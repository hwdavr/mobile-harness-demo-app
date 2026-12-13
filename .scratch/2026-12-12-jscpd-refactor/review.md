# Evaluation

| Category | Question | Score (0-5) | Notes |
| --- | --- | --- | --- |
| Correctness | Does the implemented behavior match the requested feature? | 5 | In-scope mapping and regression evidence support the approved behavior-preserving scope. |
| Verification | Did the required checks actually run, with evidence? | 5 | Current-source suites and conformance evidence recorded; fresh re-review runs are listed below. |
| Scope discipline | Did the session stay inside the chosen feature scope? | 5 | Approved amendment leaves AC-014–016 as follow-up gaps. |
| Reliability | Does the result survive restart or rerun without repair? | 5 | Current-source suites and device journeys passed in prior independent review. |
| Maintainability | Is the code and documentation clear enough for the next session? | 5 | Dispositions and in-scope mapping recorded. |
| Handoff readiness | Can a fresh session continue work from repo artifacts only? | 5 | Evidence, approvals, excluded gaps and dispositions recorded. |
| Code & Test Review | Do the platform format/static-analysis/lint checks (Ktlint, Detekt, Lint / SwiftLint), the full-source rules bundle, and comprehensive test reviews pass? | 5 | Prior independent quality and current-source suite evidence passed. |
| Rule Applicability | Does every approved rule decision have diff-trigger reconciliation and evidence in both review reports? | 5 | Ten rows reconciled in each report. |

### Overall: 5.0 / 5

## Platform Hard Gate

- Platform Capability Matrix present in the plan's platform contract: N/A — plan declares non-platform-bound.
- Minimum, target, and important API boundaries explicitly tested: N/A — no new platform capability.
- Unsupported environment policy is `fail_loudly`: N/A — no platform capability matrix required; missing required runtime evidence remains non-passing.
- Real instrumented platform-boundary test passed: N/A — non-platform-bound; device UI and keyboard runs are recorded separately.
- Fake-only or JVM-only evidence used as the sole platform proof: No — real device/simulator UI runs recorded.

## Rule Applicability Hard Gate

- Complete approved matrix exists in the feature specification: Yes — approved implementation plan.
- The Code Review part includes all ten reconciliation rows: Yes.
- The Test Review part includes all ten reconciliation rows: Yes.
- Every `Not applicable` / exception decision is supported by the diff and cited approval: Yes — as reconciled in both reports; the four iOS clone exceptions remain user-approved and report-bound.

## Visual Verification Hard Gate

- Every `UI_contract.md` state has a review capture rendered at its Viewport (Pen frame size and density): Yes — nine per platform.
- Every state's structural check (test identifiers present, ordered, bounds within tolerance) passes: Yes — conformance checks pass; IME restoration independently checked against the window-bottom anchor.
- The user approved every state side by side with its approved design in `ui_verification.json`: Yes — 18 current captures.
- `ui_verification.json` passes `check-ui-verification-artifact.sh`; no screenshot golden was recorded or compared: Yes — recorded platform-keyed artifact checks and conformance review; no golden claimed as approval.
- Reused registered components are called from the changed UI files, and the UI-framework "Registered design-system components" rule passes: Yes — visual contracts and source bundles passed.
- `check-visual-evidence-contract.sh "$FEATURE_DIR" --evaluate` exits 0: Yes — independently executed for both platforms in Stage 5.
- Rich-text/inline-formatting appearance claims assert the rendered AnnotatedString span styles: N/A — no such claims in this slice.

## Evidence Contract

2026-12-13 amended-scope review: lifecycle, acceptance traceability, platform and visual gates, and product-docs checker passed on both platforms as applicable. Current app source fingerprints match the preceding independent review: Android `9a4152a22ba0b3611e415dc9ff24788a97f09d6a4de8f128f0394e95a12d6f5b`; iOS `502287bfecddce3c9cc82e126e65be945238bc69b76d43f0cd9aa205d94ba5aa`. Prior independent full suites, quality checks and IME evidence are documented in `evidence/final-independent-review-notes.md`; fresh evaluator runs are recorded below. The Skill invocation interface was unavailable; the applicable skill files were read manually. The tracker is owned by the orchestrator; evaluation gates require its score-based transition before they can pass.

## Verdict

**Accept**

## Required Follow-Up

- Note Sharing AC-014/015 and AC-016 remain separate unverified product gaps, excluded by the user-approved scope amendment. Do not claim them tested or implemented.
- Orchestrator: transition the tracker and rerun both evaluation gates.

# Code Review

## Review Scope and Evidence Provenance

| Item | Value |
|---|---|
| Slice | US-2, presentation refactor and clone dispositions |
| Reviewed base → commit | Android `f2dd639` → `47b0f13`; iOS `80f4982` → `391ec68`; common scoped paths `357ebca` → `2b6e20d`; current common HEAD `b76c7ef` |
| Baselines | Approved intent and plan, tasks, US-2 summary, Test Review, living Home/Folders/Sharing requirements and `evidence/commits/US-2.json` |
| Scope | Changed sheets, Settings, preview factories, tests and scoped common harness changes; commit manifest lists paths. Local platform and common review skills read in full; no Skill invocation interface exposed. |
| Evidence | Prior independent commands below; amended-scope fresh review execution is recorded at the end of this report. |

## Rule Applicability Reconciliation

| Rule ID | Approved decision / rationale | Trigger observed | Evidence checked | Result |
|---|---|---|---|---|
| ARCH | Required — UI/data layers | Shared UI components | UI diffs; Android and iOS source scans passed on retry | PASS |
| IMPL | Required — refactor | Shared cancel, headings and settings | Compare old/new call sites and callbacks | PASS for inspected paths |
| TEST | Required — both platforms | Regression and UI evidence | Current-source suites and journeys; Android IME comparison inspected | PASS — in-scope AC-023/024 covered; excluded AC-014–016 retained as follow-up |
| SUI | Required — views/previews | Both platforms' UI | Nine UI states per platform; runtime/visual contracts pass; all 18 approved capture hashes match | PASS — Stage 4 |
| L10N | N/A — no copy or label changes | Existing resource keys retained | Sheet and settings diffs | N/A; iOS global scan passed on retry |
| NAV | N/A — no route/back-stack changes | No navigation edits in scoped diff | Manifest and diffs | N/A; iOS global scan passed on retry |
| API | Required — request/error handling | No request logic change in US-2 | US-1 recorded evidence, plan | PASS for inspected US-2 diff; runtime not independently verified |
| OBS | Required — async recovery | Existing error presentation retained | Shared `SheetErrorText`, callbacks | PASS for inspected US-2 diff |
| ANL | N/A — no analytics | No event edits | Scoped diffs | N/A |
| SEC | Required — credentials/session | No changed credential path in US-2 | Prior recorded US-1 evidence and source bundle; iOS AI security check passed | PASS for inspected US-2 diff; real runtime evidence remains recorded, not rerun |

