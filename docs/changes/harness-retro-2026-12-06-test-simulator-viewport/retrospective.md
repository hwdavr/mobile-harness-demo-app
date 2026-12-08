# Harness retrospective — structure tests need a 390 x 844 pt simulator

## Incident

- Trigger: `fix-home-folder-filter` Code Quality Fix on iOS (`.scratch/2026-12-05-fix-home-folder-filter/`).
- Evidence: the documented `xcodebuild ... name=iPhone 16 ... test` failed 26 XCUITests. The structure tests
  assert `app.frame.width == 390` (design frames are 390 x 844 pt) and iPhone 16 is 393 x 852 pt. The same tests
  passed on iPhone 16e (390 x 844 pt).
- Affected stage: every iOS test run (Code Quality Fix, Baseline, code review, `ci-checks.md` section 1).

## Classification and root cause

`HARNESS_ENVIRONMENT`. The harness named a default simulator whose screen made the required tests fail, and
nothing checked the screen size before a long build and test run.

## Invariant

An iOS test run starts only on a simulator whose screen is 390 x 844 pt; any other, missing or non-simulator
destination fails before `xcodebuild` with the size it found and how to create the right device.

## Decision

The user chose, on 2026-12-06, a 390 pt default simulator with a pre-run check, over making the structure tests
independent of screen size (a hosted-frame trial with `UIHostingController` was dropped as too complicated).

## Harness change

- `ios/harness/scripts/check-test-simulator.py` (new): reads the destination (argument, `$HARNESS_IOS_DESTINATION`,
  or the adapter default), resolves each matching simulator's device type profile, and exits 1 unless every match is
  390 x 844 pt.
- `ios/harness/platform_adapter.py`: default destination `name=iPhone 16e`.
- `harness/scripts/lib/stage_gates.py`: the check runs before `xcodebuild` in the Baseline and Code Quality Fix
  commands for iOS.
- Instruction files (edit approved by the user, 2026-12-06): `.agents/skills/code-quality-fix/SKILL.md`,
  `ios/.agents/rules/testing-strategy.md`, `ios/.agents/rules/testing-runtime-evidence.md`,
  `ios/.agents/skills/ios-testing/SKILL.md`, `ios/.agents/skills/ios-code-quality-checks/SKILL.md`,
  `ios/.agents/skills/ios-code-review/SKILL.md`, `ios/.agents/skills/ui-verification/SKILL.md`,
  `ios/.agents/gates/ci-checks.md`: `iPhone 16` becomes `iPhone 16e`. The check line is added only to `code-quality-fix`, `ios-testing`,
  `ios-code-quality-checks` and `ci-checks.md` (the stage gates run it anyway); the L1 and UI-review instruction
  budgets (`instruction-budget-contract-test.sh`) left no room for it elsewhere. `ios/AGENTS.md` changes the name only.
- Regression tests: `ios/harness/scripts/tests/test-simulator-contract-test.sh` (fake `xcrun`: 390 pt passes; 393 pt,
  missing device and non-simulator destination fail); `harness/scripts/tests/ios-quality-gate-contract-test.py`
  (check precedes `xcodebuild`, default is 16e).

## Verification (2026-12-06)

- `check-test-simulator.py` on the real machine: iPhone 16 exits 1 (393 x 852); iPhone 16e and Sample Tabs Review 16e
  exit 0.
- `test-simulator-contract-test.sh`, `ios-quality-gate-contract-test.py`, `instruction-budget-contract-test.sh`,
  `instruction-change-approval-contract-test.sh`, `feature-lifecycle-contract-test.sh`: exit 0.
- Real stage gate on the default destination: see the Result in
  `.scratch/2026-12-05-fix-home-folder-filter/summary.md` (log `evidence/quality/ios-stage-gate-default-16e.log`).
- No app source changed.

## Routed outside this change

- `ios/harness/scripts/tests/visual-runtime-contract-test.sh` and
  `harness/scripts/tests/platform/ios/ui-contract-contract-test.sh` still use `iPhone 16` as fixture text; they
  never select a simulator, so they were left alone.

## Remaining risk

The check trusts the CoreSimulator device type profile; a custom device created with another size under the name
`iPhone 16e` is measured by its type, not its name. A future design viewport other than 390 x 844 needs the
`VIEWPORT` constant and the tests changed together.
