# US-2 post-accessibility Test rerun — 2026-12-05

## Scope and source identity

This rerun covers TC-US-2-01…08 on Android and iOS after the iOS Home grid accessibility containment change. It does not update plans, production source, tracker evidence, Test receipt, or user conformance decisions.

- Approved `test-plan.md` SHA-256: `d3e37a58755d7b52c865d873560e6ca1c945e5c1a9a897dcb2c6bec88fa806d1`.
- Android production Home source SHA-256: `49f7302d6a02a17f5ae32622e6c7b6a4063f1ad9b57eae7360243940f950a59b`.
- iOS production Home source SHA-256: `5561d0a2742e62b56b7466a60c69dfdc341ac4c445e0b2cf8ce9f45dfdbd86d8`.
- Android emulator: `emulator-5554`. iOS simulator: `D3D6FFF4-004C-4541-BB09-1391776102CB`, iPhone 16e, iOS 26.5.
- Initial sandboxed runtime discovery could not access adb/CoreSimulator services. Retrying approved local runtime commands with elevated execution succeeded; this did not change app data or configuration.

## Acceptance, integration, journeys, and structure

| Evidence | Result |
|---|---|
| Android Home acceptance and notes integration: `./gradlew :app:testDebugUnitTest --tests 'com.example.notesapp.HomeViewModelTest' --tests 'com.example.notesapp.NotesSessionIntegrationTest.testHomePreviewMapsSharedMixedItemsFromOneUnfilteredRequest' --tests 'com.example.notesapp.NotesSessionIntegrationTest.loadsMixedItems'` | Exit 0; 18 executed (17 HomeViewModel + 1 mixed-items integration), 0 failed. XML reports: `android/tests/US-2-HomeViewModelTest.xml`, `android/tests/US-2-NotesSessionIntegrationTest.xml`; log `US-2-post-accessibility-android-acceptance-integration-rerun.log`. |
| Android structural suite and Roborazzi captures: `./gradlew :app:testDebugUnitTest -Proborazzi.test.record=true --tests 'com.example.notesapp.AppTabsStructureTest' --tests 'com.example.notesapp.roborazzi.AppTabsReviewCaptureTest'` | Exit 0; structural 9/9, capture 6/6. XML reports: `android/tests/US-2-AppTabsStructureTest.xml`, `android/tests/US-2-AppTabsReviewCaptureTest.xml`; final log `US-2-post-accessibility-android-structure-capture-final.log`. |
| Android production Retry and tab-return journeys | Both selected journey invocations exit 0, 1/1 each; logs `US-2-post-accessibility-android-retry-journey.log` and `US-2-post-accessibility-android-tab-return.log`. |
| Android registered journey suite | `check-journey-registry.sh --platform android --run-all`, `ANDROID_SERIAL=emulator-5554`: exit 0, 3/3; log `US-2-post-accessibility-android-journey-registry.log`. |
| iOS Home acceptance and integration suites | `xcodebuild test … -only-testing:NotesTakingAppiOSTests/HomeViewModelTests -only-testing:NotesTakingAppiOSTests/NotesSessionIntegrationTests`: exit 0, 25 tests in 2 suites, 0 failed; log `US-2-post-accessibility-ios-acceptance-integration.log`, result `ios/Build/us2-post-accessibility-acceptance-integration.xcresult`. |
| iOS structural suite | `AppTabsStructureTests`: final exit 0, 9/9; result `ios/Build/us2-post-accessibility-structure-rerun.xcresult`, log `US-2-post-accessibility-ios-structure-rerun.log`. |
| iOS production Retry and tab-return journeys | Final selector rerun exits 0, 2/2; result `ios/Build/us2-post-accessibility-journey-contract-rerun.xcresult`, log `US-2-post-accessibility-ios-journeys-final.log`. |
| iOS registered journey suite | `check-journey-registry.sh --platform ios --run-all`: exit 0, 3/3; log `US-2-post-accessibility-ios-journey-registry-final.log`. |

