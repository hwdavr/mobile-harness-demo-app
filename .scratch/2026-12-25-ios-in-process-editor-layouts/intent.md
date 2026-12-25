# ios-in-process-editor-layouts — More editor layout tests without launching the app

**Mode**: fast
**Kind**: test-only
**Platforms**: ios
**Status**: Requested by user — 2026-12-25
**Input**: "yes, start the 31 editor tests on a new branch"

## Intent

Follows `2026-12-25-ios-in-process-layout-pilot`. Of the 31 editor structure XCUITests that need no keyboard, gesture or
scroll to reach their state, replace those whose in-process version catches the same deliberate breaks, and keep the rest.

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
| Structure | Each replaced state keeps its presence, order, bounds, enabled-state and value checks | unit |
| Sensitivity | Both versions fail on the same deliberately broken layouts (in a throwaway copy) | unit / UI |
| Traceability | No `state:` tag or acceptance-criterion tag is lost from the tests | static |

## Result

2026-12-25, iPhone 16e simulators. 17 of the 31 replaced, 14 kept. No `state:` or acceptance-criterion tag was lost.

| Outcome | Tests |
|---|---|
| Replaced (17) | ready, new, read-only, save error, unsupported, conflict draft, conflict latest; More favorite; Move ready, loading, empty, error; formula format row, rendered; link picker loading, empty; linked note |
| Kept (5): only the XCUITest sees Back behind an overlay | conflict, latest-version error, More sheet, favorite error, archive error |
| Kept (2): the sheet opens the keyboard by itself | Rename, Rename changed |
| Kept (7): the only UI test of its requirement or tap | formula edit, read-only, unavailable; link results, failed, lost target; Move pending |

- Deliberate breaks, one per state: all 17 in-process tests and their XCUITests failed on the break for their state. The old
  save-error test also fails without a break when it loses keyboard focus, so its catch proves little.
- Back removed behind a sheet or dialog: five XCUITests caught it, the in-process versions did not. The app hides Back from
  assistive technology there, and no journey uses it, so those five stay.
- Unit suite with the final tests: 8 of 8 runs passed, 381 tests in 4.4 to 7.7 s each.
- Earlier in the work, with Rename hosted in process: one run failed because a keyboard moved another suite's toolbar, and
  two runs hung waiting for the simulator's pasteboard service, one of them in the existing copy and paste test, with four
  simulators running. Hosting no keyboard state removed the first cause; the hang did not recur on two simulators.
- XCUITests left in the edited classes: passed, except `testStructureOfEditorPendingSync` and
  `testStructureOfEditorNewPendingSync`. Both fail the same way with the old test files: they expect Undo to be disabled
  after typing.
- `check-full-source-rules.sh`, `check-test-assertions-quality.sh` and `check-feature-lifecycle.sh` exit 0.
- `check-quick-change.sh --platform ios`: **FAIL**. It rejects the `project.pbxproj` edit that registers the four new files.
- Not run: the full UI suite, and the UI contract gates of the finished workspaces that name these states.
