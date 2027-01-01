"""Paired scheduling, independent grading and durable run records."""

import concurrent.futures
import datetime
import json
import os
import random
import re
import shutil
import tempfile
import time
from pathlib import Path

from .adapters import ADAPTERS, limit_state
from .grading import evaluate, gate_status, review_candidate
from .metrics import complete_sum, metric_scores, raw_metrics
from .profiles import instructions
from .reuse import measure, shared_code
from .registry import Invalid, applicable, digest, file_digest, load, require
from .workspace import (capture, catalog, check_effective, clean_links, git,
                        guard_metadata, history, prepare, process_file)

# A long run uses about half of the account's five-hour allowance, so one started later than this would be cut off.
LIMIT_SHARE = 0.4
MAX_CUT_OFF = 2
NATIVE = {"implementation": "overlay", "components": []}
DECISION = "DECISION NEEDED:"
HANDOVER = "NEW SESSION NEEDED:"
MAX_APPROVALS = 6
# Planning, two slices, the review and a round of fixes need five.
MAX_SESSIONS = 8
# Every profile gets the same rule and the same answers, so approvals are measured instead of deciding the result.
UNATTENDED = (f"If you need a person's approval or decision before you can continue, end your turn with one last line "
              f"starting `{DECISION}` followed by the question. The answer arrives in the next turn. "
              f"If your workflow calls for a new session, do not propose staying in this one: end your turn with one last "
              f"line starting `{HANDOVER}` followed by the message that starts it. The new session sees only that message "
              "and the files in the workspace. Otherwise finish the task.")
APPROVAL = ("Approved by the user. Where you offered options, take the one you recommend, "
            "within the stated requirements. This does not approve doing work here that your workflow gives to a new "
            f"session: when you reach that point, end your turn with the `{HANDOVER}` line. Otherwise continue.")


def save(path, value):
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(value, indent=2, allow_nan=False) + "\n")
    temporary.replace(path)


def now():
    return datetime.datetime.now(datetime.UTC).isoformat()


def platform_scope(task):
    """Both apps have most features, so a task that does not name its app cannot be graded fairly."""
    names = {"android": "Android", "ios": "iOS"}
    name = names.get(task["platform"])
    if not name:
        return None
    other = names[next(key for key in names if key != task["platform"])]
    return f"Platform\n{name} only, in `{task['platform']}/`. Leave the {other} app unchanged."


def task_prompt(task, profile):
    if task["level"] == "workflow":
        action = "Implement the requested change in the workspace."
    else:
        action = f"Perform the requested {task['level']} task and put the deliverable in delivery.md."
    return "\n\n".join(part for part in (action, task_text(task), UNATTENDED, instructions(profile, task)) if part)


def environment(task):
    return "Environment\n" + "\n".join(task["environment"]["setup"])


def session_prompt(message, task, profile):
    """What a new session is told: the user's message and the standing facts, not the earlier conversation."""
    return "\n\n".join(part for part in (message, environment(task), UNATTENDED, instructions(profile, task)) if part)


def task_text(task):
    return "\n\n".join((
        f"# {task['title']}\n{task['description']}",
        platform_scope(task),
        "Requirements\n" + "\n".join(f"- R{i}: {line}" for i, line in enumerate(task["requirements"], 1)),
        "Public acceptance criteria\n" + "\n".join(f"- {line}" for line in task["acceptance_criteria"]),
        environment(task),
    ))


def last_line(message, marker):
    """What follows the marker when the turn's last line starts with it, or None."""
    lines = [line.strip().strip("*`") for line in (message or "").splitlines() if line.strip()]
    return lines[-1][len(marker):].strip(" *`") if lines and lines[-1].startswith(marker) else None


def ask(message):
    """The question in a turn that ends by asking for a decision, or None."""
    return last_line(message, DECISION)


def handover(message):
    """The message that starts the next session, or None when the turn does not ask for one."""
    asked = last_line(message, HANDOVER)
    if asked or ask(message):
        return asked
    # The workflow's own closing words, for an agent that forgets the marker.
    found = re.search(r"`(Continue [^`\n]+ with [^`\n]+)`", message or "")
    return found[1] if found and re.search(r"new session", message, re.I) else None


class UsageLimit(Exception):
    """The account's allowance ran out during a run. Its half-finished work says nothing about the harness."""