## Requirement-to-Production Traceability

| Source ID | Required behavior | Production entry / completion | Test evidence | Result |
|---|---|---|---|---|
| SC-001/002 | Disposition baseline and remaining clones | `evidence/clone-dispositions.md`; `harness/scripts/lib/duplication.py` | Recorded audit and report-bound exception manifest | PASS — pair-by-pair comparison below; remaining windows justified and exceptions matched |
| SC-003/004; Folders FR-009 AC-027 | Preserve sheet behavior, keyboard restoration and gates | `FoldersSheets.kt` / `FoldersSheets.swift` create, dismiss callbacks | Modified Android IME geometry test and focused mapped journeys | PASS — targeted geometry and prior full current-source Stage 4 suites and quality gates passed |
| Home FR-007/008/009; Folders FR-006/008/010; Sharing FR-005 AC-023/024 | Preserve state, actions and read-only behavior | Existing Home/Folders entry points; shared sheet components | Per-AC crosswalk below and focused current-source assertions | PASS for in-scope mapped assertions; AC-014–016 are separate follow-up gaps |

Per-AC source and test mapping is recorded in the Test Review crosswalk below. This Code Review section does not treat source inspection as runtime proof.

## Independent clone disposition review

Compared all report fragments individually with the dispositions, reviewed current source implementations and fresh report windows. The Android baseline has 32 pairs, iOS 39; fresh exact reports have 34 Android and one iOS pair. All 35 fresh report paths resolve and their first fragments match current source windows. SHA-256 values of fresh reports match the dispositions (`80e5a519…` Android, `f569e565…` iOS). The source evidence and conclusions by pair are:

| Report and pair IDs | Independent finding |
|---|---|
| Android baseline 1, 3–21, 24–31 | Every fragment consists of package/import declarations, with no duplicated executable logic. Retention justified. |
| Android baseline 2 | Imports plus private `TAG`; a local logging label rather than shared request behavior. Retain. |
| Android baseline 22 | `SheetHeading` now shared by folder and item sheets; tags and title styling retained. Addressed. |
| Android baseline 23 | `SheetCancelButton` and `SheetActionRow` shared; Add remains enabled, edit disabled while saving, distinct tags retained. Addressed. |
| Android baseline 32 | `SettingsSection` shares surface/padding/spacing and preserves distinct bodies. Addressed; disposition calls it `SettingsSectionCard`, an inaccurate name. |
| iOS baseline 1–2 | Three repositories use `protectedGrant`; individual unauthorized invalidation/replay remains in callers. Addressed in US-1. |
| iOS baseline 3 | `NotesService.performJSON` consolidates encoding, transport and HTTP response validation; operation-specific status mapping remains at callers. Addressed in US-1. |
| iOS baseline 4 | Account profile and note-title sanitizers perform similar trimming but are distinct domain/privacy owners with independent `maxLength`; retaining the small overlap is reasonable. |
| iOS baseline 5 | One shared `CollectionsReviewRepository` and `CollectionsReviewTitles` serve the scenes; individual outcomes retained. Addressed. |
| iOS baseline 6–14 and 17–21 | Named collection/tree previews now call shared scene content and `reviewTabsContent`; distinct loading, failure, selection and action fixtures remain. Addressed. |
| iOS baseline 15–16, 25 | Tree, search, and sheet fixture builders call `applyReviewTileCounts`, preserving their separate trees. Addressed. |
| iOS baseline 22–24 | Folder-filter named states share `folderFilterReviewContent`, passing nil, nested and empty selections. Addressed. |
| iOS baseline 26–35 | Named search previews share `searchReviewPreview` / `SearchReviewModels.content` while passing tab, query, outcome and idle-tree values. Addressed. |
| iOS baseline 36 | Folders and Home have separate typed results, request guards, session and state transitions; retained error conversion is independently owned. |
| iOS baseline 37–38 | Home shares `loadOutcome` and `applyPreview`, retaining guarded initial/refresh finish paths and selection behavior. Addressed in US-1. |
| iOS baseline 39 | Both sheets invoke `SheetCancelButton`; IDs and edit saving-disable preserved. Addressed. |
| Android final 1, 3–25, 27–34 | Each report fragment contains imports/package declarations only. Retain. |
| Android final 2 | Imports plus private log tag; no duplicated request logic. Retain. |
| Android final 26 | Shared imports and adjacent first-file comment, not duplicated executable behavior. Retain. |
| iOS final 1 | Same independent account-profile and note-title sanitizers as baseline 4; retain. |
| iOS new-clone exception 1 | `FolderCollectionsReviewPreviews.swift:189–198`: overlapping named collection preview declarations; each names a distinct capture state. |
| iOS new-clone exceptions 2–3 | Collection preview declarations compared with `OnboardingReviewPreviews.swift:85–95`; named onboarding/home capture declarations share syntax but have distinct state arguments. |
| iOS new-clone exception 4 | `SearchReviewPreviews.swift:172–182`: named home/folders search declarations share syntax and retain distinct tab/query/outcome inputs. |

The four `isNew` entries match the user-attributed 2026-12-12 manifest's exact fingerprints, base commit and canonical report hash: independently invoking `_check_exception_manifest` returned no error. This checks the documented approval record, not an independent reconstruction of the original approval conversation. The manifest itself is the cited approval evidence. No fresh scan is claimed by this comparison.

## State Completion and Reachability Audit

| Changed state, callback, job, or listener | Entry | Completion / cleanup | Test-only substitute? | Result |
|---|---|---|---|---|
| Cancel Add / edit sheets | Production `NameSheet`, `EditSheet`, iOS `FoldersSheetContent`, `ItemSheetContent` | Shared button invokes original dismiss; edit disabled while saving | No | PASS for inspected callbacks |
| Error / retry presentation | Add/edit failed branches | Existing create/save handlers retained | No | PASS — create failure and retry traced and exercised by the recorded journey |
| Other state/async paths in referenced requirements | Existing entry points | Per-AC crosswalk below records known completion/reset paths and assertion limits | Current-source full suites and registered journeys in `evidence/fix-reverify/` | Traceability supplied; unrelated pre-existing/out-of-scope requirements gaps remain disclosed |

## Build & Test Results

