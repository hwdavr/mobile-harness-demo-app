# Harness retrospective — rigorous mode did not state what must never break (2026-12-27)

**Status**: Merged 2026-12-27 as https://github.com/hwdavr/mobile-harness-engineering/pull/5, from
`feat/invariants-and-evidence-fixes`. That branch also merges `fix/completed-record-test-source` and
`fix/device-review-capture`.

## Incident

- `note-editor` review, finding 1 (`.scratch/2026-12-13-note-editor/review.md`): iOS replayed a save with an
  unknown outcome without reading server state first. AC-020 put failure and unknown outcome in one
  scenario and did not state the rule, so only the review caught it.
- `note-editor-code-blocks` US-4 stopped at Update State: 17 of 83 states had no approval and one cannot be
  captured. Nothing asked at Orient whether the exit evidence could be produced.
- Same feature, US-1: an edge case needed a user decision in the middle of the build.

## Classification and root cause

`WORKFLOW_GAP`. Approved artifacts described single actions and screen states. No artifact stated what must
hold across slices and failures, Orient recorded no check of the plan against the code, and the review had no
row for runtime hazards.

## Invariant

A rigorous change states what must never break, in logic and UI, and every such statement has a story and a
criterion in scope before approval; no slice is built before its Slice Check is answered.

## Harness change

The 16 files approved by the user on 2026-12-27, and the size limit in Verification:

- **Invariants**: `intent-template.md`, `UI_contract-template.md`, `feature-specification`; enforced by
  `check-spec-plan-consistency.py`.
- **Slice Check and stop-and-amend**: `feature-orient`, `summary-template.md`, `sliced-lane-generator.md`;
  enforced by the Orient gate in `check-stage-artifacts.sh`.
- **Review**: Invariant Audit and Runtime Hazard Audit in `review-template.md`; `harness-evaluation.md`; both
  platforms' code-review and test-review skills.
- **Contract tests**: `spec-plan-consistency-contract-test.sh`,
  `sliced-lane-generator-artifacts-contract-test.sh`.

Both gates apply to workspaces dated 2026-12-28 or later.

## Verification

Run in a scratch copy of this repo's committed files with the branch's harness inside.

- The new invariants cases failed against the old gate, then passed. The Slice Check cases were run only with
  the new gate.
- On the merged branch, 109 of 117 contract tests pass, the per-app harness tests included. The same 8 fail
  on unmodified `main`. Three of them are sandbox failures and pass outside it: `ast-rule-checker`,
  `navigation-rules`, `claude-design-adapter`. Five were not rerun: `android-instrumented-runner`,
  `auto-harness-generator`, `project-setup`, `run-evals`, `test-simulator`.
- `instruction-budget-contract-test.sh`: the iOS UI review profile was 134,849 of 135,000 bytes before this
  change and 136,458 after. The user approved a limit of 138,000 on 2026-12-27.
- Old and new gate give identical output on `note-editor`, `note-editor-formatting`,
  `note-editor-code-blocks`, and `jscpd-refactor`.
- No app source changed, so no app build, test, or device run.

## Remaining risk

- No gate checks that the review filled the two audit tables; a `REVISION REQUIRED` row does block Accept.
- The gates prove that an answer or citation exists, not that it is right.
- Not yet used on a real feature.

## Routed elsewhere

Security checks (release configuration, secrets, dependencies) are a separate proposal.
