# Android Test Evidence — US-1

## Scope and runtime decision

- Selected acceptance IDs: `TC-US-1-01` through `TC-US-1-06` from `test-plan.md#US-1`.
- The Skill interface was unavailable; followed the full `android/.agents/skills/android-testing/SKILL.md`, `android/.agents/skills/android-unit-test/SKILL.md`, `android/.agents/rules/testing-strategy.md`, `android/.agents/rules/testing-runtime-evidence.md`, and shared `TEST`, `TEST-PRACTICES`, `RUNTIME-EVIDENCE`, and shared-scenario guidance directly.
- Android uses JVM/Robolectric tests because this slice declares no platform-bound boundary or production journey; Compose semantics verify the visible loading, empty-folder, error/retry, and count labels.
- API integration runs the shipped Retrofit service and `DefaultNoteTitleRepository` against a local MockWebServer with the shared `home-preview-items.json` response. It verifies one unfiltered request and the mapped folder order, names, and recursive counts.

## Results

| Verification | Command | Result | Evidence |
|---|---|---|---|
| Acceptance, integration, repository and affected Home structure tests | `(cd android && ./gradlew :app:testDebugUnitTest --tests 'com.example.notesapp.HomeViewModelTest' --tests 'com.example.notesapp.NotesSessionIntegrationTest' --tests 'com.example.notesapp.DefaultNoteTitleRepositoryTest' --tests 'com.example.notesapp.OnboardingStructureTest')` | Exit 0; 41 tests, 0 failures/errors/skips (6 HomeViewModel, 5 NotesSessionIntegration, 14 DefaultNoteTitleRepository, 16 OnboardingStructure) | `android/app/build/test-results/testDebugUnitTest/TEST-com.example.notesapp.HomeViewModelTest.xml`, `TEST-com.example.notesapp.NotesSessionIntegrationTest.xml`, `TEST-com.example.notesapp.DefaultNoteTitleRepositoryTest.xml`, `TEST-com.example.notesapp.OnboardingStructureTest.xml` |
| Acceptance traceability | `bash harness/scripts/check-acceptance-test-traceability.sh --platform android .scratch/2026-12-04-home-recent-previews --test US-1` | Exit 0; all 6 rows resolve to test methods and shared scenarios | `evidence/stage-receipts.jsonl` |
| Test assertion quality | `(cd android && bash harness/scripts/check-test-assertions-quality.sh)` | Exit 0; 16 test files scanned, 0 violations | `evidence/test-assertions-quality-android.log` |
| Registered Android journeys | `ANDROID_SERIAL=emulator-5554 bash harness/scripts/check-journey-registry.sh --platform android --run-all` | Exit 0; 3 instrumented journeys passed on emulator `emulator-5554` | `.qa-artifacts/android-instrumented/20261204T131357Z-17447/TEST-com.example.notesapp.SampleTabsJourneyTest_switchTabsAndReturn_com.example.notesapp.AccountJourneyTe-sha256-7defc57c59cb83e7.xml`; matching `.log` |
| Automatically triggered Code Quality Fix gate | `python3 harness/scripts/record-stage.py .scratch/2026-12-04-home-recent-previews --slice US-1 --stage Test --platform android -- <traceability command>` triggered workflow gate | Non-passing: source KtLint errors remain; release unit tests report 44 failures caused by Robolectric failing to resolve `androidx.activity.ComponentActivity`; Kover is 65.54% (388/592), below 80%. `detekt` and full-source rules passed in this run. This belongs to the next stage and needs implementer/harness follow-up. | `evidence/stage-gates/us-1-code-quality-fix-android.log`; `android/app/build/reports/tests/testReleaseUnitTest/TEST-com.example.notesapp.HomeViewModelTest.xml` |

## Coverage of planned acceptance rows

- `sharedLoading`: holds a pending preview load and asserts one visible loading indicator.
- `foldersNewestFirst`: consumes shared expected folders and fixture timestamps; verifies newest-first order and actual names.
- `noFolders`: verifies the empty-folder message is visible and folder preview cards are absent.
- `sharedFailure`: verifies one shared error and one Retry action.
- `recursiveCounts`: verifies shared recursive counts and visible singular/plural count labels.
- `zeroCount`: verifies zero remains in the loaded folder state and renders the localized plural quantity.
- `NotesSessionIntegrationTest.testHomePreviewMapsSharedMixedItemsFromOneUnfilteredRequest`: verifies a single `GET /v1/items` with no query and maps the shared mixed hierarchy through the shipped service/repository.

## Missing evidence and limitations

- US-1 has no declared production-entry journey or platform-bound test. No US-1-only on-device boundary is claimed. The registered regression journeys passed; the HomeViewModel assertions use Robolectric/Compose semantics.
- `requires_visual_verification` is false for US-1, so no Pen-frame capture or visual approval was part of this stage. The user-approved design lint waiver remains distinct from a lint pass; `design/promoted-check.log` records 411 findings.
- The Test receipt is recorded. The following Code Quality Fix gate remains non-passing for the reasons above; no coverage pass is claimed. Its KtLint findings are in production sources, which this tester did not edit.
