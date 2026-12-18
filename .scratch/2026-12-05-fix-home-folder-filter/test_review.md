# Test Review — fix-home-folder-filter

Independent review (bug-fixing Stage 7) by a fresh evaluator that did not implement or test the change. Unscored.

## Review Scope and Evidence Provenance

| Item | Value |
|---|---|
| Feature / slice | `fix-home-folder-filter` — Home All Notes card and folder note filter (bug-fixing lane, single change) |
| Current commit | common `98edb7c`; android `52f43c5` (HEAD); ios `3ed54d5` (HEAD; app sources identical to `ec060cf`, the later commit changes only `.agents/` and `harness/`) |
| Reviewed range | android `40fb01c..52f43c5` (Bug Context receipt `app_commit` 40fb01c; RED `2893380`, fix `5c55272`, quality `52f43c5`); ios `2e4acb8..ec060cf` (RED `34ca059`, fix `4dffc4e`, quality `f345966`/`ec060cf`). Both ranges also contain `b036a1d` / `1a12cd0` (approved change `home-selected-folder-border-title`) and test/lint repairs owned by `android-device-tests` and `lint-gates-green`; those are reviewed only where they touch this fix's behavior. |
| Baselines reviewed | `implementation-plan.md` (approved Fix Plan, Rule Applicability, Decisions 1–6), `test-plan.md`, `UI_contract.md`, `summary.md`, `ui_verification.android.json`, `ui_verification.ios.json`, `evidence/stage-receipts.jsonl`, `evidence/red-*.log`, `docs/product/requirements/home-tab.md` (FR-001/AC-001, FR-002/AC-004, AC-024, AC-026–AC-028). No `intent.md`, `design.md`, or `specs/` — not required for this bug-fixing workspace. |
| Changed production files reviewed | android: `DefaultNoteTitleRepository.kt`, `NoteTitle.kt`, `HomeViewModel.kt`, `HomeScreen.kt`, `MainTabsScreen.kt`, `MainActivity.kt`, `AppColors.kt`, `strings.xml`, `HomePreviewContentMapper.kt` (lint refactor). ios: `DefaultNoteTitleRepository.swift`, `NoteTitle.swift`, `HomeViewModel.swift`, `HomeScreen.swift`, `MainTabsScreen.swift`, `AppColors.swift`, `Localizable.xcstrings`, `HomeFolderFilterReviewPreviews.swift`. |
| Changed test files reviewed | android: `HomeFolderFilterJourneyTest.kt`, `NotesSessionIntegrationTest.kt`, `HomeViewModelTest.kt`, `HomeNotesHeadingStructureTest.kt`, `AuthenticatedHomeJourneyTest.kt`, `roborazzi/HomeFolderFilterReviewCaptureTest.kt`. ios: `AuthenticatedHomeJourneyTests+FolderFilter.swift`, `AuthenticatedHomeJourneyTests.swift`, `NotesSessionIntegrationTests.swift`, `HomeViewModelTests+HomeState.swift`. |

### Command Evidence

