"""Provider adapters and isolated execution transport."""

import json
import os
import re
import shutil
import signal
import subprocess
import time
import uuid
from dataclasses import dataclass
from pathlib import Path
from typing import Protocol

from .registry import Invalid, require, safe_path

USAGE_FIELDS = ("input_tokens", "output_tokens", "cached_tokens", "cost_usd", "tool_calls",
                "model_requests", "human_interventions", "internal_retries", "internal_repairs")


@dataclass
class Process:
    status: str
    exit_code: int | None
    seconds: float


def isolated_env(home):
    temp = home / "tmp"
    temp.mkdir(exist_ok=True)
    return {
        "PATH": "/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin:/opt/homebrew/bin",
        "HOME": str(home), "CODEX_HOME": str(home / ".codex"),
        "XDG_CONFIG_HOME": str(home / ".config"), "XDG_CACHE_HOME": str(home / ".cache"),
        "TMPDIR": str(temp), "LANG": "C.UTF-8",
        "GIT_CONFIG_GLOBAL": os.devnull, "GIT_CONFIG_NOSYSTEM": "1",
    }


def process(command, cwd, env, limit, log, *, stdin=None, cleanup=None):
    started = time.monotonic()
    with log.open("wb") as out, log.with_suffix(log.suffix + ".stderr").open("wb") as err:
        try:
            proc = subprocess.Popen(command, cwd=cwd, env=env, stdin=subprocess.PIPE if stdin else subprocess.DEVNULL,
                                    stdout=out, stderr=err, start_new_session=True)
        except OSError as exc:
            err.write(str(exc).encode())
            return Process("unavailable", None, time.monotonic() - started)
        status = "completed"
        try:
            proc.communicate(input=stdin, timeout=max(0.01, limit))
        except (subprocess.TimeoutExpired, KeyboardInterrupt):
            status = "timeout"
            try:
                os.killpg(proc.pid, signal.SIGKILL)
            except ProcessLookupError:
                pass
            proc.wait()
            if cleanup:
                cleanup()
            if __import__("sys").exc_info()[0] is KeyboardInterrupt:
                raise
        else:
            if cleanup:
                cleanup()
            else:
                # Remove any children left behind by a trusted local fixture.
                try:
                    os.killpg(proc.pid, signal.SIGKILL)
                except ProcessLookupError:
                    pass
        if status == "completed" and proc.returncode:
            status = "error"
        return Process(status, proc.returncode, time.monotonic() - started)


