# Harness retrospective — journey gate preflight (2027-01-01)

## Incident

During US-2 of `mermaid-diagrams`, device tests ran several times. The user asked why.

- Duplicate code found by Implement was refactored after device tests had run.
- iOS keyboard journeys failed while Connect Hardware Keyboard was ticked on the simulator.
- `commit-slice.py` accepted the slice's own commit record as a committed path, so Update State could never pass.
  One entry was removed from `evidence/commits/US-2.json` by hand.

## Classification

`HARNESS_ENVIRONMENT`. The sliced-lane workflow already orders Implement before device runs; nothing enforced it.

## Invariants

- The journey gate for a slice runs only on source that has passed Implement.
- The journey gate does not start on a simulator known to hide the software keyboard.
- A commit record cannot list itself.

## Change (`harness-core`, branch `fix/journey-gate-preflight`)

- `check-journey-registry.sh`: preflight before real runs. The Implement check applies with `--feature-dir`/`--slice`.
- `lib/stage_progress.py`: `fresh_gate_problem` moved here from `check-slice-passing.py`, now shared.
- `platforms/ios/harness/platform_adapter.py`: reads the keyboard setting of the destination simulator; by name,
  the booted ones, or every installed one when none is booted. Parallel clones are not checked.
- `commit-slice.py`: rejects its own record.
- Tests: `journey-impact`, `slice-commit` and new `ios-journey-preflight` contract tests.

No instruction file and no application source changed, so app build and device gates were not run.

## Verification

Contract tests passed: journey-impact (6), slice-commit (1), slice-passing (12), update-slice-state (8),
stage-gate-hook (23), ios-journey-preflight (3), stage-progress, single-change-testing-stage,
sliced-lane-generator-artifacts, slice-layout-gates.

## Remaining risk and routed items

- Device runs made during the Build stage (direct Gradle or `xcodebuild`) are not checked; the workflow's
  `--no-record` step is still followed by hand.
- Any source change, tests included, still makes the exit gates stale. Relaxing that is a separate decision.
- Recording a stage rewrites `summary.md` and the receipts, so Update State on a second platform needs another
  common commit. Not changed: it would loosen the dirty-file check.
- Dark-theme tests were added late; no check ties a "light and dark" task to a dark test.