| Check | Exit | Commit | Provenance | Result / detail |
|---|---:|---|---|---|
| Android full source rules | 0 | `47b0f13` | Independently executed | PASS — `evidence/us2-code-review-android-source-rules.log` |
| iOS full source rules | 0 | `391ec68` | Independently executed, scoped elevated retry | PASS — `evidence/us2-code-review-ios-source-rules-escalated.log`; original and writable-cache retry failed in sandbox, retained for provenance. |
| Android build, ktlint, detekt, lint, Kover + coverage | 0 / 0 | `47b0f13` | Independently executed, scoped elevated retry | PASS — `evidence/us2-code-review-android-quality-escalated.log`; Gradle reports 76 tasks up-to-date, 1 executed; coverage 88.53%. Initial wrapper lock failure retained. |
| iOS build / SwiftLint | 0 / 0 | `391ec68` | Independently executed, scoped elevated retry | PASS — `evidence/us2-code-review-ios-quality-escalated.log`; initial sandbox build failed. |
| Unit, integration, device, iOS coverage | 0 | both | Prior independent current-source evaluation | Full independent suites and coverage recorded in `evidence/final-independent-review-notes.md`; fresh re-review execution listed below. |
| Suppression audit | — | both | Diff review | No new source suppressions identified; Android Kover filter changes reviewed as coverage-scope changes, coverage report validated after successful Gradle task; Kover task up-to-date. |

## Rule Detail Findings

- ARCH/IMPL: inspected shared UI components preserve styling and callbacks; no placeholder found in inspected changes. In-scope per-AC crosswalk is recorded below.
- TEST/UI: IME and in-scope mapping findings are resolved; 18 approved capture hashes were verified.
- SEC: no new credential, network or logging path identified in US-2; Android source bundle and iOS AI checks pass; prior session tests are recorded evidence only.
- Unrelated changes: none established among manifest paths; common comparison contains intervening commits, so scope attribution uses the manifest.

## Release Risk

**Level**: low — current-source regression and visual evidence recorded. Backward compatible: intended; feature flag: no; force update: no; backend dependency: no new dependency.

## Required Findings

1. **Resolved — iOS source-rule environment:** escalated retry completed all checkers with exit 0; log in Build & Test Results. Initial denied runs remain recorded.
   > **Fix Status:** Fixed ✅ — successful full-source-rule retry retained (commit `391ec68`; verified: `bash harness/scripts/check-full-source-rules.sh` exit 0; 2026-12-12).
2. **Resolved — build and quality environment:** escalated Android build/lint/coverage and iOS build/SwiftLint passed; logs in Build & Test Results. Initial denied runs remain recorded.
   > **Fix Status:** Fixed ✅ — successful platform quality retries retained (commits `47b0f13`, `391ec68`; verified: commands in `evidence/us2-code-review-android-quality-escalated.log` and `evidence/us2-code-review-ios-quality-escalated.log`, exit 0; 2026-12-12).
3. **High — incomplete behavioral proof:** `android/app/src/androidTest/java/com/example/notesapp/FoldersTreeJourneyTest.kt:106` and `docs/product/requirements/home-tab.md:104` — Test Review identified missing post-IME geometry comparison and incomplete mapping of listed capability outcomes.
   > **Fix Status:** Fixed ✅ — Create and Cancel bottoms are checked against the window bottom minus the production 12 dp gap and max(navigation inset, 34 dp indicator band), independently of any previous dismissal; targeted and refreshed Stage 4 verification passed on `emulator-5554` (329 JVM tests, four IME cases, seven journeys; `evidence/fix-reverify-reopen/android/`; 2026-12-13). The Home Shared-filter/editor gaps remain unverified follow-up requirements under the user-approved scope amendment.

5. **Evaluation contract blocked:** `summary.md` US-2 Test Evidence includes five historical exit-1 rows in the generated passing evidence view. Both `check-evaluation-fix-contract.sh --evaluation` runs exit 1 before scoring; reconcile the evidence representation while preserving the failed-run history and rerun both gates.
   > **Fix Status:** Fixed ✅ — Historical attempts are excluded from passing evidence; the parser now extracts the `.xcresult` path from formatted narrative results; both platform lifecycle tests pass. The earlier evaluation contracts passed under the then-current 3.9 score; amended-scope evaluation and tracker routing are recorded below.

4. **Resolved — incomplete clone review:** independently reviewed every report pair, current replacements and all four documented exceptions; see table above. The disposition now names `SettingsSection`.
   > **Fix Status:** Fixed ✅ — pair-by-pair review and exception manifest comparison recorded above (commits `47b0f13`, `391ec68`; verified: `_check_exception_manifest` returned no error as independently recorded above; 2026-12-12).

## Verdict

**PASS** — prior in-scope findings are resolved; AC-014–016 remain separate unverified follow-up gaps by approved amendment.

> **Fix Pass:** 5/5 findings fixed; 0 unresolved within approved scope (2026-12-13).

# Test Review

## Review Scope and Evidence Provenance

US-2; Android `47b0f13`, iOS `391ec68`, common `2b6e20d` (2026-12-12). Reviewed approved intent, plan, tasks, US-2 summary and listed capability requirements; source including `CloneDispositionAuditTest.kt`, `NotesSessionIntegrationTests.swift`, `FoldersTreeJourneyTest.kt`, `SheetActionsJourneyTest.kt`, and iOS corresponding journey tests. The platform Skill invocation interface is unavailable; full local platform test-review skill files were read. This section is independent of implementation and testing.

| Command / evidence | Exit | Provenance and result |
|---|---:|---|
| `bash harness/scripts/check-acceptance-test-traceability.sh --platform android .scratch/2026-12-12-jscpd-refactor --evaluate` | 0 | Fresh Stage 4 run 2026-12-12; 23 rows resolve; raw output `evidence/fix-reverify/android/traceability.log`. |
| `bash harness/scripts/check-acceptance-test-traceability.sh --platform ios .scratch/2026-12-12-jscpd-refactor --evaluate` | 0 | Fresh Stage 4 run 2026-12-12; 14 rows resolve; raw output `evidence/fix-reverify/ios/traceability.log`. |
| `check-test-assertions-quality.sh` in each app | 0 / 0 | Independently executed 2026-12-12; semantic checker passed. |
| Android unit, UI structure/capture, audit, IME and seven journeys | 0 | Fresh Stage 4 execution; 329 unit tests (including structure/capture suites), four IME tests, seven journeys; logs/XML in `evidence/fix-reverify/android/` and `evidence/test-results/android/`. Approved captures were not regenerated. |
| iOS full XCTest, audit, keyboard, structure and seven journeys | 0 | Fresh Stage 4 execution; 162 XCTest cases, seven registered journeys; `.xcresult` bundles and raw logs in `evidence/fix-reverify/ios/`. |
| Android unit/coverage and iOS full test/coverage | 0 | Fresh Stage 4 coverage: Android 88.53% (1196/1351); iOS 94.02% (1965/2090). ViewModel/Use Case and project thresholds pass. |

