# US-2 Test final rerun — 2026-12-05

## Result

Test remains blocked; no Test receipt or UI conformance approval was recorded. Production source was not edited in this stage. The test-only structure fixtures/assertions and capture adapters are in `android/app/src/test/java/com/example/notesapp/AppTabsStructureTest.kt`, `android/app/src/test/java/com/example/notesapp/roborazzi/AppTabsReviewCaptureTest.kt`, and `ios/NotesTakingAppiOSUITests/AppTabsStructureTests.swift`.

## Runtime tests

- Android Home acceptance: 7/7 targeted `HomeViewModelTest` cases passed; `NotesSessionIntegrationTest.testHomePreviewMapsSharedMixedItemsFromOneUnfilteredRequest` passed separately (1/1). `TC-US-2-08` production tab-return journey passed separately. The eight acceptance behaviors therefore passed, with the plan traceability failure noted below. Logs: `US-2-android-unit-http.log`, `US-2-android-http-integration.log`, `US-2-android-tab-return-journey.log`.
- iOS `NotesTakingAppiOSTests` target: 48/48 tests passed across five suites, including HomeViewModel acceptance cases and `NotesSessionIntegrationTests.loadsMixedItems`. The prior selector run that executed zero tests is excluded. Log/result bundle: `US-2-ios-unit-integration.log`, `ios/Build/us2-final-unit-integration.xcresult`.
- Shared Retry and tab-return production journeys passed on both platforms: Android 1/1 each; iOS direct UI target 2/2. Android and iOS `journey-registry --run-all` each validated and passed 3/3 registered journeys. Logs: `US-2-{android-retry-journey,android-tab-return-journey,ios-production-journeys,journey-registry-android,journey-registry-ios}.log`.
- Assertion quality passed: Android 0 violations; iOS semantic-content assertions passed. Logs: `US-2-android-assertion-quality.log`, `US-2-ios-assertion-quality.log`.

## Structures and captures

- Android structure suite: 9/9 passed (six Home states plus Home/Folders/Settings); capture suite: 6/6 passed. Exact UI-02 and UI-06 note-card bound assertions passed at 4 dp position/spacing and 5% size tolerances. Evidence/log: `US-2-android-struct-capture.log`; XML reports are under `android/app/build/test-results/testDebugUnitTest/`.
- iOS structure suite: 7/9 passed. UI-02 `testPopulated` and UI-06 `testEmptyBody` fail at four expected `notes_title_item` elements vs zero found, before card frames can be verified. Other Home states and existing tab structures passed. Log/result bundle: `US-2-ios-structure.log`, `ios/Build/us2-final-AppTabsStructure.xcresult`.
- Fresh capture/compare sets: Android six 390×844 PNGs at `evidence/android/ui/` and comparisons in `evidence/android/ui/compare/`; iOS six SwiftShot previews at `evidence/ios/ui/` and comparisons in `evidence/ios/ui/compare/`. SwiftShot command: `swiftshot run --project NotesTakingAppiOS.xcodeproj --scheme NotesTakingAppiOS --devices "iPhone 16e" --previews "loading,populated,empty-folders,empty-notes,load-error,note-with-empty-body" --output Build/ui-review-final-all`; exact model selector succeeded, screenshots are 390×844 points / 1170×2532 px at 3×, with no resizing. Hashes and dimensions: `US-2-capture-sha256.txt`, `US-2-capture-dimensions.txt`. Per-state findings: `evidence/{android,ios}/ui/compare/findings.md`.

## Gates and blockers

- Initial traceability `--test US-2`: Android 8/8 rows pass; iOS fails at `TC-US-2-08` because the plan names `tabReturnPreservesContent` while XCTest discovery requires `testTabReturnPreservesContent`. The journey itself passed under the XCTest name. Successful executed-command evidence for all eight rows was then added to the existing US-2 feature-list evidence schema. Final `--evaluate US-2` passes Android 8/8; iOS proceeds through seven rows, then fails at the same TC-US-2-08 method-source mismatch. Logs include `US-2-{android,ios}-traceability-evaluate-evidence-refresh.log`.
- UI contract check: iOS passes all six states and plan mappings. Android fails because the approved implementation plan still points to missing `android/app/src/main/java/com/example/notesapp/ui/sample/screen/SampleHomeScreen.kt` and `ios/NotesTakingAppiOS/Views/Sample/HomeScreen.swift`; current Home files are under `ui/tabs/screen/HomeScreen.kt` and `Views/Tabs/HomeScreen.swift`. The plan is unchanged pending user reapproval. Logs: `US-2-{android,ios}-ui-contract.log`.
- Review artifact and platform visual evidence gates were run and remain non-passing: `ui_verification.json`, `ui_verification.android.json`, and `ui_verification.ios.json` are absent. This preserves user conformance decisions as pending. Logs: `US-2-ui-verification-artifact.log`, `US-2-{android,ios}-visual-gate.log`.
- Remaining visual decisions after the three review loops are recorded per state. Both platforms: folder icon set and selected Home fill mismatch (capture `#6E7BFF`, approved `#6A5AE0`). iOS also has different folder fill order, and its UI-06 SwiftShot fixture renders only the title-only note instead of the approved four cards. iOS icon/style differences are marked needs user decision; no production change was made.

## Follow-up: TC-US-2-01 evidence and UI-06 fixture request

- Added successful `TC-US-2-01` test evidence for Android (1 test) and iOS (20 tests in the `HomeViewModelTests` suite) to the existing US-2 `feature_list.json` evidence schema. The iOS file-level Xcode selector discovers the Swift Testing suite; a method-level selector previously yielded zero tests and remains excluded.
- Re-ran `check-acceptance-test-traceability.sh --evaluate US-2` on both platforms. Both now validate TC-US-2-01 and stop at TC-US-2-02, which still has no successful feature-list evidence. These are test-evidence entries only; no stage receipt or conformance decision was added.
- The requested UI-06 fixture edit was rejected by the pretool hook at `ios/NotesTakingAppiOS/ReviewPreviews/AppTabsReviewPreviews.swift`: “The tester writes tests and evidence, not production source.” The file is `#if DEBUG`, but the hook classifies its path as production source. No bypass or workaround was used. UI-06 remains one card; findings and SwiftShot comparison remain visibly non-conforming until the hook/role allows the fixture update.
