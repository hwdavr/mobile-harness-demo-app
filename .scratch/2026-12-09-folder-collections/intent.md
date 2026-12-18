# folder-collections — Folders tab Collections

**Mode**: standard
**Status**: Archived — 2026-12-09
**Platforms**: android, ios
**Input**: "Use harness-router skill to implement the folder tab top part"
**Design source**: approved `UI_contract.md` states UI-1 to UI-7 (`UX/NotesApp.fig`)

## Intent

The top of the Folders tab shows sample Collections tiles, so counts do not describe the user's account and
nothing opens. Signed-in users get real All Notes, Favorites and Archive counts and a read-only list for each,
on Android and iOS.

## Mode Reason

Standard: a new screen and route, and a new use of `GET /v1/items` (`includeDeleted=true`). Not Fast for those
reasons. Not Rigorous: no `SEC` trigger beyond the existing authorized read, no data change, no contract change.

## Scope

- In: note icons in the Folders tab tree and Shared section use `primary` instead of green (appearance only; iOS already does); real tile counts; loading and failure with Retry; a read-only list screen per collection with back and empty message.
- Non-goals: search, profile button, My Notes tree, Shared section (all stay sample content); opening a note or
  folder; favoriting, restoring or archiving from a list; pull to refresh (folders-tab AC-012); changing Home.

## Impact

- **Anchors**: Folders tab, Collections tiles, `GET /v1/items`, `isFavorite`, `deletedAt`, `isShared`, strings `sample_all`/`sample_favorites`/`sample_archive`/`sample_12`/`sample_3`/`sample_0`, `folders_*_label`, test ID `sample_folders_item`.
- **Code**: android: `ui/tabs/screen/FoldersScreen.kt`, `ui/tabs/screen/MainTabsScreen.kt` (hosts the tab; `AppScreen` has no tab-level route), `data/notes/remote/NotesService.kt` (needs `includeDeleted` and `isFavorite`), `data/notes/repository/DefaultNoteTitleRepository.kt` (same service and renewal-replay pattern; Home must keep excluding deleted items); other users: `HomeScreen.kt` uses `R.string.sample_all`. ios: `Views/Tabs/FoldersScreen.swift`, `Views/Tabs/MainTabsScreen.swift`, `Data/Notes/NotesService.swift` (`makeRequest` drops query items; 4 MiB response cap now also covers archived items), `Data/Notes/DefaultNoteTitleRepository.swift`; other users: `HomeScreen.swift` uses `folders_all_notes_label`.
- **Related requirements (must not regress)**: sample-tabs.md#AC-002, sample-tabs.md#AC-005, home-tab.md#AC-024, home-tab.md#AC-030, folders-and-collections.md#AC-006, note-management.md#AC-002.
- **Contracts**: openapi `listItems` already defines `includeDeleted` (no change); journey registry needs a Folders → collection → back journey per platform; analytics none; component registries empty; new localized strings with plurals.
- **Existing tests**: `AppTabsJourneyTest`, `AccountJourneyTest`, `AppTabsStructureTest`, `OnboardingStructureTest` and iOS `AppTabsJourneyTests`, `AppTabsStructureTests`, `AuthenticatedHomeJourneyTests` assert `sample_folders_item` (the tree row stays); structure tests also measure Folders positions. Gaps: nothing covers collections.
- **Platform differences**: Android loads Home in `HomeViewModel` from Hilt; iOS creates a per-session model passed into `MainTabsScreen`.
- **Knowledge**: none found (`docs/knowledge/` does not exist).

## Acceptance Criteria

- `specs/folders-tab.md` — ADDED FR-006 (AC-013, AC-014, AC-015, AC-016, AC-017); ADDED FR-007 (AC-018, AC-019, AC-020, AC-021)
- `specs/sample-tabs.md` — MODIFIED FR-002 (AC-004, AC-005, AC-007, AC-008)

## Rule Applicability

| Rule ID | Decision | Trigger / reason and planned evidence |
|---|---|---|
| ARCH | Required | data, domain, ViewModel and UI layers on both apps |
| IMPL | Required | real load, retry, navigation and empty branches |
| TEST | Required | unit, integration and device UI tests below |
| SUI | Required | new screen and new tab states; conformance review UI-1 to UI-7 |
| L10N | Required | new strings and count plurals |
| NAV | Required | new collection list route with back |
| API | Required | `GET /v1/items?includeDeleted=true`; `isFavorite` mapping |
| OBS | Required | load failures logged by category only, as the Home load does |
| ANL | Not applicable — no analytics events are defined or added | |
| SEC | Not applicable — reuses the existing authorized TLS read, renewal and session discard; no new storage, endpoint host or SDK | |