## Rule Applicability Test Reconciliation

| Rule ID | Approved decision / rationale | Trigger or planned evidence checked | Evidence | Result |
|---|---|---|---|---|
| ARCH | Required; layers | Source checks and review | Recorded quality gates | PASS |
| IMPL | Required; refactor | Branches/callbacks and regressions | Recorded tests; code review separately | PASS |
| TEST | Required; both platforms | UI and runtime regressions | Current-source device suites and all registered journeys pass; see `evidence/fix-reverify/` | PASS |
| SUI | Required; views and previews | Nine states, keyboard | Current runtime UI contract and visual evidence validator pass on both platforms; all 18 approved captures retained unchanged | PASS |
| L10N | Not applicable; no copy or label change | Preserved resources | Scope/diff; quality logs | N/A |
| NAV | Not applicable; no route/back-stack change | Existing journeys | Recorded seven journeys per platform | N/A |
| API | Required; request/error handling | US-1 shared scenarios | Plan and prior slice evidence in summary | PASS for US-2 scope |
| OBS | Required; async failure/recovery | Create error/retry | Journey and structural evidence; logging review belongs to code review | PASS for US-2 scope |
| ANL | Not applicable — analytics: none | No events | Plan and scope | N/A |
| SEC | Required; credentials/session recovery | US-1 session isolation and security | Prior slice regression evidence in summary; security review separate | PASS for US-2 scope |

## Requirement-to-Test Traceability

| Source ID | Test ID | Behavior | Test and production trigger | Observable assertion / evidence | Result |
|---|---|---|---|---|---|
| SC-001 | TC-US-2-02 | Disposition 32/39 baseline pairs | `CloneDispositionAuditTest#baselineReportInventoryAndFreshReportAreCoveredByDispositions`; iOS `NotesSessionIntegrationTests#testBaselineReportInventoryAndFreshReportAreCoveredByDispositions` read reports and dispositions | Count, unique IDs and reasons; recorded audit results | PASS for inventory; substantive disposition review separate |
| SC-002 | TC-US-2-03 | Fresh report and remaining matches | Same audit methods read fresh reports | Report count and sequential nonempty rows; recorded audit results; four iOS exceptions approved in `evidence/jscpd-exceptions-ios.json` | PASS for inventory; substantive comparison review separate |
| SC-003 / derived | TC-US-2-01 | Preserve selected UI states and actions | Nine structure checks plus named review captures; real journeys as recorded in summary | State semantics, bounds, user-approved captures; recorded results | PASS for sampled states |
| SC-003 / derived; folders FR-009 AC-027 | TC-US-2-01 | Keyboard dismissal restores Add sheet geometry | Android `FoldersTreeJourneyTest#imeDismissKeepsSheetOpenAndRestoresGeometry` opens shipped sheet, waits for IME then closes | Current-source assertion compares Create/Cancel bottoms to the independent window-bottom anchor; four Android and four iOS keyboard cases pass in `evidence/fix-reverify/` | Fixed ✅ — Stage 4 runtime evidence passed |
| SC-004 | TC-US-2-01 | Regression, UI conformance and quality evidence | Selected structure, IME and journey methods; quality gates | Android 329 unit tests, iOS 162 XCTest, seven journeys each, 18 approved captures and all relevant quality/visual validators pass | Fixed ✅ — Stage 4 re-verification passed |

The gate maps SC IDs; the crosswalk below records observed assertions for in-scope capability outcomes. Note Sharing AC-014–016 are excluded follow-up gaps, and the rows do not claim proof of unasserted branches.

### Complete Fix Findings crosswalk — requested capability ACs

Conventions: entry/completion is source inspection; runtime status cites the current-source artifacts listed per row. Android `runtime-review/android-unit-xml/` contains the 329-test full unit suite; `android-ime.xml` is the four-method device suite; `android-journeys.xml` is seven journeys. iOS `ios-unit.xcresult` is 126 unit/integration tests and `ios-ime.xcresult` is four keyboard methods; `evidence/stage-gates/us-2-code-quality-fix-ios.log` is the current-source full suite (162 tests, zero failures) and includes exact UI test case names and results. `ios-journeys.xcresult` contains seven journeys. Extracted method inventory with `xcrun xcresulttool get test-results tests --path evidence/runtime-review/ios-unit.xcresult --format json` confirms specific unit methods; the seven-journey bundle does not include the cited requested UI method names. A suite run proves a method ran only when its exact testcase is present; it does not prove unasserted outcomes.

