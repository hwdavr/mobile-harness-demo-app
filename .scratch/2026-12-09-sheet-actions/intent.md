# sheet-actions — Enable the remaining Home and Folders sheet actions

**Mode**: standard
**Status**: Archived — 2026-12-10
**Platforms**: android, ios
**Input**: "Use harness-router skill to implement the rest of features at the home and folder tab bottom sheets."
**Design source**: `UI_contract.md` states UI-1 to UI-15 (`UX/NotesApp.fig`, nodes assigned when the frames are created; sheets follow the approved edge-attached style of `folders-tree-sheets` and the Home options sheet)

## Intent

The Home note options sheet and the Folders folder and note actions sheets still show Add to favorites, Move to, Rename and
(Folders) Description and Archive disabled. Signed-in users can use all of them on Android and iOS: favorite, rename, edit a
folder description, move through a full-screen Move to picker, and archive from Folders as Home already does.

## Mode Reason

Standard: five API integrations (`favoriteItem`, `renameItem`, `moveItem`, `updateItemContent`, `deleteItem` from Folders), a new
screen and route (Move to picker, rule `NAV`) and new sheet states that need design frames. Not Fast for those reasons. Not
Rigorous: additive and revertible, no data migration or contract change, and every call reuses the existing authorized
bearer-token requests, renewal and session discard (same judgement as `archive-home-note-option` and `folders-tree-sheets`).

## Scope

- In: favorite toggle, rename (name field in the sheet), folder description (multi-line field in the sheet), move (full-screen
  picker), archive from Folders (folders and notes), on Folders for folders and notes and on Home for editable notes; reload of
  tree, counts and Home content after a change; progress, failure and session-end behavior; read-only shared notes stay disabled.
- Home sheet restyle (user, 2026-12-09): the Home note options sheet adopts the Folders-tab sheet style (centered heading with subtitle, no icon or divider, 16 dp row padding), so its existing archive states change appearance only; the Home sheet and its Rename state in UI-13 and UI-14 are the reference.
- Non-goals: opening a note or folder, the note editor, reordering, choosing a sort position on move (the item keeps its sort
  key), restore from Archive, the Shared section, offline queueing, conflict resolution UI, changing the Collections lists.
- Chain: none — one change; large, so delivered through `tasks.md` after approval.

## Impact

- **Anchors**: Home note options sheet, Folders folder/note actions sheets, Move to picker (new), Rename/Description sheet states
  (new), `favoriteItem` / `renameItem` / `moveItem` / `updateItemContent` / `deleteItem`, `Item.version` → `lastSyncedVersion`,
  `isFavorite`, `parentId`, `content` (folder description), `MutationResult.status` (`merged`/`conflict`), error dialog,
  strings `home_note_*`, `folders_*`, test IDs `home_note_*_action`, `folders_*_action`.
- **Code**: android: `ui/folders/screen/FoldersSheets.kt` (actions sheet, disabled rows), `ui/folders/viewmodel/FoldersViewModel.kt`
  (sheet state), `ui/tabs/screen/HomeScreen.kt` and `MainTabsScreen.kt` (Home sheet, hosting, new route), `data/notes/remote/NotesService.kt`
  (add favorite/rename/move/content calls; archive exists), `data/notes/repository/DefaultCollectionsRepository.kt`,
  `DefaultArchiveRepository.kt`, `DefaultNoteTitleRepository.kt` (Home note model needs `version`, favorite flag, parent),
  `domain/notes/model/Collections.kt`. ios: `Views/Tabs/FoldersSheets.swift`, `FoldersTree.swift`, `FoldersScreen.swift`,
  `HomeNoteOptionsSheet.swift`, `HomeScreen.swift`, `MainTabsScreen.swift`, `ViewModels/FoldersViewModel.swift`, `HomeViewModel.swift`,
  `Data/Notes/NotesService.swift`, `DefaultCollectionsRepository.swift`, `DefaultNoteArchiver.swift` (archive precedent: `DELETE`,
  `merged` only, renew-and-replay once), `DefaultNoteTitleRepository.swift`. Other users: Collections tiles/lists (counts after
  favorite/archive), Home folder filter and previews.
- **Related requirements (must not regress)**: home-tab.md#AC-024, home-tab.md#AC-029–AC-032, folders-tab.md#AC-009–AC-011,
  folders-tab.md#AC-013–AC-033, folders-and-collections.md#AC-001, #AC-003, #AC-006, note-management.md#AC-002, #AC-004,
  note-sharing.md (FR-005 read-only), sample-tabs.md#AC-005.
- **Contracts**: `sharedContracts/openapi.yaml` operations exist (no change); mutations need `deviceId` and the item's
  `version` as `lastSyncedVersion`; `MoveItemRequest` has no `sortKey`; design system Note Action Sheet / Overlays and Sheets;
  journey registry needs Home/Folders → rename, move, favorite, archive journeys per platform; new localized strings; analytics none.
- **Existing tests**: android `FoldersViewModelTest`, `DefaultCollectionsRepositoryTest`, `FoldersTreeJourneyTest` (asserts
  disabled actions — changes), `HomeNoteArchiveSheetTest`, `AppTabsJourneyTest`; ios `FoldersTreeTests`, `FoldersTreeJourneyTests`
  (same), `HomeViewModelTests`, `AuthenticatedHomeJourneyTests`. Gaps: nothing covers favorite, rename, move, description.
- **Platform differences**: Android hosts Folders state in a Hilt `FoldersViewModel` with Compose `ModalBottomSheet`; iOS uses a
  per-session `FoldersViewModel` and an edge-attached overlay panel (the system sheet floats on iOS 26).
- **Knowledge**: none found — `docs/knowledge/` does not exist.

