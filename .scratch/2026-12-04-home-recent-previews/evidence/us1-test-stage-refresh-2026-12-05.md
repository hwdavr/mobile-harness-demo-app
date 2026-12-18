# US-1 Test-stage refresh — 2026-12-05

## Runtime and acceptance results

- Android `emulator-5554`: `./gradlew :app:testDebugUnitTest --rerun-tasks` with the six `HomeViewModelTest` selectors for `sharedLoading`, `foldersNewestFirst`, `noFolders`, `sharedFailure`, `recursiveCounts`, and `zeroCount`, plus `NotesSessionIntegrationTest.testHomePreviewMapsSharedMixedItemsFromOneUnfilteredRequest` — exit 0. Six acceptance tests and one shared `/v1/items` integration test passed; 0 failures/errors/skips. JUnit reports: `us1-android-home-acceptance.xml` (6) and `us1-android-home-integration.xml` (1); command log: `us1-android-home-tests.log`.
- iOS Simulator `D3D6FFF4-004C-4541-BB09-1391776102CB`: `xcodebuild ... test` with six `-only-testing:` HomeViewModel Swift Testing selectors and `NotesSessionIntegrationTests/loadsMixedItems()` — exit 0, 7 tests passed. Log: `us1-ios-acceptance-integration.log`; result bundle: `ios/Build/Logs/Test/Test-NotesTakingAppiOS-2026.12.05_01-08-46-+0800.xcresult`.
- Android Home structure checks: `OnboardingStructureTest.testHomeLoadingTitles`, `testHomeLoadedTitles`, `testHomeEmptyTitles`, `testHomeTitleLoadError`, and `AppTabsStructureTest.home` — exit 0, 5 tests passed; reports `us1-android-home-onboarding-structure.xml` (4) and `us1-android-home-tab-structure.xml` (1), log `us1-android-home-structure.log`.
- iOS Home structure checks: `OnboardingStructureTests/testHomeSignedIn`, `testHomeLoadingTitles`, `testHomeLoadedTitles`, `testHomeTitleLoadError`, and `AppTabsStructureTests/testHome` — exit 0, 5 tests passed; log `us1-ios-home-structure.log`; result bundle `ios/Build/Logs/Test/Test-NotesTakingAppiOS-2026.12.05_01-04-23-+0800.xcresult`.

## Required gates

- Android and iOS assertion quality — exit 0; logs `us1-android-assertion-quality.log` and `us1-ios-assertion-quality.log`.
- `check-journey-registry.sh --platform android --run-all` — exit 0, 3/3 journeys passed on `emulator-5554`.
- `check-journey-registry.sh --platform ios --run-all` — exit 0, 3/3 journeys passed on iPhone 16 Simulator. Result bundle: `/Users/hwdavr/Library/Developer/Xcode/DerivedData/NotesTakingAppiOS-admogbusjwnypzfmqvgkodnacwui/Logs/Test/Test-NotesTakingAppiOS-2026.12.05_01-05-44-+0800.xcresult`.
- Acceptance traceability `--test US-1` and `--evaluate US-1` — exit 0, 6/6 rows on each platform. Logs: `us1-{android,ios}-traceability-{test,evaluate}.log`. `feature_list.json` now contains successful Android and iOS evidence for TC-US-1-01 through TC-US-1-06.
- TC-US-1-15 remains separately documented as manual in the onboarding-authentication scope; this refresh makes no automated Home-test claim for it.

## Receipt and scope notes

- `record-stage.py --slice US-1 --stage Test` recorded complete Android and iOS receipts after the passing `--test` traceability command. `record-stage.py --status` reports 10/23 stages and next `US-1 Update State`.
- The workflow hook ran its Code Quality Fix gate when the Android Test receipt was recorded and refreshed the Android Code Quality Fix receipt as complete; the iOS Code Quality Fix receipt remained current. No application production source was changed and no separate implementer stage was started.
- The common Skill interface was unavailable; the full `android/.agents/skills/android-testing/SKILL.md` and `ios/.agents/skills/ios-testing/SKILL.md` were read and followed. The complete platform suites were not rerun as part of this scoped refresh; coverage remains in the separate Code Quality Fix evidence.
