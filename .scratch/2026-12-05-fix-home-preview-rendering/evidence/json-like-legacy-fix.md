# Post-review Fix — JSON-like Legacy Note Bodies

Date: 2026-12-05. User authorized the correction after reviewing the independent code-review finding.

## Regression Reproduction (before the mapper change)

The approved shared scenario `sharedContracts/test-scenarios/home-preview-rich-content.json` now includes legacy bodies `{"version":"draft"}` and `{"blocks":"draft"}`. Both are expected to remain visible as literal note text.

- Android command: `./gradlew :app:testDebugUnitTest --tests 'com.example.notesapp.NotesSessionIntegrationTest.homePreviewExtractsReadableBody'` — exit 1, 1 test failed at the complete repository-mapping assertion. Both expected JSON-like bodies were empty in the actual Home preview domain objects. Detailed XML at the time: `android/app/build/test-results/testDebugUnitTest/TEST-com.example.notesapp.NotesSessionIntegrationTest.xml`.
- iOS command: `xcodebuild test -project NotesTakingAppiOS.xcodeproj -scheme NotesTakingAppiOS -destination 'platform=iOS Simulator,id=D3D6FFF4-004C-4541-BB09-1391776102CB' -derivedDataPath Build -only-testing:NotesTakingAppiOSTests/NotesSessionIntegrationTests` — exit 65, 6 tests executed, 1 failed. `testHomePreviewExtractsReadableBody` received empty bodies for both JSON-like values. Result bundle: `ios/Build/Logs/Test/Test-NotesTakingAppiOS-2026.12.05_14-14-24-+0800.xcresult`.

## Correction

Both Data-layer mappers now parse JSON objects and recognize an editor document only when the root has a numeric `version` and a root `blocks` field. Supported version 1 with a blocks array is converted to paragraph text. Unsupported or malformed recognized envelopes still yield an empty preview. A malformed canonical versioned prefix remains suppressed if JSON parsing fails. Ordinary JSON-like legacy strings without the document signature are returned unchanged.

## GREEN Verification

| Check | Result |
|---|---|
| Android TC-01 repository integration | `./gradlew :app:testDebugUnitTest --tests 'com.example.notesapp.NotesSessionIntegrationTest.homePreviewExtractsReadableBody'` — exit 0, 1 test passed. |
| iOS TC-01 repository integration | `xcodebuild test ... -resultBundlePath Build/Logs/Test/HomePreviewTC01.xcresult -only-testing:NotesTakingAppiOSTests/NotesSessionIntegrationTests` — exit 0, 6 tests passed on iPhone 16e / iOS 26.5. |
| Android full-source rules | `bash harness/scripts/check-full-source-rules.sh` — all checkers passed. |
| iOS full-source rules and build | `bash harness/scripts/check-full-source-rules.sh` and simulator `xcodebuild build` — both exit 0. |
| Android debug build | `./gradlew assembleDebug` — exit 0. |
| Android coverage | Kover debug/release test suites and report passed; project-owned line coverage 83.14% (513/617); `HomePreviewContentMapper.kt` 100% (20/20). |
| iOS full unit/integration suite with coverage | `xcodebuild test ... -enableCodeCoverage YES -only-testing:NotesTakingAppiOSTests` — exit 0, 49 tests passed; project-owned non-UI coverage 81.74% (667/816); `HomePreviewContentMapper.swift` 100% (32/32). |
| Acceptance traceability | Android and iOS `check-acceptance-test-traceability.sh --evaluate` — exit 0 for TC-01 on both platforms. |
| Formatting diff check | Android and iOS `git diff --check` — exit 0. |

The initial iOS coverage run selected only the integration class and therefore reported 68.14% overall; the complete iOS unit/integration suite was then run and passed the 80% project threshold. The initial unprivileged Android build could not access the Gradle wrapper cache; the same build passed with access to that local cache. Lint remains skipped under the user's earlier instruction; no lint pass is claimed.

The review's other findings concern broader Home behavior and the review-workflow baseline mismatch. They were not changed by this targeted mapper correction and remain documented in `test_review.md` and `evaluator-rubric.md`.