## Decisions

- Data source: one `GET /v1/items?includeDeleted=true` feeds all three counts and lists, so they always agree. Home keeps its own request without deleted items.
- Freshness: reload on every opening of the Folders tab (not cached per session), so a note archived on Home is counted.
- Navigation: the list is a screen inside the Folders tab; the tab bar stays; leaving the Folders tab and returning shows the tiles.
- List items: a note shows title plus up to two lines of body text, converted with the existing `HomePreviewContentMapper` on each app; a folder shows its name only; note cards and folder rows are visually distinct (user, 2026-12-09).
- Note icon color: `primary` in the collection lists and the Folders tab (user, 2026-12-09). Android changes `FoldersScreen.kt`; `AppColors.IconNote` stays for its Home use.
- Order: most recently updated first; archived items are listed flat, including descendants of an archived folder.

## Verification

| AC / Rule | Android | iOS | Level |
|---|---|---|---|
| AC-013 | `FoldersViewModelTest.countsPerCollection` | `FoldersViewModelTests.testCountsPerCollection` | unit |
| AC-014 | `FoldersViewModelTest.loadingState` | `FoldersViewModelTests.testLoadingState` | unit |
| AC-015 | `FoldersViewModelTest.failureAndRetry` | `FoldersViewModelTests.testFailureAndRetry` | unit |
| AC-016 | `FoldersViewModelTest.reloadsOnOpen` | `FoldersViewModelTests.testReloadsOnOpen` | unit |
| AC-017 | `FoldersViewModelTest.sessionChangeDiscards` | `FoldersViewModelTests.testSessionChangeDiscards` | unit |
| AC-018 | `FolderCollectionsJourneyTest.openEachCollection` | `FolderCollectionsJourneyTests.testOpenEachCollection` | device |
| AC-019 | `FolderCollectionsJourneyTest.emptyCollection` | `FolderCollectionsJourneyTests.testEmptyCollection` | device |
| AC-020 | `FolderCollectionsJourneyTest.backReturnsToTiles` | `FolderCollectionsJourneyTests.testBackReturnsToTiles` | device |
| AC-021 | `FolderCollectionsJourneyTest.rowsAreReadOnly` | `FolderCollectionsJourneyTests.testRowsAreReadOnly` | device |
| AC-004, AC-005 | `AppTabsJourneyTest` | `AppTabsJourneyTests` | regression |
| AC-007, AC-008 | not affected — Settings and Home unchanged | not affected — Settings and Home unchanged | regression |
| sample-tabs AC-002 | `AppTabsJourneyTest.switchTabsAndReturn` | `AppTabsJourneyTests.testSwitchTabsAndReturn` | regression |
| home-tab AC-024, AC-030 | `HomeViewModelTest` | `HomeViewModelTests` | regression |

- Runtime evidence: ui-verification UI-1 to UI-7; new journey; device tests against the loopback fixture.
- Triggered gates: coverage, L10N checker, API contract checks, journey registry.
- Independent review: no — no trigger.

## Open Questions

None.

## Result

Status: complete. The user approved UI-1 to UI-7 on both platforms on 2026-12-09.

