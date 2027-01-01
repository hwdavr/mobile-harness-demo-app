#!/usr/bin/env bash
# Run the Android unit tests on an untouched export, with no network:
#   run-unit-tests.sh <new-output-dir> [parent-commit] [extra Gradle arguments...]
set -euo pipefail
source "$(dirname "$0")/common.sh"
[[ $# -ge 1 ]] || { echo "usage: $0 <new-output-dir> [parent-commit] [gradle args...]" >&2; exit 2; }
output="$1"; commit="${2:-HEAD}"; shift; [[ $# -gt 0 ]] && shift
mkdir "$output"
stage="$(mktemp -d)"
container=""
cleanup() { rm -r "$stage"; [[ -z "$container" ]] || docker rm -f "$container" >/dev/null; }
trap cleanup EXIT
export_project "$stage/project" "$commit"

container="$(docker create --platform linux/amd64 --network none --cap-drop ALL \
  --security-opt no-new-privileges --pids-limit 4096 "$IMAGE" bash -c '
    set -e
    cp -r /input /home/eval/project
    cd /home/eval/project/android
    exec ./gradlew --offline --no-daemon --console=plain --continue :app:testDebugUnitTest "$@"
  ' run "$@")"
docker cp -q "$stage/project" "$container:/input"
status=0
docker start -a "$container" >"$output/gradle.log" 2>&1 || status=$?
docker cp -q "$container:/home/eval/project/android/app/build/test-results/testDebugUnitTest" "$output/results" || true
docker cp -q "$container:/home/eval/project/android/app/build/reports/tests/testDebugUnitTest" "$output/report" || true

python3 - "$output/results" <<'PY'
import sys, xml.etree.ElementTree as ET
from pathlib import Path
total = skipped = 0
failed = []
for path in sorted(Path(sys.argv[1]).glob("TEST-*.xml")):
    for case in ET.parse(path).getroot().iter("testcase"):
        total += 1
        skipped += case.find("skipped") is not None
        if case.find("failure") is not None or case.find("error") is not None:
            failed.append(f'{case.get("classname")}.{case.get("name")}')
print(f"tests {total}, failed {len(failed)}, skipped {skipped}")
print("\n".join(f"  FAILED {name}" for name in failed))
if not total:
    sys.exit("No test results were produced")
PY
echo "gradle exit code $status"
exit "$status"