| AC | Platform | Behavior | Production entry / completion / cleanup | Existing test file + method | Direct observable assertion | Current-source run evidence | Assessment |
|---|---|---|---|---|---|---|---|
| Home FR-007 AC-012 | Android + iOS | Shared loading | Home entry `onShown`/`load` and `loadIfNeeded`/`startLoad`, completion publishes shared Loading→Loaded/Error; lifecycle/session reset clears/cancels. | `HomeViewModelTest#sharedLoading`; `HomeViewModelTests#sharedLoading` | Both section states remain loading during held shared request. | Android XML `runtime-review/android-unit-xml/TEST-com.example.notesapp.HomeViewModelTest.xml`; iOS `runtime-review/ios-unit-summary.json` (full suite). | Covered |
| Home FR-007 AC-013 | Android + iOS | Recent folder name/order | Same Home load; mapper sorts folder last-updated newest first; completion publishes actual folder previews. | `HomeViewModelTest#foldersNewestFirst`; `HomeViewModelTests#foldersNewestFirst` | Expected folder ID/name ordering equals newest-first. | Same Android HomeViewModel XML; iOS full-suite xcresult `runtime-review/ios-unit.xcresult`. | Covered |
| Home FR-007 AC-014 | Android + iOS | No folders | Home preview load maps empty folders and publishes empty state. | `HomeViewModelTest#noFolders`; `HomeViewModelTests#noFolders` | Empty folders, no fixture/sample rows. | Same suite evidence. | Covered |
| Home FR-007 AC-015 | Android + iOS | Shared load failure/retry | Home completion maps failed shared request to one retryable error; retry re-enters shared load. | `HomeViewModelTest#sharedFailure`; `HomeViewModelTests#sharedFailure` | Error state for shared sections; retry affordance/state. | Same suite evidence; full device journeys in `runtime-review/android-journeys.xml`, `ios-journeys.xcresult` (not isolated AC proof). | Covered |
| Home FR-007 AC-024 | Android + iOS | Recursive folder note count | Home preview mapper builds descendant counts; completion attaches count to folder cards. | `HomeViewModelTest#recursiveCounts`; `NotesSessionIntegrationTest#testHomePreviewCountsDeepDescendantsOnceAndTerminatesFolderCycles`; `HomeViewModelTests#recursiveCounts`; `NotesSessionIntegrationTests#testHomePreviewCountsDeepDescendantsOnceAndTerminatesFolderCycles` | Nested descendants counted once; cycle termination. | Android Home + NotesSession XML in `runtime-review/android-unit-xml/`; iOS `runtime-review/ios-unit.xcresult`. | Covered |
| Home FR-007 AC-025 | Android + iOS | Zero count | Home completion emits a folder preview with zero children. | `HomeViewModelTest#zeroCount`; `HomeViewModelTests#zeroCount` | Android renders “0 notes”; iOS formats the zero plural resource as “0 notes”. | Android `runtime-review/android-unit-xml/TEST-com.example.notesapp.HomeViewModelTest.xml`; iOS `runtime-review/ios-unit.xcresult`. | Covered |
| Home FR-008 AC-016 | Android + iOS | Shared loading | `android/.../ui/notes/viewmodel/HomeViewModel.kt` + `HomeScreen.kt`; iOS `NotesTakingAppiOS/ViewModels/HomeViewModel.swift` + `Views/Tabs/HomeScreen.swift`; loading/result completion and session reset paths. | `HomeViewModelTest#sharedLoading`; `HomeViewModelTests#sameSharedLoading` | held shared request keeps folders and notes in loading state. | Android `runtime-review/android-unit-xml/TEST-com.example.notesapp.HomeViewModelTest.xml`; iOS `runtime-review/ios-unit.xcresult` (126-test run). | Covered |
| Home FR-008 AC-017 | Android + iOS | Note cards/title/body | `android/.../ui/notes/viewmodel/HomeViewModel.kt` + `HomeScreen.kt`; iOS `NotesTakingAppiOS/ViewModels/HomeViewModel.swift` + `Views/Tabs/HomeScreen.swift`; loading/result completion and session reset paths. | `HomeViewModelTest#allNotePreviews`; `HomeViewModelTests#allNotePreviews` | actual titles and excerpt projection; no folder/time card fields. | Android `runtime-review/android-unit-xml/TEST-com.example.notesapp.HomeViewModelTest.xml`; iOS `runtime-review/ios-unit.xcresult` (126-test run). | Covered |
| Home FR-008 AC-018 | Android + iOS | No notes | `android/.../ui/notes/viewmodel/HomeViewModel.kt` + `HomeScreen.kt`; iOS `NotesTakingAppiOS/ViewModels/HomeViewModel.swift` + `Views/Tabs/HomeScreen.swift`; loading/result completion and session reset paths. | `HomeViewModelTest#noNotes`; `HomeViewModelTests#noNotes` | empty notes state and no sample cards. | Android `runtime-review/android-unit-xml/TEST-com.example.notesapp.HomeViewModelTest.xml`; iOS `runtime-review/ios-unit.xcresult` (126-test run). | Covered |
| Home FR-008 AC-019 | Android + iOS | Retry shared load | `android/.../ui/notes/viewmodel/HomeViewModel.kt` + `HomeScreen.kt`; iOS `NotesTakingAppiOS/ViewModels/HomeViewModel.swift` + `Views/Tabs/HomeScreen.swift`; loading/result completion and session reset paths. | `HomeViewModelTest#retryReloadsPreviewsAfterFailure`; `HomeViewModelTests#retrySharedLoad` | retry makes a second load and emits resulting loaded/empty/error. | Android `runtime-review/android-unit-xml/TEST-com.example.notesapp.HomeViewModelTest.xml`; iOS `runtime-review/ios-unit.xcresult` (126-test run). | Covered |
| Home FR-008 AC-020 | Android + iOS | Session change/stale request | `android/.../ui/notes/viewmodel/HomeViewModel.kt` + `HomeScreen.kt`; iOS `NotesTakingAppiOS/ViewModels/HomeViewModel.swift` + `Views/Tabs/HomeScreen.swift`; loading/result completion and session reset paths. | `HomeViewModelTest#sessionChangeRejectsStale`; `HomeViewModelTests#sessionChangeRejectsStale` | old generation result not published; prior content cleared. | Android `runtime-review/android-unit-xml/TEST-com.example.notesapp.HomeViewModelTest.xml`; iOS `runtime-review/ios-unit.xcresult` (126-test run). | Covered |
| Home FR-008 AC-021 | Android + iOS | Empty body | `android/.../ui/notes/viewmodel/HomeViewModel.kt` + `HomeScreen.kt`; iOS `NotesTakingAppiOS/ViewModels/HomeViewModel.swift` + `Views/Tabs/HomeScreen.swift`; loading/result completion and session reset paths. | `HomeViewModelTest#emptyBody`; `HomeViewModelTests#emptyBody` | body preview absent for empty content. | Android `runtime-review/android-unit-xml/TEST-com.example.notesapp.HomeViewModelTest.xml`; iOS `runtime-review/ios-unit.xcresult` (126-test run). | Covered |
| Home FR-008 AC-022 | Android + iOS | Blank title | `android/.../ui/notes/viewmodel/HomeViewModel.kt` + `HomeScreen.kt`; iOS `NotesTakingAppiOS/ViewModels/HomeViewModel.swift` + `Views/Tabs/HomeScreen.swift`; loading/result completion and session reset paths. | `HomeViewModelTest#blankTitle`; `HomeViewModelTests#blankTitle` | display title becomes Untitled note. | Android `runtime-review/android-unit-xml/TEST-com.example.notesapp.HomeViewModelTest.xml`; iOS `runtime-review/ios-unit.xcresult` (126-test run). | Covered |
| Home FR-008 AC-023 | Android + iOS | Same-session retained state | Android `HomeViewModel` retains loaded preview across tab selection; iOS `HomeViewModel` retains the loaded state while tabs switch. | Android `AuthenticatedHomeJourneyTest#testNoteManagementReturnToHomeWithinTheSameSession`; iOS `AuthenticatedHomeJourneyTests#testNoteManagementReturnToHomeWithinTheSameSession` | Previously loaded titles remain visible after returning to Home. | Android `runtime-review/android-journeys.xml`; iOS `evidence/stage-gates/us-2-code-quality-fix-ios.log` (journey passed). | Covered |
| Home FR-009 AC-029 | Android + iOS | Editable note options and dismiss | Home card opens `ItemActionsViewModel`; dismissal clears the sheet without issuing a mutation. | Android `ItemActionsViewModelTest#openShowsTheActionsSheet`; iOS `SheetActionsTests#dismissingIdleNoteActionsClosesSheetWithoutChangingItem`; iOS UI `AuthenticatedHomeJourneyTests+NoteArchive#testHomeNoteArchiveOptionsSheetOffersArchive` | New tests assert the sheet closes and the fake repository has no calls. | Android dismissal test passed (1 test) and iOS SheetActionsTests passed (15 tests), `evidence/fix-findings/android-dismissal-focused-retry.log` and `evidence/fix-findings/ios-dismissal-suite.log`; iOS options-sheet journey passed in `evidence/stage-gates/us-2-code-quality-fix-ios.log`. | Targeted dismissal verification passed; Stage 4 suite rerun passed |
| Home FR-009 AC-032 | Android + iOS | Read-only options blocked | Home maps read-only note targets to disabled actions; ViewModel guards mutation commands. | Android `ItemActionsSheetTest#readOnlyNoteOptionsAreAllDisabled`; iOS `AuthenticatedHomeJourneyTests+NoteArchive#testHomeReadOnlyNoteOptionsAreAllDisabled`; ViewModels `ItemActionsViewModelTest#readOnlyOrUnversionedTargetsDoNothing` and `SheetActionsTests#readOnlyOrUnversionedTargetsDoNothing` | Four action rows disabled; taps do not call the fake repository; iOS Home UI verifies no DELETE. | Android read-only UI method passed in `evidence/fix-findings/android-ui-fix-focused-retry.log`; iOS passed in `evidence/stage-gates/us-2-code-quality-fix-ios.log`; Stage 4 suite rerun passed. | Targeted assertion and UI verification passed |
| Folders FR-006 AC-013 | Android + iOS | Count each collection | Folders entry `onShown`/`load`, `onHidden`/`reset`, `onSessionChanged`; iOS `shown`/`startLoad`, `hidden`/`reset`, session observer. Completion writes counts/load/error or drops stale request. | `FoldersViewModelTest#countsPerCollection`; `FoldersViewModelTests#testCountsPerCollection` | counts separate collection rows. | Android `runtime-review/android-unit-xml/TEST-com.example.notesapp.FoldersViewModelTest.xml`; iOS `runtime-review/ios-unit.xcresult` (full suite). | Covered |
| Folders FR-006 AC-014 | Android + iOS | Loading counts | Folders entry `onShown`/`load`, `onHidden`/`reset`, `onSessionChanged`; iOS `shown`/`startLoad`, `hidden`/`reset`, session observer. Completion writes counts/load/error or drops stale request. | `FoldersViewModelTest#loadingState`; `FoldersViewModelTests#testLoadingState` | loading state before response. | Android `runtime-review/android-unit-xml/TEST-com.example.notesapp.FoldersViewModelTest.xml`; iOS `runtime-review/ios-unit.xcresult` (full suite). | Covered |
| Folders FR-006 AC-015 | Android + iOS | Failure and retry | Folders entry `onShown`/`load`, `onHidden`/`reset`, `onSessionChanged`; iOS `shown`/`startLoad`, `hidden`/`reset`, session observer. Completion writes counts/load/error or drops stale request. | `FoldersViewModelTest#failureAndRetry`; `FoldersViewModelTests#testFailureAndRetry` | failure then retry loads and publishes results. | Android `runtime-review/android-unit-xml/TEST-com.example.notesapp.FoldersViewModelTest.xml`; iOS `runtime-review/ios-unit.xcresult` (full suite). | Covered |
| Folders FR-006 AC-016 | Android + iOS | Current counts on return | Folders entry `onShown`/`load`, `onHidden`/`reset`, `onSessionChanged`; iOS `shown`/`startLoad`, `hidden`/`reset`, session observer. Completion writes counts/load/error or drops stale request. | `FoldersViewModelTest#reloadsOnOpen`; `FoldersViewModelTests#testReloadsOnOpen` | hide/show causes second load and refreshed result. | Android `runtime-review/android-unit-xml/TEST-com.example.notesapp.FoldersViewModelTest.xml`; iOS `runtime-review/ios-unit.xcresult` (full suite). | Covered |
| Folders FR-006 AC-017 | Android + iOS | Session end | Folders entry `onShown`/`load`, `onHidden`/`reset`, `onSessionChanged`; iOS `shown`/`startLoad`, `hidden`/`reset`, session observer. Completion writes counts/load/error or drops stale request. | `FoldersViewModelTest#sessionChangeDiscards`; `FoldersViewModelTests#testSessionChangeDiscards` | session change clears state/discards stale result. | Android `runtime-review/android-unit-xml/TEST-com.example.notesapp.FoldersViewModelTest.xml`; iOS `runtime-review/ios-unit.xcresult` (full suite). | Covered |
| Folders FR-008 AC-022 | Android + iOS | Tree contents | Folders screen observes ViewModel tree/load state; completion/retry updates tree or error; reset clears stale tree. | `FoldersTreeStructureTest#treeReady`; `FoldersTreeTests#buildsOwnedActiveTree` | rows/order/indentation. | Android Folders tree/Home unit XML under `runtime-review/android-unit-xml/`; iOS `runtime-review/ios-unit.xcresult`. | Named methods passed — refreshed Android unit XML under `evidence/fix-reverify-reopen/android/unit-xml/` and iOS `evidence/final-independent-ios-test-inventory.json`; assertions inspected. These methods prove the listed assertions, not necessarily every clause of the AC. (2026-12-13) |
| Folders FR-008 AC-023 | Android + iOS | Expand/collapse | Folders screen observes ViewModel tree/load state; completion/retry updates tree or error; reset clears stale tree. | `FoldersViewModelTest#expandCollapseAndResetOnOpen`; `FoldersTreeTests#expandCollapseAndResetOnOpen` | expanded set changes and rows hide/reappear. | Android Folders tree/Home unit XML under `runtime-review/android-unit-xml/`; iOS `runtime-review/ios-unit.xcresult`. | Named methods passed — refreshed Android unit XML under `evidence/fix-reverify-reopen/android/unit-xml/` and iOS `evidence/final-independent-ios-test-inventory.json`; assertions inspected. These methods prove the listed assertions, not necessarily every clause of the AC. (2026-12-13) |
| Folders FR-008 AC-024 | Android + iOS | Empty tree | Folders screen observes ViewModel tree/load state; completion/retry updates tree or error; reset clears stale tree. | `FoldersViewModelTest#emptyTree`; `FoldersTreeTests#emptyLoadingAndFailedTree` | empty tree state. | Android Folders tree/Home unit XML under `runtime-review/android-unit-xml/`; iOS `runtime-review/ios-unit.xcresult`. | Named methods passed — refreshed Android unit XML under `evidence/fix-reverify-reopen/android/unit-xml/` and iOS `evidence/final-independent-ios-test-inventory.json`; assertions inspected. These methods prove the listed assertions, not necessarily every clause of the AC. (2026-12-13) |
| Folders FR-008 AC-025 | Android + iOS | Tree loading/failure | Folders screen observes ViewModel tree/load state; completion/retry updates tree or error; reset clears stale tree. | `FoldersTreeStructureTest#treeLoading`; `FoldersTreeStructureTest#treeFailed`; `FoldersTreeTests#emptyLoadingAndFailedTree` | loading/error/retry presentation. | Android Folders tree/Home unit XML under `runtime-review/android-unit-xml/`; iOS `runtime-review/ios-unit.xcresult`. | Named methods passed — refreshed Android unit XML under `evidence/fix-reverify-reopen/android/unit-xml/` and iOS `evidence/final-independent-ios-test-inventory.json`; assertions inspected. These methods prove the listed assertions, not necessarily every clause of the AC. (2026-12-13) |
| Folders FR-010 AC-031 | Android + iOS | Folder actions sheet | Folders tree row opens the shared action sheet; dismissal clears its target and retains the tree. | Android `FoldersTreeJourneyTest#actionsSheetsOfferEveryActionAndDismiss`; iOS `FoldersTreeJourneyTests#testFolderActionsSheetOffersActionsAndDismisses` | Folder name and all five enabled actions appear, then dismissal returns to the tree. | Android current-source method passed in `evidence/fix-findings/android-ui-fix-focused-retry.log`; iOS passed in `evidence/stage-gates/us-2-code-quality-fix-ios.log`; Stage 4 suite rerun passed. | Targeted journey verification passed |
| Folders FR-010 AC-032 | Android + iOS | Note actions sheet | Folders note row opens the shared action sheet; dismissal clears its target and retains the tree. | Android `FoldersTreeJourneyTest#actionsSheetsOfferEveryActionAndDismiss`; iOS `FoldersTreeJourneyTests#testNoteActionsSheetHasNoDescriptionAndDismisses` | Note name and allowed actions appear; Description is absent; dismissal returns to the tree. | Android current-source method passed in `evidence/fix-findings/android-ui-fix-focused-retry.log`; iOS passed in `evidence/stage-gates/us-2-code-quality-fix-ios.log`; Stage 4 suite rerun passed. | Targeted journey verification passed |
| Folders FR-010 AC-033 | Android + iOS | Dismiss actions sheet | Scrim/back dismissal clears the action sheet when no request is running. | Android `FoldersTreeJourneyTest#actionsSheetsOfferEveryActionAndDismiss`; iOS `FoldersTreeJourneyTests#testFolderActionsSheetOffersActionsAndDismisses` and `#testNoteActionsSheetHasNoDescriptionAndDismisses` | Sheet disappears; Folders tree remains visible. | Android current-source method passed in `evidence/fix-findings/android-ui-fix-focused-retry.log`; iOS passed in `evidence/stage-gates/us-2-code-quality-fix-ios.log`; Stage 4 suite rerun passed. | Targeted journey verification passed |
| Note Sharing FR-005 AC-014 | Android; iOS | Shared notes appear in Folders Shared and Home Shared filter | Folders mapper separates shared items; current Home screen has All Notes and folder cards but no Shared filter. | Android/iOS collections mapper; `NotesSessionIntegrationTest#testHomePreviewMapsSharedMixedItemsFromOneUnfilteredRequest`; iOS `FoldersTreeTests#buildsOwnedActiveTree` confirms shared rows are excluded from My Notes. | Shared mapping exists, but no Home Shared-filter assertion or direct base-screen Shared-section assertion was found. | Android/iOS unit suites in `runtime-review/`; source paths and test sources recorded above. | Existing product/requirements mismatch outside this approved refactor: Home Shared filter is not implemented. |
| Note Sharing FR-005 AC-015 | Android; iOS | All Notes combines owned+shared; Shared filters shared | Home preview maps the unfiltered result; current Home state supports folder selection/search but no Shared filter. | Android `HomeViewModelTest#allNotePreviews`; iOS `HomeViewModelTests#allNotePreviews`; no Shared-selection state method exists. | Mixed note previews are mapped, but Shared selection cannot be asserted because the control/state is absent. | Android `runtime-review/android-unit-xml/TEST-com.example.notesapp.HomeViewModelTest.xml`; iOS `runtime-review/ios-unit.xcresult`. | Existing product/requirements mismatch outside this approved refactor; implementing the filter needs approved scope. |
| Note Sharing FR-005 AC-016 | Android; iOS | Read-only editor controls/share omitted; full access editable | Read-only state maps to non-editable note actions. The Android editor behavior is outside this approved refactor; no iOS editor flow is in this capability scope. | Android `ItemActionsViewModelTest#readOnlyOrUnversionedTargetsDoNothing`; iOS N/A for editor clause; `SheetActionsTests#readOnlyOrUnversionedTargetsDoNothing` covers shared action guard. | Action mutations are suppressed; no editor/share-control assertion exists in this flow. | Android/iOS ViewModel unit suites ran in `runtime-review/`; source inspection confirms no editor screen in the touched flow. | Existing editor requirement is outside the approved refactor scope; no editor behavior is claimed covered. |
| Note Sharing FR-005 AC-023 | Android; iOS | Read-only actions disabled/omitted; mutations are not sent | `ItemActionsViewModel` checks editable before invoking the action repository; Home/Folders sheets render disabled rows for read-only targets. | Android `ItemActionsViewModelTest#readOnlyOrUnversionedTargetsDoNothing`, `ItemActionsSheetTest#readOnlyNoteOptionsAreAllDisabled`; iOS `SheetActionsTests#readOnlyOrUnversionedTargetsDoNothing`, `AuthenticatedHomeJourneyTests+NoteArchive#testHomeReadOnlyNoteOptionsAreAllDisabled`, and `FoldersSearchJourneyTests#testResultRowsOpenAndCloseOpenSheetsAndKeepTheSharedLimits` | Fake repositories have no calls; UI tests verify disabled rows/no DELETE. | Android ViewModel XML in `runtime-review/android-unit-xml/`; iOS cases passed in `evidence/stage-gates/us-2-code-quality-fix-ios.log`. | Covered for client mutation blocking; no claim of server-side authorization |
| Note Sharing FR-005 AC-024 | Android; iOS N/A | Rejected HTTP mutation does not use offline local mutation fallback (Android only) | `DefaultItemActionsRepository` sends the request, maps HTTP/I/O failure to `Failed`, and has no local write path. | Android `DefaultItemActionsRepositoryTest#testHttpErrorNoResponseBadConfigurationAndBadBodyAreFailures`; iOS N/A — Android-only AC. | HTTP 500 and offline I/O errors return `ItemChangeResult.Failed`. | Android `runtime-review/android-unit-xml/TEST-com.example.notesapp.DefaultItemActionsRepositoryTest.xml`; iOS N/A. | Covered by failure-result test plus inspected no-local-write implementation |