- Android: assembleDebug, testDebugUnitTest (205, 0 failures), ktlintCheck, detekt, lintDebug, full-source rules exit 0; coverage 86.47% (780/902) PASS; device suite 71/71 on emulator-5554 (`android/.qa-artifacts/android-instrumented/20261209T012310Z-20922/TEST-all.xml`); installed on emulator-5554.
- iOS (iPhone 16e): full test run 83 unit and 99 UI tests, 0 failures; coverage 90.51% (1144/1264) PASS with `--exclude-target-if-present Auth0`; swiftlint and full-source rules exit 0. After that run the back button target was restored to 44 pt: `FolderCollectionsJourneyTests` (9, 0 failures), rules and lint re-run and the app reinstalled on FCD67129-0FD4-411B-A8D5-81D9C8889A31; the rest of the suite was not re-run after that one-view change. Then, to give every iOS review state its own structural test, `testAllNotesRowsMatchTheDesign` and `testArchiveRowsMatchTheDesign` were added and the preview file was restructured to call `MainTabsScreen` directly; the 11 `FolderCollectionsJourneyTests` pass (0 failures), swiftlint and source rules pass, and the seven swiftshot renders are byte-identical to the approved captures.
- UI conformance: `ui_verification.json` approved for 7 states per platform; `check-ui-verification-artifact.sh` and `check-visual-evidence-contract.sh --evaluate` pass for android and ios. Pre-existing, unchanged sample content (folder tree and Shared rows spacing) is an accepted difference.
- Install: Android on emulator-5554; iOS on simulator FCD67129-0FD4-411B-A8D5-81D9C8889A31 (built before the test-only and preview-only edits).
- Product docs: `archive-change.py` merged FR-006/FR-007 into `folders-tab.md` and the FR-002 change into `sample-tabs.md`.
- Review: self-review — 0 blocking, 4 non-blocking. Scope: the gates above, a scan of both diffs for TODO, FIXME and suppressions (none), and the structural and journey tests; no independent review is required (no SEC trigger, no migration, no public API change). Non-blocking: (1) fail-first not shown; (2) archived items are verified against fixtures only; (3) the iOS 4 MiB response cap can turn a very large account into the failed state; (4) a note without a preview is a shorter card than the design's 84 pt, which has no frame.
- Journey registry: J-FOLDER-COLLECTIONS-ANDROID and -IOS validate on both platforms.
- API contract checks: missing (not run) — the repository has no such script. `includeDeleted` is already in `sharedContracts/openapi.yaml`.
- Fail-first: not demonstrated. The new behavior tests were written after the implementation.
- Not verified: the live Notes API (fixtures only), including that it returns archived items for `includeDeleted=true`.
- Limitation: the iOS client's 4 MiB response cap also applies to the larger `includeDeleted=true` response; over it, the tiles show the failed state.
- Found during implementation: the tiles on both apps did not match the approved frame (height, icon chips, content width); fixed within the tiles scope. This moves the Folders content column to 15 from the left, 350 wide, and updates three iOS UI tests that counted requests or had no Folders response.
- UI review captures and findings: `evidence/<platform>/ui/`. Comparison images were composed by a local Swift script; the Android comparison tool needs Pillow, which is not installed.

**UI review decision**: approved by the user, 2026-12-09, for all seven states on both platforms (decision per state in `ui_verification.json`). Accepted differences: font rasterization, simulated Android status-bar chrome, SF Symbols on iOS, and the pre-existing sample folder tree and Shared rows, which are spaced wider than the design.

### UI State Verification — android