class Executor:
    """The child receives its workspace, fresh home and an argv, never the control directory."""

    def __init__(self, *, image=None, launcher=None):
        require(not (image and launcher), "Select one isolated executor")
        if image:
            require(re.fullmatch(r"[^\s]+@sha256:[0-9a-f]{64}", image), "Container image must be pinned by digest")
            require(os.getuid() != 0, "Container executor requires a non-root host user")
        self.docker = shutil.which("docker")
        require(not image or self.docker, "Docker is not on PATH")
        self.image = image
        self.launcher = launcher

    def identity(self):
        return {"image": self.image, "launcher": str(self.launcher) if self.launcher else None,
                "isolation": "container" if self.image else "external" if self.launcher else "trusted-mock-only"}

    def execute(self, argv, workspace, home, seconds, log, *, role, cwd=".", stdin=None, hosts=(), secrets=()):
        directory = workspace / safe_path(cwd)
        require(directory.resolve().is_relative_to(workspace.resolve()), "Command cwd escapes workspace")
        home.mkdir(mode=0o700, parents=True, exist_ok=True)
        env = isolated_env(home)
        if self.image:
            name = "harness-eval-" + uuid.uuid4().hex
            # /tmp must allow execution: build tools such as Room's SQLite unpack native libraries there.
            docker = [self.docker, "run", "--name", name, "--pull", "never", "--read-only", "--cap-drop", "ALL",
                      "--security-opt", "no-new-privileges", "--pids-limit", "4096",
                      "--user", f"{os.getuid()}:{os.getgid()}", "--tmpfs", "/tmp:rw,exec,nosuid,nodev",
                      "--mount", f"type=bind,source={workspace},target=/workspace",
                      "--mount", f"type=bind,source={home},target=/run-home",
                      "--workdir", str(Path("/workspace") / cwd), "--interactive",
                      "--env", "HOME=/run-home", "--env", "CODEX_HOME=/run-home/.codex",
                      "--env", "XDG_CONFIG_HOME=/run-home/.config", "--env", "XDG_CACHE_HOME=/run-home/.cache",
                      # An anonymous volume starts as a copy of the image's dependency cache and dies with the container.
                      "--mount", "type=volume,target=/opt/gradle-seed",
                      "--env", "GIT_CONFIG_NOSYSTEM=1", "--env", "GIT_CONFIG_GLOBAL=/dev/null"]
            for person in ("AUTHOR", "COMMITTER"):
                docker += ["--env", f"GIT_{person}_NAME=Benchmark", "--env", f"GIT_{person}_EMAIL=benchmark@invalid"]
            # Docker's control client requires its own host context. This environment is not passed to the container.
            daemon_env = {key: os.environ[key] for key in ("HOME", "DOCKER_HOST", "DOCKER_CONTEXT") if key in os.environ}
            daemon_env["PATH"] = env["PATH"]
            def control(*command, check=True):
                done = subprocess.run([self.docker, *command], env=daemon_env, stdin=subprocess.DEVNULL,
                                      stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=60)
                require(not check or done.returncode == 0,
                        f"docker {command[0]} failed: {done.stdout.decode(errors='replace').strip()}")

            def cleanup():
                control("rm", "-f", "-v", name, check=False)
                control("rm", "-f", "-v", name + "-proxy", check=False)
                control("network", "rm", name, check=False)

            if role in {"generator", "reviewer"} and hosts:
                # An internal network has no route out. The proxy on it forwards only to the model provider, so an
                # agent cannot fetch the finished app, or anything else, from the internet.
                try:
                    control("network", "create", "--internal", name)
                    control("run", "-d", "--name", name + "-proxy", "--pull", "never", "--read-only",
                            "--cap-drop", "ALL", "--security-opt", "no-new-privileges", self.image,
                            "python3", "/opt/eval/proxy.py", *hosts)
                    control("network", "connect", "--alias", "egress", name, name + "-proxy")
                except (Invalid, subprocess.TimeoutExpired):
                    cleanup()
                    raise
                docker += ["--network", name, "--env", "HTTPS_PROXY=http://egress:3128"]
                for key in secrets:
                    if key in os.environ:
                        daemon_env[key] = os.environ[key]
                        docker += ["--env", key]
            else:
                docker += ["--network", "none"]

            result = process(docker + [self.image, *argv], log.parent, daemon_env, seconds,
                             log, stdin=stdin, cleanup=cleanup)
            if result.exit_code == 125 and result.status == "error":
                result.status = "unavailable"
            return result
        if self.launcher:
            # The launcher is a trusted operator integration. Its job is to present only these mounts in a fresh guest.
            command = [str(self.launcher), role, str(workspace), str(home), str(cwd), "--", *argv]
            if role in {"generator", "reviewer"}:
                env.update({key: os.environ[key] for key in secrets if key in os.environ})
            return process(command, log.parent, env, seconds, log, stdin=stdin)
        require(role == "check", "A real agent requires an isolated executor")
        return process(argv, directory, env, seconds, log, stdin=stdin)


def empty_usage():
    return dict.fromkeys(USAGE_FIELDS)


class Adapter(Protocol):
    name: str
    supports_resume: bool
    hard_budget_fields: frozenset[str]

    def execute(self, *, prompt, workspace, home, model, effort, seconds, log,
                profile, role="generator", session=None, cost=None, tools="") -> dict: ...


class Mock:
    name = "mock"
    supports_resume = True
    hard_budget_fields = frozenset({"seconds", "tokens", "cost_usd"})

    def __init__(self, responses=None):
        self.responses = responses or [{"files": {"delivery.md": "Mock planning artifact.\n"}}]

    def execute(self, *, prompt, workspace, home, model, effort, seconds, log,
                profile, role="generator", session=None, cost=None, tools=""):
        started = time.monotonic()
        home.mkdir(mode=0o700, parents=True, exist_ok=True)
        index = int(session) if session else 0
        response = self.responses[min(index, len(self.responses) - 1)]
        for name, value in response.get("files", {}).items():
            path = workspace / safe_path(name)
            require(path.resolve().is_relative_to(workspace.resolve()), "Mock file escapes workspace")
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(value)
        log.write_text(json.dumps({"mock": True, "attempt": index + 1}) + "\n")
        usage = empty_usage()
        usage.update(input_tokens=0, output_tokens=0, cached_tokens=0, cost_usd=0,
                     tool_calls=0, model_requests=0, human_interventions=0, internal_retries=0, internal_repairs=0)
        return {"status": response.get("status", "completed"), "seconds": time.monotonic() - started,
                "exit_code": 0, "session": str(index + 1), "usage": usage, "message": response.get("message", "")}