**Pre-existing / out-of-scope gaps:** Note Sharing FR-005 AC-014/015 describe a Home Shared filter absent from current Home source; AC-016 editor behavior is outside the approved refactor scope. This is explicitly separate from the behavior-preserving refactor; no implementation is claimed. The Stage 4 suites and targeted tests passed; the corrected Android geometry assertion now has independent emulator evidence.

## Test Quality Findings

1. Resolved — Android IME restoration now compares both controls against an independent window-bottom anchor; focused emulator execution passed. See re-review below.
2. Per-AC mapping is attached. User-approved scope excludes the Home Shared-filter and editor gaps from this refactor; the gaps remain follow-up requirements and are not claimed verified. The mapped Folders methods have current-source execution evidence. The traceability gate confirms tagged SC mappings, not every capability branch.

Conditional categories: permissions N/A (no permission change); API/data and security inherited from US-1; lifecycle/navigation recorded journeys pass; create failure/retry represented in `FoldersTreeJourneyTests#testFailedCreateKeepsTheSheetWithErrorAndRetry`; IME restoration passed independently on Android. UI conformance approvals are recorded for 18 states in `ui_verification.json`; no golden is claimed as acceptance evidence.

## Coverage and Regression

Recorded quality gates report Android 88.53% and iOS 94.02% overall. No new domain use case or ViewModel was identified in US-2; bug-fix red/green N/A (refactor). Timing review is limited to the inspected IME tests; no full timing audit claimed.

