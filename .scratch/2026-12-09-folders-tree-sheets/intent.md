# folders-tree-sheets — Folders tab notes tree and bottom sheets

**Mode**: standard
**Status**: Archived — 2026-12-09
**Platforms**: android, ios
**Input**: "Use harness-router skill to implement the folder tab notes tree and bottom sheets"
**Design source**: `UI_contract.md` states UI-1 to UI-10 (`UX/NotesApp.fig` nodes 0:6694–0:8372 once promoted; tree rows from node 0:6024, sheets redesigned 2026-12-09 in an edge-attached iOS style, approved by the user; Delete replaced by Archive like Home)

## Intent

The My Notes tree on the Folders tab is sample content and its row buttons do nothing. Signed-in users get their
real folders and notes as an expandable tree, an Add sheet that creates a folder or an empty note, and folder and
note actions sheets (actions shown disabled until delivered), on Android and iOS.

## Mode Reason

Standard: an API integration (`POST /v1/folders`, `POST /v1/notes`), new sheet states that need design frames, and a
new use of the already loaded item list. Not Fast for those reasons. Not Rigorous: additive and revertible, no
data migration or contract change, and it reuses the existing authorized bearer-token requests, renewal and session
discard (same judgement as `folder-collections` and `archive-home-note-option`).

## Scope

- In: real read-only My Notes tree (expand/collapse, indentation, empty and loading/failed states); Add sheet from
  a folder row's `+` and the My Notes `+` (New folder / New note, name field, Cancel/Create, blank name disabled,
  failure with Retry); folder and note actions sheets from `…` with every action disabled; tree and counts reload
  after a create; the parent folder is expanded afterwards.
- Non-goals: search, Shared section and its row buttons (stay sample content); opening a note or folder; any
  action in the actions sheets (favorite, move, description, rename, archive); note editor; pull to refresh;
  reordering; offline creation or sync queueing; changing Home or the collection lists.

## Impact

- **Anchors**: Folders tab My Notes section, folder/note rows and their `…` / `+` buttons, Add sheet, actions sheets, `GET /v1/items?includeDeleted=true` (items, `parentId`, `sortKey`, `isShared`, `deletedAt`), `POST /v1/folders`, `POST /v1/notes`, `CreateFolderRequest`/`CreateNoteRequest` (`name`, `sortKey`, `deviceId`, `content`), strings `sample_my_notes`/`sample_personal`… and `folders_*_label`, test ID `sample_folders_item`.
- **Code**: android: `ui/tabs/screen/FoldersScreen.kt` (sample tree today), `ui/tabs/screen/MainTabsScreen.kt` (`FoldersActions`), `ui/folders/viewmodel/FoldersViewModel.kt` (add tree and sheet state), `ui/folders/screen/CollectionTiles.kt`, `data/notes/remote/NotesService.kt` (add `createFolder`/`createNote`, DTO `sortKey`), `data/notes/repository/DefaultCollectionsRepository.kt` (same renewal-replay pattern for the create calls; data layer to also expose the tree), `data/notes/mapper/CollectionsMapper.kt`, `data/notes/local/DeviceIdStore.kt`, `domain/notes/model/Collections.kt`. Other users: `HomeScreen.kt` / `DefaultNoteTitleRepository.kt` (Home keeps its own request), `DefaultArchiveRepository.kt` (shares service and device id). ios: `Views/Tabs/FoldersScreen.swift`, `Views/Tabs/MainTabsScreen.swift`, `Views/Tabs/CollectionTiles.swift`, `ViewModels/FoldersViewModel.swift`, `Data/Notes/NotesService.swift` (`makeRequest` already takes a query; needs a JSON POST body), `Data/Notes/DefaultCollectionsRepository.swift`, `Data/Notes/DeviceIdentifierStore.swift`, `Domain/Notes/NoteCollections.swift`; Home sheet precedent `Views/Tabs/HomeNoteOptionsSheet.swift`.
- **Related requirements (must not regress)**: sample-tabs.md#AC-002, sample-tabs.md#AC-005, folders-tab.md#AC-013–AC-021, folders-and-collections.md#AC-001, folders-and-collections.md#AC-003, folders-and-collections.md#AC-006, home-tab.md#AC-024, home-tab.md#AC-029, note-management.md#AC-002.
- **Contracts**: `sharedContracts/openapi.yaml` `createFolder`/`createNote`/`listItems` already defined (no change); design system Note Action Sheet and Overlays and Sheets (bottom sheet 16 top radius, 56-high rows, `error` tint); journey registry needs a Folders → add folder journey per platform; analytics none; component registries empty; new localized strings with plurals.
- **Existing tests**: android `FoldersViewModelTest`, `DefaultCollectionsRepositoryTest`, `FolderCollectionsStructureTest`, `FolderCollectionsJourneyTest`, `AppTabsJourneyTest`, `HomeNoteArchiveSheetTest`; ios `FoldersViewModelTests`, `FolderCollectionsJourneyTests`, `AppTabsJourneyTests`, `AuthenticatedHomeJourneyTests`. Gaps: nothing covers the tree, create calls or Folders sheets; `sample_folders_item` is asserted by the tab tests and moves to the first real root folder row.
- **Platform differences**: Android hosts Folders state in a Hilt `FoldersViewModel`; iOS creates a per-session `FoldersViewModel` passed into `MainTabsScreen`. Compose `ModalBottomSheet` vs SwiftUI sheet presentation; the name field needs IME handling on both.
- **Knowledge**: none found — `docs/knowledge/` does not exist.