| Command | Exit code | Timestamp | Commit | Provenance | Result / failure detail |
|---|---:|---|---|---|---|
| Android: `./gradlew testDebugUnitTest ktlintCheck detekt lintDebug` (JAVA_HOME = Android Studio JBR) | 0 | 2026-12-06 12:41 | android 52f43c5 | Independently executed | 156 tests, 0 failures, 0 errors, 0 skipped (fresh XML 12:41:59). No Roborazzi record flag; no evidence image changed. Log: `evidence/review/android-unit-ktlint-detekt-lint.log` |
| Android: `./gradlew ktlintCheck detekt --rerun-tasks` | 0 | 2026-12-06 12:43 | android 52f43c5 | Independently executed (forced rerun) | PASS. Log: `evidence/review/android-ktlint-detekt-rerun.log` |
| Android: `./gradlew :app:koverXmlReportDebug && bash harness/scripts/check-coverage.sh app/build/reports/kover/reportDebug.xml` | 0 | 2026-12-06 12:43 | android 52f43c5 | Independently executed (report built from the 12:41 test run) | Overall 83.90% (547/652). Log: `evidence/review/android-coverage.log` |
| Android: `ANDROID_SERIAL=emulator-5554 bash harness/scripts/run-android-instrumented-tests.sh --class com.example.notesapp.HomeFolderFilterJourneyTest --class com.example.notesapp.AuthenticatedHomeJourneyTest` | 0 | 2026-12-06 12:43 | android 52f43c5 | Independently executed | `OK (18 tests)` on emulator-5554 (TC-01–TC-05, heading test, `tabReturnPreservesContent` and the rest of the Home journey). Log: `evidence/review/android-device-folder-filter.log` |
| iOS: `python3 harness/scripts/check-test-simulator.py 'platform=iOS Simulator,name=iPhone 16e'` | 0 | 2026-12-06 12:44 | ios 3ed54d5 | Independently executed | `'iPhone 16e' is 390 x 844 pt` |
| iOS: `xcodebuild -project NotesTakingAppiOS.xcodeproj -scheme NotesTakingAppiOS -destination 'platform=iOS Simulator,name=iPhone 16e' -derivedDataPath Build test -enableCodeCoverage YES -resultBundlePath <scratchpad>/ios-review-1.xcresult` + `check-coverage.sh <xcresult> --exclude-target-if-present Auth0` | 0 | 2026-12-06 12:44–12:54 | ios 3ed54d5 (= ec060cf app sources) | Independently executed | `** TEST SUCCEEDED **`: 137 tests, 0 failures (53 Swift Testing in 5 suites + 84 XCTest/XCUITest), incl. all 8 `testHomeFolderFilter*` UI tests, `testTabReturnPreservesContent`, and `testHomePreviewAssignsNotesToTheirFolderAncestors`. Coverage: non-UI 88.21% (756/857), `PASS: coverage thresholds met`. Log: `evidence/review/ios-test.log` |
| RED: `evidence/red-android-folder-filter.log`, `evidence/red-ios-folder-filter.log` | non-zero (expected) | 2026-12-05 18:30 | android 2893380, ios 34ca059 | Recorded bug-reproduction evidence | Android: 2 tests, 2 failures (`assertExists` home_all_notes_card; `assertDoesNotExist` Direct). iOS: 2 executed, 2 failures on assertions. |
| Testing-stage GREEN for TC-01–TC-06 | — | — | — | Not recorded in this workspace | `summary.md` has no executed counts (test-plan TEST row requires them); the Testing receipt (2026-12-05 20:41) names the pre-fix app commit 2893380/34ca059 with a dirty-tree source hash. GREEN is supplied by this review's fresh runs above. |

## Rule Applicability Test Reconciliation

| Rule ID | Approved decision / rationale | Trigger or planned evidence checked | Test / static-check evidence | Result |
|---|---|---|---|---|
| ARCH | Required — membership in Data, selection in ViewModel, views render | TC-06 on both platforms; views only forward `onSelectFolder` | Android `NotesSessionIntegrationTest.testHomePreviewAssignsNotesToTheirFolderAncestors` (passes, fresh); iOS `NotesSessionIntegrationTests.testHomePreviewAssignsNotesToTheirFolderAncestors` (137/137 on iPhone 16e (390×844), fresh); full-source bundles exit 0 | PASS (see F-T4 for the Android name mismatch) |
| IMPL | Required — TC-01 to TC-05 drive each branch | Every new production branch traced (select folder, select All Notes, unknown id, before-load, reset on load) | TC-01–TC-05 pass on both platforms; the unknown-id, re-tap, persistence, and reset branches have no test (F-T1) | REVISION REQUIRED |
| TEST | Required — on-device UI + repository integration, executed counts in `summary.md` | Suite-scoped commands run fresh | Android 18/18 device, 156/156 JVM; iOS 137/137 on iPhone 16e (390×844), fresh. Executed counts absent from `summary.md` (N-T1) | PASS for execution; gaps in F-T1–F-T3 |
| SUI | Required — structural checks TC-01, TC-04; conformance review | Selected state and first position | Android TC-04 does not assert the selected state (F-T2); iOS TC-04 and the design-bounds test assert `isSelected` | REVISION REQUIRED (Android) |
| L10N | Required — reuse `sample_all` / `folders_all_notes_label`, no hardcoded strings | `check-localization-rules.sh` both apps | Android 0 violations; iOS "All localization rules passed" (fresh) | PASS |
| NAV | Not applicable — no route/tab/back-stack change | Diff checked: no navigation change | — | N/A (valid) |
| API | Not applicable — existing `GET /v1/items`, `parentId` already in DTO | Diff checked: no DTO/endpoint change (iOS `NoteItemDTO.content` default removal is lint-only) | — | N/A (valid) |
| OBS | Not applicable — in-memory filtering | No logging/network/persistence added | — | N/A (valid) |
| ANL | Not applicable — no events | No analytics call added | — | N/A (valid) |
| SEC | Not applicable — no trust-boundary change | In-memory filtering of already-loaded data | Full-source bundles (incl. AI/WebView evaluators) exit 0 | N/A (valid) |

