# US-1 iOS Test-fix rerun — green

## Runtime and full-suite result

- Simulator: `Sample Tabs Review 16e` (`D3D6FFF4-004C-4541-BB09-1391776102CB`), iPhone-16e, iOS 26.5, 390 × 844 pt.
- Command from `ios/`: `set -o pipefail; xcodebuild -project NotesTakingAppiOS.xcodeproj -scheme NotesTakingAppiOS -destination 'platform=iOS Simulator,id=D3D6FFF4-004C-4541-BB09-1391776102CB' -derivedDataPath Build test -enableCodeCoverage YES` — exit 0.
- Result bundle: `ios/Build/Logs/Test/Test-NotesTakingAppiOS-2026.12.05_00-15-14-+0800.xcresult`.
- Swift Testing: 41 tests in 5 suites passed. XCUITest: 67 tests passed, 0 failed. Total: 108 tests, 0 failures.
- Full log: `/private/tmp/us1-ios-full-rerun.log`.

## Geometry checks and scoped acceptance methods

- Targeted UI command from `ios/`: `set -o pipefail; xcodebuild -project NotesTakingAppiOS.xcodeproj -scheme NotesTakingAppiOS -destination 'platform=iOS Simulator,id=D3D6FFF4-004C-4541-BB09-1391776102CB' -derivedDataPath Build test -only-testing:NotesTakingAppiOSUITests/OnboardingStructureTests/testHomeLoadingTitles -only-testing:NotesTakingAppiOSUITests/OnboardingStructureTests/testHomeSignedIn` — exit 0, 2 tests passed, 0 failures. Result: `ios/Build/Logs/Test/Test-NotesTakingAppiOS-2026.12.05_00-14-41-+0800.xcresult`; log: `/private/tmp/us1-ios-targeted-rerun.log`.
- Both `testHomeLoadingTitles` and `testHomeSignedIn` passed again in the full suite.
- The six selected US-1 methods were run with Xcode Swift Testing selectors ending in `()` — exit 0, 6 tests passed, 0 failures. Result: `ios/Build/Logs/Test/Test-NotesTakingAppiOS-2026.12.05_00-27-19-+0800.xcresult`; log: `/private/tmp/us1-ios-acceptance-methods-filtered.log`.
- An initial selector attempt without `()` exited 0 but executed 0 tests; it is not counted as evidence. The subsequent parenthesized selectors executed all six methods.

## Required verification gates

- Traceability: `bash harness/scripts/check-acceptance-test-traceability.sh --platform ios .scratch/2026-12-04-home-recent-previews --test US-1` — exit 0, 6/6 rows. After adding per-row evidence, evaluation mode also passed: `bash harness/scripts/check-acceptance-test-traceability.sh --platform ios .scratch/2026-12-04-home-recent-previews --evaluate US-1` — exit 0, 6/6 rows.
- Assertion quality: `bash harness/scripts/check-test-assertions-quality.sh` from `ios/` — exit 0.
- Journey registry: `bash harness/scripts/check-journey-registry.sh --platform ios --run-all` — exit 0, 3/3 registered journeys passed.
- Non-UI coverage: `bash harness/scripts/check-coverage.sh Build/Logs/Test/Test-NotesTakingAppiOS-2026.12.05_00-15-14-+0800.xcresult --exclude-target Auth0` from `ios/` — exit 0, 87.00% (676/777). The `Auth0` target appears in the result and was explicitly excluded as directed.
- TC-US-1-15 is manual per the user's clarification; this xcodebuild run does not claim it.
- Skill interface: no Skill invocation tool was available. Read `.agents/skills/ios-testing/SKILL.md` and `ios/.agents/skills/ios-ui-test/SKILL.md` in full and followed them.

## Disposition

The two previously failing Home geometry checks now pass. Test-stage gates pass; this evidence does not advance Code Quality Fix or change the slice status.
