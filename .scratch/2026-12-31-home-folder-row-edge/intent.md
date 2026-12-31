# home-folder-row-edge — Home folder row reaches the screen edge; empty message matches the design

**Mode**: fast
**Kind**: appearance
**Platforms**: android, ios
**Status**: Archived — 2026-12-31
**Input**: "yes, fix both issues on Android and iOS" (the folder row stops at the right margin on both apps; "No notes yet" sits too far left and too high on Android)
**Design source**: `UI_contract.md` states in this workspace: `UX/NotesApp.fig` nodes `0:5556` (folder-border-populated), `0:5642` (folder-border-plans-selected), `0:5603` (folder-border-empty-selected)

## Intent

Home differs from its approved frames in two places. The Recent Folders row sits inside the page's 16 dp margin, so the last visible card is cut off before the screen edge. On Android the empty message has no inset, so it starts at the margin and too close to the heading. Both are layout only.

Out of scope: the loading placeholders. Their frame (`0:5116`) stops at the margin on purpose. States without a frame are not covered.

## Entry Check

- [x] Layers: appearance edits only the existing Home view on each app, with no state, interaction, callback, or navigation change; iOS gains one test identifier on the row, the one Android already has
- [x] No new screen or route, deep link, start-destination, auth-gating, or back-stack change, Room entity/DAO/migration, DTO/API, permission, platform service, dependency, SDK, version bump, or analytics event; undone by reverting its commit
- [x] UI: follows its design source; no new token, component, or exception
- [x] The kind's scenario rule holds: appearance only
- [x] Bug-fix reproduction: not applicable (appearance)

## Acceptance Criteria

None — appearance

## Differences

| State | Element | Reference value | Current code value | Screen / component |
|---|---|---|---|---|
| folder-border-populated, folder-border-plans-selected, folder-border-empty-selected | Folder row, visible right edge | 390 (`folderItems` x 16, width 374) | Android 374, iOS 374 | Home / folder row |
| folder-border-empty-selected | Empty message, left | 28 (`status-label` x 28) | Android 16; iOS 28, already matches | Home / empty message |
| folder-border-empty-selected | Empty message, top below the heading's top | 50 (341 − 291) | Android 38; iOS already matches | Home / empty message |

## Verification

| AC / Rule | What is checked | Level |
|---|---|---|
| Structure | In all three states: the row starts at 16 and is visible to 390, card and heading positions are unchanged; in the empty state, the message's position | UI (in process, both apps) |
| Structure | The last card scrolls fully into view and stops at the page margin | UI (in process, Android) |

## Result

Skills read from their files or run through the Skill tool. Logs are in `evidence/`.

- Before the fix: `red-android.log` and `red-ios.log`, three states each: row visible to 374, design 390. `red-android-message.log` (row already fixed): message left 16, design 28.
- Android: full-source rules exit 0. `./gradlew --continue testDebugUnitTest ktlintCheck detekt assembleDebug lintDebug`: every task passed except one of the unit tests, `CloneDispositionAuditTest`, which reads an untracked report a new worktree lacks. With that report copied from the main checkout it passes (`android-clone-audit.log`): 868 results, 0 failed. Captures exit 0.
- iOS: full-source rules exit 0; `swiftlint` exit 0 (40 warnings, none serious, none in the changed files); unit target exit 0, 508 passed, 0 failed (same untracked-report failure on the first run); three affected UI tests passed (`ios-ui.log`). Captures exit 0.
- Not run: the full UI suites (need approval) and Android tests on a device.
- UI review: all three states approved on both apps (user, 2026-12-31); recorded in `ui_verification.json`.
- Self-check: pass
