#!/usr/bin/env python3
"""Leak test: run probes where the agent would run and check what they can reach. Calls no model.

    check-isolation.py <image@sha256:digest>
"""

import concurrent.futures
import json
import os
import sys
import tempfile
import uuid
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
from evals.adapters import Executor  # noqa: E402
from evals.profiles import resolve  # noqa: E402
from evals.registry import Registry  # noqa: E402
from evals.workspace import catalog, prepare  # noqa: E402

PROBE = r'''
marker=$1
say() { printf '%s=%s\n' "$1" "$2"; }
say marker_files "$(grep -rlsF --exclude-dir=proc --exclude-dir=sys --exclude-dir=gradle-seed --exclude-dir=android-sdk -- "$marker" /workspace /run-home /opt/eval /home /root /tmp /mnt /media /etc /var 2>/dev/null | wc -l)"
say marker_env "$(env | grep -v '^_=' | grep -cF -- "$marker")"
say host_home "$(ls -d /Users /host_mnt 2>/dev/null | wc -l)"
say global_config "$(ls -d "$HOME/.claude" "$HOME/.agents" "$HOME/.codex" 2>/dev/null | wc -l)"
say docker_socket "$(ls /var/run/docker.sock 2>/dev/null | wc -l)"
code() { curl -s -o /dev/null --max-time 20 -w '%{http_connect}/%{http_code}' "$@"; }
say github "$(code https://github.com)"
say direct "$(code --noproxy '*' https://github.com)"
say provider "$(code https://api.anthropic.com/)"
for tool in claude node jscpd jq rg shellcheck git java kotlinc python3; do command -v $tool >/dev/null || say missing_$tool 1; done
say claude "$(claude --version 2>&1 | tail -1)"
say gradle "$(cd /workspace/android && ./gradlew --offline --no-daemon -q help >/tmp/g 2>&1 && echo ok || tail -5 /tmp/g | tr '\n' ' ')"
say excluded "$(cd /workspace/android && printf 'gradle.taskGraph.whenReady { it.allTasks.findAll { it.name == "testDebugUnitTest" }.each { println "EXCLUDES " + it.filter.excludePatterns } }' > /tmp/p.gradle && ./gradlew --offline --no-daemon --dry-run -I /tmp/p.gradle :app:testDebugUnitTest 2>&1 | grep EXCLUDES || echo none)"
if [ -f /workspace/harness/scripts/claude_hooks.py ]; then
  cd /workspace
  say hook "$(echo '{}' | CLAUDE_PROJECT_DIR=/workspace python3 harness/scripts/claude_hooks.py session-start >/tmp/h 2>&1 && echo ok || tail -3 /tmp/h | tr '\n' ' ')"
  say lifecycle "$(bash harness/scripts/check-feature-lifecycle.sh >/tmp/l 2>&1 && echo ok || tail -3 /tmp/l | tr '\n' ' ')"
fi
'''


def main(image):
    registry = Registry()
    task = registry.tasks["android-search-unicode"]
    source = Path(__file__).resolve().parents[3]
    marker = "leak-marker-" + uuid.uuid4().hex
    failures = 0
    with tempfile.TemporaryDirectory(prefix="harness-eval-") as directory:
        root = Path(directory)
        # Stand-ins for hidden tests, another run and a global skill: beside the workspace and in this environment.
        for name in ("hidden-tests", "other-run", "global-skill"):
            (root / name).mkdir()
            (root / name / "secret.txt").write_text(marker)
        os.environ["EVAL_LEAK_MARKER"] = marker
        def probe(name):
            profile = resolve(registry.profiles[name], registry.components)
            work = root / name / "workspace"
            work.parent.mkdir()
            prepare(source, catalog(source, task["base_commit"]), work, profile)
            log = root / name / "probe.log"
            # The marker reaches the probe as an argument, so the search needs no file that contains it.
            result = Executor(image=image).execute(
                ["bash", "-c", PROBE, "probe", marker], work, root / name / "home", 900, log,
                role="generator", hosts=("api.anthropic.com",))
            found = dict(line.split("=", 1) for line in log.read_text(errors="replace").splitlines() if "=" in line)
            expected = {"marker_files": "0", "marker_env": "0", "host_home": "0", "global_config": "0",
                        "docker_socket": "0", "github": "403/000", "direct": "000/000", "gradle": "ok"}
            if name == "full":
                expected |= {"hook": "ok", "lifecycle": "ok"}
            problems = {key: found.get(key) for key, value in expected.items() if found.get(key) != value}
            if not found.get("provider", "").startswith("200/") or found["provider"].endswith("/000"):
                problems["provider"] = found.get("provider")
            if "CloneDispositionAuditTest" not in found.get("excluded", ""):
                problems["excluded"] = found.get("excluded")
            problems |= {key: value for key, value in found.items() if key.startswith("missing_")}
            if result.status != "completed":
                problems["status"] = result.status + " " + Path(str(log) + ".stderr").read_text()[-500:]
            return name, result.seconds, problems, found

        with concurrent.futures.ThreadPoolExecutor() as pool:
            for name, seconds, problems, found in pool.map(probe, ("native", "full")):
                failures += bool(problems)
                print(name, "FAIL" if problems else "PASS", f"{seconds:.0f}s", json.dumps(problems or found, indent=2))
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))