The first iOS structure rerun passed all geometry/card-identifier assertions but exposed two stale test labels at `AppTabsStructureTests.swift` lines 167–168. The fixture constructs “Review the project plan and identify the next steps.” and “Form follows function, but thoughtful details make it useful.”, not “Direct body”/“Nested body”. Only those test assertions were corrected to the fixture's exact body labels. The isolated populated check passed 1/1, then the full structure suite passed 9/9. No production source changed.

The iOS TC-US-2-08 test now loads and validates `home-preview-items.json` in the planned discoverable `testTabReturnPreservesContent` method and passes that `SharedScenario` into the fixture helper. This test-only correction makes the scenario trace explicit and keeps the production gestures in the planned method.

## Traceability, assertion quality, and UI contracts

- Acceptance traceability `--test US-2`: Android and iOS both exit 0, 8/8 rows. Final logs: `US-2-post-accessibility-android-traceability-test.log`, `US-2-post-accessibility-ios-traceability-test-final.log`.
- Acceptance evidence traceability `--evaluate US-2`: Android and iOS both exit 0, 8/8 rows. Final logs: `US-2-post-accessibility-android-traceability-evaluate.log`, `US-2-post-accessibility-ios-traceability-evaluate-final.log`.
- Journey test contract: Android and iOS both exit 0. Final iOS selector check confirms the production-entry journey contains real tab taps, return boundary, and visible post-return assertions.
- Test assertion quality: Android and iOS both exit 0; 0 violations. Logs `US-2-post-accessibility-android-assertion-quality.log` and `US-2-post-accessibility-ios-assertion-quality-final.log`.
- Plan-aware runtime UI contract: Android and iOS both exit 0; all six states have valid mappings and evidence roots. Logs `US-2-post-accessibility-android-ui-contract.log` and `US-2-post-accessibility-ios-ui-contract.log`.
- Visual evidence evaluation exits 1 on each platform because the user has not decided on the fresh comparisons and `ui_verification.android.json` / `ui_verification.ios.json` are intentionally absent. Logs `US-2-post-accessibility-android-visual-evidence.log` and `US-2-post-accessibility-ios-visual-evidence.log`. No conformance artifact or Test receipt was created.

## Fresh review captures and findings

- Android Roborazzi captures are `evidence/android/ui/{loading,populated,empty-folders,empty-notes,load-error,note-with-empty-body}.png`, 390×844 px. Capture command includes the required `-Proborazzi.test.record=true` flag.
- iOS SwiftShot captured all six named previews from current source with `swiftshot run --project NotesTakingAppiOS.xcodeproj --scheme NotesTakingAppiOS --devices 'iPhone 16e' --previews 'loading,populated,empty-folders,empty-notes,load-error,note-with-empty-body' --output Build/ui-review-post-accessibility`. All six are 1170×2532 px (390×844 pt at 3×) in `ios/Build/ui-review-post-accessibility/en-US/`, copied to `evidence/ios/ui/`.
- The exact fresh iOS UI-06 capture was opened: it shows four cards; the first is title-only (“Empty body”), followed by the other three previews. Android UI-06 comparison also shows four cards with the first title-only.
- Both documented platform comparison generators exited 0 and regenerated six comparisons each: logs `US-2-post-accessibility-android-compare-final.log` and `US-2-post-accessibility-ios-compare.log`. Capture fingerprints are in `US-2-post-accessibility-capture-sha256.txt`.
- Per-state pre-review findings: `android/ui/compare/findings.md` and `ios/ui/compare/findings.md`. Only minor loading-ring/shimmer timing differences remain; no Critical or Major difference was observed. No state has a user decision yet.

## Stage status

Acceptance, structure, production journeys, traceability, assertion-quality, and plan-aware UI-contract evidence pass. The conformance-review decision is still pending user review of the fresh comparisons. Therefore this rerun does not record a Test receipt, `ui_verification.json`, conformance approval, stage transition, or tracker status.
