# Retrospective — platform runtime rows (2026-12-19)

## Incident
- Trigger: while reviewing `.scratch/2026-12-19-note-editor-formatting/implementation-plan.md`, the user asked why the feature needed platform coverage and believed only features whose implementation differs by OS API version trigger the platform gate.
- Evidence: the plan's Runtime Matrix listed every real-boundary test twice (Android API 24 and 34; iOS 18.0 and the latest runtime) and asked the user to approve creating two emulators (decision 1).
- Stage: harness-planning Stage 3 (Implementation Plan & Analyze).

## Classification and root cause
`WORKFLOW_GAP`. Rule `RUNTIME-EVIDENCE` already defines the trigger by OS-owned boundary ("crosses a device or platform boundary"), which is correct and unchanged. What was missing is the second decision: how many runtimes the test runs on. `harness/templates/implementation-plan-fragments/platform.md` showed a minimum-API row and a target-API row as the default pattern, and nothing asked whether behavior differs between them. Correction to the first diagnosis: `check-platform-evidence.sh` required the minimum and target API to be declared plus at least one API-level row, not two rows; the doubled rows came from the template example.

## Invariant
A Runtime Matrix with more than one runtime must justify each minimum-runtime row with a version-specific reason (a version-gated code path or documented OS behavior difference); otherwise the test runs on the target runtime only.

## Harness change
- `.agents/rules/testing-runtime-evidence.md`: platform-bound is defined by an OS-owned boundary, not a version difference; runtime rows default to the target runtime; a minimum runtime needs a `Version-specific reason`.
- `harness/templates/implementation-plan-fragments/platform.md`: matrix example now has a `Version-specific reason` column and lists the target runtime first.
- `harness/scripts/check-platform-evidence.sh`: new check rejects a minimum-runtime row beside another runtime without a reason (applies to `--planning` and `--evaluate`; a single-runtime matrix needs none).
- Regression: `harness/scripts/tests/platform/{android,ios}/platform-evidence-contract-test.sh` assert rejection with no reason column and with an empty reason, and acceptance with a reason.

## Verification
- Both platform evidence contract tests pass; `plan-template-fragments`, `rule-registry`, `cross-platform-sliced-planning` and `instruction-budget` contract tests pass; `bash -n` and `git diff --check` clean.
- The note-editor-formatting plan now fails the new check (expected): its matrix lists API 24 and 34 and iOS 18.0 and latest without reasons.

## Routed outside harness scope
- Revising `implementation-plan.md` decision 1 for note-editor-formatting is the planner's work: API 24 only for reduced motion (its `areAnimatorsEnabled()` fork at API 26); iOS on one runtime. The iOS platform rule `ios/.agents/rules/testing-runtime-evidence.md` was not changed.

## Remaining risk
One runtime per platform misses OS bugs that appear only on other versions; the user accepted this trade-off on 2026-12-19. The reason text is reviewed by the evaluator, not parsed for truth.