## Requirement-to-Test Traceability

| Source ID | Acceptance Test ID | Required behavior | Test file + method | Production trigger exercised | Observable assertion | Evidence status | Result |
|---|---|---|---|---|---|---|---|
| FR-001 / AC-001 + Decision 1 | TC-01 | Home opens with All Notes as the first card | A: `HomeFolderFilterJourneyTest#allNotesCardLeadsTheRecentFolders`; I: `testHomeFolderFilterAllNotesCardLeadsRecentFolders` | Real launch, loopback fixture | All Notes left of first folder card | Fresh pass both | PASS |
| FR-001 / AC-001 + Decision 1 | TC-01 (selected) | All Notes is **selected** when Home opens | A: none on the production path (`HomeNotesHeadingStructureTest.allNotesSelectedMatchesTheDesignBounds` builds `HomeUiState.Loaded(selectedFolderId = null)` directly); I: `testHomeFolderFilterSelectedStatesMatchTheDesignBounds` asserts `allNotes.isSelected` after launch | A: preset UiState only; I: real launch | A: none; I: `isSelected` | A: no production-path assertion; I: fresh pass | A: REVISION REQUIRED (F-T2); I: PASS |
| FR-002 / AC-004 | TC-02 (RED repro) | Selecting a folder shows only its notes | A: `#selectingAFolderFiltersTheNotesBelow`; I: `testHomeFolderFilterSelectingAFolderFiltersTheNotesBelow` | Tap on `Plans` | `Nested` shown, `Direct` absent | RED recorded, GREEN fresh both | PASS |
| FR-002 / AC-004, AC-024 | TC-03 | Parent folder includes subfolder notes | A: `#selectingAParentFolderIncludesSubfolderNotes`; I: `testHomeFolderFilterParentIncludesSubfolderNotes` | Tap on `Projects` | `Direct` and `Nested` shown | Fresh pass both | PASS |
| FR-002 / AC-004 (note-management FR-002) | TC-04 | Re-selecting All Notes restores every note **and All Notes is selected** | A: `#reselectingAllNotesRestoresEveryNote` (`HomeFolderFilterJourneyTest.kt:84`); I: `testHomeFolderFilterReselectingAllNotesRestoresEveryNote` | Tap `Plans`, then All Notes | A: both notes shown, **no selected-state assertion**; I: both notes + `isSelected` | Fresh pass both | A: REVISION REQUIRED (F-T2); I: PASS |
| FR-002 / AC-004, AC-018 copy | TC-05 | Empty folder shows the empty message, no notes | A: `#emptyFolderShowsNoNotes`; I: `testHomeFolderFilterEmptyFolderShowsNoNotes` | Tap `Empty` | Empty message shown (A by text, I by `notes_empty_message`); `Direct`/`Nested` absent | Fresh pass both | PASS |
| ARCH; FR-002 / AC-002 | TC-06 | Repository assigns each note its folder ancestors; counts agree | A: `NotesSessionIntegrationTest#testHomePreviewAssignsNotesToTheirFolderAncestors` (plan names `homePreviewAssignsNotesToTheirFolderAncestors`); I: `NotesSessionIntegrationTests#testHomePreviewAssignsNotesToTheirFolderAncestors` | Production repository over loopback + shared fixture | Membership sets and counts | Fresh pass both | A: REVISION REQUIRED for the plan/test name mismatch (F-T4); I: PASS. Neither asserts the planned "deleted and duplicate items excluded" (N-T2) |
| Decision 1 | derived | All Notes count = all active notes (2 in fixture) | A: `AuthenticatedHomeJourneyTest#tabReturnPreservesContent` (`ALL_NOTES_CARD` contains "2 notes"); I: none | Real launch | A: count label | A fresh pass; I none | A: PASS; I: REVISION REQUIRED (F-T3) |
| Decision 1 | derived | All Notes count stays the total while a folder is selected | none (either platform) | — | — | — | REVISION REQUIRED (F-T1) |
| Decision 5 | documented edge | Tapping the selected folder keeps it selected | none (either platform) | — | — | — | REVISION REQUIRED (F-T1) |
| Decision 5 | documented edge | A selected folder persists across tab switches | none — `tabReturnPreservesContent` covers only the default All Notes state | — | — | — | REVISION REQUIRED (F-T1) |
| Decision 5 | documented edge | Selection resets to All Notes on a fresh load (retry, new session) | none (either platform) | — | — | — | REVISION REQUIRED (F-T1) |
| Decision 5 | regression | Default All Notes state after tab return shows both notes, one request | A: `tabReturnPreservesContent`; I: `testTabReturnPreservesContent` | Real tab switch | Both bodies, 1 GET receipt | Fresh pass both | PASS |
| derived (VM guard) | derived | A folder id not on Home, or a selection before load, is ignored | none (Kover: `HomeViewModel.kt:78–79` branches missed) | — | — | — | Non-blocking (defensive guard, not a requirement) — N-T3 |
| AC-026–AC-028 | (other change) | Selected border; "Notes in <folder>" heading | `headingNamesTheSelectedFolder` / `testHomeFolderFilterHeadingNamesTheSelectedFolder`, unit tests | Real taps | Heading text | Fresh pass both | PASS — owned by `home-selected-folder-border-title`, listed only because it changes the Decision 5 "heading stays Notes" baseline |

