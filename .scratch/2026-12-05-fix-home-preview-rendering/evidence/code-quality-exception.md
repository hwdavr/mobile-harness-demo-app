# Code Quality Fix — User-Approved Lint Exception

**Status**: Non-lint checks passed; lint/static-lint checks skipped by explicit user instruction (“Ignore the lint check continue”). No lint pass is claimed.

## Android

- Build: `evidence/android-build.log` — `BUILD SUCCESSFUL`.
- Full source rules: `evidence/android-source-rules-final.log` — `PASS: full-source rules bundle (all checkers passed)` after the Home test updates.
- Unit tests: `./gradlew koverLog :app:koverXmlReportDebug` — `BUILD SUCCESSFUL`; debug and release test tasks passed after correcting stale Home assertions in `OnboardingStructureTest.kt`.
- Coverage: `bash harness/scripts/check-coverage.sh app/build/reports/kover/reportDebug.xml` — `PASS: coverage thresholds met`; non-UI coverage 83.12% (512/616), `HomePreviewContentMapper` 100% (19/19). UI rendering sources are excluded by the approved coverage filters.
- Dummy-code scan: no matches in Android app source, iOS app source, or shared contracts.
- Lint exception: the automatic `./gradlew ktlintCheck detekt lintDebug` gate was attempted and failed on existing/new test-source formatting and Detekt findings. The initial Kover attempt also exposed four obsolete Home assertions; those four tests now pass, and the complete Kover run succeeds. Lint findings remain unsuppressed and are not represented as passing.

## iOS

- Build: `evidence/ios-build-color-final.log` — `** BUILD SUCCEEDED **`.
- Full source rules: `evidence/ios-source-rules-color-final.log` — full source bundle passed; `evidence/ios-swiftui-rules-color-final.log` and `evidence/ios-localization.log` pass.
- Tests: `evidence/ios-full-final-summary.json` — 124 passed, 0 failed; focused post-color UI and Home journey checks also passed 11/11.
- Coverage: `evidence/ios-coverage.log` — non-UI coverage 87.71% (714/814); `HomePreviewContentMapper` 100% (30/30); UI and preview files excluded by default.
- Lint exception: SwiftLint was skipped under the same user instruction; no SwiftLint pass is claimed.

The Code Quality Fix stage is recorded complete with this explicit user-approved lint exception. Other passing build, rule, test, and coverage evidence remains independently referenced above.

## Post-review mapper-fix re-verification — 2026-12-05

- Android full-source rules passed; ./gradlew assembleDebug passed; Kover debug/release suites passed. Fresh coverage is 83.14% (513/617) project-owned non-UI, with HomePreviewContentMapper.kt at 100% (20/20).
- iOS full-source rules and simulator build passed; the full unit/integration suite passed 49/49. Fresh coverage is 81.74% (667/816) project-owned non-UI, with HomePreviewContentMapper.swift at 100% (32/32).
- A later Code Quality receipt attempt reran the combined Android KtLint/Detekt/lint gate and was rejected with KtLint test-source findings and 22 weighted Detekt issues. Log: evidence/stage-gates/-code-quality-fix-android.log. This remains skipped under the user's standing instruction; no lint/static-lint pass is claimed. The other checks above passed independently.
