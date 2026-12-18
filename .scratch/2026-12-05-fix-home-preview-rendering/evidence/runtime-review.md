# Independent Review — Runtime Verification

Date: 2026-12-05 (Asia/Singapore)
Feature: `fix-home-preview-rendering` — Android and iOS

## Executed Checks

| Platform | Command / evidence | Result |
|---|---|---|
| Android JVM | From `android/`: `./gradlew testDebugUnitTest --rerun-tasks` | Exit 0; 142 tests, 0 failures, 0 errors, 0 skipped. XML reports are under `android/app/build/test-results/testDebugUnitTest/`. |
| Android emulator boundary | `ANDROID_SERIAL=emulator-5554 bash harness/scripts/run-android-instrumented-tests.sh --class com.example.notesapp.HomePreviewBoundaryTest#folderPreviewCardsHaveConsistentHeightOnDevice` | Exit 0; 1 test passed. XML: `android/.qa-artifacts/android-instrumented/20261205T053607Z-16746/TEST-com.example.notesapp.HomePreviewBoundaryTest_folderPreviewCardsHaveConsistentHeightOnDevice.xml`. |
| Android authenticated Home journey | `ANDROID_SERIAL=emulator-5554 bash harness/scripts/run-android-instrumented-tests.sh --class com.example.notesapp.AuthenticatedHomeJourneyTest#testNoteManagementDisplayAvailableNoteTitles` | Exit 0; 1 test passed and production app remains installed. XML: `android/.qa-artifacts/android-instrumented/20261205T053626Z-16896/TEST-com.example.notesapp.AuthenticatedHomeJourneyTest_testNoteManagementDisplayAvailableNoteTitles.xml`. |
| iOS simulator integration/unit | `xcodebuild test -project NotesTakingAppiOS.xcodeproj -scheme NotesTakingAppiOS -destination 'platform=iOS Simulator,id=D3D6FFF4-004C-4541-BB09-1391776102CB' -derivedDataPath Build -only-testing:NotesTakingAppiOSTests` | Exit 0; 49 tests passed across 5 suites. Result: `ios/Build/Logs/Test/Test-NotesTakingAppiOS-2026.12.05_13-35-34-+0800.xcresult`. |
| iOS simulator UI | Same `xcodebuild test` destination and derived data path, with `-only-testing:NotesTakingAppiOSUITests/AppTabsStructureTests -only-testing:NotesTakingAppiOSUITests/AuthenticatedHomeJourneyTests/testNoteManagementDisplayAvailableNoteTitles` | Exit 0; 11 tests passed (10 structure cases plus the authenticated Home journey). Result: `ios/Build/Logs/Test/Test-NotesTakingAppiOS-2026.12.05_13-36-28-+0800.xcresult`. |

The Android emulator boundary case confirms equal 96 × 103 dp folder cards, visible compact counts, and exact accessible counts. The authenticated journey confirms real note title/body excerpts through production Home entry. The iOS UI suite confirms folder geometry, counts, Home states, and the corresponding authenticated journey on the simulator.

## Approved Visual Conformance

- User approval is recorded for all six Android and all six iOS states in `ui_verification.android.json` and `ui_verification.ios.json`.
- `check-ui-verification-artifact.sh` passed for each report.
- `check-visual-evidence-contract.sh --platform android ... --evaluate` and the iOS equivalent both passed; each state has an approved review and structural check.
- The required Skill invocation interface is unavailable in this session. The approved conformance artifacts and required gates were checked directly; no Skill invocation is claimed.

## Environment and Provenance

The initial unprivileged Xcode attempt could not access the local simulator/cache. The initial Android instrumentation attempt could not open ADB. Both were rerun with access to the already-authorized local simulator/emulator services and passed. Code-review report `code_review.md` records its earlier failed environment attempts; the successful executions above are later Stage 4 evidence and do not alter that report's source finding.

## Review Disposition

Runtime checks pass for the tested device configurations. They do not invalidate the code-review finding that JSON-like legacy plain text can be mistaken for a document envelope, nor the test-review observations about broader unchanged parent-feature behaviors that lack explicit production-boundary assertions.
