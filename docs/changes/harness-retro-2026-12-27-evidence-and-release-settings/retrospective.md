# Harness retrospective — missing evidence found late, release settings unchecked (2026-12-27)

**Status**: Merged 2026-12-27 as https://github.com/hwdavr/mobile-harness-engineering/pull/6 (evidence) and
https://github.com/hwdavr/mobile-harness-engineering/pull/7 (release settings). `harness-core` is at `aea4697`.

## Incident

- `note-editor-code-blocks`: 4 of 4 slices are recorded passing, but 3 Android evidence rows (2 tests) and 11
  iOS rows (7 tests) are missing. A slice's gate checked only its own evidence, so tests that a later slice
  added or moved for an earlier one were not noticed.
- A finished feature was checked against the app's current source, so tests added by later features counted as
  its missing evidence.
- Release settings (permissions, exported components, backup, network, entitlements, signing) had human review
  only. No check compared them with what the user accepted.

## Classification and root cause

`HARNESS_ENVIRONMENT` for the evidence: the gate's scope allowed a false pass. The release settings were a
`WORKFLOW_GAP`: no stage was given the comparison.

## Invariants

- A slice that passed stays proven: the gate rechecks it whenever a later slice passes.
- A finished feature is judged on the commit its slices recorded, not on later work.
- A release setting that differs from the list the user approved, or cannot be read, never passes.

## Harness change

Both file lists were approved by the user on 2026-12-27.

- **Evidence (9 files)**: `check-acceptance-test-traceability.sh`, `check-slice-passing.py`,
  `lib/slice_plan.py`, `lib/test_tags.py`, one sentence in `sliced-lane-generator.md`, and four contract tests.
- **Release settings (14 files)**: `check-release-config.py`, both platform adapters, and `lib/stage_gates.py`,
  which runs the check in Implement and Code Quality Fix only when a release file changed. Both
  `check-ai-security-rules.py` scripts also reject code that accepts any certificate or hostname. Both security
  rules, `project-rules.yml`, `release-checklist.md`, and the contract tests changed with them.

Values from private configuration are neither stored nor printed.

## Verification

Run in scratch copies of this repo and both apps.

- The new contract cases failed before the change and pass after it.
- With both branches combined, 114 of 118 contract tests pass, four of them run outside the sandbox.
  `android-instrumented-runner`, `auto-harness-generator`, `project-setup`, and `run-evals` fail with the same
  message on the earlier `main`; their cause was not investigated.
- Release settings on the real apps: an unchanged app passes, seven deliberate changes (four Android, three
  iOS) are each reported, and the apps pass again once restored.
- The certificate and hostname patterns report nothing in either app.
- No app source changed, so no app test or device run.

## Remaining risk

- Neither app has `harness/release-config.json` yet, so a slice that changes a release file is blocked. The
  user approved the starting lists on 2026-12-27; they are added after the `note-editor-code-blocks` review,
  because a new app file makes its recorded results out of date.
- A setting made only in an untracked xcconfig is not covered on iOS.
- The certificate and hostname check matches source patterns; it does not prove that a connection is safe.
- No gate checks that a review filled the Invariant Audit and Runtime Hazard Audit tables.

## Routed elsewhere

- Evidence rows: `note-editor-code-blocks` (above), and 5 iOS rows for `note-editor-formatting`.
- App work: Android requests microphone, notification, foreground service, and on-device AI permissions that no
  app code was found to use.
- Secret and dependency vulnerability scans are a separate proposal.
