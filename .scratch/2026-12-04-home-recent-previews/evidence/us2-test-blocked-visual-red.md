# US-2 Test — Blocked on production Home UI assertions

Test is blocked on production UI contract failures. No production source was edited by the Tester.

## Android RED

- Command from `android/`: `./gradlew :app:testDebugUnitTest --rerun-tasks --tests 'com.example.notesapp.AppTabsStructureTest.populated' --tests 'com.example.notesapp.AppTabsStructureTest.emptyBody'`
- Result: exit 1; 2 tests, 2 failures (`populated`, `emptyBody`), both `AppTabsStructureTest.kt:145`.
- Failure: `required Home section label 'Notes' is missing; required static Home search row is missing; required static Home floating plus is missing`.
- JUnit: `android/app/build/test-results/testDebugUnitTest/TEST-com.example.notesapp.AppTabsStructureTest.xml`; console: `/private/tmp/us2-android-static-home-defect.log`.

## iOS RED

- Command from `ios/`: `xcodebuild -project NotesTakingAppiOS.xcodeproj -scheme NotesTakingAppiOS -destination 'platform=iOS Simulator,id=D3D6FFF4-004C-4541-BB09-1391776102CB' -derivedDataPath Build test -only-testing:NotesTakingAppiOSUITests/AppTabsStructureTests/testPopulated -only-testing:NotesTakingAppiOSUITests/AppTabsStructureTests/testEmptyBody`
- Result: exit 65; 2 tests, 2 failures (`AppTabsStructureTests.testPopulated`, `.testEmptyBody`), at `AppTabsStructureTests.swift:109` and `:157`.
- Failure: `XCTAssertTrue failed - the approved static Home floating plus is missing` in both states. The exact Notes heading, search row, and shared-fixture note body assertions passed.
- Result bundle: `ios/Build/Logs/Test/Test-NotesTakingAppiOS-2026.12.05_02-00-25-+0800.xcresult`; console: `/private/tmp/us2-ios-static-home-defect.log`.

Android captures already exist at `evidence/ui/UI-01.png` through `UI-06.png` (390×844). iOS production captures at the required 390×844 remain unavailable; enumerated Swiftshot devices do not include that viewport. No visual conformance decision is recorded. Do not mark T026 done or close Test pending the fresh Test-fix implementation, reruns, and user visual review.
