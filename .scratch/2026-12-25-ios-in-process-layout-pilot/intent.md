# ios-in-process-layout-pilot — Editor layout tests without launching the app

**Mode**: fast
**Kind**: test-only
**Platforms**: ios
**Status**: Requested by user — 2026-12-25
**Input**: "yes, start the pilot on a new branch"

## Intent

The iOS UI tests are slow and flaky. This pilot adds a helper that draws a production screen inside the unit-test process
and reads its accessibility elements, and in-process versions of the 12 `EditorReviewStructureTests` that need no keyboard,
typing or gesture. Both versions run side by side; no XCUITest is removed.

## Entry Check

- [x] Layers: test sources and the project's test file list only; no production code
- [x] No new screen or route, no deep link, start-destination, auth-gating, or back-stack change, DTO/API, permission, platform service, new dependency or SDK, major version bump, or new analytics event; the change is undone by reverting its commit
- [x] UI: not applicable
- [x] The kind's scenario rule holds
- [x] Bug fixes: not applicable

## Acceptance Criteria

None — test-only

## Verification

| AC / Rule | What is checked | Level |
|---|---|---|
| Structure | The 12 editor states meet the same presence, order, bounds, enabled-state and value checks in process as in their XCUITests | unit |
| Sensitivity | The in-process and XCUITest versions fail on the same deliberately broken layouts (in a throwaway copy) | unit / UI |

The in-process tests carry no `state:` tag during the pilot: a tagged test needs a result in every finished workspace that
names the state, so tagging belongs to the change that retires the XCUITests.

## Result

Trial run 2026-12-25 on iPhone 16e simulators; the record stays open (scope gate below, and the skeleton gap).

- In process: 12 of 12 passed in 5.3 s; 20 more repeats, 240 of 240 passed, about 3.6 s each once warm.
- XCUITest: 11 of 12 passed in 149 s, with the unit suite running beside it. The conflict-draft test failed with "The edit
  was never sent" and passed 3 of 3 alone.
- Unit suite with the new tests: 364 passed. `check-full-source-rules.sh` and `check-test-assertions-quality.sh` exit 0.
  `swiftlint` exits 2 on `harness/ast-checker/.build/checkouts`; it reports nothing in the two new files.
- `check-quick-change.sh --platform ios --base main`: **FAIL**. It rejects the `project.pbxproj` edit that registers the
  two new test files.

Deliberate breaks, made in a throwaway copy (13; the last three ran only the status-none XCUITest):

| Break | In process | XCUITest |
|---|---|---|
| More missing on the `EditorScreen` skeleton | caught | missed: it checks the other loading view, in `MainTabView` |
| Smile missing; status past the edge; Format enabled on read-only; unsupported title editable | caught | caught |
| Formula missing; Italic reads active; row past the edge; title below the body | caught | caught |
| Toolbar shown on the conflict draft | caught | missed: the format row is open, so `editor_tool_format` is absent |
| Top bar 120 pt too low; a button over Back | caught | caught |
| A plain colour block over Back | missed | missed |

Gap: opening a saved note from Home shows the loading view in `MainTabView`, which neither the two in-process skeleton tests nor
the `editor-skeleton-*` previews draw. Those two XCUITests cannot be retired on this evidence.

### Replacement, 2026-12-25

The user asked to replace the ten old tests once the wording change was merged. Their `state:` tags moved to the in-process
tests and the ten XCUITests were removed; 16 XCUITests remain in `EditorReviewStructureTests`, both skeleton states included.

- Unit suite: 364 passed. The two skeleton XCUITests and the format-toolbar one: 3 of 3 passed.
- `check-full-source-rules.sh` and `check-test-assertions-quality.sh` exit 0.
- Not run: the UI contract gates of `note-editor-formatting` and `read-only-link-a11y`, which cite these states. Neither
  workspace has saved iOS test results on this machine.
