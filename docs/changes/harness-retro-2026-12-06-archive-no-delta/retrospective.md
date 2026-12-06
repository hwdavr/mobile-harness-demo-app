# Harness retrospective — archive a standard change with no requirement delta

## Incident

- Trigger: `.scratch/2026-12-06-lint-gates-green/` and `.scratch/2026-12-06-android-device-tests/`, both standard
  changes with no behavior change.
- Evidence: `python3 harness/scripts/archive-change.py <workspace>` exited 1 with "specs/ has no requirement delta
  to archive". `lint-gates-green/intent.md`: "the Archived status was set by hand after approval".
- Affected stage: standard-change completion item 6 and `check-quick-change.sh --complete` (requires Archived).

## Classification and root cause

`HARNESS_ENVIRONMENT`. The workflow requires the script for every standard change; the script required a delta
from every record.

## Invariant

An Approved `**Mode**: standard` record with no `specs/*.md` file is archived without touching the living
requirements; any other record without a delta is refused and left unchanged.

## Decision

The user chose, on 2026-12-06, to archive **any** standard change with no delta, over a guarded variant that would
also have required every cited `AC-###` to exist in a living capability file.

## Harness change

- `harness/scripts/archive-change.py`: the rule above.
- `.agents/workflows/standard-change.md` item 6: one sentence (edit approved by the user, 2026-12-06).
- `harness/scripts/tests/archive-change-contract-test.sh`: no-delta archive, dry run, empty `specs/`, unapproved
  record, and refusal for fast, rigorous, override-only and mode-less records.
- `harness/scripts/tests/standard-change-contract-test.sh`: no-delta record archives, then passes `--complete` on
  both platforms.

## Verification (2026-12-06)

- Contract tests `archive-change`, `standard-change`, `instruction-budget`, `feature-lifecycle`,
  `instruction-change-approval` and `product-docs-contract-test.py` (14 tests): exit 0. `instruction-budget` also
  prints an `rg` "No such file" line for `.agents/skills/android-ui-layer/SKILL.md` and still passes.
- `bash -n` on both changed shell tests, `git diff --check`, `check-feature-lifecycle.sh`: pass.
- `archive-change.py .scratch/2026-12-06-android-device-tests --dry-run`: exit 0, nothing written.
- No app source changed, so app build, unit, coverage, lint and device gates were not run.

## Routed outside this change

- `android-device-tests` is still Approved / In Progress; archiving and closing it belongs to its owner.

## Remaining risk

A standard change that needed a delta but never wrote one now archives, and `--complete` only checks the deltas
that exist. Review of the final diff is the remaining guard.