def wait_for_allowance(output, sleep=time.sleep, clock=time.time):
    """Wait for the five-hour allowance to reset when the last run left too little of it for another one."""
    states = [limit_state(log) for place in ("runs", "interrupted")
              for log in output.glob(f"{place}/*/attempt-*/agent*.jsonl")]
    _, share, resets, _ = max(states, default=("", 0, 0, False))
    if share > LIMIT_SHARE and clock() < resets:
        print(f"{share:.0%} of the five-hour allowance is used. Waiting until "
              f"{datetime.datetime.fromtimestamp(resets):%d %b %H:%M}.", flush=True)
        while clock() < resets + 60:
            sleep(30)


def run_agent(adapter, prompt, log, deadline, cost, session, *, start=lambda message: message, **options):
    """One attempt: agent turns, with a scripted user who approves each decision and opens each requested session."""
    turns, decisions, sessions = [], [], 1
    while True:
        spent = complete_sum(turn["usage"]["cost_usd"] for turn in turns) or 0
        turn = adapter.execute(
            prompt=prompt, session=session, seconds=max(0.01, deadline - time.monotonic()),
            cost=None if cost is None else max(0.0001, cost - spent),
            log=log if not turns else log.with_name(f"{log.stem}-{len(turns) + 1}{log.suffix}"), **options)
        turns.append(turn)
        session = turn.get("session") if adapter.supports_resume else None
        question = ask(turn.get("message")) if turn["status"] == "completed" else None
        following = handover(turn.get("message")) if turn["status"] == "completed" else None
        status = turn["status"]
        if question is None and following is None:
            break
        if following is not None:
            if sessions == MAX_SESSIONS:
                status = "session-limit"
                break
        else:
            decisions.append(question)
            if not session or len(decisions) > MAX_APPROVALS:
                status = "approval-limit"
                break
        if time.monotonic() >= deadline:
            status = "timeout"
            break
        if following is not None:
            prompt, session, sessions = start(following), None, sessions + 1
        else:
            prompt = APPROVAL
    usage = {key: complete_sum(turn["usage"][key] for turn in turns) for key in turns[0]["usage"]}
    usage["human_interventions"] = len(decisions)
    return {**turns[-1], "status": status, "seconds": sum(turn["seconds"] for turn in turns),
            "session": session, "usage": usage, "decisions": decisions, "turns": len(turns), "sessions": sessions}


def make_plan(tasks, profiles, repetitions, seed, source, settings, registry):
    rng = random.Random(seed)
    entries = []
    for repetition in range(1, repetitions + 1):
        blocks = list(tasks)
        rng.shuffle(blocks)
        for task in blocks:
            checks, evaluator_version = registry.checks(task)
            cols = list(profiles)
            rng.shuffle(cols)
            commits = catalog(source, task["base_commit"], settings.get("harness_revision"),
                              task.get("harness_commit"))
            budget = {**task["budget"], **settings["budget_override"]}
            if settings["mode"] == "equal-budget":
                budget["attempts"] = 1
            else:
                require(any(check["mandatory"] and check["visibility"] == "public" and applicable(check, task)
                            for check in checks), f'{task["id"]}: equal-target needs a mandatory public check')
            rubric = registry.rubrics[task["rubric"]]
            bundles = {}
            for check in checks:
                if "bundle" in check:
                    root = registry.root / "evaluators/bundles" if check.get("public_development_fixture") else registry.private
                    bundle = root / check["bundle"] if root else None
                    bundles[check["id"]] = (
                        {str(p.relative_to(bundle)): file_digest(p) for p in sorted(bundle.rglob("*"))
                         if p.is_file() and not p.is_symlink()}
                        if bundle and bundle.is_dir() else None)
                    # Without its hidden tests a run could not be graded, after the money was spent.
                    require(bundles[check["id"]], f'{task["id"]}: hidden tests "{check["bundle"]}" not found. '
                                                  "Pass their folder with --private.")
            for profile in cols:
                config = {
                    "task": task["id"], "task_version": task["version"], "task_digest": digest(task),
                    "dataset": task["dataset"], "dataset_config": registry.datasets[task["dataset"]],
                    "commits": commits, "profile": profile, "repetition": repetition,
                    # Runs made before this rule kept planning and every slice in one session.
                    "session_rule": "workflow",
                    "platform": task["platform"], "size": task["size"], "categories": task["categories"],
                    "level": task["level"], "budget": budget, "environment": task["environment"],
                    "evaluator": {"id": task["evaluator"], "version": evaluator_version, "digest": digest(checks),
                                  "private_bundles": bundles},
                    "rubric": {"id": rubric["id"], "version": rubric["version"], "digest": digest(rubric)},
                }
                entries.append({"id": f"{len(entries)+1:04d}-{task['id']}-{profile['id']}-r{repetition}", **config})
    return {"schema_version": 1, "seed": seed, "source": str(source), "settings": settings, "runs": entries}