## Test Quality Findings

- [x] Names describe the real Given / When / Then behavior.
- [ ] Each mapped test exercises a production trigger — Android's only All Notes selected-state assertion is `HomeNotesHeadingStructureTest`, which presets `HomeUiState.Loaded` (F-T2).
- [ ] Each mapped test has a direct observable assertion for the requirement — Android TC-04 omits the planned "All Notes is selected" assertion (F-T2).
- [x] No unused capture variables, tautological assertions, empty verifies, or assertion-free interaction tests.
- [x] Isolation fits each layer: on-device tests use the production repositories with the loopback fixture; integration tests use the production repository with a loopback service.
- [x] API tests use the shared `home-preview-items.json` scenario; no inline payloads were added.
- [x] Loopback-boundary tests drive the shipped client and record request receipts (`tabReturnPreservesContent`).
- [x] Import hygiene passes (ktlint, detekt, swiftlint fresh exit 0). The pre-existing fully-qualified `kotlinx.coroutines.withContext(kotlinx.coroutines.NonCancellable)` in `HomeViewModelTest.kt` is untouched by this fix.

### Conditional Categories

| Category | In scope? | Coverage / N/A reason | Result |
|---|---|---|---|
| Runtime permissions | No | No permission in the change | N/A |
| Asynchronous callbacks and animation | No new async path | Filtering is synchronous over the loaded preview | N/A |
| Lifecycle and navigation cleanup | Yes (Decision 5: tab switch keeps selection; fresh load resets) | Untested for a non-default selection (F-T1) | REVISION REQUIRED |
| Error and retry behavior | Yes (retry resets selection) | Untested (F-T1) | REVISION REQUIRED |
| API/data error matrix | No new endpoint | Existing `GET /v1/items` matrix unchanged | N/A |
| UI conformance review | Yes | Three states have review captures at 390×844, passing structural checks, and user approval (2026-12-05) in both `ui_verification.*.json`; no golden. The Android capture PNGs were rewritten 2026-12-06 08:52 by the later border/heading change (N-T4) | PASS |

## Coverage Distribution

