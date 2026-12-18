# US-1 iOS Test-fix rerun

## Runtime and command

- Device: `Sample Tabs Review 16e`, simulator device type `iPhone-16e`, iOS 26.5; viewport assertions confirmed 390 × 844 pt.
- Command: `set -o pipefail; xcodebuild -project NotesTakingAppiOS.xcodeproj -scheme NotesTakingAppiOS -destination 'platform=iOS Simulator,name=Sample Tabs Review 16e' -derivedDataPath Build test -enableCodeCoverage YES` from `ios/`.
- Result: exit 65. Swift Testing passed 41 tests in 5 suites. XCUITest passed 65 of 67 tests; 2 structural checks failed. Result bundle: `ios/Build/Logs/Test/Test-NotesTakingAppiOS-2026.12.04_23-59-30-+0800.xcresult`.
- Full output: `evidence/us-1-ios-xcodebuild-sample-tabs-review-16e-final.log`.

## Failures

- `NotesTakingAppiOSUITests.OnboardingStructureTests.testHomeLoadingTitles` and `testHomeSignedIn` both measured Recent Folders heading x = -9 pt against approved x = 16 pt. The Home tab measured x = -4 pt, width = 129.33 pt against approved x = 21 pt, width = 112.67 pt. Folders and Settings tab frames also differed from their approved x positions and 112.67 pt widths.
- The loading progress center passed at y = 458 pt. Home empty, loaded, error, and Home tab structure tests passed with the updated approved JSON geometry. The mismatch is confined to the loading/signed-in Home structural run; it is not resolved by changing those approved expectations.
- No production source was changed by the tester. The issue is reported for the implementer to address in the Home layout.

## Required gates

- Acceptance traceability: `bash harness/scripts/check-acceptance-test-traceability.sh --platform ios .scratch/2026-12-04-home-recent-previews --test US-1` — exit 0, 6/6 selected rows resolve.
- Assertion quality: `bash harness/scripts/check-test-assertions-quality.sh` from `ios/` — exit 0.
- Journey registry: `bash harness/scripts/check-journey-registry.sh --platform ios --run-all` — exit 0, 3/3 registered journeys pass.
- Non-UI coverage: `bash harness/scripts/check-coverage.sh Build/Logs/Test/Test-NotesTakingAppiOS-2026.12.04_23-59-30-+0800.xcresult` from `ios/` — exit 1, 8.82% (677/7,672), below the required 80%.
- Gate logs: `evidence/us-1-ios-gate-traceability.log`, `evidence/us-1-ios-gate-assertions.log`, `evidence/us-1-ios-gate-journey.log`, and `evidence/us-1-ios-gate-coverage.log`.
- TC-US-1-15 is manual per the user's clarification and was not executed by `xcodebuild`.

## Disposition

Test remains blocked. Do not advance to Code Quality Fix. The Home layout failures and the non-UI coverage shortfall both remain unresolved.