def rebuild_candidate(base, snapshot, patch, changed, profile):
    shutil.copytree(base, snapshot, symlinks=True)
    # The same project instructions and build tree are used by the judge for all profiles.
    # Profile-only files remain in the archived raw diff, but never change the external runner's tools.
    relevant = [path for path in changed if not process_file(path)]
    if relevant:
        git(snapshot, "apply", "--binary", *[f"--include={path}" for path in relevant], "-", input=patch.read_bytes())
    clean_links(snapshot)


def rebuild_saved(source, entry, task, folder, patch, changed):
    """The app before and after a saved run's change, for checks that are added later."""
    base, snapshot = folder / "base", folder / "candidate"
    prepare(Path(source), entry["commits"], base, NATIVE, grading=True, **history(task))
    rebuild_candidate(base, snapshot, patch, changed, entry["profile"])
    return base, snapshot


def attempt_summary(agent):
    # Raw stdout is stored separately. This summary intentionally excludes model text.
    return {key: value for key, value in agent.items() if key != "message"}


def execute_run(config, plan, registry, source, folder, executor, adapter):
    started = time.monotonic()
    launch_at = now()
    folder.mkdir(mode=0o700, exist_ok=True)
    task = registry.tasks[config["task"]]
    checks, _ = registry.checks(task)
    rubric = registry.rubrics[task["rubric"]]
    settings = plan["settings"]
    profile = config["profile"]
    mobile = "harness-core" in config["commits"]
    attempts, reviews = [], []
    effective = {}
    reuse = {"status": "na"}
    final_evidence = {"changed_files": []}
    error = None
    try:
        with tempfile.TemporaryDirectory(prefix="harness-eval-") as directory:
            private = Path(directory)
            work, base = private / "workspace", private / "evaluation-base"
            heads = prepare(source, config["commits"], work, profile, **history(task))
            effective = check_effective(work, profile, mobile)
            guard_metadata(work, heads, private / "evidence")
            prepare(source, config["commits"], base, NATIVE, grading=True, **history(task))
            prompt = task_prompt(task, profile)
            session = None
            deadline = time.monotonic() + config["budget"]["seconds"]
            counter = []
            for index in range(1, config["budget"]["attempts"] + 1):
                if time.monotonic() >= deadline:
                    break
                attempt_dir = folder / f"attempt-{index}"
                attempt_dir.mkdir()
                cap = config["budget"].get("cost_usd")
                if cap is not None:
                    cap -= complete_sum(row["agent"]["usage"]["cost_usd"] for row in attempts) or 0
                    if cap <= 0:
                        break
                agent = run_agent(
                    adapter, prompt, attempt_dir / "agent.jsonl", deadline, cap, session,
                    workspace=work, home=private / "generator-home", model=settings["model"],
                    effort=settings["effort"], profile=profile,
                    start=lambda message: session_prompt(message, task, profile),
                )
                if agent["status"] == "usage-limit":
                    raise UsageLimit
                session = agent.get("session") if adapter.supports_resume else None
                candidate_seconds = time.monotonic() - started
                patch = attempt_dir / "candidate.diff"
                evidence = capture(work, heads, private / "evidence", patch)
                save(attempt_dir / "workspace-state.json", evidence)
                final_evidence = evidence
                snapshot = private / f"candidate-{index}"
                attempt = {
                    "index": index, "agent": attempt_summary(agent), "evidence": evidence,
                    "candidate_seconds": candidate_seconds, "checks": [], "accepted": False,
                    "public_gate": None, "mandatory_gate": "inconclusive",
                    "raw_ref": attempt_dir.name,
                }
                attempts.append(attempt)
                rebuild_candidate(base, snapshot, patch, evidence["changed_files"], profile)
                counter.append((attempt, snapshot, attempt_dir))
                if settings["mode"] == "equal-target":
                    public = evaluate(task, checks, "public", snapshot, evidence, executor,
                                      attempt_dir / "public", registry.private, lambda: deadline - time.monotonic())
                    attempt["checks"] = public
                    attempt["public_gate"] = gate_status(public)
                    if agent["status"] != "completed" or attempt["public_gate"] != "fail":
                        break
                    feedback = [check["feedback"] for check in checks if check.get("feedback")
                                and any(row["id"] == check["id"] and row["status"] == "fail" for row in public)]
                    prompt = task_prompt(task, profile) + "\n\nThe public check target was not met. " + " ".join(feedback)
                else:
                    break
            for attempt, snapshot, attempt_dir in counter:
                if settings["mode"] == "equal-budget":
                    attempt["checks"] = evaluate(task, checks, "public", snapshot, attempt["evidence"], executor,
                                                 attempt_dir / "public", registry.private)
                sealed = evaluate(task, checks, "sealed", snapshot, attempt["evidence"], executor,
                                  attempt_dir / "sealed", registry.private)
                attempt["checks"] += sealed
                sealed_status = gate_status(sealed)
                combined = gate_status(attempt["checks"])
                attempt["mandatory_gate"] = "fail" if "fail" in (sealed_status, combined) else (
                    "pass" if sealed_status == combined == "pass" else "inconclusive")
                attempt["accepted"] = (attempt["mandatory_gate"] == "pass"
                                       and attempt["agent"]["status"] == "completed")
            if counter:
                final, snapshot, attempt_dir = counter[-1]
                shutil.copyfile(attempt_dir / "candidate.diff", folder / "candidate.diff")
                save(folder / "workspace-state.json", final["evidence"])
                reuse = measure(base, snapshot, task["platform"])
                if settings["evaluator_models"]:
                    artifact = snapshot / "delivery.md"
                    reviews = review_candidate(
                        task, rubric, (folder / "candidate.diff").read_text(errors="replace"),
                        artifact.read_text(errors="replace") if artifact.is_file() and not artifact.is_symlink() else None,
                        final["checks"], ADAPTERS[settings["evaluator_adapter"]](executor), settings["evaluator_models"],
                        folder / "reviews", settings["evaluator_seconds"], reuse=reuse,
                        shared=shared_code(base, task["platform"]),
                    )
    except (Invalid, OSError, ValueError) as exc:
        error = str(exc)
    final = attempts[-1] if attempts else {}
    scores, quality, coverage = metric_scores(rubric, final.get("checks", []), reviews)
    module_rules = task["environment"].get("modules", {})
    metrics = raw_metrics(attempts, reviews, time.monotonic() - started, final_evidence["changed_files"],
                          module_rules, settings["mode"])
    result = {
        "schema_version": 1, **config, "started_at": launch_at, "finished_at": now(), "effective_paths": effective,
        "model": settings["model"], "effort": settings["effort"], "adapter": adapter.name,
        "executor": settings["executor"], "mode": settings["mode"], "deviations": settings["deviations"],
        "mandatory_gate": final.get("mandatory_gate", "inconclusive"),
        "termination": final.get("agent", {}).get("status", "unavailable"),
        "accepted": metrics["final_accepted"], "error": error, "attempts": attempts, "reviews": reviews,
        "quality": {"metrics": scores, "weighted_score": quality, "scored_weight_fraction": coverage},
        "metrics": metrics, "reuse": reuse,
    }
    save(folder / "run.json", result)
    return result