## Acceptance Criteria

- `specs/folders-tab.md` — ADDED FR-011 (AC-034, AC-035), FR-012 (AC-036, AC-037, AC-038), FR-013 (AC-039, AC-040), FR-014 (AC-041, AC-042, AC-043, AC-044), FR-015 (AC-045, AC-046, AC-047); MODIFIED FR-010 (AC-031, AC-032, AC-033), FR-004 (AC-009, AC-010, AC-011)
- `specs/home-tab.md` — ADDED FR-012 (AC-033), FR-013 (AC-034), FR-014 (AC-035); MODIFIED FR-009 (AC-029, AC-032)

## Rule Applicability

| Rule ID | Decision | Trigger / reason and planned evidence |
|---|---|---|
| ARCH | Required | data, domain, ViewModel and UI layers on both apps |
| IMPL | Required | every action sends a real request; every failure and dismiss branch implemented |
| TEST | Required | unit, integration and device UI tests below |
| SUI | Required | new sheet states and Move to screen; conformance review UI-1 to UI-15 |
| L10N | Required | new labels, dialogs and errors |
| NAV | Required | new Move to route (Home and Folders entry); journey registry |
| API | Required | five operations, request bodies, `version`→`lastSyncedVersion`, `merged`/`conflict` mapping |
| OBS | Required | failures logged by category only, as the collections load does |
| ANL | Not applicable — no analytics events are defined or added | |
| SEC | Not applicable — reuses the existing authorized TLS requests, renewal and session discard; no new storage, host, SDK or exported component | |

## Decisions

Assumptions confirmed by the user at approval, 2026-12-09:

- Favorite toggles the server flag; the sheet label reads Add to / Remove from favorites; progress on the row; failure → error dialog (as Archive on Home).
- Rename and Description swap the sheet to a field with Cancel/Save; Save disabled when blank (rename) or unchanged; failure stays inline with Retry; the sheet stays open while typing (`sheet-stays-open`).
- Move: full-screen picker (user, this session); tap a destination, then a Move button; current parent and the item's own subtree are not selectable; item keeps its sort key.
- Archive of a folder uses `DELETE /v1/items/{id}` like a note; the server decides what happens to children (not verified against a live server).
- Mutations use the item's last loaded `version`; a `conflict` or stale version is a failure and the user reopens to retry after a reload.
- Home sheet style: Folders-tab style on both platforms (user, 2026-12-09); Home's existing archive pending/failed states are re-captured in the new style.
- While a request runs the other rows are dimmed and inactive, on both tabs (user, 2026-12-09).
- Home: actions apply to editable notes only; read-only shared notes stay disabled.

## Verification

Device journeys: android `SheetActionsJourneyTest` (favorite, rename, description, move, archive from Folders; favorite, rename, move from Home), ios `SheetActionsJourneyTests`; each AC below is also driven there.

