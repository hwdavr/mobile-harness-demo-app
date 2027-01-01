# Shared by build.sh and run-unit-tests.sh.
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO="$(cd "$HERE/../../.." && pwd)"
IMAGE="${EVAL_ANDROID_IMAGE:-notes-eval-android:sdk34}"

# Export committed files only: untracked files such as local.properties can never enter the image or a run.
# The evaluation framework stays out: it holds the hidden checks, and the image does not need it.
# The app is exported at the commit the parent repository pins, not at its current checkout.
export_project() {
  local target="$1" commit="${2:-HEAD}" app
  app="$(git -C "$REPO" rev-parse "$commit:android")"
  mkdir -p "$target/android"
  git -C "$REPO" archive "$commit" -- . ':(exclude)evals' | tar -x -C "$target"
  git -C "$REPO/android" archive "$app" | tar -x -C "$target/android"
}
