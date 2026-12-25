# ios-faster-ui-waits — Look for an element at once instead of after a second

**Mode**: fast
**Kind**: test-only
**Platforms**: ios
**Status**: Requested by user — 2026-12-25
**Input**: "yes, try the faster wait helper on a new branch"

## Intent

`waitForExistence` took 1.0 to 1.2 s on every call in 24 saved test logs, 6.2 calls per test. Try a helper that looks at
once, on `EditorMoreStateStructureTests` and the three shared editor helpers it uses. The branch starts from
`test/in-process-editor-layouts`.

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
| Speed | The class run with old and new waits, alternating on two simulators, four runs each | UI |
| Stability | Other classes that use the shared helpers | UI |

## Result

2026-12-25, two iPhone 16e simulators.

- `EditorMoreStateStructureTests`: sum of median test times 62.8 s before, 35.8 s after, 4.5 s per test. 48 of 48 test runs passed.
- Seven other classes that use the helpers: 28 of 29 tests passed. The failure,
  `testConflictDraftCopiedIntoLatestSavesOnLatestRevision`, failed 4 of 4 with the old waits and 4 of 4 with the new: after a
  paste into the latest version, the save no longer holds "Server text". Cause not established.
- `testStoredContentClassesOpenEditableOrReadOnly` takes 446 s with the new waits and 512 s with the old: it launches the app
  once for each of 61 samples. `NoteEditorDocumentCoverageTests` reads the same samples in the unit suite.
- `check-full-source-rules.sh` and `check-test-assertions-quality.sh` exit 0.
- Not run: the remaining classes that use the helpers, and the full UI suite.