## Acceptance Criteria

- `specs/folders-tab.md` — ADDED FR-008 (AC-022, AC-023, AC-024, AC-025); ADDED FR-009 (AC-026, AC-027, AC-028, AC-029, AC-030); ADDED FR-010 (AC-031, AC-032, AC-033); MODIFIED FR-001 (AC-001, AC-002, AC-003); MODIFIED FR-004 (AC-009, AC-010, AC-011)
- `specs/sample-tabs.md` — MODIFIED FR-002 (AC-004, AC-005, AC-007, AC-008)

## Rule Applicability

| Rule ID | Decision | Trigger / reason and planned evidence |
|---|---|---|
| ARCH | Required | data, domain, ViewModel and UI layers on both apps |
| IMPL | Required | real tree, create, retry and dismiss branches; no stubbed callbacks (disabled actions are specified, not stubs) |
| TEST | Required | unit, integration and device UI tests below |
| SUI | Required | new tree and sheet states; conformance review UI-1 to UI-10 |
| L10N | Required | new strings and labels |
| NAV | Not applicable — modal sheets inside the Folders tab; no route or back-stack change | |
| API | Required | `POST /v1/folders`, `POST /v1/notes` bodies and `sortKey`/`parentId` mapping |
| OBS | Required | load and create failures logged by category only, as the collections load does |
| ANL | Not applicable — no analytics events are defined or added | |
| SEC | Not applicable — reuses the existing authorized TLS requests, renewal and session discard; no new storage, endpoint host, SDK or exported component | |

## Decisions

- Data source: the tree is built from the same `GET /v1/items?includeDeleted=true` result as the collections, filtering to owned (`isShared` false), non-archived items, so tiles and tree agree; one load per tab opening.
- Collapsed by default each time the tab opens (no persistence); a create expands its parent only.
- Create: `POST /v1/folders` or `POST /v1/notes` with `parentId` (null at top level), trimmed name, empty `content` for a note, the install's `deviceId`. A new item is appended: its `sortKey` is the largest sibling key with `0` appended (or `a0` for the first), computed on the device. The server's authoritative response is not trusted for ordering; the tree is reloaded.
- Failure: the Add sheet stays open with the typed name and an inline error with Retry (user, 2026-12-09); a 401 renews the session and replays once, as the collections load does.
- Sheets: the sheets use one edge-attached iOS-style design on both platforms (user, 2026-12-09), and Archive replaces Delete as on the Home note options sheet; the name field lives in the same sheet (user, 2026-12-09); the sheet stays open while typing.
- Actions sheets list every action disabled (user, 2026-12-09), like Home's first release; the Shared section's buttons stay inactive.
- Parity: both apps meet the same AC-### and draw the same sheet design; Android uses a bottom-sheet container, iOS an edge-attached overlay panel (the system sheet floats on iOS 26).