| Stage ID | Review capture (test#method) | Structural check (test#method) | Command |
|---|---|---|---|
| UI-1 | `app/src/test/java/com/example/notesapp/roborazzi/FolderCollectionsReviewCaptureTest.kt#ready` | `app/src/test/java/com/example/notesapp/FolderCollectionsStructureTest.kt#readyTilesMatchTheDesign` | `cd android && ./gradlew testDebugUnitTest --tests 'com.example.notesapp.FolderCollectionsStructureTest' --tests 'com.example.notesapp.roborazzi.FolderCollectionsReviewCaptureTest' -Proborazzi.test.record=true` |
| UI-2 | `app/src/test/java/com/example/notesapp/roborazzi/FolderCollectionsReviewCaptureTest.kt#loading` | `app/src/test/java/com/example/notesapp/FolderCollectionsStructureTest.kt#loadingTilesAreDisabledWithProgress` | `cd android && ./gradlew testDebugUnitTest --tests 'com.example.notesapp.FolderCollectionsStructureTest' --tests 'com.example.notesapp.roborazzi.FolderCollectionsReviewCaptureTest' -Proborazzi.test.record=true` |
| UI-3 | `app/src/test/java/com/example/notesapp/roborazzi/FolderCollectionsReviewCaptureTest.kt#failed` | `app/src/test/java/com/example/notesapp/FolderCollectionsStructureTest.kt#failedShowsTheMessageAndRetryUnderTheTiles` | `cd android && ./gradlew testDebugUnitTest --tests 'com.example.notesapp.FolderCollectionsStructureTest' --tests 'com.example.notesapp.roborazzi.FolderCollectionsReviewCaptureTest' -Proborazzi.test.record=true` |
| UI-4 | `app/src/test/java/com/example/notesapp/roborazzi/FolderCollectionsReviewCaptureTest.kt#allNotes` | `app/src/test/java/com/example/notesapp/FolderCollectionsStructureTest.kt#allNotesCardsMatchTheDesign` | `cd android && ./gradlew testDebugUnitTest --tests 'com.example.notesapp.FolderCollectionsStructureTest' --tests 'com.example.notesapp.roborazzi.FolderCollectionsReviewCaptureTest' -Proborazzi.test.record=true` |
| UI-5 | `app/src/test/java/com/example/notesapp/roborazzi/FolderCollectionsReviewCaptureTest.kt#favorites` | `app/src/test/java/com/example/notesapp/FolderCollectionsStructureTest.kt#favoritesFolderRowPrecedesTheNoteCards` | `cd android && ./gradlew testDebugUnitTest --tests 'com.example.notesapp.FolderCollectionsStructureTest' --tests 'com.example.notesapp.roborazzi.FolderCollectionsReviewCaptureTest' -Proborazzi.test.record=true` |
| UI-6 | `app/src/test/java/com/example/notesapp/roborazzi/FolderCollectionsReviewCaptureTest.kt#archive` | `app/src/test/java/com/example/notesapp/FolderCollectionsStructureTest.kt#archiveShowsAFolderRowAndANoteCard` | `cd android && ./gradlew testDebugUnitTest --tests 'com.example.notesapp.FolderCollectionsStructureTest' --tests 'com.example.notesapp.roborazzi.FolderCollectionsReviewCaptureTest' -Proborazzi.test.record=true` |
| UI-7 | `app/src/test/java/com/example/notesapp/roborazzi/FolderCollectionsReviewCaptureTest.kt#favoritesEmpty` | `app/src/test/java/com/example/notesapp/FolderCollectionsStructureTest.kt#emptyFavoritesShowsTheCentredMessage` | `cd android && ./gradlew testDebugUnitTest --tests 'com.example.notesapp.FolderCollectionsStructureTest' --tests 'com.example.notesapp.roborazzi.FolderCollectionsReviewCaptureTest' -Proborazzi.test.record=true` |

### UI State Verification — ios

| Stage ID | Review capture (test#method) | Structural check (test#method) | Command |
|---|---|---|---|
| UI-1 | `NotesTakingAppiOS/ReviewPreviews/FolderCollectionsReviewPreviews.swift#folders-collections-ready` | `NotesTakingAppiOSUITests/FolderCollectionsJourneyTests.swift#testReadyTilesMatchTheDesign` | `cd ios && xcodebuild test -project NotesTakingAppiOS.xcodeproj -scheme NotesTakingAppiOS -destination 'platform=iOS Simulator,name=iPhone 16e' -derivedDataPath Build -only-testing:NotesTakingAppiOSUITests/FolderCollectionsJourneyTests && swiftshot run --project NotesTakingAppiOS.xcodeproj --scheme NotesTakingAppiOS --devices "iPhone 16e" --previews "folders-collections-ready" --output Build/swiftshot-folder-collections && cp "Build/swiftshot-folder-collections/en-US/iPhone 16e-folders-collections-ready.png" "../.scratch/2026-12-09-folder-collections/evidence/ios/ui/folders-collections-ready.png"` |
| UI-2 | `NotesTakingAppiOS/ReviewPreviews/FolderCollectionsReviewPreviews.swift#folders-collections-loading` | `NotesTakingAppiOSUITests/FolderCollectionsJourneyTests.swift#testLoadingTilesAreDisabledWithProgress` | `cd ios && xcodebuild test -project NotesTakingAppiOS.xcodeproj -scheme NotesTakingAppiOS -destination 'platform=iOS Simulator,name=iPhone 16e' -derivedDataPath Build -only-testing:NotesTakingAppiOSUITests/FolderCollectionsJourneyTests && swiftshot run --project NotesTakingAppiOS.xcodeproj --scheme NotesTakingAppiOS --devices "iPhone 16e" --previews "folders-collections-loading" --output Build/swiftshot-folder-collections && cp "Build/swiftshot-folder-collections/en-US/iPhone 16e-folders-collections-loading.png" "../.scratch/2026-12-09-folder-collections/evidence/ios/ui/folders-collections-loading.png"` |
| UI-3 | `NotesTakingAppiOS/ReviewPreviews/FolderCollectionsReviewPreviews.swift#folders-collections-failed` | `NotesTakingAppiOSUITests/FolderCollectionsJourneyTests.swift#testFailedShowsTheMessageAndRetryUnderTheTiles` | `cd ios && xcodebuild test -project NotesTakingAppiOS.xcodeproj -scheme NotesTakingAppiOS -destination 'platform=iOS Simulator,name=iPhone 16e' -derivedDataPath Build -only-testing:NotesTakingAppiOSUITests/FolderCollectionsJourneyTests && swiftshot run --project NotesTakingAppiOS.xcodeproj --scheme NotesTakingAppiOS --devices "iPhone 16e" --previews "folders-collections-failed" --output Build/swiftshot-folder-collections && cp "Build/swiftshot-folder-collections/en-US/iPhone 16e-folders-collections-failed.png" "../.scratch/2026-12-09-folder-collections/evidence/ios/ui/folders-collections-failed.png"` |
| UI-4 | `NotesTakingAppiOS/ReviewPreviews/FolderCollectionsReviewPreviews.swift#collection-all-notes` | `NotesTakingAppiOSUITests/FolderCollectionsJourneyTests.swift#testAllNotesRowsMatchTheDesign` | `cd ios && xcodebuild test -project NotesTakingAppiOS.xcodeproj -scheme NotesTakingAppiOS -destination 'platform=iOS Simulator,name=iPhone 16e' -derivedDataPath Build -only-testing:NotesTakingAppiOSUITests/FolderCollectionsJourneyTests && swiftshot run --project NotesTakingAppiOS.xcodeproj --scheme NotesTakingAppiOS --devices "iPhone 16e" --previews "collection-all-notes" --output Build/swiftshot-folder-collections && cp "Build/swiftshot-folder-collections/en-US/iPhone 16e-collection-all-notes.png" "../.scratch/2026-12-09-folder-collections/evidence/ios/ui/collection-all-notes.png"` |
| UI-5 | `NotesTakingAppiOS/ReviewPreviews/FolderCollectionsReviewPreviews.swift#collection-favorites` | `NotesTakingAppiOSUITests/FolderCollectionsJourneyTests.swift#testListRowsMatchTheDesign` | `cd ios && xcodebuild test -project NotesTakingAppiOS.xcodeproj -scheme NotesTakingAppiOS -destination 'platform=iOS Simulator,name=iPhone 16e' -derivedDataPath Build -only-testing:NotesTakingAppiOSUITests/FolderCollectionsJourneyTests && swiftshot run --project NotesTakingAppiOS.xcodeproj --scheme NotesTakingAppiOS --devices "iPhone 16e" --previews "collection-favorites" --output Build/swiftshot-folder-collections && cp "Build/swiftshot-folder-collections/en-US/iPhone 16e-collection-favorites.png" "../.scratch/2026-12-09-folder-collections/evidence/ios/ui/collection-favorites.png"` |
| UI-6 | `NotesTakingAppiOS/ReviewPreviews/FolderCollectionsReviewPreviews.swift#collection-archive` | `NotesTakingAppiOSUITests/FolderCollectionsJourneyTests.swift#testArchiveRowsMatchTheDesign` | `cd ios && xcodebuild test -project NotesTakingAppiOS.xcodeproj -scheme NotesTakingAppiOS -destination 'platform=iOS Simulator,name=iPhone 16e' -derivedDataPath Build -only-testing:NotesTakingAppiOSUITests/FolderCollectionsJourneyTests && swiftshot run --project NotesTakingAppiOS.xcodeproj --scheme NotesTakingAppiOS --devices "iPhone 16e" --previews "collection-archive" --output Build/swiftshot-folder-collections && cp "Build/swiftshot-folder-collections/en-US/iPhone 16e-collection-archive.png" "../.scratch/2026-12-09-folder-collections/evidence/ios/ui/collection-archive.png"` |
| UI-7 | `NotesTakingAppiOS/ReviewPreviews/FolderCollectionsReviewPreviews.swift#collection-favorites-empty` | `NotesTakingAppiOSUITests/FolderCollectionsJourneyTests.swift#testEmptyMessageIsCentred` | `cd ios && xcodebuild test -project NotesTakingAppiOS.xcodeproj -scheme NotesTakingAppiOS -destination 'platform=iOS Simulator,name=iPhone 16e' -derivedDataPath Build -only-testing:NotesTakingAppiOSUITests/FolderCollectionsJourneyTests && swiftshot run --project NotesTakingAppiOS.xcodeproj --scheme NotesTakingAppiOS --devices "iPhone 16e" --previews "collection-favorites-empty" --output Build/swiftshot-folder-collections && cp "Build/swiftshot-folder-collections/en-US/iPhone 16e-collection-favorites-empty.png" "../.scratch/2026-12-09-folder-collections/evidence/ios/ui/collection-favorites-empty.png"` |

Self-check: pass

### Historical requirement reference

Sample Tabs was retired on 2026-12-12. The original delta remains part of this record. See the [retired Sample Tabs snapshot](../../docs/changes/2026-11-30-sample-tabs/sample-tabs.md) and the [current Folders requirements](../../docs/product/requirements/folders-tab.md).
