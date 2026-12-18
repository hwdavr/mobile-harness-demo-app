# Test Plan — Sample tab experience

**Feature ID**: `sample-tabs`
**Workspace**: `.scratch/2026-11-30-sample-tabs/`

## Rule Applicability Test Mapping

Canonical decisions: [`implementation-plan.md#rule-applicability`](implementation-plan.md#rule-applicability).

| Required Rule ID | Planned verification |
|---|---|
| ARCH | Full source rules and review layer ownership. |
| IMPL | TC-01–TC-05 and review that secondary actions have no handlers. |
| TEST | Unit tests, production journey, coverage and full gates. |
| SUI | UI-01–UI-03 review captures and structure; accessibility semantics. |
| L10N | Full source localization checks and review resource keys. |
| NAV | TC-02, TC-03 and Production Journey Boundary. |

## Acceptance Test Cases

Each test is maintained regression on both platforms. Android methods live in `android/app/src/androidTest/java/com/example/notesapp/SampleTabsJourneyTest.kt`; iOS methods live in `ios/NotesTakingAppiOSUITests/SampleTabsJourneyTests.swift`. Scoped commands below run from the respective app root. All scenarios: `N/A — no API`.

| Test ID | Covers AC | Test layer | Test file and method | Shared scenario(s) | Setup and action | Required assertions | Exact command |
|---|---|---|---|---|---|---|---|
| TC-01 | AC-001 | Instrumented UI | `SampleTabsJourneyTest#launchShowsHome`, `SampleTabsJourneyTests/testLaunchShowsHome` | N/A — no API | Launch shipped app | Home content visible and Home selected | Android: `ANDROID_SERIAL=<device> bash harness/scripts/run-android-instrumented-tests.sh --class com.example.notesapp.SampleTabsJourneyTest`; iOS: `xcodebuild test -project NotesTakingAppiOS.xcodeproj -scheme NotesTakingAppiOS -destination 'platform=iOS Simulator,name=iPhone 16' -only-testing:NotesTakingAppiOSUITests/SampleTabsJourneyTests` |
| TC-02 | AC-002 | Instrumented UI | `SampleTabsJourneyTest#switchTabsAndReturn`, `SampleTabsJourneyTests/testSwitchTabsAndReturn` | N/A — no API | Launch, select Folders, Settings, then Home | Each matching screen and selected state visible | Same scoped commands as TC-01 |
| TC-03 | AC-003 | Instrumented UI | `SampleTabsJourneyTest#reselectCurrentTab`, `SampleTabsJourneyTests/testReselectCurrentTab` | N/A — no API | Launch and reselect Home | Home remains visible and selected | Same scoped commands as TC-01 |
| TC-04 | AC-004 | Instrumented UI | `SampleTabsJourneyTest#sampleContentIsVisible`, `SampleTabsJourneyTests/testSampleContentIsVisible` | N/A — no API | Visit all three tabs | Appropriate fixed content visible on each | Same scoped commands as TC-01 |
| TC-05 | AC-005 | Instrumented UI | `SampleTabsJourneyTest#secondaryContentIsNotInteractive`, `SampleTabsJourneyTests/testSecondaryContentIsNotInteractive` | N/A — no API | Visit sample content on all tabs | Sample rows have no clickable or enabled action semantics | Same scoped commands as TC-01 |

## Acceptance Test Cases — android

| Test ID | Covers AC | Test layer | Test file and method | Shared scenario(s) | Setup and action | Required assertions | Exact command |
|---|---|---|---|---|---|---|---|
| TC-01 | AC-001 | Instrumented UI | `app/src/androidTest/java/com/example/notesapp/SampleTabsJourneyTest.kt#launchShowsHome` | N/A — no API | Launch app | Home selected | `ANDROID_SERIAL=emulator-5554 bash harness/scripts/run-android-instrumented-tests.sh --class com.example.notesapp.SampleTabsJourneyTest` |
| TC-02 | AC-002 | Instrumented UI | `app/src/androidTest/java/com/example/notesapp/SampleTabsJourneyTest.kt#switchTabsAndReturn` | N/A — no API | Select each tab and return | Matching tab and content visible | `ANDROID_SERIAL=emulator-5554 bash harness/scripts/run-android-instrumented-tests.sh --class com.example.notesapp.SampleTabsJourneyTest` |
| TC-03 | AC-003 | Instrumented UI | `app/src/androidTest/java/com/example/notesapp/SampleTabsJourneyTest.kt#reselectCurrentTab` | N/A — no API | Reselect Home | Home remains selected | `ANDROID_SERIAL=emulator-5554 bash harness/scripts/run-android-instrumented-tests.sh --class com.example.notesapp.SampleTabsJourneyTest` |
| TC-04 | AC-004 | Instrumented UI | `app/src/androidTest/java/com/example/notesapp/SampleTabsJourneyTest.kt#sampleContentIsVisible` | N/A — no API | Inspect each tab | Representative sample content visible | `ANDROID_SERIAL=emulator-5554 bash harness/scripts/run-android-instrumented-tests.sh --class com.example.notesapp.SampleTabsJourneyTest` |
| TC-05 | AC-005 | Instrumented UI | `app/src/androidTest/java/com/example/notesapp/SampleTabsJourneyTest.kt#secondaryContentIsNotInteractive` | N/A — no API | Inspect sample rows | Sample rows expose no action | `ANDROID_SERIAL=emulator-5554 bash harness/scripts/run-android-instrumented-tests.sh --class com.example.notesapp.SampleTabsJourneyTest` |

## Acceptance Test Cases — ios

| Test ID | Covers AC | Test layer | Test file and method | Shared scenario(s) | Setup and action | Required assertions | Exact command |
|---|---|---|---|---|---|---|---|
| TC-01 | AC-001 | Instrumented UI | `NotesTakingAppiOSUITests/SampleTabsJourneyTests.swift#testLaunchShowsHome` | N/A — no API | Launch app | Home selected | `xcodebuild test -project NotesTakingAppiOS.xcodeproj -scheme NotesTakingAppiOS -destination 'platform=iOS Simulator,name=iPhone 16' -only-testing:NotesTakingAppiOSUITests/SampleTabsJourneyTests` |
| TC-02 | AC-002 | Instrumented UI | `NotesTakingAppiOSUITests/SampleTabsJourneyTests.swift#testSwitchTabsAndReturn` | N/A — no API | Select each tab and return | Matching tab and content visible | `xcodebuild test -project NotesTakingAppiOS.xcodeproj -scheme NotesTakingAppiOS -destination 'platform=iOS Simulator,name=iPhone 16' -only-testing:NotesTakingAppiOSUITests/SampleTabsJourneyTests` |
| TC-03 | AC-003 | Instrumented UI | `NotesTakingAppiOSUITests/SampleTabsJourneyTests.swift#testReselectCurrentTab` | N/A — no API | Reselect Home | Home remains selected | `xcodebuild test -project NotesTakingAppiOS.xcodeproj -scheme NotesTakingAppiOS -destination 'platform=iOS Simulator,name=iPhone 16' -only-testing:NotesTakingAppiOSUITests/SampleTabsJourneyTests` |
| TC-04 | AC-004 | Instrumented UI | `NotesTakingAppiOSUITests/SampleTabsJourneyTests.swift#testSampleContentIsVisible` | N/A — no API | Inspect each tab | Representative sample content visible | `xcodebuild test -project NotesTakingAppiOS.xcodeproj -scheme NotesTakingAppiOS -destination 'platform=iOS Simulator,name=iPhone 16' -only-testing:NotesTakingAppiOSUITests/SampleTabsJourneyTests` |
| TC-05 | AC-005 | Instrumented UI | `NotesTakingAppiOSUITests/SampleTabsJourneyTests.swift#testSecondaryContentIsNotInteractive` | N/A — no API | Inspect sample rows | Sample rows expose no action | `xcodebuild test -project NotesTakingAppiOS.xcodeproj -scheme NotesTakingAppiOS -destination 'platform=iOS Simulator,name=iPhone 16' -only-testing:NotesTakingAppiOSUITests/SampleTabsJourneyTests` |

## Layer Selection

| Layer | Included | Reason |
|---|---|---|
| Unit tests | Yes | Maintained selection state and reselect behavior on both platforms. |
| Integration tests | No | No data or service boundary. |
| On-device UI tests | Yes | Maintained production-entry navigation and UI semantics. |
| Ephemeral exploration | No | No separate exploratory scope. |

## Production Journey Boundary — android

- Test file: `app/src/androidTest/java/com/example/notesapp/SampleTabsJourneyTest.kt`
- Test method: `switchTabsAndReturn`
- Production entry point: `MainActivity`
- User actions: tap stable Home, Folders and Settings identifiers through the app UI.
- Return boundary: select Folders, then Settings, then return to Home via the Home tab.
- Post-return assertion: visible Home sample content and selected Home tab.
- Register the journey in `docs/product/journey-registry.yaml`, then execute the platform journey registry gate.

## Production Journey Boundary — ios

- Test file: `NotesTakingAppiOSUITests/SampleTabsJourneyTests.swift`
- Test method: `testSwitchTabsAndReturn`
- Production entry point: `XCUIApplication().launch()`
- User actions: tap stable Home, Folders and Settings identifiers through the app UI.
- Return boundary: select Folders, then Settings, then return to Home via the Home tab.
- Post-return assertion: visible Home sample content and selected Home tab.
- Register the journey in `docs/product/journey-registry.yaml`, then execute the platform journey registry gate.

## UI State Verification — android

| Stage ID | Review capture (test#method) | Structural check (test#method) | Command |
|---|---|---|---|
| UI-01 | `app/src/test/java/com/example/notesapp/roborazzi/SampleTabsReviewCaptureTest.kt#home` | `app/src/test/java/com/example/notesapp/SampleTabsStructureTest.kt#home` | `./gradlew testDebugUnitTest -Proborazzi.test.record=true --tests "com.example.notesapp.roborazzi.SampleTabsReviewCaptureTest" --tests "com.example.notesapp.SampleTabsStructureTest"` |
| UI-02 | `app/src/test/java/com/example/notesapp/roborazzi/SampleTabsReviewCaptureTest.kt#folders` | `app/src/test/java/com/example/notesapp/SampleTabsStructureTest.kt#folders` | `./gradlew testDebugUnitTest -Proborazzi.test.record=true --tests "com.example.notesapp.roborazzi.SampleTabsReviewCaptureTest" --tests "com.example.notesapp.SampleTabsStructureTest"` |
| UI-03 | `app/src/test/java/com/example/notesapp/roborazzi/SampleTabsReviewCaptureTest.kt#settings` | `app/src/test/java/com/example/notesapp/SampleTabsStructureTest.kt#settings` | `./gradlew testDebugUnitTest -Proborazzi.test.record=true --tests "com.example.notesapp.roborazzi.SampleTabsReviewCaptureTest" --tests "com.example.notesapp.SampleTabsStructureTest"` |

## UI State Verification — ios

| Stage ID | Review capture (test#method) | Structural check (test#method) | Command |
|---|---|---|---|
| UI-01 | `NotesTakingAppiOS/ReviewPreviews/SampleTabsReviewPreviews.swift#sample-home-selected` | `NotesTakingAppiOSUITests/SampleTabsStructureTests.swift#testHome` | `swiftshot run --project NotesTakingAppiOS.xcodeproj --scheme NotesTakingAppiOS --devices "iPhone 16e" --previews "sample-home-selected" --output /private/tmp/sample-tabs-swiftshot` and `xcodebuild test -project NotesTakingAppiOS.xcodeproj -scheme NotesTakingAppiOS -destination 'platform=iOS Simulator,name=iPhone 16e' -only-testing:NotesTakingAppiOSUITests/SampleTabsStructureTests` |
| UI-02 | `NotesTakingAppiOS/ReviewPreviews/SampleTabsReviewPreviews.swift#sample-folders-selected` | `NotesTakingAppiOSUITests/SampleTabsStructureTests.swift#testFolders` | `swiftshot run --project NotesTakingAppiOS.xcodeproj --scheme NotesTakingAppiOS --devices "iPhone 16e" --previews "sample-folders-selected" --output /private/tmp/sample-tabs-swiftshot` and `xcodebuild test -project NotesTakingAppiOS.xcodeproj -scheme NotesTakingAppiOS -destination 'platform=iOS Simulator,name=iPhone 16e' -only-testing:NotesTakingAppiOSUITests/SampleTabsStructureTests` |
| UI-03 | `NotesTakingAppiOS/ReviewPreviews/SampleTabsReviewPreviews.swift#sample-settings-selected` | `NotesTakingAppiOSUITests/SampleTabsStructureTests.swift#testSettings` | `swiftshot run --project NotesTakingAppiOS.xcodeproj --scheme NotesTakingAppiOS --devices "iPhone 16e" --previews "sample-settings-selected" --output /private/tmp/sample-tabs-swiftshot` and `xcodebuild test -project NotesTakingAppiOS.xcodeproj -scheme NotesTakingAppiOS -destination 'platform=iOS Simulator,name=iPhone 16e' -only-testing:NotesTakingAppiOSUITests/SampleTabsStructureTests` |

## Test Cases

### Selection state — Unit

| ID | Given | When | Then |
|---|---|---|---|
| U1 | Fresh state | Read selection | Home selected |
| U2 | Home selected | Select Folders, Settings, Home | Each selection matches the requested tab |
| U3 | Home selected | Select Home again | Selection remains Home |

1. Construct a fresh state owner on each platform.
2. Perform the event for the relevant case.
3. Assert the exposed selection; no UI callbacks are substituted for the production journey.

### TC-01–TC-05 — Production UI

1. Launch the shipped app on the declared device.
2. Execute the launch, selection, reselect or content inspection described in the acceptance table using stable identifiers.
3. Assert the corresponding visible selection, content, content or disabled-action semantics independently for each case.

## Shared JSON Scenarios

None — no API.

## Coverage Targets

| Scope | Minimum |
|---|---|
| Overall project | ≥ 80% line coverage |
| New ViewModel classes | ≥ 90% line coverage |
| UI screens | excluded |

## Verification Commands

Run each platform's full source, build, unit, coverage and device gates from its `AGENTS.md`; execute the scoped tests above and the common journey registry checks. Missing runtimes, tests or coverage evidence are blocked, never passing.
