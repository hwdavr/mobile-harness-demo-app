# Harness retrospective — review audits could be left empty (2026-12-27)

**Status**: Merged 2026-12-27 as https://github.com/hwdavr/mobile-harness-engineering/pull/8. `harness-core` is
at `e806ee0`.

## Incident

The [rigorous invariants change](../harness-retro-2026-12-27-rigorous-invariants/retrospective.md) added an
Invariant Audit and a Runtime Hazard Audit to the review template and listed as a remaining risk that no gate
checks them. A review with both left empty could still be accepted. No real review had done so; the gap was
found by reading the gate.

## Classification and root cause

`HARNESS_ENVIRONMENT`: `check-evaluation-fix-contract.sh` looked for failed rows, so a missing row passed.

## Invariant

A rigorous review is not valid until every invariant and every runtime hazard has an answer, and every failed
answer is a numbered Required Finding.

## Harness change

The 5 files approved by the user on 2026-12-27:

- **Check**: `check-review-audits.py`, run by `check-evaluation-fix-contract.sh` in evaluation mode. It reads
  the invariants from `intent.md` and the hazards from `review-template.md`.
- **Template**: `review-template.md` shows the allowed results on every hazard row.
- **Contract tests**: `review-audits-contract-test.py` and the Android `review-lifecycle-contract-test.sh`.

It applies to workspaces dated 2026-12-28 or later, like the invariants rule.

## Verification

- The new cases failed before the change and pass after it.
- 115 of 119 contract tests pass, four of them run outside the sandbox. `android-instrumented-runner`,
  `auto-harness-generator`, `project-setup`, and `run-evals` also fail on earlier `main`; their cause was not
  investigated.
- The gate gives identical output before and after on `jscpd-refactor`, `note-editor`, and
  `note-editor-formulas`. It rejects all three for earlier reasons, so the new check was also run on them
  directly and skips them by date.
- A copy of the `note-editor` review dated 2026-12-28 is rejected for all seven hazards and for its missing
  invariants section.
- No app source changed, so no app build, test, or device run.

## Remaining risk

- The check proves that each question was answered, not that the answer is right.
- Standard-mode independent reviews do not pass through this gate, so their hazard audit is not checked.
- Not yet used on a real feature.
