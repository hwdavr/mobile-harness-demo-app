# Retrospective — Update State script and baseline question (2026-12-20)

## Incident
- Trigger: after US-1 and US-2 of `note-editor-formatting`, the user asked whether Verify Baseline should run only at the first slice and whether Update State steps can be scripted.
- Evidence: the US-1 session committed with a plain `git commit` and then hand-wrote `evidence/commits/US-1.json`, because Stage 6 of `.agents/workflows/sliced-lane-generator.md` said `git commit -m ...` while `harness/scripts/lib/slice_commits.py` (`validate`) requires the record written by `harness/scripts/commit-slice.py`: "has no commit record. Run harness/scripts/commit-slice.py". No workflow or template named `commit-slice.py`.

## Classification and root cause
`WORKFLOW_GAP`. The validator and the workflow disagreed, and the deterministic Update State edits (task checkoff with commit hashes, tracker status) were left to the agent.

## Baseline question (no change)
`harness/scripts/lib/stage_gates.py` already reuses Verify Baseline when the app source is unchanged since the last complete Test and Code Quality Fix receipts (same `source_sha256`); US-2's baseline was reused from US-1. It reruns only when source changed outside the slices, which is when it is useful. Running it only at the first slice would save nothing in the common case and drop that drift check.

## Invariant
Update State records its commits through `commit-slice.py`, and the mechanical edits it implies (tasks checked off with the recorded hashes, tracker row) come from one script that refuses to run without the commit record and the three complete exit-gate receipts.

## Harness change
- `.agents/workflows/sliced-lane-generator.md` Stage 6: step 1 names `commit-slice.py` for each app repository; step 2 runs `update-slice-state.py`; step 5 commits the common repository with `commit-slice.py --repository common`.
- `harness/scripts/update-slice-state.py` (new): requires the commit record and `record-stage.py --check --require-complete --through "Code Quality Fix"`, checks off the slice's open tasks and appends `android <hash>, ios <hash>`, sets the tracker row to `To be reviewed` when every other slice is `passing`, else `In Progress`; never `To be human reviewed`; changes only `Awaiting implementation approval` or `In Progress` rows; idempotent.
- `harness/scripts/tests/update-slice-state-contract-test.py` (new): six tests (task checkoff and idempotence, commit suffix, target status, tracker row guard, never human review, refusal without the commit record).
- Not scripted on purpose: journey registration (the registry needs ids, destinations and selectors the slice table does not hold), the requirement reconciliation table (Retain/Replace is a judgement; `check-product-docs.py` validates it), and the choice of files to commit.

## Verification
- `python3 harness/scripts/tests/update-slice-state-contract-test.py`: 6 tests OK.
- `instruction-change-approval`, `plan-template-fragments`, `rule-registry`, `slice-commit` and `slice-layout-gates` contract tests pass.
- `instruction-budget-contract-test.sh` failed at 128849 bytes (limit 128000); the user raised the android complex UI review budget to 130000 bytes on 2026-12-20 and the test now passes. The overage was not caused by this change: the test does not read `sliced-lane-generator.md`, and the number did not change when this edit was shortened, so the overage comes from other uncommitted or recently committed instruction files (commit `37fb58f` and the ios `ios-testing` skill edit), not from this change.
- `generator-lane-selection-contract-test.sh` fails identically with and without this change (`mktemp` is not permitted in the sandbox).
- The script was not run against the live `note-editor-formatting` workspace because US-2 is mid-slice there.

## Remaining risk
The script's tracker edit assumes the product index table layout (status in the fourth cell, date in the fifth); `check-feature-lifecycle.sh` still validates the result. The first real use is the US-2 Update State.
