# Platform Capability Matrix

## Scope

- Feature/slice: `fix-home-preview-rendering` (single-change bug fix)
- Platform: Android and iOS
- Platform boundary: Native text measurement and layout in the production Home UI
- Minimum API: Android API 24; iOS deployment target 18.0
- Target API: Android target SDK 34; current Xcode iOS simulator SDK
- Single resource owner: The native Home screen owns folder-card text measurement and geometry
- Input/output contract: Deterministic folder names and note counts render as one-line labels inside equal-size cards

## Runtime Matrix

| Runtime/API | Capability under test | Required behavior | Test ID / exact command | Environment evidence | Status |
|---|---|---|---|---|---|
| Android API 33 emulator | Compose text measurement, localized compact counts, and 96 × 103 dp folder-card bounds | A wrapping title stays on one line; a 1,234-note folder shows `1.2K notes` in English while accessibility exposes `1,234 notes`; every visible folder card has the approved uniform geometry. | UI-02 — `ANDROID_SERIAL="$ANDROID_SERIAL" bash harness/scripts/run-android-instrumented-tests.sh --class com.example.notesapp.HomePreviewBoundaryTest#folderPreviewCardsHaveConsistentHeightOnDevice` | `evidence/android-device-boundary.log`: `sdk_gphone64_arm64`, API 33, `TEST_COUNT=1`, runner exit 0; app and test package installed. | Verified |
| iPhone 16e simulator, iOS 26.5 | SwiftUI text measurement, localized compact counts, and folder-card bounds | A wrapping title stays on one line; a 1,234-note folder shows `1.2K notes` in English while accessibility exposes `1,234 notes`; every visible folder card has the approved uniform geometry. | UI-02 — `xcodebuild test -project NotesTakingAppiOS.xcodeproj -scheme NotesTakingAppiOS -destination 'platform=iOS Simulator,id=D3D6FFF4-004C-4541-BB09-1391776102CB' -derivedDataPath Build -only-testing:NotesTakingAppiOSUITests/AppTabsStructureTests/testFolderPreviewCardsHaveConsistentHeight` | `evidence/ios-folder-boundary.log` and `ios/Build/Logs/Test/HomePreviewUI02.xcresult`: iPhone 16e / iOS 26.5, one test passed, zero failures. | Verified |

## Real Platform Boundary Test

- Required: Yes on both platforms.
- Test IDs: UI-02.
- Instrumented test files: `android/app/src/androidTest/java/com/example/notesapp/HomePreviewBoundaryTest.kt`; `ios/NotesTakingAppiOSUITests/AppTabsStructureTests.swift`.
- Real-platform signal: Android `HomeScreen` hosted by `ComponentActivity`; iOS `XCUIApplication` launches the production Home tab.
- Exact commands: Android and iOS commands from the Runtime Matrix.
- Fixture/data source: Deterministic folder values including a 1,234-note folder; iOS uses the signed-in UI test's local Notes fixture, with no live backend.
- Assertion: All measured folder-card bounds have equal height and match 96 × 103 dp/pt; title labels remain one line and expose full accessible names; the count displays compactly and exposes its full localized value to accessibility.

## Unsupported Environment Policy

- Policy: `fail_loudly`.
- Missing environment result: non-zero command or `Blocked`.
- Explicit fallback for a genuinely unsupported API: None; the change uses supported native text/layout behavior.
- Evidence owner: Android and iOS Testing stage.