def codex_events(log):
    usage = empty_usage()
    session = message = None
    turns, tool_ids = [], set()
    completed = failed = False
    for line in log.read_text(errors="replace").splitlines():
        try:
            event = json.loads(line)
        except json.JSONDecodeError:
            continue
        if not isinstance(event, dict):
            continue
        event_type = event.get("type")
        if event_type == "thread.started":
            session = event.get("thread_id")
        if event_type == "turn.failed":
            failed = True
        if event_type == "turn.completed":
            completed = True
            turns.append(event.get("usage") or {})
        if event_type in {"item.completed", "item.started"}:
            item = event.get("item") or {}
            if item.get("type") in {"command_execution", "mcp_tool_call", "web_search"} and item.get("id"):
                tool_ids.add(item["id"])
            if event_type == "item.completed" and item.get("type") == "agent_message":
                message = item.get("text")
    if completed and not failed:
        for field, codex_field in (("input_tokens", "input_tokens"), ("output_tokens", "output_tokens"),
                                   ("cached_tokens", "cached_input_tokens")):
            values = [turn.get(codex_field) for turn in turns]
            if all(type(value) is int and value >= 0 for value in values):
                usage[field] = sum(values)
        # This is the JSONL-observable subset, including no emitted events.
        usage["tool_calls"] = len(tool_ids)
        usage["human_interventions"] = 0  # unattended invocation
    return session, message, usage, completed and not failed


class Codex:
    name = "codex"
    supports_resume = True
    hard_budget_fields = frozenset({"seconds"})

    def __init__(self, executor):
        self.executor = executor

    def execute(self, *, prompt, workspace, home, model, effort, seconds, log,
                profile, role="generator", session=None, cost=None, tools=""):
        require(not tools, "Codex cannot limit the reviewer to reading tools")
        on = profile["components"]
        args = ["codex", "-a", "never", "exec", "--json", "--skip-git-repo-check",
                "--sandbox", "read-only" if role == "reviewer" else "workspace-write",
                "--model", model, "-c", "web_search=\"disabled\"",
                "-c", "shell_environment_policy.exclude=[\"OPENAI_API_KEY\"]",
                "-c", 'project_root_markers=[".git"]', "--enable" if "policy-engine" in on else "--disable", "hooks"]
        if effort:
            args += ["-c", "model_reasoning_effort=" + json.dumps(effort)]
        args += ["--trust"]
        if "policy-engine" in on:
            args += ["--dangerously-bypass-hook-trust"]
        if role == "reviewer":
            args += ["--ephemeral"]
        if session and role == "generator":
            args += ["resume", session]
        args.append("-")
        result = self.executor.execute(args, workspace, home, seconds, log,
                                       role=role, stdin=prompt.encode(),
                                       hosts=("api.openai.com",), secrets=("OPENAI_API_KEY",))
        session, message, usage, complete = codex_events(log)
        status = result.status if result.status != "completed" or complete else "error"
        return {**vars(result), "status": status, "session": session, "usage": usage, "message": message}


def claude_events(log):
    """Read a stream-json log. Usage comes from the per-model totals, which include subagents."""
    usage = empty_usage()
    session = message = result = None
    tools, requests = set(), set()
    for line in log.read_text(errors="replace").splitlines():
        try:
            event = json.loads(line)
        except json.JSONDecodeError:
            continue
        if not isinstance(event, dict):
            continue
        session = event.get("session_id") or session
        if event.get("type") == "assistant":
            body = event.get("message") or {}
            requests.add(body.get("id"))
            tools |= {block.get("id") for block in body.get("content") or []
                      if isinstance(block, dict) and block.get("type") == "tool_use"}
        if event.get("type") == "result":
            result = event
    if result is None:
        return session, message, usage, "error"
    message = result.get("result")
    models = result.get("modelUsage")
    if isinstance(models, dict) and models:
        def total(*fields):
            return complete_total([model.get(field) for model in models.values() for field in fields])

        usage["input_tokens"] = total("inputTokens", "cacheReadInputTokens", "cacheCreationInputTokens")
        usage["cached_tokens"] = total("cacheReadInputTokens")
        usage["output_tokens"] = total("outputTokens")
    cost = result.get("total_cost_usd")
    usage["cost_usd"] = cost if type(cost) in (int, float) else None
    usage["tool_calls"] = len(tools - {None})
    usage["model_requests"] = len(requests - {None})
    usage["human_interventions"] = 0
    status = "completed" if result.get("subtype") == "success" and not result.get("is_error") else (
        "budget" if result.get("subtype") == "error_max_budget_usd" else "error")
    return session, message, usage, status


