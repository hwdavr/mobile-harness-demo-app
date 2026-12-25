# ios-stored-content-tests — Check the stored-content samples without 61 app launches

**Mode**: fast
**Kind**: test-only
**Platforms**: ios
**Status**: Requested by user — 2026-12-25
**Input**: "yes, commit it and shorten the 61-sample test"

## Intent

`testStoredContentClassesOpenEditableOrReadOnly` launched the app once for each of the 61 samples in
`note-editor-content-classification.json`. It now opens three of them in one launch: a formula, marks the editor reorders,
and unsupported content. `EditorStateLayoutTests` draws all 61 on the real editor screen, in process. The in-process test
repeats the rule in `MainTabView` that content the editor cannot read opens as unsupported; the UI test covers the real one.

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
| Speed | The UI test before and after; the unit suite | UI, unit |
| Fault detection | The app broken on purpose in a throwaway copy | UI, unit |

## Result

2026-12-25, iPhone 16e simulators.

- UI test: 446 s before; 7.5, 7.5 and 7.9 s after, all passed. The new in-process test takes about 11 s.
- Full unit suite: 382 tests passed in 14.3 s.
- Loading that calls every note editable: the UI test fails, the in-process test passes.
- An editor that ignores the unsupported state, drops its notice, or stores a draft on opening: the in-process test fails.
- No longer checked through the whole app: the other 58 samples, and that opening them sends no request. In process, no
  draft is stored and no save is sent for any of the 61.
- Not run: the other tests of the UI class, and the full UI suite.
