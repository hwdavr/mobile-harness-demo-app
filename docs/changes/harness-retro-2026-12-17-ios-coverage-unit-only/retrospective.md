# Harness retrospective — iOS Code Quality Fix coverage runs the unit target only

Date: 2026-12-17 · Feature in progress: `note-editor` (slice US-2) · User approval: chat, 2026-12-17
("Approve, go ahead"), covering the files listed under Harness change.

## Incident

- Trigger: `python3 harness/scripts/run-stage-gate.py .scratch/2026-12-13-note-editor --stage "Code Quality Fix" --platform ios --slice US-2`.
- Evidence: `evidence/stage-gates/us-2-code-quality-fix-ios.log` —
  `xcodebuild … test -enableCodeCoverage YES -resultBundlePath Build/stage-gate-coverage.xcresult → exit 124, timed out after 1500s`,
  then `check-coverage.sh … Failed to load result bundle` (the killed run left an unfinished bundle).
- Affected stage: Code Quality Fix (iOS). The gate ran the whole scheme: the unit target and about 238 UI-test
  methods. UI tests run serially on one simulator at roughly 12 s each (a 46-test run took 583 s).

## Classification and root cause

`HARNESS_ENVIRONMENT`. The gate's coverage command did not match what the coverage checker measures.
`ios/harness/scripts/check-coverage.sh` excludes `Views/`, `DesignSystem/`, `ReviewPreviews/` and `Support/UITest*`
("measures testable product logic only … verify those with UI and visual-conformance checks"), so UI tests add no
measured coverage, yet the gate ran them. As UI-test count grew, the run could no longer finish inside
`GATE_TIMEOUT` (1500 s). Verify Baseline already ran `-only-testing:<unit target>`.

## Invariant added

The iOS coverage run measures the unit-test target only and never runs the UI-test target; UI tests are
proven in Stage 5 (Test). UI-test runs may opt in to parallel simulators, serial by default.

## Harness change

- `harness/scripts/lib/stage_gates.py` — iOS Code Quality Fix coverage `xcodebuild` adds `-only-testing:<UNIT_TEST_TARGET>`.
- `ios/harness/platform_adapter.py` — `parallel_testing_args()`; `journey_commands()` appends
  `-parallel-testing-enabled YES -parallel-testing-worker-count N` only when `HARNESS_IOS_PARALLEL_WORKERS=N` (N ≥ 2);
  invalid values fail loudly.
- `harness/scripts/tests/ios-quality-gate-contract-test.py` — regression: the coverage command selects the unit
  target and no UI-test target (this assertion failed on the old gate before the fix); journey runs are serial by
  default and parallel only with the variable.
- Instruction files (user-approved): `.agents/skills/code-quality-fix/SKILL.md` (iOS command and sentence),
  `ios/.agents/gates/ci-checks.md` (full test run stays in "Build and tests"; coverage step is unit-only).

## Verification

- `python3 harness/scripts/tests/ios-quality-gate-contract-test.py` — red on the old gate, then both lines PASS.
- `python3 harness/scripts/tests/stage-gate-hook-contract-test.py` — 20 tests OK.
- `bash harness/scripts/tests/run-platform-gate-tests.sh` — 37 passed, 1 failed:
  `android journey-registry-contract-test.sh` stops on a missing built-APK metadata file
  (`app/build/outputs/apk/debug/output-metadata.json`). No Android file changed; not confirmed on the untouched
  baseline.
- Not run: the iOS coverage gate itself and a parallel UI run (see Remaining risk).

## Routed items outside harness scope

None.

## Remaining risk

- Unit-only coverage may be below 80%; the gate then fails honestly and needs more unit tests (not a lower bar).
  The number has not been measured yet.
- Parallel simulators are untried on this suite. Known risks: the Copy/Paste UI test shares the Mac pasteboard
  (suspect in an earlier unproven conflict-test failure), waits tuned for one simulator may flake under load, and
  Mac CPU/memory. Trial on the layout-test classes before making it a default.
- A `HARNESS_STAGE_GATE_TIMEOUT` of 1500 s remains for any other long command.
