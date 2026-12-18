# Test Plan — Home Preview Rendering Corrections

**Feature ID**: `fix-home-preview-rendering`
**Workspace**: `.scratch/2026-12-05-fix-home-preview-rendering/`

## Rule Applicability Test Mapping

Canonical decisions: [`implementation-plan.md#rule-applicability`](implementation-plan.md#rule-applicability).

| Required Rule ID | Planned verification |
|---|---|
| ARCH | Both repository integration cases prove parsing stays in the Data layer; source-rule and architecture checks in Code Quality Fix. |
| IMPL | TC-01 on Android and iOS covers document parsing and legacy/plain/empty behavior. |
| TEST | TC-01, the UI-02 structure/runtime checks, and the existing authenticated Home journey regression on both platforms; suite-scoped commands and non-zero test counts recorded in `summary.md`. |
| SUI | UI-02 folder geometry structure checks, all six UI-contract review captures per platform, bounds checks, and user conformance decisions. |
| L10N | UI-02 checks compact visible counts and exact accessible plural values on both platforms; run `bash android/harness/scripts/check-localization-rules.sh` and `bash ios/harness/scripts/check-localization-rules.sh`. |
| API | TC-01 uses `home-preview-rich-content.json` through each existing `GET /v1/items` repository/client; OpenAPI and DTO remain unchanged. |

## Reproduction Test *(bug-fixing lane only; written in the bug-reproduction stage)*

- File (ios): `NotesTakingAppiOSUITests/AppTabsStructureTests.swift`
- Class (ios): `AppTabsStructureTests`
- Test name (ios): `testFolderPreviewCardsHaveConsistentHeight`
- Layer (ios): XCUITest structural semantics; the method asserts the frames of real folder-card elements
- Run result (ios): FAILED ✓ — `testFolderPreviewCardsHaveConsistentHeight` observed title bounds `[18.0, 18.0, 36.0]`; the wrapping “My Family” title is taller than the other visible cards.
- File (android): `app/src/test/java/com/example/notesapp/NotesSessionIntegrationTest.kt`
- Class (android): `NotesSessionIntegrationTest`
- Test name (android): `homePreviewExtractsReadableBody`
- Layer (android): JVM repository integration test
- Run result (android): FAILED ✓ — expected body `Review the launch plan\nShare the update`; actual body was the serialized `version` / `blocks` JSON document.
- Additional reproduction cases: Android `NotesSessionIntegrationTest.homePreviewExtractsReadableBody` failed because the actual domain body was the serialized `version` / `blocks` JSON instead of `Review the launch plan\nShare the update`; Android `AppTabsStructureTest.folderPreviewTitlesStayOnOneLine` failed with title heights `[18.0, 18.0, 18.0, 36.0]`; iOS `NotesSessionIntegrationTests.testHomePreviewExtractsReadableBody` failed with the same serialized body mismatch. Logs: `evidence/red-android-body.log`, `evidence/red-android-folder.log`, `evidence/red-ios-body.log`, and `evidence/red-ios-folder.log`.

## Acceptance Test Cases — android

| Test ID | Covers AC | Test layer | Test file and method | Shared scenario(s) | Setup and action | Required assertions | Exact command |
|---|---|---|---|---|---|---|---|
| TC-01 | FR-001 / AC-001 | JVM integration | `app/src/test/java/com/example/notesapp/NotesSessionIntegrationTest.kt#homePreviewExtractsReadableBody` | `sharedContracts/test-scenarios/home-preview-rich-content.json` | Given a successful `/v1/items` response with a versioned document body, load Home preview through the production repository/client. | Assert paragraphs become readable note-card preview text without JSON metadata; legacy plain text, empty, and null bodies remain compatible. | `./gradlew :app:testDebugUnitTest --tests 'com.example.notesapp.NotesSessionIntegrationTest.homePreviewExtractsReadableBody'` |

## Acceptance Test Cases — ios

| Test ID | Covers AC | Test layer | Test file and method | Shared scenario(s) | Setup and action | Required assertions | Exact command |
|---|---|---|---|---|---|---|---|
| TC-01 | FR-001 / AC-001 | Repository integration | `NotesTakingAppiOSTests/NotesSessionIntegrationTests.swift#testHomePreviewExtractsReadableBody` | `sharedContracts/test-scenarios/home-preview-rich-content.json` | Given a successful `/v1/items` response with a versioned document body, load Home preview through the production repository/client. | Assert paragraphs become readable note-card preview text without JSON metadata; legacy plain text, empty, and null bodies remain compatible. | `xcodebuild test -project NotesTakingAppiOS.xcodeproj -scheme NotesTakingAppiOS -destination 'platform=iOS Simulator,id=D3D6FFF4-004C-4541-BB09-1391776102CB' -derivedDataPath Build -only-testing:NotesTakingAppiOSTests/NotesSessionIntegrationTests` |

## Existing Authenticated Home Journey Regression

The Home preview requirement was added after the original title-only journey assertion. Keep this existing production-entry regression aligned with approved `FR-008/AC-017`: verify the actual titles and body excerpts are visible, while preserving the untitled fallback, sample-note exclusion, and one-request assertion.

**Test-name context:** `testNoteManagementDisplayAvailableNoteTitles` is the legacy method name from the title-only requirement. The approved spec change is why its assertions now include readable body excerpts on both platforms. The method name remains unchanged so the existing journey and its invocation stay stable; the acceptance behavior is the current title-plus-body-preview requirement, not title-only behavior.

| Platform | Test file and method | Fixture | Required assertion | Exact command |
|---|---|---|---|---|
| Android | `app/src/androidTest/java/com/example/notesapp/AuthenticatedHomeJourneyTest.kt#testNoteManagementDisplayAvailableNoteTitles` | `sharedContracts/test-scenarios/notes-authenticated-titles.json` | Show `Groceries`, both `Untitled note` titles, and every body excerpt from `titlesLoaded`; issue exactly one request. | `ANDROID_SERIAL=emulator-5554 bash harness/scripts/run-android-instrumented-tests.sh --class com.example.notesapp.AuthenticatedHomeJourneyTest#testNoteManagementDisplayAvailableNoteTitles` |
| iOS | `NotesTakingAppiOSUITests/AuthenticatedHomeJourneyTests.swift#testNoteManagementDisplayAvailableNoteTitles` | `sharedContracts/test-scenarios/notes-authenticated-titles.json` | Show `Groceries`, both `Untitled note` titles, and every body excerpt from `titlesLoaded`; issue exactly one request. | `xcodebuild test -project NotesTakingAppiOS.xcodeproj -scheme NotesTakingAppiOS -destination 'platform=iOS Simulator,id=D3D6FFF4-004C-4541-BB09-1391776102CB' -derivedDataPath Build -only-testing:NotesTakingAppiOSUITests/AuthenticatedHomeJourneyTests/testNoteManagementDisplayAvailableNoteTitles` |

## Layer Selection

| Layer | Included | Reason |
|-------|----------|--------|
| Unit tests (Android `app/src/test/`; iOS `NotesTakingAppiOSTests/`) | ❌ | The defect is in the end-to-end repository response mapping; TC-01 exercises the actual repository/client path instead of only a parser helper. |
| Integration tests (unit-test targets, or the on-device loopback boundary) | ✅ | The content envelope is carried by the existing API endpoint; use the shared fixture through each production service and repository. |
| On-device UI tests (Android instrumented `app/src/androidTest/`; iOS XCUITest `NotesTakingAppiOSUITests/`) | ✅ | iOS folder-card geometry requires the real SwiftUI simulator layout; Android also has a deterministic Compose structural test, with runtime conformance capture on device. |
| Ephemeral exploration (`exploratory-qa` / `agent-device`) | ❌ | This is a maintained bug-fix regression, not a request for exploratory QA. Initial runtime reproduction uses Maestro because `agent-device` is not available in this session. |

## UI State Verification

## UI State Verification — android

For UI-02, deterministic structural and device fixtures include a folder with 1,234 notes. Verify its one-line visible label uses locale-aware compact notation (`1.2K notes` in English), its accessibility value retains the exact localized count (`1,234 notes`), and folder card bounds remain uniform.

| Stage ID | Review capture (test#method) | Structural check (test#method) | Command |
|---|---|---|---|
| UI-01 | `app/src/test/java/com/example/notesapp/roborazzi/AppTabsReviewCaptureTest.kt#loading` | `app/src/test/java/com/example/notesapp/AppTabsStructureTest.kt#loading` | `./gradlew :app:testDebugUnitTest -Proborazzi.test.record=true --tests 'com.example.notesapp.AppTabsStructureTest.loading' --tests 'com.example.notesapp.roborazzi.AppTabsReviewCaptureTest.loading'` |
| UI-02 | `app/src/test/java/com/example/notesapp/roborazzi/AppTabsReviewCaptureTest.kt#populated` | `app/src/test/java/com/example/notesapp/AppTabsStructureTest.kt#folderPreviewCardsShowCompactCountsAccessibly` | `./gradlew :app:testDebugUnitTest -Proborazzi.test.record=true --tests 'com.example.notesapp.AppTabsStructureTest.populated' --tests 'com.example.notesapp.AppTabsStructureTest.folderPreviewTitlesStayOnOneLine' --tests 'com.example.notesapp.AppTabsStructureTest.folderPreviewCardsShowCompactCountsAccessibly' --tests 'com.example.notesapp.roborazzi.AppTabsReviewCaptureTest.populated'` and `ANDROID_SERIAL="$ANDROID_SERIAL" bash harness/scripts/run-android-instrumented-tests.sh --class com.example.notesapp.HomePreviewBoundaryTest#folderPreviewCardsHaveConsistentHeightOnDevice` |
| UI-03 | `app/src/test/java/com/example/notesapp/roborazzi/AppTabsReviewCaptureTest.kt#emptyFolders` | `app/src/test/java/com/example/notesapp/AppTabsStructureTest.kt#emptyFolders` | `./gradlew :app:testDebugUnitTest -Proborazzi.test.record=true --tests 'com.example.notesapp.AppTabsStructureTest.emptyFolders' --tests 'com.example.notesapp.roborazzi.AppTabsReviewCaptureTest.emptyFolders'` |
| UI-04 | `app/src/test/java/com/example/notesapp/roborazzi/AppTabsReviewCaptureTest.kt#emptyNotes` | `app/src/test/java/com/example/notesapp/AppTabsStructureTest.kt#emptyNotes` | `./gradlew :app:testDebugUnitTest -Proborazzi.test.record=true --tests 'com.example.notesapp.AppTabsStructureTest.emptyNotes' --tests 'com.example.notesapp.roborazzi.AppTabsReviewCaptureTest.emptyNotes'` |
| UI-05 | `app/src/test/java/com/example/notesapp/roborazzi/AppTabsReviewCaptureTest.kt#loadError` | `app/src/test/java/com/example/notesapp/AppTabsStructureTest.kt#loadError` | `./gradlew :app:testDebugUnitTest -Proborazzi.test.record=true --tests 'com.example.notesapp.AppTabsStructureTest.loadError' --tests 'com.example.notesapp.roborazzi.AppTabsReviewCaptureTest.loadError'` |
| UI-06 | `app/src/test/java/com/example/notesapp/roborazzi/AppTabsReviewCaptureTest.kt#emptyBody` | `app/src/test/java/com/example/notesapp/AppTabsStructureTest.kt#emptyBody` | `./gradlew :app:testDebugUnitTest -Proborazzi.test.record=true --tests 'com.example.notesapp.AppTabsStructureTest.emptyBody' --tests 'com.example.notesapp.roborazzi.AppTabsReviewCaptureTest.emptyBody'` |

## UI State Verification — ios

For UI-02, the folder-layout test fixture includes a folder with 1,234 notes. Verify its one-line visible label uses locale-aware compact notation (`1.2K notes` in English), its accessibility label retains the exact localized count (`1,234 notes`), and folder card bounds remain uniform.

| Stage ID | Review capture (test#method) | Structural check (test#method) | Command |
|---|---|---|---|
| UI-01 | `NotesTakingAppiOS/ReviewPreviews/AppTabsReviewPreviews.swift#loading` | `NotesTakingAppiOSUITests/AppTabsStructureTests.swift#testLoading` | `swiftshot run --project NotesTakingAppiOS.xcodeproj --scheme NotesTakingAppiOS --devices 'iPhone 16e' --previews loading --output Build/ui-review` and `xcodebuild test -project NotesTakingAppiOS.xcodeproj -scheme NotesTakingAppiOS -destination 'platform=iOS Simulator,id=D3D6FFF4-004C-4541-BB09-1391776102CB' -derivedDataPath Build -only-testing:NotesTakingAppiOSUITests/AppTabsStructureTests/testLoading` |
| UI-02 | `NotesTakingAppiOS/ReviewPreviews/AppTabsReviewPreviews.swift#populated` | `NotesTakingAppiOSUITests/AppTabsStructureTests.swift#testFolderPreviewCardsHaveConsistentHeight` | `swiftshot run --project NotesTakingAppiOS.xcodeproj --scheme NotesTakingAppiOS --devices 'iPhone 16e' --previews populated --output Build/ui-review` and `xcodebuild test -project NotesTakingAppiOS.xcodeproj -scheme NotesTakingAppiOS -destination 'platform=iOS Simulator,id=D3D6FFF4-004C-4541-BB09-1391776102CB' -derivedDataPath Build -only-testing:NotesTakingAppiOSUITests/AppTabsStructureTests/testPopulated -only-testing:NotesTakingAppiOSUITests/AppTabsStructureTests/testFolderPreviewCardsHaveConsistentHeight` |
| UI-03 | `NotesTakingAppiOS/ReviewPreviews/AppTabsReviewPreviews.swift#empty-folders` | `NotesTakingAppiOSUITests/AppTabsStructureTests.swift#testEmptyFolders` | `swiftshot run --project NotesTakingAppiOS.xcodeproj --scheme NotesTakingAppiOS --devices 'iPhone 16e' --previews empty-folders --output Build/ui-review` and `xcodebuild test -project NotesTakingAppiOS.xcodeproj -scheme NotesTakingAppiOS -destination 'platform=iOS Simulator,id=D3D6FFF4-004C-4541-BB09-1391776102CB' -derivedDataPath Build -only-testing:NotesTakingAppiOSUITests/AppTabsStructureTests/testEmptyFolders` |
| UI-04 | `NotesTakingAppiOS/ReviewPreviews/AppTabsReviewPreviews.swift#empty-notes` | `NotesTakingAppiOSUITests/AppTabsStructureTests.swift#testEmptyNotes` | `swiftshot run --project NotesTakingAppiOS.xcodeproj --scheme NotesTakingAppiOS --devices 'iPhone 16e' --previews empty-notes --output Build/ui-review` and `xcodebuild test -project NotesTakingAppiOS.xcodeproj -scheme NotesTakingAppiOS -destination 'platform=iOS Simulator,id=D3D6FFF4-004C-4541-BB09-1391776102CB' -derivedDataPath Build -only-testing:NotesTakingAppiOSUITests/AppTabsStructureTests/testEmptyNotes` |
| UI-05 | `NotesTakingAppiOS/ReviewPreviews/AppTabsReviewPreviews.swift#load-error` | `NotesTakingAppiOSUITests/AppTabsStructureTests.swift#testLoadError` | `swiftshot run --project NotesTakingAppiOS.xcodeproj --scheme NotesTakingAppiOS --devices 'iPhone 16e' --previews load-error --output Build/ui-review` and `xcodebuild test -project NotesTakingAppiOS.xcodeproj -scheme NotesTakingAppiOS -destination 'platform=iOS Simulator,id=D3D6FFF4-004C-4541-BB09-1391776102CB' -derivedDataPath Build -only-testing:NotesTakingAppiOSUITests/AppTabsStructureTests/testLoadError` |
| UI-06 | `NotesTakingAppiOS/ReviewPreviews/AppTabsReviewPreviews.swift#note-with-empty-body` | `NotesTakingAppiOSUITests/AppTabsStructureTests.swift#testEmptyBody` | `swiftshot run --project NotesTakingAppiOS.xcodeproj --scheme NotesTakingAppiOS --devices 'iPhone 16e' --previews note-with-empty-body --output Build/ui-review` and `xcodebuild test -project NotesTakingAppiOS.xcodeproj -scheme NotesTakingAppiOS -destination 'platform=iOS Simulator,id=D3D6FFF4-004C-4541-BB09-1391776102CB' -derivedDataPath Build -only-testing:NotesTakingAppiOSUITests/AppTabsStructureTests/testEmptyBody` |

The shared search/profile header is also used by the Folders tab. After the approved iOS header-color alignment, rerun its production-shell geometry check:

`xcodebuild test -project NotesTakingAppiOS.xcodeproj -scheme NotesTakingAppiOS -destination 'platform=iOS Simulator,id=D3D6FFF4-004C-4541-BB09-1391776102CB' -derivedDataPath Build -only-testing:NotesTakingAppiOSUITests/AppTabsStructureTests/testFolders`

## Coverage Targets

| Scope | Minimum |
|-------|---------|
| Overall project | ≥ 80% line coverage |
| New ViewModel / UseCase | N/A — no new ViewModel or use case |
| UI screens | Excluded; verify via UI structural checks and conformance review |
| New `HomePreviewContentMapper` classes on Android and iOS | ≥ 90% line coverage per class; include structured, legacy, empty, and null-content cases from TC-01 |

## Verification Commands

Run the scoped reproduction and related tests on both platforms before fix approval, then rerun GREEN after the fix. Repository-wide quality and coverage commands belong to Code Quality Fix.
