#!/usr/bin/env bash
# Build the offline Android image: build.sh [parent-commit]
set -euo pipefail
source "$(dirname "$0")/common.sh"
SDK="${ANDROID_HOME:-$HOME/Library/Android/sdk}"
[[ -s "$SDK/licenses/android-sdk-license" ]] || {
  echo "Accept the Android SDK licence on this computer first (Android Studio or sdkmanager --licenses)." >&2; exit 2; }
context="$(mktemp -d)"
trap 'rm -r "$context"' EXIT
export_project "$context/project" "${1:-HEAD}"
# Tasks that start from an older app version need the libraries that version used.
mkdir "$context/older"
python3 - "$HERE/../../benchmarks" <<'PY' | while read -r commit; do export_project "$context/older/$commit" "$commit"; done
import json, sys
from pathlib import Path
tasks = [json.loads(path.read_text()) for path in Path(sys.argv[1]).glob("android-*.json")]
print("\n".join(sorted({task["base_commit"] for task in tasks if task.get("harness_commit")})))
PY
mkdir "$context/licenses"
cp "$SDK/licenses/android-sdk-license" "$context/licenses/"
cp "$HERE/exclude-tests.gradle" "$HERE/proxy.py" "$HERE/enter.sh" "$context/"
docker build --platform linux/amd64 --progress plain -t "$IMAGE" -f "$HERE/Dockerfile" "$context"
