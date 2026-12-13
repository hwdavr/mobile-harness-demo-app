#!/usr/bin/env bash

set -euo pipefail

# Ported from the ios app: exercises the common gate with --platform ios.
COMMON_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../../../../.." && pwd)"
APP_ROOT="$COMMON_ROOT/ios"
export HARNESS_PLATFORM=ios
# iOS target names come from ios/harness/platform_adapter.py; this test never hardcodes them.
APP_TARGET="$(python3 "$COMMON_ROOT/harness/scripts/lib/harness_platform.py" ios get APP_TARGET)"
UNIT_TEST_TARGET="$(python3 "$COMMON_ROOT/harness/scripts/lib/harness_platform.py" ios get UNIT_TEST_TARGET)"
UI_TEST_TARGET="$(python3 "$COMMON_ROOT/harness/scripts/lib/harness_platform.py" ios get UI_TEST_TARGET)"
: "${APP_TARGET:?}" "${UNIT_TEST_TARGET:?}" "${UI_TEST_TARGET:?}"
export APP_TARGET UNIT_TEST_TARGET UI_TEST_TARGET
REPO_ROOT="$COMMON_ROOT"
VALIDATOR="$REPO_ROOT/harness/scripts/check-evaluation-fix-contract.sh"
FIXTURE_ROOT=$(mktemp -d "${TMPDIR:-/tmp}/review-lifecycle-test.XXXXXX")
trap 'rm -rf "$FIXTURE_ROOT"' EXIT

fail_test() {
  echo "FAIL: $1" >&2
  exit 1
}

expect_failure() {
  local expected="$1"
  shift
  local output
  if output=$(HARNESS_PROJECT_ROOT="$FIXTURE_ROOT" "$@" 2>&1); then
    fail_test "validator unexpectedly accepted fixture"
  fi
  printf '%s\n' "$output" | grep -Fq "$expected" || {
    echo "$output" >&2
    fail_test "validator did not report '$expected'"
  }
}

FEATURE_DIR="$FIXTURE_ROOT/.scratch/2026-08-29-fixture"

write_tracker() {
  local status="$1"
  mkdir -p "$FEATURE_DIR" "$FIXTURE_ROOT/docs/product"
  printf '%s\n' \
    '# Fixture' \
    '<!-- HARNESS_TRACKER_START -->' \
    '| ID | Feature | Workspace | Status | Updated | Notes |' \
    '|---|---|---|---|---|---|' \
    "| fixture | Fixture | [.scratch/2026-08-29-fixture/](../../.scratch/2026-08-29-fixture/) | $status | 2026-08-30 | Contract fixture |" \
    '<!-- HARNESS_TRACKER_END -->' \
    > "$FIXTURE_ROOT/docs/product/product.md"
}

write_feature() {
  local result_text="${1:-1 test passed}"
  local status="${2:-passing}"
  mkdir -p "$FEATURE_DIR" "$FIXTURE_ROOT/${UNIT_TEST_TARGET}"
  cat > "$FEATURE_DIR/feature_list.json" <<JSON
{
  "features": [{
    "id": "US-1",
    "status": "$status",
    "acceptance_test_ids": ["TC-US-1-01"],
    "evidence": [{
      "test_id": "TC-US-1-01",
      "executed_command": "xcodebuild test -project ${APP_TARGET}.xcodeproj -scheme ${APP_TARGET} -only-testing:${UNIT_TEST_TARGET}/FixtureTest",
      "exit_status": 0,
      "result": "$result_text"
    }]
  }]
}
JSON
  printf '%s\n' \
    '# Sprint Contract' \
    '' \
    '| Test ID | Covers AC | Test layer | Test file and method | Shared scenario(s) | Setup and action | Required assertions | Exact command |' \
    '|---|---|---|---|---|---|---|---|' \
    '| TC-US-1-01 | AC-US-1-01 | JVM unit | '"${UNIT_TEST_TARGET}"'/FixtureTest.swift#primaryAcceptance | N/A — no API | Run fixture behavior. | Fixture expectation passes. | xcodebuild test -project '"${APP_TARGET}"'.xcodeproj -scheme '"${APP_TARGET}"' -only-testing:'"${UNIT_TEST_TARGET}"'/FixtureTest |' \
    > "$FEATURE_DIR/test-plan.md"
  cat > "$FIXTURE_ROOT/${UNIT_TEST_TARGET}/FixtureTest.swift" <<'EOF'


import XCTest

final class FixtureTest: XCTestCase {
    @Test
    func primaryAcceptance() {
        XCTAssertTrue(true)
    }
}
EOF
  printf '%s\n' '# Evaluator Rubric' > "$FEATURE_DIR/evaluator-rubric.md"
  printf '%s\n' '# Code Review' > "$FEATURE_DIR/code_review_fixture.md"
  printf '%s\n' '# Test Review' > "$FEATURE_DIR/test_review_fixture.md"
  printf '%s\n' '# Summary' > "$FEATURE_DIR/summary.md"
  rm -f "$FEATURE_DIR/evidence/stage-receipts.jsonl"
}