def limit_state(log):
    """The account's five-hour allowance as last seen in a log: when, share used, reset time, and whether it ran out."""
    seen, share, resets, hit = "", 0, 0, False
    for line in log.read_text(errors="replace").splitlines():
        if '"rate_limit_event"' not in line and '"usage_limit_reached"' not in line:
            continue
        try:
            event = json.loads(line)
        except json.JSONDecodeError:
            continue
        if not isinstance(event, dict):
            continue
        if event.get("type") == "result" and event.get("api_error") == "usage_limit_reached":
            hit = True
        if event.get("type") == "rate_limit_event":
            window = ((event.get("rate_limit_info") or {}).get("unifiedWindows") or {}).get("five_hour") or {}
            if type(window.get("resetsAt")) in (int, float):
                seen, share, resets = event.get("written_at") or seen, window.get("utilization") or 0, window["resetsAt"]
    return seen, share, resets, hit


def turn_usage(session_total, previous):
    """One turn's share of a resumed session, whose cost and tokens are reported as running totals."""
    usage = dict(session_total)
    for key in ("input_tokens", "cached_tokens", "output_tokens", "cost_usd"):
        if previous and usage[key] is not None:
            usage[key] = None if previous[key] is None else usage[key] - previous[key]
            require(usage[key] is None or usage[key] >= 0, f"Session total of {key} went down")
    return usage


def complete_total(values):
    return sum(values) if values and all(type(value) in (int, float) for value in values) else None


class Claude:
    name = "claude"
    supports_resume = True
    hard_budget_fields = frozenset({"seconds", "cost_usd"})

    def __init__(self, executor, single_model=False):
        self.executor = executor
        self.single_model = single_model
        self.totals = {}

    def execute(self, *, prompt, workspace, home, model, effort, seconds, log,
                profile, role="generator", session=None, cost=None, tools=""):
        # Same permissions for every profile. The container is the boundary; the harness's own deny rules and
        # hooks still apply on top where its settings are present. Web tools are off: there is no web access.
        args = ["claude", "-p", "--output-format", "stream-json", "--verbose", "--model", model,
                "--setting-sources", "project", "--strict-mcp-config", "--permission-prompts", "none"]
        if role == "reviewer":
            args += ["--tools", tools, "--no-session-persistence"]
        else:
            args += ["--permission-mode", "acceptEdits", "--allowedTools", "Bash",
                     "--disallowedTools", "WebFetch,WebSearch"]
        if effort:
            args += ["--effort", effort]
        if cost is not None:
            args += ["--max-budget-usd", f"{cost:.4f}"]
        if session and role == "generator":
            args += ["--resume", session]
        # Agent files can name their own model. Forcing one here leaves the harness under test unchanged.
        one = [f"CLAUDE_CODE_SUBAGENT_MODEL={model}", "CLAUDE_CODE_SUBAGENT_MODEL_FORCE=1"] if self.single_model else []
        result = self.executor.execute(
            ["env", "DISABLE_AUTOUPDATER=1", "CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC=1", *one, *args],
            workspace, home, seconds, log, role=role, stdin=prompt.encode(),
            hosts=("api.anthropic.com",), secrets=("ANTHROPIC_API_KEY", "CLAUDE_CODE_OAUTH_TOKEN"))
        previous = self.totals.get(session)
        session, message, total, status = claude_events(log)
        usage = turn_usage(total, previous)
        self.totals[session] = total
        if result.status in {"timeout", "unavailable"}:
            status = result.status
        elif limit_state(log)[3]:
            status = "usage-limit"
        return {**vars(result), "status": status, "session": session, "usage": usage, "message": message}


ADAPTERS = {"claude": Claude, "codex": Codex}
