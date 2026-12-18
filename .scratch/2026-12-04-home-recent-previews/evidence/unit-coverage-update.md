# Unit coverage update — Home recent previews

## Android

- Verification rerun after the source renames: `./gradlew testDebugUnitTest :app:koverXmlReportDebug ktlintCheck --offline` (cwd: `android`) — exit 0. JUnit XML totals are 123 tests, 0 failures, 0 errors, 0 skipped; KtLint passed. Kover report: `android/app/build/reports/kover/reportDebug.xml`.
- Coverage gate: `bash harness/scripts/check-coverage.sh app/build/reports/kover/reportDebug.xml` (cwd: `android`) — **82.58% (493/597), PASS**. Kover excludes Compose screen, component, and theme classes before producing XML; `check-coverage.sh` now prints that scope and rejects reports that contain those packages. UI ViewModel/navigation logic under `ui/` remains covered. The earlier baseline was 65.83% (393/597), so this work adds 100 covered lines (+16.75 percentage points).
- Android tab helpers and iOS design helpers, review previews, and tab test filenames/types no longer use the stale `Sample*` names; existing resource keys and UI test identifiers remain stable.
- Feature and touched classes: `HomeViewModel` 19/19 (100%); `DefaultNoteTitleRepository` 78/80 (97.50%); `NotesServiceKt` 18/18 (100%); `AndroidSessionStore` 53/53 (100%). The Android session-store unit tests use an in-memory test KeyStore provider while exercising the real store serialization and AES-GCM code; existing emulator journeys remain the real AndroidKeyStore boundary evidence.

## iOS

- Full unit-test target: `xcodebuild -project NotesTakingAppiOS.xcodeproj -scheme NotesTakingAppiOS -destination 'platform=iOS Simulator,name=iPhone 16' -derivedDataPath Build test -enableCodeCoverage YES -only-testing:NotesTakingAppiOSTests` — exit 0; **41 tests in 5 suites passed**. Result bundle: `ios/Build/Logs/Test/Test-NotesTakingAppiOS-2026.12.04_22-35-14-+0800.xcresult`.
- The approved unit-coverage scope excludes SwiftUI views, DesignSystem rendering components, review previews, and UI-test-only app composition. The checker validates all four path groups are present, reports 13 excluded source files for this result, and measures the remaining production logic.
- The same app target is 41.77% (975/2,334) before that scope filter; the reported 80.82% is explicitly non-UI unit coverage, not an all-source percentage.
- Coverage gate with changed-class floors: `ios/harness/scripts/check-coverage.sh Build/Logs/Test/Test-NotesTakingAppiOS-2026.12.04_22-35-14-+0800.xcresult --exclude-target Auth0 --min-file HomeViewModel.swift=90 --min-file DefaultNoteTitleRepository.swift=90` — **80.82% (628/777), PASS**. The report includes the third-party `Auth0` target, so this run excludes that observed dependency target while keeping app logic in scope. `HomeViewModel.swift` is 98.48% (65/66); `DefaultNoteTitleRepository.swift` is 91.67% (88/96).
- Coverage checker contract: `ios/harness/scripts/tests/coverage-contract-test.sh` — PASS. The actual result includes `Auth0` and does not include `SwiftMath`; approved iOS test and review guidance now uses explicit target exclusions only when the result contains that third-party target.

## Scope and remaining stage state

- Android and iOS coverage gates pass in the documented non-UI unit-test scope. UI behavior remains covered by simulator journeys and conformance checks, not counted as unit coverage.
- The feature's iOS Test stage remains blocked by its separately recorded replacement-install requirement for signed earlier/newer builds. This coverage update does not record or advance that stage.