write_valid_evaluator_rubric() {
  cat > "$FEATURE_DIR/evaluator-rubric.md" <<'EOF'
# Evaluator Rubric

| Category | Question | Score (0-5) | Notes |
| --- | --- | ---: | --- |
| Correctness | | 5 | |
| Verification | | 5 | |
| Scope discipline | | 5 | |
| Reliability | | 5 | |
| Maintainability | | 5 | |
| Handoff readiness | | 5 | |
| Code & Test Review | | 5 | |
| Rule Applicability | | 5 | |

### Overall: 5.0 / 5

## Verdict

**Accept**
EOF
}

write_valid_fix_reports() {
  cat > "$FEATURE_DIR/code_review_fixture.md" <<'EOF'
# Code Review

## Required Findings

1. Fixture finding.
   > **Fix Status:** Fixed ✅ — fixture fix (commit abc123; verified: fixture, exit 0; 2026-08-30).

## Verdict

> **Fix Pass:** 1/1 findings fixed; 0 unresolved (2026-08-30).

**APPROVED**
EOF
  cat > "$FEATURE_DIR/test_review_fixture.md" <<'EOF'
# Test Review

## Fix Status Overlay

| Source ID / finding | Fix Status | Re-verification |
|---|---|---|
| AC-US-1-01 | Fixed ✅ | fixture |

## Fix Pass Summary

**Fixed:** 1/1. **Unresolved:** 0.

## Verdict

**APPROVED**
EOF
  printf '# Fix Pass Summary\n\n**Status**: x\n\n## Fix Pass\n' > "$FEATURE_DIR/summary.md"
  rm -f "$FEATURE_DIR/evidence/stage-receipts.jsonl"
  local stage
  for stage in "Fix Orient" "Fix Setup & Verify Baseline" "Fix Findings" "Fix Re-verify"; do
    python3 "$REPO_ROOT/harness/scripts/record-stage.py" "$FEATURE_DIR" --fix --stage "$stage" --evidence summary.md >/dev/null
  done
}

write_tracker "To be human reviewed"
write_feature
write_valid_evaluator_rubric
write_valid_fix_reports
HARNESS_PROJECT_ROOT="$FIXTURE_ROOT" bash "$VALIDATOR" .scratch/2026-08-29-fixture --evaluation

# Narrative prefixes and Markdown formatting must resolve the actual bundle path.
mkdir -p "$FIXTURE_ROOT/present.xcresult"
write_feature "result bundle copied to \`$FIXTURE_ROOT/present.xcresult\`"
write_valid_evaluator_rubric
HARNESS_PROJECT_ROOT="$FIXTURE_ROOT" bash "$VALIDATOR" .scratch/2026-08-29-fixture --evaluation
write_feature "result bundle copied to \`$FIXTURE_ROOT/missing.xcresult\`"
write_valid_evaluator_rubric
expect_failure "evidence references missing result bundle $FIXTURE_ROOT/missing.xcresult" \
  bash "$VALIDATOR" .scratch/2026-08-29-fixture --evaluation
write_feature
write_valid_evaluator_rubric

sed 's/### Overall: 5.0/### Overall: 4.9/' \
  "$FEATURE_DIR/evaluator-rubric.md" > "$FEATURE_DIR/evaluator-rubric.tmp"
mv "$FEATURE_DIR/evaluator-rubric.tmp" "$FEATURE_DIR/evaluator-rubric.md"
expect_failure "does not match arithmetic mean 5.0" \
  bash "$VALIDATOR" .scratch/2026-08-29-fixture --evaluation

write_valid_evaluator_rubric
write_feature "coverage attempt stalled and terminated" "passing"
expect_failure "contradicts success" \
  bash "$VALIDATOR" .scratch/2026-08-29-fixture --evaluation

write_feature
write_valid_evaluator_rubric
write_valid_fix_reports
write_tracker "To be human reviewed"
python3 "$REPO_ROOT/harness/scripts/record-stage.py" "$FEATURE_DIR" --fix --stage "Fix Setup & Verify Baseline" \
  --blocked "baseline red" >/dev/null