def run_plan(plan, registry, output, executor, adapter, parallel, resume=False):
    output.mkdir(mode=0o700, parents=True, exist_ok=resume)
    manifest = output / "experiment.json"
    if resume:
        require(load(manifest) == plan, "Resume requires the identical experiment plan and evaluator versions")
    else:
        save(manifest, plan)
    lock = output / ".lock"
    try:
        lock.mkdir()
    except FileExistsError as exc:
        raise Invalid(f"Experiment is locked: {lock}. Remove the lock only after confirming no runner is active.") from exc
    try:
        folders = output / "runs"
        folders.mkdir(exist_ok=True)

        def execute(entry):
            target = folders / entry["id"]
            if (target / "run.json").exists():
                return load(target / "run.json")
            for _ in range(MAX_CUT_OFF + 1):
                if target.exists():
                    interrupted = output / "interrupted"
                    interrupted.mkdir(exist_ok=True)
                    target.rename(interrupted / f'{target.name}-{time.time_ns()}')
                wait_for_allowance(output)
                try:
                    return execute_run(entry, plan, registry, Path(plan["source"]), target, executor, adapter)
                except UsageLimit:
                    print(f'{entry["id"]} was cut off by the usage limit and will be redone.', flush=True)
            raise Invalid(f'{entry["id"]} was cut off by the usage limit {MAX_CUT_OFF + 1} times')

        with concurrent.futures.ThreadPoolExecutor(max_workers=parallel) as workers:
            return list(workers.map(execute, plan["runs"]))
    finally:
        lock.rmdir()
