# ios-pending-sync-undo-tests — Expect Undo after an edit in the pending-sync tests

**Mode**: fast
**Kind**: test-only
**Platforms**: ios
**Status**: Requested by user — 2026-12-25
**Input**: "yes, fix the two pending-sync tests on a new branch"

## Intent

`testStructureOfEditorPendingSync` and `testStructureOfEditorNewPendingSync` expected Undo to be disabled after typing. They
were outdated since iOS commit `b634103` delivered undo and redo (`note-editor.md#FR-009`). They now expect Undo enabled and
Redo disabled, both in the bottom bar.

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
| FR-009 | `EditorStateStructureTests`, four runs | UI |

## Result

2026-12-25, two iPhone 16e simulators.

- Both tests failed in the full UI run and alone before the change. All 4 tests of the class passed 4 of 4 runs after it.
- `check-full-source-rules.sh`, `check-test-assertions-quality.sh` and SwiftLint on the file exit 0.
- Full UI run before this change, at iOS `e54a86c`: 312 of 317 passed. The other three failures need the simulator's Reduce
  Motion setting and passed with it on. The full suite was not run again.
