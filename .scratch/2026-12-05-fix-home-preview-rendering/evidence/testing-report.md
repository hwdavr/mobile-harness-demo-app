# Testing and Quality Evidence

## Focused Acceptance and Runtime Tests

| Platform / case | Command or evidence | Result |
|---|---|---|
| Android TC-01 readable note body | `./gradlew :app:testDebugUnitTest --tests 'com.example.notesapp.NotesSessionIntegrationTest.homePreviewExtractsReadableBody'`; report: `android/.qa-artifacts/home-preview/TC-01.xml` | PASS, 1 test |
| Android Home baseline assertions | `./gradlew :app:testDebugUnitTest --tests 'com.example.notesapp.OnboardingStructureTest.testHomeSignedIn' --tests 'com.example.notesapp.OnboardingStructureTest.testHomeEmptyTitles' --tests 'com.example.notesapp.OnboardingStructureTest.testHomeLoadedTitles' --tests 'com.example.notesapp.OnboardingStructureTest.testHomeTitleLoadError'` | PASS, 4 tests; stale assertions were replaced with current Home state semantics while retaining the separate design-bound AppTabs checks. |
| Android Home UI states and folder semantics | `./gradlew :app:testDebugUnitTest --tests 'com.example.notesapp.AppTabsStructureTest.loading' --tests 'com.example.notesapp.AppTabsStructureTest.populated' --tests 'com.example.notesapp.AppTabsStructureTest.emptyFolders' --tests 'com.example.notesapp.AppTabsStructureTest.emptyNotes' --tests 'com.example.notesapp.AppTabsStructureTest.loadError' --tests 'com.example.notesapp.AppTabsStructureTest.emptyBody' --tests 'com.example.notesapp.AppTabsStructureTest.folderPreviewTitlesStayOnOneLine' --tests 'com.example.notesapp.AppTabsStructureTest.folderPreviewCardsShowCompactCountsAccessibly'` | PASS, 8 tests; `evidence/android-structure-tests.xml` records 8/8 with no failures. |
| Android real UI boundary | `ANDROID_SERIAL=emulator-5554 bash harness/scripts/run-android-instrumented-tests.sh --class com.example.notesapp.HomePreviewBoundaryTest#folderPreviewCardsHaveConsistentHeightOnDevice` | PASS, 1 test on API 33; 96 × 103 dp cards are uniform, all counts fit without text-layout overflow, and 1,234 is visibly compact while accessibility exposes the exact count. Red and green logs/XML: `evidence/android-folder-count-fix/` |
| iOS TC-01 readable note body | `xcodebuild test -project NotesTakingAppiOS.xcodeproj -scheme NotesTakingAppiOS -destination 'platform=iOS Simulator,id=D3D6FFF4-004C-4541-BB09-1391776102CB' -derivedDataPath Build -resultBundlePath Build/Logs/Test/HomePreviewTC01.xcresult -only-testing:NotesTakingAppiOSTests/NotesSessionIntegrationTests` | PASS, 6 tests, 0 failures; iPhone 16e / iOS 26.5; summary: `evidence/ios-tc-01-final-summary.json`. |
| iOS real UI boundary | `xcodebuild test ... -only-testing:NotesTakingAppiOSUITests/AppTabsStructureTests/testFolderPreviewCardsHaveConsistentHeight`; result: `ios/Build/Logs/Test/HomePreviewUI02.xcresult` | PASS, 1 test; iPhone 16e / iOS 26.5 |
| Android authenticated Home journey | `ANDROID_SERIAL=emulator-5554 bash harness/scripts/run-android-instrumented-tests.sh --class com.example.notesapp.AuthenticatedHomeJourneyTest#testNoteManagementDisplayAvailableNoteTitles` | PASS, 1 test; all three fixture note bodies appear in Home cards |
| iOS authenticated Home journey | `xcodebuild test ... -only-testing:NotesTakingAppiOSUITests/AuthenticatedHomeJourneyTests/testNoteManagementDisplayAvailableNoteTitles`; result: `ios/Build/Logs/Test/HomePreviewJourney.xcresult` | PASS, 1 test; all three fixture note bodies appear in Home cards |
| iOS complete suite | `xcodebuild test ... -resultBundlePath Build/Logs/Test/HomePreviewFullFinal.xcresult -enableCodeCoverage YES` | PASS, 124 tests, 0 failures, iPhone 16e / iOS 26.5; summary: `evidence/ios-full-final-summary.json` |
| iOS post-color UI checks | `xcodebuild test ... -resultBundlePath Build/Logs/Test/HomePreviewUIColorFinal.xcresult -only-testing:NotesTakingAppiOSUITests/AppTabsStructureTests -only-testing:NotesTakingAppiOSUITests/AuthenticatedHomeJourneyTests/testNoteManagementDisplayAvailableNoteTitles` | PASS, 11 tests, 0 failures; covers six Home structure states, shared Folders header geometry, folder-card bounds/counts, and authenticated Home body previews; summary: `ios/Build/Logs/Test/HomePreviewUIColorFinal.xcresult` |

The full UI capture set and design comparisons are under `evidence/android/ui/` and `evidence/ios/ui/`. The approved iOS color alignment was recaptured in all six Home states. The Android populated state was recaptured after fixing the clipped count row; its updated comparison confirms visible counts at the approved card size. Both platform findings contain only minor differences. The user approved all six Android and six iOS comparison states on 2026-12-05; the decisions are recorded in `ui_verification.android.json` and `ui_verification.ios.json`.

## Static Rules and Coverage

| Platform | Result | Evidence |
|---|---|---|
| Android full source rules | PASS | `evidence/android-source-rules-final.log`: `full-source rules bundle (all checkers passed)` |
| Android localization rules | PASS | `evidence/android-localization.log`: `All localization rules passed — 0 violations` |
| Android coverage | PASS | `evidence/android-coverage.log`: non-UI 83.12% (512/616); mapper 100% (19/19) |
| iOS full source rules | PASS | `evidence/ios-source-rules-color-final.log`: `full-source rules bundle (all checkers passed)` |
| iOS SwiftUI rules | PASS | `evidence/ios-swiftui-rules-color-final.log`: `All swiftui rules passed` |
| iOS localization rules | PASS | `evidence/ios-localization.log`: `All localization rules passed` |
| iOS coverage | PASS | `evidence/ios-coverage.log`: project-owned non-UI 87.71% (714/814); mapper 100% (30/30); SwiftUI/UI files excluded; Auth0 third-party target excluded when present |

The user instructed us to ignore lint and continue. The automatic Android quality gate nevertheless attempted `ktlintCheck detekt lintDebug` and reported KtLint/Detekt failures; the full-source and coverage checks pass. `lintDebug` did not produce a passing result. iOS SwiftLint was skipped. See `evidence/code-quality-exception.md`; no lint pass is claimed.

## Stage Notes

- Acceptance-test traceability passes for TC-01 on Android and iOS in evaluation mode.
- The complete iOS suite and both authenticated Home journey tests pass after updating the stale body-hidden assertions to the approved body-preview requirement.
- The user's lint exception is recorded explicitly; no lint pass is claimed.