## Verdict

**PASS** — the corrected IME test passed independently, and the approved contract limits Note Sharing to AC-023/024. AC-014–016 remain unverified follow-up requirements.

## Fix Status Overlay

| Source ID / Finding | Fix Status | Evidence / remaining work |
|---|---|---|
| Test Review 1 — IME restoration | Fixed ✅ | Create and Cancel bottoms match the independent window-bottom anchor after dismissal; current-source method and all four IME cases passed on `emulator-5554`. Fresh Android Stage 4: `evidence/fix-reverify-reopen/android/`; iOS evidence remains current because no iOS source changed. |
| Test Review 2 — derived outcomes | Fixed ✅ | In-scope mapping recorded; user-approved amendment excludes AC-014–016, retained as separate unverified follow-up gaps. Android: `evidence/fix-reverify-reopen/android/`; iOS: `evidence/fix-reverify/ios/`. |

## Fix Pass Summary

Both test findings are resolved for the approved scope. Android coverage is 88.53% (1196/1351); iOS coverage is 94.02% from current-source Stage 4 evidence. The Home Shared-filter/editor gaps remain separate unverified follow-ups.



## Amended-scope evaluator re-review — 2026-12-13

The approved intent hash is `18cbe0d7f7c4525607a99c2beedab7aed1d4d70a10ecc3edf0e506dbeba4ca71`; plan hash is `36944c7083c6d7c31333b0403eb717cb02a1d76f66858c042849137d4f860746`. Their scope amendment expressly excludes AC-014/015 and AC-016; the living requirements and exact follow-up dispositions remain in `summary.md`. The prior requirement-reconciliation concern is resolved as a scope issue, not as proof of those outcomes. The in-scope AC-023/024 action guards and error handling remain mapped above. The IME assertion compares both controls against a window-bottom anchor independent of any prior dismissal. Prior current-source independent verification passed as documented in `evidence/final-independent-review-notes.md`.

