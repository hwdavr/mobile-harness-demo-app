# ios-paste-test-fix — Paste at the cursor in the conflict test

**Mode**: fast
**Kind**: test-only
**Platforms**: ios
**Status**: Requested by user — 2026-12-25
**Input**: "yes, commit it and fix the conflict test"

## Intent

`testConflictDraftCopiedIntoLatestSavesOnLatestRevision` failed on every run. Its long press came straight after a tap, so iOS
selected the word "Server" and the paste replaced it. The app did not lose the text. The test now waits for the keyboard
first. It and `testCopyAndPasteCarryPlainTextOnly` also chose between a Paste menu item and a Paste button before the menu
was open; both now wait for the menu item.

## Entry Check

- [x] Layers: test sources only; no production code
- [x] No new screen or route, no deep link, start-destination, auth-gating, or back-stack change, DTO/API, permission, platform service, new dependency or SDK, major version bump, or new analytics event; the change is undone by reverting its commit
- [x] UI: not applicable
- [x] The kind's scenario rule holds
- [x] Bug fixes: not applicable

## Acceptance Criteria

None — test-only

## Verification

| AC / Rule | What is checked | Level |
|---|---|---|
| Stability | Both classes, three times each | UI |

## Result

2026-12-25, two iPhone 16e simulators.

- Conflict test: failed 11 of 11 runs before; passed 3 of 3 after, and 8 of 8 in an earlier trial of the same steps.
- `EditorConflictJourneyTests` and `EditorFormatBoundaryTests`: all 9 tests passed 3 of 3 runs.
- Not explained: pasting with Command-V in a trial version failed on repeated runs. The app received no paste request in the
  run that was logged.
- Not run: the full UI suite.