| AC / Rule | Android | iOS | Level |
|---|---|---|---|
| AC-031, AC-032, AC-033 (folders-tab) | `FoldersTreeJourneyTest.actionsSheetsOfferEveryActionAndDismiss`; `ItemActionsViewModelTest.openShowsTheActionsSheet`; `ItemActionsSheetTest.sheetStaysOpenWhileAnActionIsInFlight`, `sheetStaysOpenWhileARenameIsSaving` | `FoldersTreeJourneyTests.testFolderActionsSheetOffersActionsAndDismisses`, `testNoteActionsSheetHasNoDescriptionAndDismisses` | unit / device |
| AC-034 (folders-tab) | `ItemActionsViewModelTest.favoriteSendsTheOppositeAndAnnounces`; `DefaultItemActionsRepositoryTest.testEachChangeSendsOneRequestWithTheSyncedVersion`; `SheetActionsJourneyTest``.favoriteSendsTheOppositeStateAndCloses` | `SheetActionsTests.favoriteSendsTheOppositeAndReportsTheChange`; `ItemActionsIntegrationTests.eachChangeSendsOneRequest`; `testFavoriteSendsOneRequestAndCloses` | unit / integration / device |
| AC-035 (folders-tab) | `ItemActionsViewModelTest.favoriteOrArchiveFailureShowsTheDialog` | `SheetActionsTests.failureShowsTheDialog` | unit |
| AC-036, AC-037 | `ItemActionsViewModelTest.renameNeedsAChangedNonBlankName`; `SheetActionsJourneyTest``.renameAppliesTheNewName` | `SheetActionsTests.renameNeedsAChangedNameAndKeepsTheFieldOnFailure`; `testRenameAppliesTheNewName` | unit / device |
| AC-038 | `ItemActionsViewModelTest.renameFailureKeepsTheFieldForRetry`; `failedRenameKeepsTheSheetWithTheError` | `SheetActionsTests.renameNeedsAChangedNameAndKeepsTheFieldOnFailure`; `testFailedRenameKeepsTheEnteredNameWithRetry` | unit / device |
| AC-039, AC-040 | `ItemActionsViewModelTest.descriptionIsFolderOnlyAndMayBeCleared`; `ItemActionsViewModelTest.renameFailureKeepsTheFieldForRetry` (shared save failure path); `descriptionIsSavedAsContent` | `SheetActionsTests.descriptionIsFolderOnlyAndMayBeCleared`; `testDescriptionIsSavedAsContent` | unit / device |
| AC-041, AC-044 | `ItemActionsViewModelTest.moveListsDestinationsWithoutTheItemSubtree`; `ItemActionsViewModelTest.movePickerShowsLoadingUntilTheTreeArrives`; `ItemActionsViewModelTest.destinationsLoadFailureRetries` | `SheetActionsTests.moveListsDestinationsWithoutTheItemSubtree`; `SheetActionsTests.movePickerLoadsThenOffersOnlyMyNotesWithoutFolders`; `SheetActionsTests.destinationLoadFailureCanRetry` | unit |
| AC-042 | `ItemActionsViewModelTest.moveSelectsOnlyOtherDestinationsAndSendsOneRequest`; `ItemActionsViewModelTest.moveToTheTopLevelSendsNullParent`; `FoldersViewModelTest.aMoveReloadsTheTreeWithItsDestinationExpanded`; `SheetActionsJourneyTest``.moveToTopLevelSendsNullParent` | `SheetActionsTests.moveSelectsAnotherDestinationAndSendsOneRequest`; `FoldersTreeTests.refreshAfterAMoveExpandsTheDestination`; `testMoveToTopLevelSendsNullParent` | unit / device |
| AC-043 | `ItemActionsViewModelTest.moveFailureAllowsRetryAndBackLeavesPickerOnly`; `MoveScreenLongTreeTest` | `SheetActionsTests.moveFailureStaysOnThePickerAndBackCloses`; `testLongMoveTreeScrollsAboveTheFailureMessage` | unit / device |
| AC-045, AC-046 | `ItemActionsViewModelTest.favoriteOrArchiveFailureShowsTheDialog`; `SheetActionsJourneyTest``.archiveRemovesTheFolder` | `SheetActionsTests.failureShowsTheDialog`; `SheetActionsTests.busyRowBlocksDismissAndSecondAction`; `testArchiveRemovesTheFolder` | unit / device |
| AC-047 | `ItemActionsViewModelTest.sessionChangeClosesEverything`; `ItemActionsViewModelTest.sessionEndedResultLeavesTheStateToTheSessionReset`; `DefaultItemActionsRepositoryTest.testSecondRejectionEndsTheSession` | `SheetActionsTests.endedSessionIsReported`; `ItemActionsIntegrationTests.rejectedReplayEndsTheSession` | unit / integration |
| AC-033, AC-034, AC-035 (home-tab) | `HomeViewModelTest.targetCarriesTheNoteFields`, `mergedChangeReloadsHome`; the shared view-model tests above; `SheetActionsJourneyTest``.homeNoteOptionsOfferEveryActionAndSendTheFavorite` | `SheetActionsTests.homeTargetsCarryTheNoteFieldsAndRefreshReloads`; the shared view-model tests above | unit / device |
| AC-029, AC-032 (home-tab) | `HomeViewModelTest.readOnlyNoteTargetCannotChange`; `ItemActionsSheetTest.readOnlyNoteOptionsAreAllDisabled`; `ItemActionsViewModelTest.readOnlyOrUnversionedTargetsDoNothing`; `SheetActionsJourneyTest``.homeNoteOptionsOfferEveryActionAndSendTheFavorite` | `testHomeNoteArchiveOptionsSheetOffersArchive`; `testHomeReadOnlyNoteOptionsAreAllDisabled` | unit / device |
| AC-009, AC-010 (folders-tab) | `SheetActionsJourneyTest``.archiveRemovesTheFolder`; `FolderCollectionsJourneyTest` | `SheetActionsJourneyTests``.testArchiveRemovesTheFolder`; `FolderCollectionsJourneyTests` | device |
| AC-011 (folders-tab) | not affected: shared notes are not in the tree; read-only notes stay disabled on Home (`readOnlyNoteTargetCannotChange`) | `testHomeReadOnlyNoteOptionsAreAllDisabled` | regression |

- Runtime evidence: ui-verification conformance review UI-1 to UI-15 on each platform; real-device request boundary tests against the fixture server for the five operations; IME boundary tests for the rename and description fields (rule `RUNTIME-EVIDENCE`).
- Triggered gates: coverage (ViewModel logic added), L10N checker, API contract checks, `check-journey-registry.sh` (new Move to route and journeys).
- Independent review: no — no trigger (no `SEC` override, migration or public API change).

### UI State Verification — android