Fresh review: Android and iOS full-source scans exited 0 (`evidence/amendment-review-android-source.log`, `amendment-review-ios-source-retry.log`); iOS SwiftLint exited 0 (`amendment-review-ios-swiftlint.log`). Initial sandboxed Android Gradle, iOS source and simulator attempts failed due to denied cache or simulator access; elevated retries used. Initial Android forced unit run failed one clone audit because `HARNESS_COMMON_ROOT` was unset; a configured rerun is recorded separately. Fresh runtime reruns are recorded in `evidence/amendment-review-android-unit-configured.log`, `amendment-review-android-device.log`, and `amendment-review-ios-test-retry.log`; see final status below.

Fresh evaluator execution completed: configured `HARNESS_COMMON_ROOT="$PWD/.." ./gradlew testDebugUnitTest --rerun-tasks` exited 0 (329 tests); the initial unset-variable run exited 1 and is retained in `evidence/amendment-review-android-unit-retry.log`. `ANDROID_SERIAL=emulator-5554 bash harness/scripts/run-android-instrumented-tests.sh --all` exited 0 (94 instrumented tests); Android build, ktlint, detekt, lint, Kover and coverage checker exited 0 (88.53%). Logs: `evidence/amendment-review-android-unit-configured.log`, `amendment-review-android-device.log`, `amendment-review-android-quality.log`. iOS focused `xcodebuild` test exited 0 (15 SheetActions unit tests and one folder-action UI journey), log `evidence/amendment-review-ios-focused.log`. The repeated full iOS run was deliberately interrupted (exit 130); prior independent full-scheme evidence remains separately identified in `evidence/final-independent-ios-test.log` (127 Swift Testing, 162 UI XCTest); it is not claimed as this evaluator's run. Source fingerprints still match after execution.

Before the tracker transition, both `check-evaluation-fix-contract.sh --evaluation` commands exited 1 because the 5.0 / Accept verdict requires `To be human reviewed`; those attempts remain in `evidence/amendment-review-android-evaluation.log` and `evidence/amendment-review-ios-evaluation.log`. After the tracker transition, both platform evaluation gates and both `--fix` gates passed (exit 0); final logs are `evidence/finalize-evaluation-android.log`, `finalize-evaluation-ios.log`, `finalize-fix-android.log`, and `finalize-fix-ios.log`. The lifecycle validator also passed after the transition.