| Scope / class | Coverage | Branches or requirements not proven | Result |
|---|---:|---|---|
| Android overall | 83.90% line (fresh) | — | PASS |
| Android `HomeViewModel` | 100% line, 14/18 branches (78%) | `selectFolder` before load and unknown-id guards (`HomeViewModel.kt:78–79`); folder-selected filter path at `:116` is not exercised in JVM tests (device only) | PASS on line threshold; branch gaps feed F-T1/N-T3 |
| Android `DefaultNoteTitleRepository` | 86/88 line, 101/116 branches | — | PASS |
| iOS non-UI overall | 88.21% non-UI line (fresh) | — | PASS |
| iOS `HomeViewModel` | 98.99% line (98/99, incl. UI-test execution) | Coverage comes mostly from XCUITests; no unit test drives `selectFolder` filtering, re-select, or reset (only the AC-027/028 name tests) | PASS (line); branch gaps feed F-T1/N-T3 |

## Regression Verification

| Item | Evidence | Result |
|---|---|---|
| Reproduction test red before fix | `evidence/red-android-folder-filter.log` (2 failures, android 2893380); `evidence/red-ios-folder-filter.log` (2 failures, ios 34ca059). RED assertions unchanged afterward (`git diff 2893380 52f43c5` only reformats). | PASS |
| Reproduction test green after fix | Fresh: Android `OK (18 tests)` on emulator-5554; iOS 137/137 on iPhone 16e (390×844), fresh | PASS |
| No uncontrolled timing or threading | Android uses `waitUntilAtLeastOneExists` with a bounded timeout; iOS uses `waitForExistence`. No sleeps. | PASS |

## Findings

### Blocking

- **F-T1 (Android + iOS) — Approved Decision 5 interaction defaults and the All Notes count while filtered have no test.** The approved Fix Plan (`implementation-plan.md:60`, Decision 5) fixes three behaviors, and Decision 1 fixes the All Notes count; none of these has a test on either platform: (a) tapping the selected folder keeps it selected; (b) a selected folder survives a tab switch (`tabReturnPreservesContent` only covers the default All Notes state); (c) selection resets to All Notes on a fresh load (retry after error, new session); (d) the All Notes card keeps the total count while a folder is selected. The code implements them (`android/.../HomeViewModel.kt:77–82, 93–97, 120`; `ios/.../HomeViewModel.swift` `selectFolder`, `startLoad`), but untested documented edge cases block under B2/B2a. Cheapest fix: ViewModel unit tests on both platforms (re-select, retry/session reset, count after selection), plus one on-device tab-switch test with `Plans` selected. Owner: Testing.
- **F-T2 (Android) — "All Notes is selected" is never asserted on the production path.** AC-001 (selected on open) and TC-04's required assertion "All Notes is selected" (`test-plan.md` TC-04) are missing from `android/app/src/androidTest/java/com/example/notesapp/HomeFolderFilterJourneyTest.kt:49` and `:84`. The only selected-state assertion is `HomeNotesHeadingStructureTest.kt:57`, which presets `HomeUiState.Loaded(selectedFolderId = …)` and so does not exercise the production load or the tap. iOS asserts `isSelected` in both places. Fix: `compose.onNodeWithTag(ALL_NOTES_CARD).assertIsSelected()` at open and after re-selection (and `assertIsNotSelected()` while `Plans` is selected). Owner: Testing.
- **F-T3 (iOS) — The All Notes card count (Decision 1: all active notes, 2 in the fixture) is not asserted anywhere on iOS.** No iOS test reads the `home_all_notes_card` count; Android checks it in `tabReturnPreservesContent`. Fix: assert the card's "2 notes" label in `testHomeFolderFilterAllNotesCardLeadsRecentFolders` or `testTabReturnPreservesContent`, and a `HomeViewModel.allNotesCount` unit assertion. Owner: Testing.
- **F-T4 (Android) — TC-06's named method does not exist.** `test-plan.md` names `NotesSessionIntegrationTest#homePreviewAssignsNotesToTheirFolderAncestors` and its exact command filters `…NotesSessionIntegrationTest.homePreviewAssignsNotesToTheirFolderAncestors`. The test is `testHomePreviewAssignsNotesToTheirFolderAncestors` (`android/app/src/test/java/com/example/notesapp/NotesSessionIntegrationTest.kt:267`), so the plan command matches no test. Fix: correct the `test-plan.md` row and command (or rename the method). Owner: Testing (record fix).