## Verification

| AC / Rule | Android | iOS | Level |
|---|---|---|---|
| AC-022 | `DefaultCollectionsRepositoryTest.buildsOwnedActiveTree`, `FoldersViewModelTest.treeRows` | `FoldersTreeTests.buildsOwnedActiveTree` | unit |
| AC-023 | `FoldersViewModelTest.expandCollapseAndResetOnOpen`; device `FoldersTreeJourneyTest.expandCollapseAndNoteDoesNothing` | `FoldersTreeTests.expandCollapseAndResetOnOpen`; UI `FoldersTreeJourneyTests.testExpandCollapseAndNoteDoesNothing` | unit / device |
| AC-024 | `FoldersViewModelTest.emptyTree` | `FoldersTreeTests.emptyLoadingAndFailedTree` | unit |
| AC-025 | `FoldersViewModelTest.treeLoadingAndFailed` | `FoldersTreeTests.emptyLoadingAndFailedTree` | unit |
| AC-026 | `FoldersTreeJourneyTest.addSheetOpensAndDismisses` | `FoldersTreeJourneyTests.testAddSheetOpensAndDismisses` | device |
| AC-027 | `FoldersViewModelTest.createRequiresName`, `createAtTopLevelStartsAfterRoots`, `DefaultCollectionsRepositoryTest.createBodies`, `sortKeysAppendAfterSiblings` | `FoldersTreeTests.createRequiresNameAndAppends`, `createAtTopLevelStartsAfterRoots`, `testCreateBodies`, `sortKeysAppendAfterSiblings` | unit / integration |
| AC-028 | `FoldersTreeJourneyTest.createFolderAppearsExpandedUnderItsParent`, `createNoteAtTopLevelSendsEmptyContent` | `FoldersTreeJourneyTests.testCreateFolderAppearsExpandedUnderItsParent`, `testCreateNoteAtTopLevelSendsEmptyContent` | device |
| AC-029 | `FoldersViewModelTest.createFailureKeepsSheet`, `DefaultCollectionsRepositoryTest.createFailuresKeepTheSession` | `FoldersTreeTests.createFailureKeepsSheetAndRetries` | unit |
| AC-030 | `FoldersViewModelTest.sessionEndsDuringCreate`, `DefaultCollectionsRepositoryTest.createRenewsAndReplaysOnce` | `FoldersTreeTests.sessionEndsDuringCreate` | unit |
| AC-031, AC-032 | `FoldersTreeJourneyTest.actionsSheetsAreDisabledAndDismiss`, `FoldersViewModelTest.actionsSheets` | `FoldersTreeJourneyTests.testActionsSheetsAreDisabledAndDismiss`, `FoldersTreeTests.actionsSheets` | device / unit |
| AC-033 | `FoldersTreeJourneyTest.actionsSheetsAreDisabledAndDismiss` | `FoldersTreeJourneyTests.testActionsSheetsAreDisabledAndDismiss` | device |
| AC-001, AC-002 | `FolderCollectionsJourneyTest`, `FoldersTreeJourneyTest.expandCollapseAndNoteDoesNothing` | `FolderCollectionsJourneyTests`, `FoldersTreeJourneyTests.testExpandCollapseAndNoteDoesNothing` | regression |
| AC-003, AC-004, AC-005 | `AppTabsJourneyTest` (Shared and search stay sample and inactive) | `AppTabsJourneyTests` | regression |
| AC-007, AC-008 | not affected — Settings and Home unchanged | not affected — Settings and Home unchanged | regression |
| AC-009 | `FoldersTreeJourneyTest.actionsSheetsAreDisabledAndDismiss` | `FoldersTreeJourneyTests.testActionsSheetsAreDisabledAndDismiss` | device |
| AC-010 | not affected — Archive is disabled; archiving from Folders is delivered later | not affected — same | regression |
| AC-011 | not affected — shared notes are not in the tree; shared mutation rules are delivered with Shared | not affected — same | regression |
| Related (Impact) | `FolderCollectionsJourneyTest`, `AuthenticatedHomeJourneyTest`, `HomeNoteArchiveSheetTest`, `AppTabsJourneyTest` | `FolderCollectionsJourneyTests`, `AuthenticatedHomeJourneyTests`, `AppTabsJourneyTests` | regression |