| Stage ID | Review capture (test#method) | Structural check (test#method) | Command |
|---|---|---|---|
| UI-1 | `app/src/test/java/com/example/notesapp/roborazzi/SheetActionsReviewCaptureTest.kt#foldersFolderActionsEnabled` | `app/src/test/java/com/example/notesapp/SheetActionsStructureTest.kt#folderActions` | `cd android && ./gradlew testDebugUnitTest --tests 'com.example.notesapp.SheetActionsStructureTest' --tests 'com.example.notesapp.roborazzi.SheetActionsReviewCaptureTest' -Proborazzi.test.record=true` |
| UI-2 | `app/src/test/java/com/example/notesapp/roborazzi/SheetActionsReviewCaptureTest.kt#foldersNoteActionsEnabled` | `app/src/test/java/com/example/notesapp/SheetActionsStructureTest.kt#noteActions` | `cd android && ./gradlew testDebugUnitTest --tests 'com.example.notesapp.SheetActionsStructureTest' --tests 'com.example.notesapp.roborazzi.SheetActionsReviewCaptureTest' -Proborazzi.test.record=true` |
| UI-3 | `app/src/test/java/com/example/notesapp/roborazzi/SheetActionsReviewCaptureTest.kt#foldersActionsPending` | `app/src/test/java/com/example/notesapp/SheetActionsStructureTest.kt#actionsPending` | `cd android && ./gradlew testDebugUnitTest --tests 'com.example.notesapp.SheetActionsStructureTest' --tests 'com.example.notesapp.roborazzi.SheetActionsReviewCaptureTest' -Proborazzi.test.record=true` |
| UI-4 | `app/src/test/java/com/example/notesapp/roborazzi/SheetActionsReviewCaptureTest.kt#foldersRenameSheet` | `app/src/test/java/com/example/notesapp/SheetActionsStructureTest.kt#renameSheet` | `cd android && ./gradlew testDebugUnitTest --tests 'com.example.notesapp.SheetActionsStructureTest' --tests 'com.example.notesapp.roborazzi.SheetActionsReviewCaptureTest' -Proborazzi.test.record=true` |
| UI-5 | `app/src/test/java/com/example/notesapp/roborazzi/SheetActionsReviewCaptureTest.kt#foldersRenameFailed` | `app/src/test/java/com/example/notesapp/SheetActionsStructureTest.kt#renameFailed` | `cd android && ./gradlew testDebugUnitTest --tests 'com.example.notesapp.SheetActionsStructureTest' --tests 'com.example.notesapp.roborazzi.SheetActionsReviewCaptureTest' -Proborazzi.test.record=true` |
| UI-6 | `app/src/test/java/com/example/notesapp/roborazzi/SheetActionsReviewCaptureTest.kt#foldersDescriptionSheet` | `app/src/test/java/com/example/notesapp/SheetActionsStructureTest.kt#descriptionSheet` | `cd android && ./gradlew testDebugUnitTest --tests 'com.example.notesapp.SheetActionsStructureTest' --tests 'com.example.notesapp.roborazzi.SheetActionsReviewCaptureTest' -Proborazzi.test.record=true` |
| UI-7 | `app/src/test/java/com/example/notesapp/roborazzi/SheetActionsReviewCaptureTest.kt#foldersDescriptionFailed` | `app/src/test/java/com/example/notesapp/SheetActionsStructureTest.kt#descriptionFailed` | `cd android && ./gradlew testDebugUnitTest --tests 'com.example.notesapp.SheetActionsStructureTest' --tests 'com.example.notesapp.roborazzi.SheetActionsReviewCaptureTest' -Proborazzi.test.record=true` |
| UI-8 | `app/src/test/java/com/example/notesapp/roborazzi/SheetActionsReviewCaptureTest.kt#foldersMovePicker` | `app/src/test/java/com/example/notesapp/SheetActionsStructureTest.kt#movePicker` | `cd android && ./gradlew testDebugUnitTest --tests 'com.example.notesapp.SheetActionsStructureTest' --tests 'com.example.notesapp.roborazzi.SheetActionsReviewCaptureTest' -Proborazzi.test.record=true` |
| UI-9 | `app/src/test/java/com/example/notesapp/roborazzi/SheetActionsReviewCaptureTest.kt#foldersMovePickerLoading` | `app/src/test/java/com/example/notesapp/SheetActionsStructureTest.kt#movePickerLoading` | `cd android && ./gradlew testDebugUnitTest --tests 'com.example.notesapp.SheetActionsStructureTest' --tests 'com.example.notesapp.roborazzi.SheetActionsReviewCaptureTest' -Proborazzi.test.record=true` |
| UI-10 | `app/src/test/java/com/example/notesapp/roborazzi/SheetActionsReviewCaptureTest.kt#foldersMovePickerFailed` | `app/src/test/java/com/example/notesapp/SheetActionsStructureTest.kt#movePickerFailed` | `cd android && ./gradlew testDebugUnitTest --tests 'com.example.notesapp.SheetActionsStructureTest' --tests 'com.example.notesapp.roborazzi.SheetActionsReviewCaptureTest' -Proborazzi.test.record=true` |
| UI-11 | `app/src/test/java/com/example/notesapp/roborazzi/SheetActionsReviewCaptureTest.kt#foldersMovePickerEmpty` | `app/src/test/java/com/example/notesapp/SheetActionsStructureTest.kt#movePickerEmpty` | `cd android && ./gradlew testDebugUnitTest --tests 'com.example.notesapp.SheetActionsStructureTest' --tests 'com.example.notesapp.roborazzi.SheetActionsReviewCaptureTest' -Proborazzi.test.record=true` |
| UI-12 | `app/src/test/java/com/example/notesapp/roborazzi/SheetActionsReviewCaptureTest.kt#foldersActionErrorDialog` | `app/src/test/java/com/example/notesapp/SheetActionsStructureTest.kt#errorDialog` | `cd android && ./gradlew testDebugUnitTest --tests 'com.example.notesapp.SheetActionsStructureTest' --tests 'com.example.notesapp.roborazzi.SheetActionsReviewCaptureTest' -Proborazzi.test.record=true` |
| UI-13 | `app/src/test/java/com/example/notesapp/roborazzi/SheetActionsReviewCaptureTest.kt#homeNoteOptionsEnabled` | `app/src/test/java/com/example/notesapp/SheetActionsStructureTest.kt#homeNoteOptions` | `cd android && ./gradlew testDebugUnitTest --tests 'com.example.notesapp.SheetActionsStructureTest' --tests 'com.example.notesapp.roborazzi.SheetActionsReviewCaptureTest' -Proborazzi.test.record=true` |
| UI-14 | `app/src/test/java/com/example/notesapp/roborazzi/SheetActionsReviewCaptureTest.kt#homeRenameSheet` | `app/src/test/java/com/example/notesapp/SheetActionsStructureTest.kt#homeRename` | `cd android && ./gradlew testDebugUnitTest --tests 'com.example.notesapp.SheetActionsStructureTest' --tests 'com.example.notesapp.roborazzi.SheetActionsReviewCaptureTest' -Proborazzi.test.record=true` |
| UI-15 | `app/src/test/java/com/example/notesapp/roborazzi/SheetActionsReviewCaptureTest.kt#homeNoteOptionsPending` | `app/src/test/java/com/example/notesapp/SheetActionsStructureTest.kt#homeNoteOptionsPending` | `cd android && ./gradlew testDebugUnitTest --tests 'com.example.notesapp.SheetActionsStructureTest' --tests 'com.example.notesapp.roborazzi.SheetActionsReviewCaptureTest' -Proborazzi.test.record=true` |

### UI State Verification — ios

| Stage ID | Review capture (test#method) | Structural check (test#method) | Command |
|---|---|---|---|
| UI-1 | `NotesTakingAppiOS/ReviewPreviews/SheetActionsReviewPreviews.swift#folders-folder-actions-enabled` | `NotesTakingAppiOSUITests/SheetActionsJourneyStructureTests.swift#testStructureOfFolderActions` | `cd ios && xcodebuild test -project NotesTakingAppiOS.xcodeproj -scheme NotesTakingAppiOS -destination 'platform=iOS Simulator,name=iPhone 16e' -derivedDataPath Build -only-testing:NotesTakingAppiOSUITests/SheetActionsJourneyStructureTests && swiftshot run --project NotesTakingAppiOS.xcodeproj --scheme NotesTakingAppiOS --devices "iPhone 16e" --previews "folders-folder-actions-enabled" --output Build/swiftshot-sheet-actions && cp "Build/swiftshot-sheet-actions/en-US/iPhone 16e-folders-folder-actions-enabled.png" "../.scratch/2026-12-09-sheet-actions/evidence/ios/ui/folders-folder-actions-enabled.png"` |
| UI-2 | `NotesTakingAppiOS/ReviewPreviews/SheetActionsReviewPreviews.swift#folders-note-actions-enabled` | `NotesTakingAppiOSUITests/SheetActionsJourneyStructureTests.swift#testStructureOfNoteActions` | `cd ios && xcodebuild test -project NotesTakingAppiOS.xcodeproj -scheme NotesTakingAppiOS -destination 'platform=iOS Simulator,name=iPhone 16e' -derivedDataPath Build -only-testing:NotesTakingAppiOSUITests/SheetActionsJourneyStructureTests && swiftshot run --project NotesTakingAppiOS.xcodeproj --scheme NotesTakingAppiOS --devices "iPhone 16e" --previews "folders-note-actions-enabled" --output Build/swiftshot-sheet-actions && cp "Build/swiftshot-sheet-actions/en-US/iPhone 16e-folders-note-actions-enabled.png" "../.scratch/2026-12-09-sheet-actions/evidence/ios/ui/folders-note-actions-enabled.png"` |
| UI-3 | `NotesTakingAppiOS/ReviewPreviews/SheetActionsReviewPreviews.swift#folders-actions-pending` | `NotesTakingAppiOSUITests/SheetActionsJourneyStructureTests.swift#testStructureOfPendingFolderActions` | `cd ios && xcodebuild test -project NotesTakingAppiOS.xcodeproj -scheme NotesTakingAppiOS -destination 'platform=iOS Simulator,name=iPhone 16e' -derivedDataPath Build -only-testing:NotesTakingAppiOSUITests/SheetActionsJourneyStructureTests && swiftshot run --project NotesTakingAppiOS.xcodeproj --scheme NotesTakingAppiOS --devices "iPhone 16e" --previews "folders-actions-pending" --output Build/swiftshot-sheet-actions && cp "Build/swiftshot-sheet-actions/en-US/iPhone 16e-folders-actions-pending.png" "../.scratch/2026-12-09-sheet-actions/evidence/ios/ui/folders-actions-pending.png"` |
| UI-4 | `NotesTakingAppiOS/ReviewPreviews/SheetActionsReviewPreviews.swift#folders-rename-sheet` | `NotesTakingAppiOSUITests/SheetActionsJourneyStructureTests.swift#testStructureOfRenameSheet` | `cd ios && xcodebuild test -project NotesTakingAppiOS.xcodeproj -scheme NotesTakingAppiOS -destination 'platform=iOS Simulator,name=iPhone 16e' -derivedDataPath Build -only-testing:NotesTakingAppiOSUITests/SheetActionsJourneyStructureTests && swiftshot run --project NotesTakingAppiOS.xcodeproj --scheme NotesTakingAppiOS --devices "iPhone 16e" --previews "folders-rename-sheet" --output Build/swiftshot-sheet-actions && cp "Build/swiftshot-sheet-actions/en-US/iPhone 16e-folders-rename-sheet.png" "../.scratch/2026-12-09-sheet-actions/evidence/ios/ui/folders-rename-sheet.png"` |
| UI-5 | `NotesTakingAppiOS/ReviewPreviews/SheetActionsReviewPreviews.swift#folders-rename-failed` | `NotesTakingAppiOSUITests/SheetActionsJourneyStructureTests.swift#testStructureOfFailedRename` | `cd ios && xcodebuild test -project NotesTakingAppiOS.xcodeproj -scheme NotesTakingAppiOS -destination 'platform=iOS Simulator,name=iPhone 16e' -derivedDataPath Build -only-testing:NotesTakingAppiOSUITests/SheetActionsJourneyStructureTests && swiftshot run --project NotesTakingAppiOS.xcodeproj --scheme NotesTakingAppiOS --devices "iPhone 16e" --previews "folders-rename-failed" --output Build/swiftshot-sheet-actions && cp "Build/swiftshot-sheet-actions/en-US/iPhone 16e-folders-rename-failed.png" "../.scratch/2026-12-09-sheet-actions/evidence/ios/ui/folders-rename-failed.png"` |
| UI-6 | `NotesTakingAppiOS/ReviewPreviews/SheetActionsReviewPreviews.swift#folders-description-sheet` | `NotesTakingAppiOSUITests/SheetActionsJourneyStructureTests.swift#testStructureOfDescriptionSheet` | `cd ios && xcodebuild test -project NotesTakingAppiOS.xcodeproj -scheme NotesTakingAppiOS -destination 'platform=iOS Simulator,name=iPhone 16e' -derivedDataPath Build -only-testing:NotesTakingAppiOSUITests/SheetActionsJourneyStructureTests && swiftshot run --project NotesTakingAppiOS.xcodeproj --scheme NotesTakingAppiOS --devices "iPhone 16e" --previews "folders-description-sheet" --output Build/swiftshot-sheet-actions && cp "Build/swiftshot-sheet-actions/en-US/iPhone 16e-folders-description-sheet.png" "../.scratch/2026-12-09-sheet-actions/evidence/ios/ui/folders-description-sheet.png"` |
| UI-7 | `NotesTakingAppiOS/ReviewPreviews/SheetActionsReviewPreviews.swift#folders-description-failed` | `NotesTakingAppiOSUITests/SheetActionsJourneyStructureTests.swift#testStructureOfFailedDescription` | `cd ios && xcodebuild test -project NotesTakingAppiOS.xcodeproj -scheme NotesTakingAppiOS -destination 'platform=iOS Simulator,name=iPhone 16e' -derivedDataPath Build -only-testing:NotesTakingAppiOSUITests/SheetActionsJourneyStructureTests && swiftshot run --project NotesTakingAppiOS.xcodeproj --scheme NotesTakingAppiOS --devices "iPhone 16e" --previews "folders-description-failed" --output Build/swiftshot-sheet-actions && cp "Build/swiftshot-sheet-actions/en-US/iPhone 16e-folders-description-failed.png" "../.scratch/2026-12-09-sheet-actions/evidence/ios/ui/folders-description-failed.png"` |
| UI-8 | `NotesTakingAppiOS/ReviewPreviews/SheetActionsReviewPreviews.swift#folders-move-picker` | `NotesTakingAppiOSUITests/SheetActionsJourneyStructureTests.swift#testStructureOfMovePicker` | `cd ios && xcodebuild test -project NotesTakingAppiOS.xcodeproj -scheme NotesTakingAppiOS -destination 'platform=iOS Simulator,name=iPhone 16e' -derivedDataPath Build -only-testing:NotesTakingAppiOSUITests/SheetActionsJourneyStructureTests && swiftshot run --project NotesTakingAppiOS.xcodeproj --scheme NotesTakingAppiOS --devices "iPhone 16e" --previews "folders-move-picker" --output Build/swiftshot-sheet-actions && cp "Build/swiftshot-sheet-actions/en-US/iPhone 16e-folders-move-picker.png" "../.scratch/2026-12-09-sheet-actions/evidence/ios/ui/folders-move-picker.png"` |
| UI-9 | `NotesTakingAppiOS/ReviewPreviews/SheetActionsReviewPreviews.swift#folders-move-picker-loading` | `NotesTakingAppiOSUITests/SheetActionsJourneyStructureTests.swift#testStructureOfLoadingMovePicker` | `cd ios && xcodebuild test -project NotesTakingAppiOS.xcodeproj -scheme NotesTakingAppiOS -destination 'platform=iOS Simulator,name=iPhone 16e' -derivedDataPath Build -only-testing:NotesTakingAppiOSUITests/SheetActionsJourneyStructureTests && swiftshot run --project NotesTakingAppiOS.xcodeproj --scheme NotesTakingAppiOS --devices "iPhone 16e" --previews "folders-move-picker-loading" --output Build/swiftshot-sheet-actions && cp "Build/swiftshot-sheet-actions/en-US/iPhone 16e-folders-move-picker-loading.png" "../.scratch/2026-12-09-sheet-actions/evidence/ios/ui/folders-move-picker-loading.png"` |
| UI-10 | `NotesTakingAppiOS/ReviewPreviews/SheetActionsReviewPreviews.swift#folders-move-picker-failed` | `NotesTakingAppiOSUITests/SheetActionsJourneyStructureTests.swift#testStructureOfFailedMove` | `cd ios && xcodebuild test -project NotesTakingAppiOS.xcodeproj -scheme NotesTakingAppiOS -destination 'platform=iOS Simulator,name=iPhone 16e' -derivedDataPath Build -only-testing:NotesTakingAppiOSUITests/SheetActionsJourneyStructureTests && swiftshot run --project NotesTakingAppiOS.xcodeproj --scheme NotesTakingAppiOS --devices "iPhone 16e" --previews "folders-move-picker-failed" --output Build/swiftshot-sheet-actions && cp "Build/swiftshot-sheet-actions/en-US/iPhone 16e-folders-move-picker-failed.png" "../.scratch/2026-12-09-sheet-actions/evidence/ios/ui/folders-move-picker-failed.png"` |
| UI-11 | `NotesTakingAppiOS/ReviewPreviews/SheetActionsReviewPreviews.swift#folders-move-picker-empty` | `NotesTakingAppiOSUITests/SheetActionsJourneyStructureTests.swift#testStructureOfEmptyMovePicker` | `cd ios && xcodebuild test -project NotesTakingAppiOS.xcodeproj -scheme NotesTakingAppiOS -destination 'platform=iOS Simulator,name=iPhone 16e' -derivedDataPath Build -only-testing:NotesTakingAppiOSUITests/SheetActionsJourneyStructureTests && swiftshot run --project NotesTakingAppiOS.xcodeproj --scheme NotesTakingAppiOS --devices "iPhone 16e" --previews "folders-move-picker-empty" --output Build/swiftshot-sheet-actions && cp "Build/swiftshot-sheet-actions/en-US/iPhone 16e-folders-move-picker-empty.png" "../.scratch/2026-12-09-sheet-actions/evidence/ios/ui/folders-move-picker-empty.png"` |
| UI-12 | `NotesTakingAppiOS/ReviewPreviews/SheetActionsReviewPreviews.swift#folders-action-error-dialog` | `NotesTakingAppiOSUITests/SheetActionsJourneyStructureTests.swift#testStructureOfActionErrorDialog` | `cd ios && xcodebuild test -project NotesTakingAppiOS.xcodeproj -scheme NotesTakingAppiOS -destination 'platform=iOS Simulator,name=iPhone 16e' -derivedDataPath Build -only-testing:NotesTakingAppiOSUITests/SheetActionsJourneyStructureTests && swiftshot run --project NotesTakingAppiOS.xcodeproj --scheme NotesTakingAppiOS --devices "iPhone 16e" --previews "folders-action-error-dialog" --output Build/swiftshot-sheet-actions && cp "Build/swiftshot-sheet-actions/en-US/iPhone 16e-folders-action-error-dialog.png" "../.scratch/2026-12-09-sheet-actions/evidence/ios/ui/folders-action-error-dialog.png"` |
| UI-13 | `NotesTakingAppiOS/ReviewPreviews/SheetActionsReviewPreviews.swift#home-note-options-enabled` | `NotesTakingAppiOSUITests/SheetActionsJourneyStructureTests.swift#testStructureOfHomeNoteOptions` | `cd ios && xcodebuild test -project NotesTakingAppiOS.xcodeproj -scheme NotesTakingAppiOS -destination 'platform=iOS Simulator,name=iPhone 16e' -derivedDataPath Build -only-testing:NotesTakingAppiOSUITests/SheetActionsJourneyStructureTests && swiftshot run --project NotesTakingAppiOS.xcodeproj --scheme NotesTakingAppiOS --devices "iPhone 16e" --previews "home-note-options-enabled" --output Build/swiftshot-sheet-actions && cp "Build/swiftshot-sheet-actions/en-US/iPhone 16e-home-note-options-enabled.png" "../.scratch/2026-12-09-sheet-actions/evidence/ios/ui/home-note-options-enabled.png"` |
| UI-14 | `NotesTakingAppiOS/ReviewPreviews/SheetActionsReviewPreviews.swift#home-rename-sheet` | `NotesTakingAppiOSUITests/SheetActionsJourneyStructureTests.swift#testStructureOfHomeRenameSheet` | `cd ios && xcodebuild test -project NotesTakingAppiOS.xcodeproj -scheme NotesTakingAppiOS -destination 'platform=iOS Simulator,name=iPhone 16e' -derivedDataPath Build -only-testing:NotesTakingAppiOSUITests/SheetActionsJourneyStructureTests && swiftshot run --project NotesTakingAppiOS.xcodeproj --scheme NotesTakingAppiOS --devices "iPhone 16e" --previews "home-rename-sheet" --output Build/swiftshot-sheet-actions && cp "Build/swiftshot-sheet-actions/en-US/iPhone 16e-home-rename-sheet.png" "../.scratch/2026-12-09-sheet-actions/evidence/ios/ui/home-rename-sheet.png"` |
| UI-15 | `NotesTakingAppiOS/ReviewPreviews/SheetActionsReviewPreviews.swift#home-note-options-pending` | `NotesTakingAppiOSUITests/SheetActionsJourneyStructureTests.swift#testStructureOfPendingHomeNoteOptions` | `cd ios && xcodebuild test -project NotesTakingAppiOS.xcodeproj -scheme NotesTakingAppiOS -destination 'platform=iOS Simulator,name=iPhone 16e' -derivedDataPath Build -only-testing:NotesTakingAppiOSUITests/SheetActionsJourneyStructureTests && swiftshot run --project NotesTakingAppiOS.xcodeproj --scheme NotesTakingAppiOS --devices "iPhone 16e" --previews "home-note-options-pending" --output Build/swiftshot-sheet-actions && cp "Build/swiftshot-sheet-actions/en-US/iPhone 16e-home-note-options-pending.png" "../.scratch/2026-12-09-sheet-actions/evidence/ios/ui/home-note-options-pending.png"` |

## IME Production Boundary — android

| Screen | Input tag | Production activity | Open test | Dismiss test | Command | Result XML |
|---|---|---|---|---|---|---|
| Folders | sheet_rename_field | MainActivity | app/src/androidTest/java/com/example/notesapp/SheetActionsJourneyTest.kt#imeOpenRenameKeepsButtonsAboveKeyboard | app/src/androidTest/java/com/example/notesapp/SheetActionsJourneyTest.kt#imeDismissRenameKeepsSheetOpenAndRestoresGeometry | ANDROID_SERIAL=emulator-5554 bash harness/scripts/run-android-instrumented-tests.sh --class com.example.notesapp.SheetActionsJourneyTest#imeOpenRenameKeepsButtonsAboveKeyboard --class com.example.notesapp.SheetActionsJourneyTest#imeDismissRenameKeepsSheetOpenAndRestoresGeometry | evidence/android-instrumented.xml |
| Folders | sheet_description_field | MainActivity | app/src/androidTest/java/com/example/notesapp/SheetActionsJourneyTest.kt#imeOpenDescriptionKeepsButtonsAboveKeyboard | app/src/androidTest/java/com/example/notesapp/SheetActionsJourneyTest.kt#imeDismissDescriptionKeepsSheetOpenAndRestoresGeometry | ANDROID_SERIAL=emulator-5554 bash harness/scripts/run-android-instrumented-tests.sh --class com.example.notesapp.SheetActionsJourneyTest#imeOpenDescriptionKeepsButtonsAboveKeyboard --class com.example.notesapp.SheetActionsJourneyTest#imeDismissDescriptionKeepsSheetOpenAndRestoresGeometry | evidence/android-instrumented.xml |

## IME Production Boundary — ios

| Screen | Input tag | Production activity | Open test | Dismiss test | Command | Result XML |
|---|---|---|---|---|---|---|
| Folders | sheet_rename_field | NotesTakingAppiOSApp | NotesTakingAppiOSUITests/SheetActionsJourneyTests.swift#testImeOpenRenameKeepsButtonsAboveKeyboard | NotesTakingAppiOSUITests/SheetActionsJourneyTests.swift#testImeDismissRenameKeepsSheetOpen | cd ios && xcodebuild test -project NotesTakingAppiOS.xcodeproj -scheme NotesTakingAppiOS -destination 'platform=iOS Simulator,name=iPhone 16e' -derivedDataPath Build -only-testing:NotesTakingAppiOSUITests/SheetActionsJourneyTests/testImeOpenRenameKeepsButtonsAboveKeyboard -only-testing:NotesTakingAppiOSUITests/SheetActionsJourneyTests/testImeDismissRenameKeepsSheetOpen | evidence/ios-ime-final.xcresult |
| Folders | sheet_description_field | NotesTakingAppiOSApp | NotesTakingAppiOSUITests/SheetActionsJourneyTests.swift#testImeOpenDescriptionKeepsButtonsAboveKeyboard | NotesTakingAppiOSUITests/SheetActionsJourneyTests.swift#testImeDismissDescriptionKeepsSheetOpen | cd ios && xcodebuild test -project NotesTakingAppiOS.xcodeproj -scheme NotesTakingAppiOS -destination 'platform=iOS Simulator,name=iPhone 16e' -derivedDataPath Build -only-testing:NotesTakingAppiOSUITests/SheetActionsJourneyTests/testImeOpenDescriptionKeepsButtonsAboveKeyboard -only-testing:NotesTakingAppiOSUITests/SheetActionsJourneyTests/testImeDismissDescriptionKeepsSheetOpen | evidence/ios-ime-final.xcresult |

## Open Questions

None.

## Result

- UI conformance: UI-1 to UI-15 approved on Android and iOS — user, 2026-12-10, after the disabled-button and Move
  footer fixes. "Current" on the Move to screen stays dimmed.
- Long Move to tree with the failure message: `MoveScreenLongTreeTest` (Robolectric) and
  `testLongMoveTreeScrollsAboveTheFailureMessage` (iPhone 16e) pass.
- Android (emulator-5554): all 77 instrumented tests pass, including `SheetActionsJourneyTest` (journeys and IME).
  ktlint, detekt, lintDebug, unit tests, full-source rules and coverage (87.52% lines) pass.
- iOS (iPhone 16e): the 8 `SheetActionsJourneyTests` (journeys and IME) and the long-tree test pass; SwiftLint and
  full-source rules pass.
- Full iOS suite (iPhone 16e): 98 unit tests and 123 UI tests, 0 failures. Non-UI line coverage 92.96%, passes
  (third-party `Auth0` target excluded).
- Found during self-review (2026-12-10): on Android, Back or a downward swipe hid a sheet whose request was still
  running while the app kept it open, so a failed rename left nothing else openable. RED:
  `ItemActionsSheetTest` failed 2 of 4 ("back moved the sheet"); the guard the old Home sheet had is restored.
  GREEN: 4 of 4. iOS is unaffected (its overlay asks the model before closing).
- Found during self-review: tests added for the destination expanding after a move (both apps), the iOS picker
  loading and empty states, and the Android Home sheet on a device; six unused Android `home_note_*` strings removed.
- Found while writing the iOS structural checks (2026-12-10): a failed description save showed no error and no
  Retry, because the multi-line field handed its unchanged text back and cleared the failure. RED:
  `SheetActionsTests.unchangedTextKeepsTheSaveError`; GREEN after `changeValue` ignores unchanged text.
- Structural checks for UI-1 to UI-15 now exist and pass: `SheetActionsStructureTest` (15) and
  `SheetActionsJourneyTests+Structure` (iPhone 16e; the 18 sheet UI tests pass).
- Keyboard boundary (2026-12-10): on iOS nothing closed the keyboard on the Description field. With the user's
  approval, a tap on the sheet's heading or empty area now does. Open and dismiss tests exist per field and pass on both.
- Final runs: Android 84/84 instrumented tests, ktlint, detekt, lintDebug, unit tests, full-source rules and coverage
  87.76% pass. iOS full suite 135 UI tests, 0 failures, non-UI line coverage 93.02%; SwiftLint and full-source rules
  pass. The layout tests were then split one per screen into their own class (15/15 pass; journeys unchanged).
- UI conformance record: UI-1 to UI-15 approved on both platforms — user, 2026-12-10, from `evidence/review-sheets/`
  (`ui_verification.json`); the re-rendered Android error dialog approved again the same day.
- Journey registry: `J-ITEM-MOVE-ANDROID`, `J-ITEM-MOVE-IOS` added; `check-journey-registry.sh --validate` passes.
- Installed: Android `emulator-5554`; iOS iPhone 16e simulator.
- Review: self-review — android-test-review, android-code-review, ios-test-review, ios-code-review over the final
  diff. No open blocking finding. Non-blocking: (1) reopening an item before the reload finishes sends the old
  version, so the server answers with a conflict and the error is shown; (2) the Folders Add sheet from
  `folders-tree-sheets` uses the same unguarded Material sheet on Android (not tested, outside this change).
- UI-14: user decided to keep "Rename" above the note title on both apps (2026-12-10).
- Parity: both apps meet the same acceptance criteria.
- Self-check: pass — final diff re-read against the Rule Applicability rows.
