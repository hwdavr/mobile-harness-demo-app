# Test Plan — Home All Notes Card and Folder Note Filter

**Feature ID**: `fix-home-folder-filter`
**Workspace**: `.scratch/2026-12-05-fix-home-folder-filter/`

## Rule Applicability Test Mapping

Canonical decisions: [`implementation-plan.md#rule-applicability`](implementation-plan.md#rule-applicability).

| Required Rule ID | Planned verification |
|---|---|
| ARCH | TC-06 proves membership mapping stays in the Data layer (repository integration on both platforms); architecture and source-rule checks in Code Quality Fix. |
| IMPL | TC-01 to TC-05 cover every branch of the fix on both platforms; no placeholder branches. |
| TEST | Reproduction tests and TC-01 to TC-06 run with suite-scoped commands; non-zero executed counts recorded in `summary.md`. |
| SUI | TC-01 and TC-04 structural checks of the All Notes card and selected state; UI State Verification below; conformance review against the approved frames plus the approved amendment. |
| L10N | Run `bash android/harness/scripts/check-localization-rules.sh` and `bash ios/harness/scripts/check-localization-rules.sh`; the All Notes label reuses `sample_all` and `folders_all_notes_label`. |

## Reproduction Test *(bug-fixing lane only; written in the bug-reproduction stage)*

- File (android): `app/src/androidTest/java/com/example/notesapp/HomeFolderFilterJourneyTest.kt`
- Class (android): `HomeFolderFilterJourneyTest`
- Test name (android): `allNotesCardLeadsTheRecentFolders` and `selectingAFolderFiltersTheNotesBelow`
- Layer (android): on-device Compose UI test with the production repositories, view models, and the `home-preview-items` loopback fixture
- Run result (android): FAILED ✓ — `allNotesCardLeadsTheRecentFolders` (line 49): `Failed: assertExists. Expected exactly '1' node but could not find any node that satisfies: (TestTag = 'home_all_notes_card')`. `selectingAFolderFiltersTheNotesBelow` (line 63): `Failed: assertDoesNotExist` — the note `Direct` is still displayed after selecting folder `Plans`. Log: `evidence/red-android-folder-filter.log`.
- File (ios): `NotesTakingAppiOSUITests/AuthenticatedHomeJourneyTests.swift`
- Class (ios): `AuthenticatedHomeJourneyTests`
- Test name (ios): `testHomeFolderFilterAllNotesCardLeadsRecentFolders` and `testHomeFolderFilterSelectingAFolderFiltersTheNotesBelow`
- Layer (ios): XCUITest on the production app with the `home-preview-items` loopback fixture
- Run result (ios): FAILED ✓ — 2 executed, 2 failures. `testHomeFolderFilterAllNotesCardLeadsRecentFolders`: `XCTAssertTrue failed - Home has no All Notes folder card`. `testHomeFolderFilterSelectingAFolderFiltersTheNotesBelow`: `XCTAssertFalse failed - selecting Plans still displays the Projects note Direct`. Run on iPhone 16 (iOS 26.5). Log: `evidence/red-ios-folder-filter.log`.

## Acceptance Test Cases — android

| Test ID | Covers AC | Test layer | Test file and method | Shared scenario(s) | Setup and action | Required assertions | Exact command |
|---|---|---|---|---|---|---|---|
| TC-01 | FR-002 / AC-004; FR-001 / AC-001 | On-device UI | `app/src/androidTest/java/com/example/notesapp/HomeFolderFilterJourneyTest.kt#allNotesCardLeadsTheRecentFolders` | `sharedContracts/test-scenarios/home-preview-items.json` | Sign in and open Home on the fixture. | `home_all_notes_card` exists and is left of the first `home_folder_card`. | `cd android && ANDROID_SERIAL=emulator-5554 bash harness/scripts/run-android-instrumented-tests.sh --class com.example.notesapp.HomeFolderFilterJourneyTest#allNotesCardLeadsTheRecentFolders` |
| TC-02 | FR-002 / AC-004 | On-device UI | `app/src/androidTest/java/com/example/notesapp/HomeFolderFilterJourneyTest.kt#selectingAFolderFiltersTheNotesBelow` | `sharedContracts/test-scenarios/home-preview-items.json` | Select folder `Plans`. | `Nested` displayed; `Direct` not displayed. | `cd android && ANDROID_SERIAL=emulator-5554 bash harness/scripts/run-android-instrumented-tests.sh --class com.example.notesapp.HomeFolderFilterJourneyTest#selectingAFolderFiltersTheNotesBelow` |
| TC-03 | FR-002 / AC-004; AC-024 | On-device UI | `app/src/androidTest/java/com/example/notesapp/HomeFolderFilterJourneyTest.kt#selectingAParentFolderIncludesSubfolderNotes` *(added in Implementation)* | `home-preview-items.json` | Select folder `Projects`. | `Direct` and `Nested` both displayed (`Nested` lives in subfolder `Plans`). | `cd android && ANDROID_SERIAL=emulator-5554 bash harness/scripts/run-android-instrumented-tests.sh --class com.example.notesapp.HomeFolderFilterJourneyTest#selectingAParentFolderIncludesSubfolderNotes` |
| TC-04 | FR-002 / AC-002 (note-management) | On-device UI | `app/src/androidTest/java/com/example/notesapp/HomeFolderFilterJourneyTest.kt#reselectingAllNotesRestoresEveryNote` *(added in Implementation)* | `home-preview-items.json` | Select `Plans`, then select `All Notes`. | `Direct` and `Nested` both displayed; All Notes is selected. | `cd android && ANDROID_SERIAL=emulator-5554 bash harness/scripts/run-android-instrumented-tests.sh --class com.example.notesapp.HomeFolderFilterJourneyTest#reselectingAllNotesRestoresEveryNote` |
| TC-05 | FR-002 / AC-004 | On-device UI | `app/src/androidTest/java/com/example/notesapp/HomeFolderFilterJourneyTest.kt#emptyFolderShowsNoNotes` *(added in Implementation)* | `home-preview-items.json` | Select folder `Empty`. | No note titles displayed; the empty-notes message is displayed. | `cd android && ANDROID_SERIAL=emulator-5554 bash harness/scripts/run-android-instrumented-tests.sh --class com.example.notesapp.HomeFolderFilterJourneyTest#emptyFolderShowsNoNotes` |
| TC-06 | ARCH; FR-002 / AC-002 | JVM integration | `app/src/test/java/com/example/notesapp/NotesSessionIntegrationTest.kt#homePreviewAssignsNotesToTheirFolderAncestors` *(added in Implementation)* | `sharedContracts/test-scenarios/home-preview-items.json` | Load the preview through the production repository; read each note's folder membership. | `Direct` belongs to `Projects`; `Nested` belongs to `Plans` and `Projects`; deleted and duplicate items excluded. | `cd android && ./gradlew :app:testDebugUnitTest --tests 'com.example.notesapp.NotesSessionIntegrationTest.homePreviewAssignsNotesToTheirFolderAncestors'` |

## Acceptance Test Cases — ios

| Test ID | Covers AC | Test layer | Test file and method | Shared scenario(s) | Setup and action | Required assertions | Exact command |
|---|---|---|---|---|---|---|---|
| TC-01 | FR-002 / AC-004; FR-001 / AC-001 | XCUITest | `NotesTakingAppiOSUITests/AuthenticatedHomeJourneyTests.swift#testHomeFolderFilterAllNotesCardLeadsRecentFolders` | `sharedContracts/test-scenarios/home-preview-items.json` | Sign in and open Home on the fixture. | `home_all_notes_card` exists and its frame is left of the first `home_folder_card`. | `cd ios && xcodebuild test -project NotesTakingAppiOS.xcodeproj -scheme NotesTakingAppiOS -destination 'platform=iOS Simulator,id=A0CE9DA0-9E30-4299-8002-48390788FA06' -derivedDataPath Build -only-testing:NotesTakingAppiOSUITests/AuthenticatedHomeJourneyTests/testHomeFolderFilterAllNotesCardLeadsRecentFolders` |
| TC-02 | FR-002 / AC-004 | XCUITest | `NotesTakingAppiOSUITests/AuthenticatedHomeJourneyTests.swift#testHomeFolderFilterSelectingAFolderFiltersTheNotesBelow` | `home-preview-items.json` | Tap folder `Plans`. | `Nested` displayed; `Direct` not displayed. | `cd ios && xcodebuild test … -only-testing:NotesTakingAppiOSUITests/AuthenticatedHomeJourneyTests/testHomeFolderFilterSelectingAFolderFiltersTheNotesBelow` |
| TC-03 | FR-002 / AC-004; AC-024 | XCUITest | `NotesTakingAppiOSUITests/AuthenticatedHomeJourneyTests.swift#testHomeFolderFilterParentIncludesSubfolderNotes` *(added in Implementation)* | `home-preview-items.json` | Tap folder `Projects`. | `Direct` and `Nested` both displayed. | `cd ios && xcodebuild test … -only-testing:NotesTakingAppiOSUITests/AuthenticatedHomeJourneyTests/testHomeFolderFilterParentIncludesSubfolderNotes` |
| TC-04 | FR-002 / AC-002 (note-management) | XCUITest | `NotesTakingAppiOSUITests/AuthenticatedHomeJourneyTests.swift#testHomeFolderFilterReselectingAllNotesRestoresEveryNote` *(added in Implementation)* | `home-preview-items.json` | Tap `Plans`, then `All Notes`. | `Direct` and `Nested` both displayed; All Notes is selected. | `cd ios && xcodebuild test … -only-testing:NotesTakingAppiOSUITests/AuthenticatedHomeJourneyTests/testHomeFolderFilterReselectingAllNotesRestoresEveryNote` |
| TC-05 | FR-002 / AC-004 | XCUITest | `NotesTakingAppiOSUITests/AuthenticatedHomeJourneyTests.swift#testHomeFolderFilterEmptyFolderShowsNoNotes` *(added in Implementation)* | `home-preview-items.json` | Tap folder `Empty`. | No note titles displayed; `notes_empty_message` displayed. | `cd ios && xcodebuild test … -only-testing:NotesTakingAppiOSUITests/AuthenticatedHomeJourneyTests/testHomeFolderFilterEmptyFolderShowsNoNotes` |
| TC-06 | ARCH; FR-002 / AC-002 | Repository integration | `NotesTakingAppiOSTests/NotesSessionIntegrationTests.swift#testHomePreviewAssignsNotesToTheirFolderAncestors` *(added in Implementation)* | `home-preview-items.json` | Load the preview through the production repository; read each note's folder membership. | Same as Android TC-06. | `cd ios && xcodebuild test … -only-testing:NotesTakingAppiOSTests/NotesSessionIntegrationTests/testHomePreviewAssignsNotesToTheirFolderAncestors` |

## Existing Regression

- Android `AuthenticatedHomeJourneyTest.tabReturnPreservesContent` and iOS `AuthenticatedHomeJourneyTests.testTabReturnPreservesContent`: the default All Notes selection still shows both note bodies, `Projects` shows `2 notes`, and one request is issued.

## Layer Selection

| Layer | Included | Reason |
|-------|----------|--------|
| Unit tests (Android `app/src/test/`; iOS `NotesTakingAppiOSTests/`) | ❌ | The filter's observable behavior is an on-device interaction; TC-06 covers membership at the integration layer. |
| Integration tests (unit-test targets) | ✅ | Membership mapping is a Data-layer contract; TC-06 uses the shared fixture through each production repository. |
| On-device UI tests | ✅ | Tapping folder cards and the filtered note list are runtime behavior; the reproduction tests are on-device. |
| Ephemeral exploration (`exploratory-qa` / `agent-device`) | ❌ | Maintained regression coverage, not exploratory QA. |

## UI State Verification

Each state in [`UI_contract.md`](UI_contract.md) is verified on both platforms at 390×844 dp. The review capture is the runtime state rendered on the device with its fixture, compared by the user with the approved candidate design PNG (after design approval). The approval is recorded in `ui_verification.json`. No screenshot golden is recorded or compared.

## UI State Verification — android

| Stage ID | Review capture (test#method) | Structural check (test#method) | Command |
|---|---|---|---|
| UI-01 | `app/src/test/java/com/example/notesapp/roborazzi/HomeFolderFilterReviewCaptureTest.kt#folderFilterPopulated` | `app/src/androidTest/java/com/example/notesapp/HomeFolderFilterJourneyTest.kt#allNotesCardLeadsTheRecentFolders` | `cd android && ./gradlew testDebugUnitTest --tests 'com.example.notesapp.roborazzi.HomeFolderFilterReviewCaptureTest.folderFilterPopulated' -Proborazzi.test.record=true` (writes `evidence/android/ui/folder-filter-populated.png`) |
| UI-02 | `app/src/test/java/com/example/notesapp/roborazzi/HomeFolderFilterReviewCaptureTest.kt#folderFilterPlansSelected` | `app/src/androidTest/java/com/example/notesapp/HomeFolderFilterJourneyTest.kt#selectingAFolderFiltersTheNotesBelow` | `cd android && ./gradlew testDebugUnitTest --tests 'com.example.notesapp.roborazzi.HomeFolderFilterReviewCaptureTest.folderFilterPlansSelected' -Proborazzi.test.record=true` (writes `evidence/android/ui/folder-filter-plans-selected.png`) |
| UI-03 | `app/src/test/java/com/example/notesapp/roborazzi/HomeFolderFilterReviewCaptureTest.kt#folderFilterEmptySelected` | `app/src/androidTest/java/com/example/notesapp/HomeFolderFilterJourneyTest.kt#emptyFolderShowsNoNotes` | `cd android && ./gradlew testDebugUnitTest --tests 'com.example.notesapp.roborazzi.HomeFolderFilterReviewCaptureTest.folderFilterEmptySelected' -Proborazzi.test.record=true` (writes `evidence/android/ui/folder-filter-empty-selected.png`) |

## UI State Verification — ios

| Stage ID | Review capture (test#method) | Structural check (test#method) | Command |
|---|---|---|---|
| UI-01 | `NotesTakingAppiOS/ReviewPreviews/HomeFolderFilterReviewPreviews.swift#folder-filter-populated` | `NotesTakingAppiOSUITests/AuthenticatedHomeJourneyTests.swift#testHomeFolderFilterAllNotesCardLeadsRecentFolders` | `cd ios && xcodebuild test -project NotesTakingAppiOS.xcodeproj -scheme NotesTakingAppiOS -destination 'platform=iOS Simulator,name=Sample Tabs Review 16e' -derivedDataPath Build -only-testing:NotesTakingAppiOSUITests/AuthenticatedHomeJourneyTests/testHomeFolderFilterAllNotesCardLeadsRecentFolders && swiftshot run --project NotesTakingAppiOS.xcodeproj --scheme NotesTakingAppiOS --devices "iPhone 16e" --previews "folder-filter-populated" --output Build/swiftshot-folder-filter && cp "Build/swiftshot-folder-filter/en-US/iPhone 16e-folder-filter-populated.png" "../.scratch/2026-12-05-fix-home-folder-filter/evidence/ios/ui/folder-filter-populated.png"` |
| UI-02 | `NotesTakingAppiOS/ReviewPreviews/HomeFolderFilterReviewPreviews.swift#folder-filter-plans-selected` | `NotesTakingAppiOSUITests/AuthenticatedHomeJourneyTests.swift#testHomeFolderFilterSelectingAFolderFiltersTheNotesBelow` | `cd ios && xcodebuild test -project NotesTakingAppiOS.xcodeproj -scheme NotesTakingAppiOS -destination 'platform=iOS Simulator,name=Sample Tabs Review 16e' -derivedDataPath Build -only-testing:NotesTakingAppiOSUITests/AuthenticatedHomeJourneyTests/testHomeFolderFilterSelectingAFolderFiltersTheNotesBelow && swiftshot run --project NotesTakingAppiOS.xcodeproj --scheme NotesTakingAppiOS --devices "iPhone 16e" --previews "folder-filter-plans-selected" --output Build/swiftshot-folder-filter && cp "Build/swiftshot-folder-filter/en-US/iPhone 16e-folder-filter-plans-selected.png" "../.scratch/2026-12-05-fix-home-folder-filter/evidence/ios/ui/folder-filter-plans-selected.png"` |
| UI-03 | `NotesTakingAppiOS/ReviewPreviews/HomeFolderFilterReviewPreviews.swift#folder-filter-empty-selected` | `NotesTakingAppiOSUITests/AuthenticatedHomeJourneyTests.swift#testHomeFolderFilterEmptyFolderShowsNoNotes` | `cd ios && xcodebuild test -project NotesTakingAppiOS.xcodeproj -scheme NotesTakingAppiOS -destination 'platform=iOS Simulator,name=Sample Tabs Review 16e' -derivedDataPath Build -only-testing:NotesTakingAppiOSUITests/AuthenticatedHomeJourneyTests/testHomeFolderFilterEmptyFolderShowsNoNotes && swiftshot run --project NotesTakingAppiOS.xcodeproj --scheme NotesTakingAppiOS --devices "iPhone 16e" --previews "folder-filter-empty-selected" --output Build/swiftshot-folder-filter && cp "Build/swiftshot-folder-filter/en-US/iPhone 16e-folder-filter-empty-selected.png" "../.scratch/2026-12-05-fix-home-folder-filter/evidence/ios/ui/folder-filter-empty-selected.png"` |

**Amendment (approved by the user, 2026-12-05, "Use swiftshot"):** iOS review captures for these non-keyboard states are swiftshot renders of the `folder-filter-*` `#Preview`s in `NotesTakingAppiOS/ReviewPreviews/HomeFolderFilterReviewPreviews.swift`, at the contract's 390×844 viewport. This supersedes the XCUITest-capture amendment of the same day, which rested on the wrong conclusion that swiftshot renders Gradle projects only: swiftshot 1.0.0 renders this project's SwiftUI `#Preview`s with `--project` and `--scheme`. The device is `iPhone 16e` (390×844 pt, 3×), not `iPhone 16` (393 pt). The XCUITest capture file `HomeFolderFilterReviewCaptureTests.swift` is unregistered from the UI test target and archived in the workspace's `archive/` folder; its earlier captures are kept as `evidence/ios/ui-xcuitest-superseded/`. The structural checks stay in `AuthenticatedHomeJourneyTests.swift`.

Android uses the Roborazzi record flag only to produce temporary conformance-review images, never screenshot goldens. Each review capture renders the state at 390×844 dp with the same runtime fixture (`home-preview-items`), and the user compares it with the approved design PNG in `design/` (`UI_contract.md`). Structural checks assert the All Notes first position, the selected state, the filtered note titles, and the empty message.