- Runtime evidence: ui-verification conformance review UI-1 to UI-10 on each platform; real-device `POST` boundary tests against the fixture server for create (rule `RUNTIME-EVIDENCE`).
- Triggered gates: coverage (ViewModel logic added), L10N checker, API contract checks, `check-journey-registry.sh` (new Folders → add journey).
- Independent review: no — no trigger (no `SEC` override, migration or public API change).

### UI State Verification — android

| Stage ID | Review capture (test#method) | Structural check (test#method) | Command |
|---|---|---|---|
| UI-1 | `app/src/test/java/com/example/notesapp/roborazzi/FoldersTreeReviewCaptureTest.kt#treeReady` | `app/src/test/java/com/example/notesapp/FoldersTreeStructureTest.kt#treeReady` | `cd android && ./gradlew testDebugUnitTest --tests 'com.example.notesapp.FoldersTreeStructureTest' --tests 'com.example.notesapp.roborazzi.FoldersTreeReviewCaptureTest' -Proborazzi.test.record=true` |
| UI-2 | `app/src/test/java/com/example/notesapp/roborazzi/FoldersTreeReviewCaptureTest.kt#treeLoading` | `app/src/test/java/com/example/notesapp/FoldersTreeStructureTest.kt#treeLoading` | `cd android && ./gradlew testDebugUnitTest --tests 'com.example.notesapp.FoldersTreeStructureTest' --tests 'com.example.notesapp.roborazzi.FoldersTreeReviewCaptureTest' -Proborazzi.test.record=true` |
| UI-3 | `app/src/test/java/com/example/notesapp/roborazzi/FoldersTreeReviewCaptureTest.kt#treeFailed` | `app/src/test/java/com/example/notesapp/FoldersTreeStructureTest.kt#treeFailed` | `cd android && ./gradlew testDebugUnitTest --tests 'com.example.notesapp.FoldersTreeStructureTest' --tests 'com.example.notesapp.roborazzi.FoldersTreeReviewCaptureTest' -Proborazzi.test.record=true` |
| UI-4 | `app/src/test/java/com/example/notesapp/roborazzi/FoldersTreeReviewCaptureTest.kt#treeEmpty` | `app/src/test/java/com/example/notesapp/FoldersTreeStructureTest.kt#treeEmpty` | `cd android && ./gradlew testDebugUnitTest --tests 'com.example.notesapp.FoldersTreeStructureTest' --tests 'com.example.notesapp.roborazzi.FoldersTreeReviewCaptureTest' -Proborazzi.test.record=true` |
| UI-5 | `app/src/test/java/com/example/notesapp/roborazzi/FoldersTreeReviewCaptureTest.kt#addSheet` | `app/src/test/java/com/example/notesapp/FoldersTreeStructureTest.kt#addSheet` | `cd android && ./gradlew testDebugUnitTest --tests 'com.example.notesapp.FoldersTreeStructureTest' --tests 'com.example.notesapp.roborazzi.FoldersTreeReviewCaptureTest' -Proborazzi.test.record=true` |
| UI-6 | `app/src/test/java/com/example/notesapp/roborazzi/FoldersTreeReviewCaptureTest.kt#addNameFolder` | `app/src/test/java/com/example/notesapp/FoldersTreeStructureTest.kt#addNameFolder` | `cd android && ./gradlew testDebugUnitTest --tests 'com.example.notesapp.FoldersTreeStructureTest' --tests 'com.example.notesapp.roborazzi.FoldersTreeReviewCaptureTest' -Proborazzi.test.record=true` |
| UI-7 | `app/src/test/java/com/example/notesapp/roborazzi/FoldersTreeReviewCaptureTest.kt#addNameNote` | `app/src/test/java/com/example/notesapp/FoldersTreeStructureTest.kt#addNameNote` | `cd android && ./gradlew testDebugUnitTest --tests 'com.example.notesapp.FoldersTreeStructureTest' --tests 'com.example.notesapp.roborazzi.FoldersTreeReviewCaptureTest' -Proborazzi.test.record=true` |
| UI-8 | `app/src/test/java/com/example/notesapp/roborazzi/FoldersTreeReviewCaptureTest.kt#addNameFailed` | `app/src/test/java/com/example/notesapp/FoldersTreeStructureTest.kt#addNameFailed` | `cd android && ./gradlew testDebugUnitTest --tests 'com.example.notesapp.FoldersTreeStructureTest' --tests 'com.example.notesapp.roborazzi.FoldersTreeReviewCaptureTest' -Proborazzi.test.record=true` |
| UI-9 | `app/src/test/java/com/example/notesapp/roborazzi/FoldersTreeReviewCaptureTest.kt#folderActions` | `app/src/test/java/com/example/notesapp/FoldersTreeStructureTest.kt#folderActions` | `cd android && ./gradlew testDebugUnitTest --tests 'com.example.notesapp.FoldersTreeStructureTest' --tests 'com.example.notesapp.roborazzi.FoldersTreeReviewCaptureTest' -Proborazzi.test.record=true` |
| UI-10 | `app/src/test/java/com/example/notesapp/roborazzi/FoldersTreeReviewCaptureTest.kt#noteActions` | `app/src/test/java/com/example/notesapp/FoldersTreeStructureTest.kt#noteActions` | `cd android && ./gradlew testDebugUnitTest --tests 'com.example.notesapp.FoldersTreeStructureTest' --tests 'com.example.notesapp.roborazzi.FoldersTreeReviewCaptureTest' -Proborazzi.test.record=true` |

UI-6 also has a device-only keyboard-open check (`FoldersTreeJourneyTest.createFolderAppearsExpandedUnderItsParent`, real input method; screenshot `evidence/android/ui/folders-add-name-keyboard.png`).

### UI State Verification — ios

| Stage ID | Review capture (test#method) | Structural check (test#method) | Command |
|---|---|---|---|
| UI-1 | `NotesTakingAppiOS/ReviewPreviews/FoldersTreeReviewPreviews.swift#folders-tree-ready` | `NotesTakingAppiOSUITests/FoldersTreeJourneyTests.swift#testTreeRowsMatchTheDesign` | `cd ios && xcodebuild test -project NotesTakingAppiOS.xcodeproj -scheme NotesTakingAppiOS -destination 'platform=iOS Simulator,name=iPhone 16e' -derivedDataPath Build -only-testing:NotesTakingAppiOSUITests/FoldersTreeJourneyTests && swiftshot run --project NotesTakingAppiOS.xcodeproj --scheme NotesTakingAppiOS --devices "iPhone 16e" --previews "folders-tree-ready" --output Build/swiftshot-folders-tree && cp "Build/swiftshot-folders-tree/en-US/iPhone 16e-folders-tree-ready.png" "../.scratch/2026-12-09-folders-tree-sheets/evidence/ios/ui/folders-tree-ready.png"` |
| UI-2 | `NotesTakingAppiOS/ReviewPreviews/FoldersTreeReviewPreviews.swift#folders-tree-loading` | `NotesTakingAppiOSUITests/FoldersTreeJourneyTests.swift#testLoadingTreeDisablesAddAndShowsNoRows` | `cd ios && xcodebuild test -project NotesTakingAppiOS.xcodeproj -scheme NotesTakingAppiOS -destination 'platform=iOS Simulator,name=iPhone 16e' -derivedDataPath Build -only-testing:NotesTakingAppiOSUITests/FoldersTreeJourneyTests && swiftshot run --project NotesTakingAppiOS.xcodeproj --scheme NotesTakingAppiOS --devices "iPhone 16e" --previews "folders-tree-loading" --output Build/swiftshot-folders-tree && cp "Build/swiftshot-folders-tree/en-US/iPhone 16e-folders-tree-loading.png" "../.scratch/2026-12-09-folders-tree-sheets/evidence/ios/ui/folders-tree-loading.png"` |
| UI-3 | `NotesTakingAppiOS/ReviewPreviews/FoldersTreeReviewPreviews.swift#folders-tree-failed` | `NotesTakingAppiOSUITests/FoldersTreeJourneyTests.swift#testFailedTreeShowsRetryAndNoRows` | `cd ios && xcodebuild test -project NotesTakingAppiOS.xcodeproj -scheme NotesTakingAppiOS -destination 'platform=iOS Simulator,name=iPhone 16e' -derivedDataPath Build -only-testing:NotesTakingAppiOSUITests/FoldersTreeJourneyTests && swiftshot run --project NotesTakingAppiOS.xcodeproj --scheme NotesTakingAppiOS --devices "iPhone 16e" --previews "folders-tree-failed" --output Build/swiftshot-folders-tree && cp "Build/swiftshot-folders-tree/en-US/iPhone 16e-folders-tree-failed.png" "../.scratch/2026-12-09-folders-tree-sheets/evidence/ios/ui/folders-tree-failed.png"` |
| UI-4 | `NotesTakingAppiOS/ReviewPreviews/FoldersTreeReviewPreviews.swift#folders-tree-empty` | `NotesTakingAppiOSUITests/FoldersTreeJourneyTests.swift#testEmptyTreeShowsTheMessage` | `cd ios && xcodebuild test -project NotesTakingAppiOS.xcodeproj -scheme NotesTakingAppiOS -destination 'platform=iOS Simulator,name=iPhone 16e' -derivedDataPath Build -only-testing:NotesTakingAppiOSUITests/FoldersTreeJourneyTests && swiftshot run --project NotesTakingAppiOS.xcodeproj --scheme NotesTakingAppiOS --devices "iPhone 16e" --previews "folders-tree-empty" --output Build/swiftshot-folders-tree && cp "Build/swiftshot-folders-tree/en-US/iPhone 16e-folders-tree-empty.png" "../.scratch/2026-12-09-folders-tree-sheets/evidence/ios/ui/folders-tree-empty.png"` |
| UI-5 | `NotesTakingAppiOS/ReviewPreviews/FoldersTreeReviewPreviews.swift#folders-add-sheet` | `NotesTakingAppiOSUITests/FoldersTreeJourneyTests.swift#testAddSheetOpensAndDismisses` | `cd ios && xcodebuild test -project NotesTakingAppiOS.xcodeproj -scheme NotesTakingAppiOS -destination 'platform=iOS Simulator,name=iPhone 16e' -derivedDataPath Build -only-testing:NotesTakingAppiOSUITests/FoldersTreeJourneyTests && swiftshot run --project NotesTakingAppiOS.xcodeproj --scheme NotesTakingAppiOS --devices "iPhone 16e" --previews "folders-add-sheet" --output Build/swiftshot-folders-tree && cp "Build/swiftshot-folders-tree/en-US/iPhone 16e-folders-add-sheet.png" "../.scratch/2026-12-09-folders-tree-sheets/evidence/ios/ui/folders-add-sheet.png"` |
| UI-6 | `NotesTakingAppiOS/ReviewPreviews/FoldersTreeReviewPreviews.swift#folders-add-name-folder` | `NotesTakingAppiOSUITests/FoldersTreeJourneyTests.swift#testCreateFolderAppearsExpandedUnderItsParent` | `cd ios && xcodebuild test -project NotesTakingAppiOS.xcodeproj -scheme NotesTakingAppiOS -destination 'platform=iOS Simulator,name=iPhone 16e' -derivedDataPath Build -only-testing:NotesTakingAppiOSUITests/FoldersTreeJourneyTests && swiftshot run --project NotesTakingAppiOS.xcodeproj --scheme NotesTakingAppiOS --devices "iPhone 16e" --previews "folders-add-name-folder" --output Build/swiftshot-folders-tree && cp "Build/swiftshot-folders-tree/en-US/iPhone 16e-folders-add-name-folder.png" "../.scratch/2026-12-09-folders-tree-sheets/evidence/ios/ui/folders-add-name-folder.png"` |
| UI-7 | `NotesTakingAppiOS/ReviewPreviews/FoldersTreeReviewPreviews.swift#folders-add-name-note` | `NotesTakingAppiOSUITests/FoldersTreeJourneyTests.swift#testCreateNoteAtTopLevelSendsEmptyContent` | `cd ios && xcodebuild test -project NotesTakingAppiOS.xcodeproj -scheme NotesTakingAppiOS -destination 'platform=iOS Simulator,name=iPhone 16e' -derivedDataPath Build -only-testing:NotesTakingAppiOSUITests/FoldersTreeJourneyTests && swiftshot run --project NotesTakingAppiOS.xcodeproj --scheme NotesTakingAppiOS --devices "iPhone 16e" --previews "folders-add-name-note" --output Build/swiftshot-folders-tree && cp "Build/swiftshot-folders-tree/en-US/iPhone 16e-folders-add-name-note.png" "../.scratch/2026-12-09-folders-tree-sheets/evidence/ios/ui/folders-add-name-note.png"` |
| UI-8 | `NotesTakingAppiOS/ReviewPreviews/FoldersTreeReviewPreviews.swift#folders-add-name-failed` | `NotesTakingAppiOSUITests/FoldersTreeJourneyTests.swift#testFailedCreateKeepsTheSheetWithErrorAndRetry` | `cd ios && xcodebuild test -project NotesTakingAppiOS.xcodeproj -scheme NotesTakingAppiOS -destination 'platform=iOS Simulator,name=iPhone 16e' -derivedDataPath Build -only-testing:NotesTakingAppiOSUITests/FoldersTreeJourneyTests && swiftshot run --project NotesTakingAppiOS.xcodeproj --scheme NotesTakingAppiOS --devices "iPhone 16e" --previews "folders-add-name-failed" --output Build/swiftshot-folders-tree && cp "Build/swiftshot-folders-tree/en-US/iPhone 16e-folders-add-name-failed.png" "../.scratch/2026-12-09-folders-tree-sheets/evidence/ios/ui/folders-add-name-failed.png"` |
| UI-9 | `NotesTakingAppiOS/ReviewPreviews/FoldersTreeReviewPreviews.swift#folders-folder-actions` | `NotesTakingAppiOSUITests/FoldersTreeJourneyTests.swift#testFolderActionsSheetIsDisabledAndDismisses` | `cd ios && xcodebuild test -project NotesTakingAppiOS.xcodeproj -scheme NotesTakingAppiOS -destination 'platform=iOS Simulator,name=iPhone 16e' -derivedDataPath Build -only-testing:NotesTakingAppiOSUITests/FoldersTreeJourneyTests && swiftshot run --project NotesTakingAppiOS.xcodeproj --scheme NotesTakingAppiOS --devices "iPhone 16e" --previews "folders-folder-actions" --output Build/swiftshot-folders-tree && cp "Build/swiftshot-folders-tree/en-US/iPhone 16e-folders-folder-actions.png" "../.scratch/2026-12-09-folders-tree-sheets/evidence/ios/ui/folders-folder-actions.png"` |
| UI-10 | `NotesTakingAppiOS/ReviewPreviews/FoldersTreeReviewPreviews.swift#folders-note-actions` | `NotesTakingAppiOSUITests/FoldersTreeJourneyTests.swift#testNoteActionsSheetIsDisabledAndDismisses` | `cd ios && xcodebuild test -project NotesTakingAppiOS.xcodeproj -scheme NotesTakingAppiOS -destination 'platform=iOS Simulator,name=iPhone 16e' -derivedDataPath Build -only-testing:NotesTakingAppiOSUITests/FoldersTreeJourneyTests && swiftshot run --project NotesTakingAppiOS.xcodeproj --scheme NotesTakingAppiOS --devices "iPhone 16e" --previews "folders-note-actions" --output Build/swiftshot-folders-tree && cp "Build/swiftshot-folders-tree/en-US/iPhone 16e-folders-note-actions.png" "../.scratch/2026-12-09-folders-tree-sheets/evidence/ios/ui/folders-note-actions.png"` |

## IME Production Boundary — android

| Screen | Input tag | Production activity | Open test | Dismiss test | Command | Result XML |
|---|---|---|---|---|---|---|
| Folders | folders_add_name_field | MainActivity | app/src/androidTest/java/com/example/notesapp/FoldersTreeJourneyTest.kt#imeOpenKeepsSheetButtonsAboveKeyboard | app/src/androidTest/java/com/example/notesapp/FoldersTreeJourneyTest.kt#imeDismissKeepsSheetOpenAndRestoresGeometry | ANDROID_SERIAL=emulator-5554 bash harness/scripts/run-android-instrumented-tests.sh --class com.example.notesapp.FoldersTreeJourneyTest#imeOpenKeepsSheetButtonsAboveKeyboard --class com.example.notesapp.FoldersTreeJourneyTest#imeDismissKeepsSheetOpenAndRestoresGeometry | evidence/android-instrumented.xml |

## IME Production Boundary — ios

| Screen | Input tag | Production activity | Open test | Dismiss test | Command | Result XML |
|---|---|---|---|---|---|---|
| Folders | folders_add_name_field | NotesTakingAppiOSApp | NotesTakingAppiOSUITests/FoldersTreeJourneyTests.swift#testImeOpenKeepsSheetButtonsAboveKeyboard | NotesTakingAppiOSUITests/FoldersTreeJourneyTests.swift#testImeDismissKeepsSheetOpenAndRestoresGeometry | cd ios && xcodebuild test -project NotesTakingAppiOS.xcodeproj -scheme NotesTakingAppiOS -destination 'platform=iOS Simulator,name=iPhone 16e' -derivedDataPath Build -only-testing:NotesTakingAppiOSUITests/FoldersTreeJourneyTests/testImeOpenKeepsSheetButtonsAboveKeyboard -only-testing:NotesTakingAppiOSUITests/FoldersTreeJourneyTests/testImeDismissKeepsSheetOpenAndRestoresGeometry | evidence/ios-ime.xcresult |

## Open Questions

None.

## Result

Status: complete. The user approved UI-1 to UI-10 on both platforms on 2026-12-09.

- Android: assembleDebug, testDebugUnitTest (240, 0 failures), ktlintCheck, detekt, lintDebug, full-source rules exit 0; coverage 86.80% PASS; device suite 78/78 on emulator-5554 (`android/.qa-artifacts/android-instrumented/20261209T142811Z-39133`); IME boundary tests `imeOpenKeepsSheetButtonsAboveKeyboard` and `imeDismissKeepsSheetOpenAndRestoresGeometry` pass (`evidence/android-instrumented.xml`); installed on emulator-5554.
- iOS (iPhone 16e): full run 114 tests, 0 failures; coverage 91.7% PASS with `--exclude-target-if-present Auth0`; swiftlint and full-source rules exit 0; IME boundary tests pass (`evidence/ios-ime.xcresult`).
- UI conformance: `ui_verification.json` approved for 10 states per platform; `check-ui-verification-artifact.sh` and `check-visual-evidence-contract.sh --evaluate` pass for android and ios. iOS sheets are a custom edge-attached overlay because the system sheet floats as an inset card on iOS 26. Accepted differences: font rasterization, platform icons, the system-drawn home indicator, lighter disabled rows, and the pre-existing Shared sample rows spacing.
- Late edit after approval: the iOS option-row icon size was set to 17 pt after the approved comparison; the three affected captures (add sheet, folder and note actions) were re-rendered and re-composed; the difference is the icon size only.
- Harness: `check-ui-contract.py` now reads `## IME Production Boundary — <platform>` when present (a change on both apps needs one table per platform); the shared table could not satisfy both platforms.
- Journey registry: J-FOLDERS-TREE-ANDROID and -IOS validate.
- Review: self-review — 0 blocking, 3 non-blocking. Scope: the gates above and the structural, journey and IME tests; no independent review is required (no SEC trigger, no migration, no contract change). Non-blocking: (1) fail-first not shown; (2) live API unverified (fixtures only); (3) the iOS 4 MiB response cap also applies to the `includeDeleted=true` list.
- Not verified: the live Notes API (create and list against a real server).
- Fail-first: not demonstrated. The tests were written after the implementation.
- Archive and the other sheet options are disabled placeholders by design.
- Self-check: pass


### Historical requirement reference

Sample Tabs was retired on 2026-12-12. The original delta remains part of this record. See the [retired Sample Tabs snapshot](../../docs/changes/2026-11-30-sample-tabs/sample-tabs.md) and the [current Folders requirements](../../docs/product/requirements/folders-tab.md).
