# Harness retrospective: plans named exact test files and functions

Date: 2026-12-10. Approved by the user on 2026-12-10 (design, then the instruction files).

## Incident

The `sheet-actions` standard change had an approved `intent.md` that named source files, test classes,
and test methods (`## Impact`, `## Verification`, `### UI State Verification`), and rigorous-mode
`summary.md` tables required a file, a method, and a command per row. Those names are not decisions:
they are unknown at planning time, go stale on any rename, and had to be edited after approval.

## Classification

`WORKFLOW_GAP`: the templates and gates required names that no approval should cover. One related
`HARNESS_ENVIRONMENT` defect was found on the way (below).

## Invariant

A plan or summary names no test file or function; each test says what it covers in a comment, and a
gate passes only when a test with that tag ran and passed.

## Change

Applies to workspaces dated 2026-12-10 or later. Older workspaces keep their tables and checks.

- Tags (`harness/scripts/lib/test_tags.py`): `<capability>#AC-###`, `state:<State ID>`,
  `keyboard-open:` / `keyboard-dismiss:<input tag>`, `repro:<change-id>`.
- Results come from `<workspace>/evidence/test-results/<platform>/` (JUnit XML or `.xcresult`).
- UI approval is tied to the image: `capture_sha256` replaces the test names in
  `ui_verification.json`.
- Gates: quick-change, UI contract, UI verification artifact, visual evidence, stage artifacts
  (reproduction, journey), acceptance traceability, single-lane traceability, platform evidence,
  slice plan. Platform adapters gained `TEST_TAGS`.
- Templates, workflows, skills, and runtime-evidence rules describe tagging instead of names.
- Contract test: `harness/scripts/tests/test-tags-contract-test.py`.
  `plan-template-fragments-contract-test.sh` no longer requires a UI State Verification table in
  `summary-template.md`, and now rejects test names in planning templates.

Found and fixed while building this:

- Android screen-frame check: a same-named helper in an earlier test file could stand in for the
  capture's own helper, so a capture rendering no production screen passed.
- Acceptance traceability: empty cells collapsed in the shell reader and shifted the columns, so a
  missing test was reported as a different missing field.

## Verification

- Contract suite: 88 scripts, 80 pass. The 8 failures are the same ones present before this change:
  `agent-routing`, `auto-harness-generator`, `generator-lane-selection`, `pen-export-log`,
  `prune-harness-artifacts`, `run-evals`, `test_wiremock_jar_resolution`,
  `platform/android/journey-registry`.
- Replay of `sheet-actions` as a tagged workspace on real tests: Android 34 tagged tests and iOS 19,
  both pass the UI contract runtime check. The iOS structural results in that replay were synthetic
  XML.
- The untouched `sheet-actions` workspace still passes `check-quick-change.sh --complete` and
  `check-visual-evidence-contract.sh --evaluate` on both platforms.
- No app source changed, so app build, unit, coverage, and lint gates were not run.

## Routed outside this change

- `android-test-review` still lists `## UI State Verification` among the bug-fix inputs (not in the
  approved file list).
- The 8 pre-existing contract failures.

## Remaining risk

- A tag only claims coverage; review still judges whether the test proves the criterion.
- A test already tagged with a criterion satisfies it after the criterion is modified.
- The iOS adapter does not follow preview helper functions.
- Result folders are not checked for staleness against the sources.
- No real change has run end to end in the tagged format yet; platform-bound (real boundary) rows are
  covered only by code paths, not by a contract case.