expect_failure "contains a blocked or incomplete fix stage" \
  bash "$VALIDATOR" .scratch/2026-08-29-fixture --fix

write_feature
write_valid_evaluator_rubric
write_valid_fix_reports
write_tracker "To be human reviewed"
sed 's/\*\*APPROVED\*\*/**REVISION REQUIRED**/' \
  "$FEATURE_DIR/code_review_fixture.md" > "$FEATURE_DIR/code_review_fixture.tmp"
mv "$FEATURE_DIR/code_review_fixture.tmp" "$FEATURE_DIR/code_review_fixture.md"
expect_failure "Verdict still reports a non-passing outcome" \
  bash "$VALIDATOR" .scratch/2026-08-29-fixture --fix

write_feature
write_valid_evaluator_rubric
write_valid_fix_reports
write_tracker "To be human reviewed"
HARNESS_PROJECT_ROOT="$FIXTURE_ROOT" bash "$VALIDATOR" .scratch/2026-08-29-fixture --fix

# Workspaces planned on or after 2026-12-08 keep one review.md with three parts.
# The template carries every part and heading the evaluation and fix gates read.
TEMPLATE="$REPO_ROOT/harness/templates/review-template.md"
python3 - "$TEMPLATE" <<'PY' || fail_test "review-template.md parts lack a heading the gate reads"
import re, sys
t = open(sys.argv[1]).read()
parts = dict(re.findall(r"(?ms)^# (Evaluation|Code Review|Test Review)\n(.*?)(?=^# |^````|\Z)", t))
need = {"Evaluation": ["### Overall:", "## Verdict"],
        "Code Review": ["## Rule Applicability Reconciliation", "## Required Findings", "## Verdict",
                        "   > **Fix Status:**", "**Fix Pass:**"],
        "Test Review": ["## Rule Applicability Test Reconciliation", "## Fix Status Overlay",
                        "## Fix Pass Summary", "## Verdict"]}
missing = [f"{p}: {h}" for p, hs in need.items() for h in hs if h not in parts.get(p, "")]
if missing:
    sys.exit("missing " + "; ".join(missing))
PY
write_review_md() {
  { sed '1s/.*/# Evaluation/' "$FEATURE_DIR/evaluator-rubric.md"; echo
    cat "$FEATURE_DIR/code_review_fixture.md"; echo
    cat "$FEATURE_DIR/test_review_fixture.md"; } > "$FEATURE_DIR/review.md"
  rm "$FEATURE_DIR/evaluator-rubric.md" "$FEATURE_DIR/code_review_fixture.md" "$FEATURE_DIR/test_review_fixture.md"
}
write_feature
write_valid_evaluator_rubric
write_valid_fix_reports
write_tracker "To be human reviewed"
write_review_md
HARNESS_PROJECT_ROOT="$FIXTURE_ROOT" bash "$VALIDATOR" .scratch/2026-08-29-fixture --evaluation
HARNESS_PROJECT_ROOT="$FIXTURE_ROOT" bash "$VALIDATOR" .scratch/2026-08-29-fixture --fix

sed 's/### Overall: 5.0/### Overall: 4.9/' "$FEATURE_DIR/review.md" > "$FEATURE_DIR/review.tmp"
mv "$FEATURE_DIR/review.tmp" "$FEATURE_DIR/review.md"
expect_failure "does not match arithmetic mean 5.0" \
  bash "$VALIDATOR" .scratch/2026-08-29-fixture --evaluation

write_feature
write_valid_evaluator_rubric
write_valid_fix_reports
write_review_md
sed 's/\*\*APPROVED\*\*/**REVISION REQUIRED**/' "$FEATURE_DIR/review.md" > "$FEATURE_DIR/review.tmp"
mv "$FEATURE_DIR/review.tmp" "$FEATURE_DIR/review.md"
expect_failure "review.md # Code Review Verdict still reports a non-passing outcome" \
  bash "$VALIDATOR" .scratch/2026-08-29-fixture --fix

write_feature
write_valid_evaluator_rubric
write_valid_fix_reports
write_review_md
python3 - "$FEATURE_DIR/review.md" <<'PY'
import re, sys
p = sys.argv[1]; s = open(p).read()
open(p, "w").write(re.sub(r"(?ms)^# Test Review\n.*", "", s))
PY
expect_failure "review.md has no '# Test Review' part" \
  bash "$VALIDATOR" .scratch/2026-08-29-fixture --evaluation

echo "PASS: review lifecycle rejects inconsistent scores, contradictory evidence, and blocked fix-stage advancement, in separate files or one review.md."
