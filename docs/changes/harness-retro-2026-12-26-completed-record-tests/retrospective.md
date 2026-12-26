# Harness retrospective — completed records failed on later tests (2026-12-26)

## Incident

The Stop-hook completion check failed for five completed standard changes (`note-editor-formulas`,
`formula-sheet-preview`, `note-editor-links`, `note-editor-checklists`, `note-editor-blocks`) with
`FAIL: tagged test did not run: ... is in no result under .scratch/<workspace>/evidence/test-results/<platform>`.

## Classification and root cause

`HARNESS_ENVIRONMENT`. `check-quick-change.sh --complete` collected required tests from today's app
source. Any later test tagged with an older AC, including a renamed or moved one, became missing evidence
for a change that had already closed. Each missing test was added, renamed or moved after its record closed.

## Invariant

A committed, unchanged record must be covered by results for the tests in the app commit recorded with
it; a record still being changed must cover the current tests.

## Harness change (`harness-core`, branch `fix/completed-record-test-source`)

- `harness/scripts/lib/test_tags.py`: `recorded_sources` reads test files from the app commit pinned by
  the record's last commit; otherwise the current tree.
- `harness/scripts/check-quick-change.sh`: the tagged-test check uses it.
- `harness/scripts/tests/standard-change-contract-test.sh`: a later tagged test leaves a committed record
  passing; editing the record fails it again. Fails without the fix.
- `harness/templates/standard-change-intent-template.md`: states the rule.

No old record or its results were changed.

## Verification

- `standard-change-contract-test.sh`, `test-tags-contract-test.py`, `claude-hooks-contract-test.sh`,
  `codex-hooks-contract-test.sh`: PASS.
- `claude_hooks.standard_record_failures()`: 0 failures (8 before).
- No app source changed, so app build, unit and lint gates were not relevant.

## Remaining risk

- `evidence/test-results/` is untracked, so a fresh clone or worktree has no results and completed
  records fail there for that separate reason.
- A record committed without its app pointers updated is checked against the older app commit. The
  check before that commit still uses the current tests.
- Editing a closed record's files and committing them moves it to the app commit of that edit.
