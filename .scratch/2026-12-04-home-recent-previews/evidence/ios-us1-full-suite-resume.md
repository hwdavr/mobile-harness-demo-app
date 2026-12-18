# US-1 iOS Test resume — 2026-12-04

The user explicitly unblocked TC-US-1-15 and clarified it is manually verified. The iOS UI-test source now documents that status and no longer throws the former automated `UITestBlocked` placeholder. TC-US-1-15 was not executed by either automated full-suite run and is not counted as an automated pass.

Stage-skill interface: no Skill tool was exposed; the full `ios-testing` skill and its selected iOS unit/UI testing guidance were read from disk and followed.

## Full-suite runs

- Approved command: `xcodebuild -project NotesTakingAppiOS.xcodeproj -scheme NotesTakingAppiOS -destination 'platform=iOS Simulator,name=iPhone 16' -derivedDataPath Build test -enableCodeCoverage YES` (run from `ios/`). Result: `TEST FAILED`; 41 Swift Testing tests passed and 67 XCUITests ran with 19 failures, all exact 390×844 assertions on the 393 pt wide iPhone 16 viewport. The process output was piped to `tee` without `pipefail`, so the shell pipeline returned 0; the xcodebuild test outcome is non-passing. Log: `evidence/us1-ios-full-suite-unblocked.log`. Result bundle: `ios/Build/Logs/Test/Test-NotesTakingAppiOS-2026.12.04_23-18-03-+0800.xcresult`.
- Follow-up using the plan's UI verification device: `xcodebuild -project NotesTakingAppiOS.xcodeproj -scheme NotesTakingAppiOS -destination 'platform=iOS Simulator,name=iPhone 16e' -derivedDataPath Build test -enableCodeCoverage YES` (run from `ios/`). Result: `TEST FAILED`; 41 Swift Testing tests passed and 67 XCUITests ran with 4 failures. The 16e viewport resolved the 390×844 device-size assertions, but these structural assertions failed: `AppTabsStructureTests.testHome` could not find `home_notes_heading`; `OnboardingStructureTests.testHomeEmptyTitles` measured the empty-message centre at x=64.33/y=190.33 vs design x=195/y=423; `testHomeLoadedTitles` measured the Notes heading at y=152.5 vs 235 and grid at y=190.33 vs 273; `testHomeLoadingTitles` measured progress centre y=524 vs 421. Other UI cases passed. Log: `evidence/us1-ios-full-suite-iphone16e.log`. Result bundle: `ios/Build/Logs/Test/Test-NotesTakingAppiOS-2026.12.04_23-25-09-+0800.xcresult`.
- Coverage on the latest full-suite result passes at 87.00% (676/777) project-owned non-UI lines. Log: `evidence/us1-ios-full-suite-coverage-unblocked.log`.

## Required gates

- iOS acceptance traceability: PASS, all 6 selected US-1 rows resolve; `evidence/us1-ios-traceability-unblocked.log`.
- iOS assertion quality: PASS; `evidence/us1-ios-assertion-quality-unblocked.log`.
- iOS registered journey `--run-all`: PASS, 3 journeys / 3 tests, 0 failures; `evidence/us1-ios-journey-registry-unblocked.log`. Result bundle: `/Users/hwdavr/Library/Developer/Xcode/DerivedData/NotesTakingAppiOS-admogbusjwnypzfmqvgkodnacwui/Logs/Test/Test-NotesTakingAppiOS-2026.12.04_23-33-58-+0800.xcresult`.

## Result

Test remains **Blocked**. The former TC-US-1-15 prerequisite is cleared per the user's manual-verification clarification, and no automation pass is claimed for it. The approved full iOS suite does not pass: the iPhone 16 run has 19 viewport assertion failures, while the iPhone 16e run has 4 structural conformance failures. The failure details are reported to the implementer; no later stage is recorded.