### Non-blocking

- **N-T1** — `summary.md` records no Testing-stage executed counts or GREEN result for TC-01–TC-06 (test-plan TEST row), and the Testing/UI Verification receipts name the pre-fix app commits (2893380 / 34ca059) with dirty-tree hashes. This review's fresh runs supply GREEN; record them in `summary.md`.
- **N-T2** — Both TC-06 tests omit the planned "deleted and duplicate items excluded" assertion. Existing repository tests (Android `testHomePreviewCountsDeepDescendantsOnceAndTerminatesFolderCycles` note-id list) cover the exclusion, so the behavior is protected, but the TC-06 row does not match its required assertions.
- **N-T3** — The ViewModel guards for an unknown folder id and a selection before load (Android `HomeViewModel.kt:78–79`; iOS `selectFolder` guards) have no test; Android branch coverage of `HomeViewModel` is 78%.
- **N-T4** — The Android review captures in `evidence/android/ui/` were rewritten on 2026-12-06 08:52 (after the user's 2026-12-05 approval) by the border/heading change, so the files on disk are no longer the approved images. The approval for the newer look lives in `home-selected-folder-border-title`; say so in `ui_verification.android.json` or keep the approved copies.
- **N-T5** — The plan's Decision 5 ("The Notes heading stays 'Notes'") and `UI_contract.md` copy are superseded by the approved `home-selected-folder-border-title` change (AC-027/AC-028). Not a defect in this fix, but the workspace text is stale.
- **N-T6** — iOS `testTabReturnPreservesContent` does not check the counts the test-plan "Existing Regression" row names (`Projects` shows `2 notes`); Android does.

## Verdict (first pass — superseded by the re-review below)

**REVISION REQUIRED** — open blocking findings F-T1 (both platforms), F-T2 (Android), F-T3 (iOS), F-T4 (Android). The fix itself behaves correctly in every executed test (fresh Android 18/18 device and 156/156 JVM; iOS 137/137 on iPhone 16e (390×844), fresh); the gaps are missing assertions for approved behaviors. Next owner: Testing, then re-review of the added tests.

---

## Re-review — 2026-12-06 (test fixes android `afaf888`, ios `6b9e158`)

Fresh evaluator context; did not implement or test the change. Unscored.

### Scope and Evidence Provenance

| Item | Value |
|---|---|
| Current commit | common `ede64fd`; android `afaf888` (HEAD, clean); ios `6b9e158` (HEAD, clean) |
| Reviewed range | android `52f43c5..afaf888` (3 test files); ios `ec060cf..6b9e158` (2 test files; the rest of the range is `3ed54d5`, `.agents/` and `harness/` only) |
| Production source | Unchanged: `git diff 52f43c5..afaf888 -- app/src/main` and `git diff ec060cf..6b9e158 -- NotesTakingAppiOS` are empty |
| Baselines | `implementation-plan.md` Decisions 1 and 5, `test-plan.md` TC-01–TC-06, first-pass findings above, `summary.md` "Independent Review Findings Fixed" |

| Command | Exit | Timestamp | Commit | Provenance | Result |
|---|---:|---|---|---|---|
| Android `./gradlew testDebugUnitTest ktlintCheck detekt --rerun-tasks` (JAVA_HOME = Android Studio JBR) | 0 | 2026-12-06 13:49–13:50 | android afaf888 | Independently executed (forced rerun) | 161 tests, 0 failures, 0 errors, 0 skipped (fresh XML 13:50); ktlint ran over main, test and androidTest source sets; detekt executed. No Roborazzi record flag; `evidence/android/ui/*.png` untouched (still 08:52). Log: `evidence/review/rereview-android-unit-ktlint-detekt.log` |
| Android TC-06 exact plan command `./gradlew :app:testDebugUnitTest --tests 'com.example.notesapp.NotesSessionIntegrationTest.homePreviewAssignsNotesToTheirFolderAncestors' --rerun-tasks` | 0 | 2026-12-06 13:53 | android afaf888 | Independently executed | 1 test, 0 failures — the plan command now matches the test. Log: `evidence/review/rereview-android-tc06-plan-command.log` |
| Android `ANDROID_SERIAL=emulator-5554 bash harness/scripts/run-android-instrumented-tests.sh --class com.example.notesapp.HomeFolderFilterJourneyTest --class com.example.notesapp.AuthenticatedHomeJourneyTest` | 0 | 2026-12-06 13:50–13:51 | android afaf888 | Independently executed | `OK (20 tests)` incl. `tappingTheSelectedFolderKeepsItSelected`, `selectedFolderSurvivesATabSwitchAndAllNotesKeepsTheTotal`, TC-01–TC-05, `tabReturnPreservesContent`. Log: `evidence/review/rereview-android-device-folder-filter.log` |
| iOS `python3 harness/scripts/check-test-simulator.py 'platform=iOS Simulator,name=iPhone 16e'` | 0 | 2026-12-06 13:49 | ios 6b9e158 | Independently executed | `'iPhone 16e' is 390 x 844 pt` |
| iOS `xcodebuild test … -destination 'platform=iOS Simulator,name=iPhone 16e' -only-testing:NotesTakingAppiOSTests/HomeViewModelTests -only-testing:NotesTakingAppiOSUITests/AuthenticatedHomeJourneyTests` | 0 | 2026-12-06 13:50–13:52 | ios 6b9e158 | Independently executed | `** TEST SUCCEEDED **`: `HomeViewModelTests` 26/26 (incl. the 4 new tests); `AuthenticatedHomeJourneyTests` 23/23 XCUITest (incl. the 2 new tests, TC-01–TC-05, design-bounds and `testTabReturnPreservesContent`), 0 failures. Log: `evidence/review/rereview-ios-test.log` |
| iOS `swiftlint lint --quiet` on the two changed test files | 0 | 2026-12-06 13:53 | ios 6b9e158 | Independently executed | 0 violations. Log: `evidence/review/rereview-ios-swiftlint.log` |
| Full iOS suite / coverage, full Android `--all`, Kover | — | — | — | Not re-run | Test-only change; first-pass full runs stand for production code. The author's full iOS run (143 tests) is in `evidence/retest/ios-test.log` (recorded, not re-executed here). |

### Blocking Finding Closure

| Finding | New / changed tests | Production trigger | Observable assertion | Result |
|---|---|---|---|---|
| F-T1 (a) re-tap keeps selection | A: `HomeViewModelTest.kt:392` `selectingTheSelectedFolderKeepsItSelected`; `HomeFolderFilterJourneyTest.kt:105` `tappingTheSelectedFolderKeepsItSelected`. I: `HomeViewModelTests+HomeState.swift:120` `testSelectingTheSelectedFolderKeepsItSelected`; `AuthenticatedHomeJourneyTests+FolderFilter.swift:52` `testHomeFolderFilterTappingTheSelectedFolderKeepsItSelected` | `selectFolder` twice / two real taps on `Plans` | Selected id, filtered notes; on device the heading "Notes in Plans", `Nested` shown, `Direct` absent (iOS also a selected `home_folder_card`). A toggle-off implementation would fail every one. | CLOSED |
| F-T1 (b) selection survives a tab switch | A: `HomeFolderFilterJourneyTest.kt:118`; I: `AuthenticatedHomeJourneyTests+FolderFilter.swift:66` | Real tab taps; Android `MainTabsScreen` `when (selected)` removes Home from composition, so the session-scoped ViewModel is what keeps the state; iOS waits for `sample_folders_item` | Heading "Notes in Plans", All Notes not selected, filter kept, All Notes "2 notes" | CLOSED |
| F-T1 (c) fresh load resets to All Notes | A: `HomeViewModelTest.kt:437` `aNewSessionSelectsAllNotes` (select → sign out → sign in → `selectedFolderId == null`, 2 notes); I: `HomeViewModelTests+HomeState.swift:141` (retry after failure starts on All Notes with every note) | Session change / `retry()` | Selection null and every note shown | CLOSED. A retry with a prior selection is unreachable on both platforms (`retry` requires the error state; selection requires a loaded preview; every load clears it). iOS session change creates a new model (`ContentView.swift` `SignedInRoot` + `.id(identity)`), so TC-01 covers a fresh session. See N-T7 for the Android retry test's name. |
| F-T1 (d) All Notes count stays the total while filtered | A: `HomeViewModelTest.kt:405`, device `HomeFolderFilterJourneyTest.kt:118` (`assertTextContains("2 notes")` before and after the tab switch). I: `HomeViewModelTests+HomeState.swift:131`, UI `:71`, `:79` | `selectFolder` / tap `Plans` | `allNotesCount == 2` with 1 visible note; card label "2 notes" | CLOSED |
| F-T2 (Android) All Notes selected on the production path | `HomeFolderFilterJourneyTest.kt:57` (open), `:94` (not selected while `Plans` is), `:96` (selected after re-selection) | Real launch and taps | `assertIsSelected` / `assertIsNotSelected` on `home_all_notes_card` (`selectable` semantics) | CLOSED |
| F-T3 (iOS) All Notes count | `AuthenticatedHomeJourneyTests+FolderFilter.swift:14` (open), `:71`, `:79`; VM `allNotesCount` at `HomeViewModelTests+HomeState.swift:131`, `:141` | Real launch / taps | `allNotes.staticTexts["2 notes"].exists` | CLOSED |
| F-T4 (Android) TC-06 name | `NotesSessionIntegrationTest.kt:267` renamed `homePreviewAssignsNotesToTheirFolderAncestors` | — | Plan command runs exactly 1 test (above) | CLOSED |

First-pass N-T3 (unknown-id and pre-load guards untested) is now closed by `HomeViewModelTest.kt:451` and `HomeViewModelTests+HomeState.swift:160`, which assert the loading/idle state is unchanged by an early selection and the loaded state is unchanged by an unknown id.

### Test Quality Re-check

- [x] Every new test drives the production method or a real UI interaction; none sets state directly.
- [x] Every new test asserts an observable outcome (selected state, visible notes, count, heading); no setter-only or tautological assertions.
- [x] Timing: device tests rely on Compose idling / `waitForExistence`; no sleeps added.
- [ ] Names describe the real Given / When / Then — Android `retryAfterAFailedLoadSelectsAllNotes` does not (N-T7).
- [ ] New tests listed in `test-plan.md` — not listed (N-T8).

### Non-blocking (new)

- **N-T7 (Android)** — `HomeViewModelTest.kt:417` `retryAfterAFailedLoadSelectsAllNotes`: the reset it asserts is caused by `sessions.signedIn(2L)` at `:429` (a session change, already covered by `aNewSessionSelectsAllNotes` at `:437`), not by the retry, and nothing is asserted directly after `model.retry()`. Suggest asserting `selectedFolderId == null` and 2 notes right after `retry()` and dropping the session step, or renaming the test. The behavior is still covered: Android retry cannot follow a selection, and the session reset is tested.
- **N-T8 (both)** — The added tests are not in `test-plan.md`, whose Layer Selection still marks unit tests "❌". Traceability is only in `summary.md`. Record them as additional regression rows when the plan is next updated (or in `summary.md` with the test names, as now).

### Still open from the first pass (non-blocking)

N-T1 (Testing-stage counts — `summary.md` now has retest counts), N-T2, N-T4, N-T5, N-T6 (iOS `testTabReturnPreservesContent` still does not check `Projects` "2 notes"; the new tab-switch test checks All Notes "2 notes").

### Re-review Verdict

**PASS** — F-T1 to F-T4 are closed with tests that drive the production triggers and assert the approved outcomes; every fresh run exits 0 (Android 161/161 JVM, 20/20 on emulator-5554, ktlint and detekt; iOS 26/26 `HomeViewModelTests` and 23/23 `AuthenticatedHomeJourneyTests` on iPhone 16e 390×844, SwiftLint 0). No blocking finding remains; non-blocking N-T1, N-T2, N-T4–N-T8 are for the user to decide.
