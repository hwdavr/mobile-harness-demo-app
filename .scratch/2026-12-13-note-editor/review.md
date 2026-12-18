# Evaluation

Independent evaluation of slice US-2 (note-editor, T009 final quality gates), Android and iOS, 2026-12-18.
Evaluator did not implement or test the change. All fresh evidence is under
`evidence/review-us2/`.

| Category | Question | Score (0-5) | Notes |
| --- | --- | --- | --- |
| Correctness | Does the implemented behavior match the requested feature? | 3 | Sync, conflict, AC-042 history, More gating and Folders create work on both platforms in fresh runs. iOS does not reconcile an unknown-outcome save before replay (Code Review finding 1): a committed-but-unanswered save is resent with the stale `expectedVersion` and surfaces a false conflict, contrary to the approved Phase 0 decision. Android does reconcile. |
| Verification | Did the required checks actually run, with evidence? | 2 | Fresh: unit (Android 462/0, iOS 192/0), coverage (82.74%, 93.28%), lint/static, full-source rules (both exit 0), slice traceability `--evaluate US-2` (exit 0 both), platform and visual evidence `--evaluate` (exit 0 both). Not passing: feature-wide traceability `--evaluate` exit 1 on both platforms (stale US-1 evidence), evaluation contract exit 1 on both platforms (evidence-table contradictions), combined Android instrumented run exit 1 (IME test crash), combined iOS XCUITest run exit 65 (focus loss; passed on rerun), iOS `ui_verification.json` fails `check-ui-verification-artifact.sh`, AC-034 Partial on both platforms, AC-021 / AC-024 / AC-059 rows Partial on one platform, fixed sleeps in UI tests. |
| Scope discipline | Did the session stay inside the chosen feature scope? | 4 | Slice diff (android `8af3b2a`, ios `29e1270`) maps to T005–T008, T010. Uncommitted `UX/NotesApp.fig`, untracked candidate `.fig`, and submodule pointers belong to other work and were left untouched. |
| Reliability | Does the result survive restart or rerun without repair? | 3 | Fresh combined Android run: 67/68, `NoteEditorJourneyTest#editorTitleKeyboardKeepsTitleStatusAndBackVisible` failed with `RootViewWithoutFocusException` and the process crashed; it passed alone (16/16). Fresh iOS 10-suite run: 48/49, TC-US-2-22 failed-save variant lost keyboard focus; passed on rerun. With the two FoldersSearch failures recorded at Test stage, four intermittent journey failures, none root-caused. |
| Maintainability | Is the code and documentation clear enough for the next session? | 4 | Clear layering and comments. New SwiftLint warnings in US-2 code (cyclomatic complexity 16 and 51-line body in `EditorViewModel+Sync.swift`, `FoldersViewModel.swift` over file and type length). |
| Handoff readiness | Can a fresh session continue work from repo artifacts only? | 4 | Summary, receipts and evidence are thorough. iOS `ui_verification.json` still records build/static checks as `NOT RUN (orchestrator)`; US-1 evidence rows still cite suites US-2 moved tests out of. |
| Code & Test Review | Do the platform format/static-analysis/lint checks (Ktlint, Detekt, Lint / SwiftLint), the full-source rules bundle, and comprehensive test reviews pass? | 3 | All static gates exit 0. Test Review is REVISION REQUIRED (Partial acceptance rows, fixed sleeps, stale US-1 evidence); Code Review is REVISION REQUIRED (iOS unknown-save reconciliation, failed combined instrumented run, iOS UI artifact). |
| Rule Applicability | Does every approved rule decision have diff-trigger reconciliation and evidence in both review reports? | 4 | All ten rows reconciled in both parts; ANL Not applicable is supported by the diff. API evidence is client-side only: the backend has no independent review and is not deployed (approved user decision to proceed, recorded 2026-12-16), so the server guarantees remain unverified by this review. |

### Overall: 3.4 / 5

Never choose an independent overall score. 5.0 / 5 requires Accept (tracker: To be human
reviewed); any lower score requires Revise or Block (tracker: To be fixed).

## Platform Hard Gate

- Platform Capability Matrix present in the plan's platform contract: Yes
- Minimum, target, and important API boundaries explicitly tested: No
- Unsupported environment policy is `fail_loudly`: Yes
- Real instrumented platform-boundary test passed: Yes
- Fake-only or JVM-only evidence used as the sole platform proof: No

Notes: Android API 24 / API 34 and iOS 18 rows are user-approved exceptions (2026-12-14, 2026-12-15) and
remain not run; they are not counted as passes. The real boundary tests passed fresh on API 33
(`NoteEditorJourneyTest#homeDraftPersistsAcrossEditorReturnAndReopen`, in the 16/16 class rerun) and on
iOS 26.5 (`EditorDraftJourneyTests/testHomeDraftPersistsAcrossRestartWithSystemKeyboard`, suite passed in the fresh
10-suite run, `evidence/review-us2/ios-ui.log`).
`check-platform-evidence.sh --evaluate` exits 0 on both platforms.

## Rule Applicability Hard Gate

- Complete approved matrix exists in the feature specification: Yes
- The Code Review part includes all ten reconciliation rows: Yes
- The Test Review part includes all ten reconciliation rows: Yes
- Every `Not applicable` / exception decision is supported by the diff and cited approval: Yes

## Visual Verification Hard Gate *(when the slice owns the conformance review: Visual verification Yes in the plan's `## Slices`)*

- Every `UI_contract.md` state has a review capture rendered at its Viewport (Pen frame size and density): Yes
- Every state's structural check (test identifiers present, ordered, bounds within tolerance) passes: Yes
- The user approved every state side by side with its approved design in `ui_verification.json`: Yes
- `ui_verification.json` passes `check-ui-verification-artifact.sh`; no screenshot golden was recorded or compared: No
- Reused registered components are called from the changed UI files, and the UI-framework "Registered design-system components" rule passes: Yes
- `check-visual-evidence-contract.sh "$FEATURE_DIR" --evaluate` exits 0: Yes
- Rich-text/inline-formatting appearance claims assert the rendered AnnotatedString span styles: N/A

Notes: 30/30 states per platform are `approved`, and every `capture_sha256` matches its file (recomputed
during this review). `check-ui-verification-artifact.sh "$FEATURE_DIR" ui_verification.json android` exits 0;
the same for `ios` exits 1: `every build_and_static_checks entry must be PASS` (all three iOS entries read
`NOT RUN (orchestrator)`). No rich-text appearance claim is in US-2 scope (formatting is deferred).

## Evidence Contract

Static-quality evidence includes `bash harness/scripts/check-full-source-rules.sh` on the full tree
(Android exit 0, iOS exit 0, both run during this review). The evaluation contract
(`check-evaluation-fix-contract.sh --platform android|ios "$FEATURE_DIR" --evaluation`) exits 1 on both
platforms before reaching the scoring checks (Code Review finding 7). Its tracker-routing check also cannot
pass until the orchestrator moves the tracker to `To be fixed`, which this evaluator was told not to do.
`check-feature-lifecycle.sh` exits 1 only because T009 is unchecked (expected, recorded).

## Verdict

**Revise**

## Required Follow-Up

- Missing evidence: AC-034 edit-blocking, no-draft-discarded and archive-return outcomes on both
  platforms; AC-021 cross-process late answer (Android); AC-024 saved-generation draft removal (iOS UI);
  AC-059 favorite result update (iOS UI); refreshed US-1 evidence for TC-US-1-24 (Android) and TC-US-1-42
  (iOS) scoped to the suites the tests now live in; a passing combined Android instrumented run; iOS
  `ui_verification.json` build/static entries.
- Required fixes: Code Review findings 1–7 and Test Review findings T1–T6.
- Next review trigger: harness-fix pass on the `To be fixed` tracker state, then a fresh evaluator rerun
  of `check-acceptance-test-traceability.sh --evaluate` (unscoped) and the combined instrumented and
  XCUITest runs.

# Code Review

## Review Scope and Evidence Provenance

| Item | Value |
|---|---|
| Change / slice | note-editor US-2 (T005–T008, T010); T009 under review |
| Current commit; merge base or prior reviewed commit | common `c9b3ed2` (branch `harness/rule-triggers`); android `8af3b2a` vs `b5de468` (HEAD `0fc7ff2` changes only `.agents/rules/compose-rules.md`); ios `29e1270` vs `f2e7074` (HEAD `cdbf373` changes only `.agents/gates/ci-checks.md`, `harness/platform_adapter.py`). App source at HEAD is identical to the slice commits. |
| Baselines reviewed | `intent.md`, `specs/note-editor.md`, `specs/folders-tab.md`, `implementation-plan.md` (Rule Applicability, `## Slices` US-2, Acceptance Coverage, platform contract), `tasks.md` US-2, `summary.md` `## Slice US-2` and close-out, `UI_contract.md`, `ui_verification.json`; Test Review part below |
| Changed production and test files reviewed | Android 61 files (key: `NoteSyncUseCase.kt`, `DefaultNoteSyncRepository.kt`, `EditorViewModel.kt`, `AndroidDraftStore.kt`, `DraftSyncJson.kt`, `NoteContentJsonCodec.kt`, `NoteParagraph.kt`, `EditorRoute.kt`, `EditorRecovery.kt`, `EditorMoreSheet.kt`, `FoldersViewModel.kt`, `MainActivity.kt`, `NoteEditorSyncJourneyTest.kt`, `AccountDraftIsolationTest.kt`); iOS 67 files (key: `EditorViewModel+Sync.swift`, `EditorViewModel+Actions.swift`, `EditorViewModel.swift`, `SyncEditorNote.swift`, `DefaultNoteSyncRepository.swift`, `EditorDraftStore.swift`, `EditorNote.swift`, `NotesService.swift`, `MainTabView.swift`, `FoldersViewModel.swift`, `EditorConflictViews.swift`, UI test suites) |
| Independently executed checks | See Build & Test Results; logs under `evidence/review-us2/` |
| Recorded / up-to-date / skipped checks | Android `ktlintCheck`, `detekt`, `assembleDebug` reported UP-TO-DATE on the second Gradle run (inputs unchanged since their successful execution in the first run of this review). Backend PostgreSQL evidence is recorded in `NotesAppBackend` (not re-run; outside this repo). Android API 24/34 and iOS 18 rows: approved exceptions, not run. |

## Rule Applicability Reconciliation

| Rule ID | Approved decision / rationale | Trigger observed | Evidence checked | Result |
|---|---|---|---|---|
| ARCH | Required — state, domain and repositories | New use case, repositories, DTOs, view-model state on both platforms | Full-source architecture checkers exit 0 (both); DTOs stay in data layer (`NotesService`, `DefaultNoteSyncRepository`); `NoteSyncUseCase` (domain) owns sync; view models own UI state only | PASS |
| IMPL | Required — complete recovery and mutation paths | Sync, replay, conflict, history, More actions | iOS unknown-outcome save is replayed without the planned reconciliation read (finding 1); no placeholders, `TODO()` or no-op handlers found in the diff | REVISION REQUIRED |
| TEST | Required — unit, integration, runtime, coverage | New feature tests | Unit and coverage pass; acceptance rows Partial and combined instrumented run exit 1 (Test Review) | REVISION REQUIRED |
| SUI | Required — editor and sheet UI | Editor, dialogs, More, Rename/Move sheets | Compose/SwiftUI full-source rules exit 0; 30/30 states approved per platform; iOS `ui_verification.json` fails its validator (finding 4) | REVISION REQUIRED |
| L10N | Required — new labels and errors | `strings.xml` (+17), `Localizable.xcstrings` (+232) | Localization full-source checkers exit 0 on both platforms | PASS |
| NAV | Required — editor entry and return | Folders create opens editor; archive returns; Back | Navigation checkers exit 0; journeys `J-NOTE-EDITOR-SAVE-*`, `J-NOTE-EDITOR-FOLDERS-CREATE-*` validate (exit 0) and their tests passed fresh; archive-return from editor has no Platform UI test (Test Review T1) | PASS (with Test Review gap) |
| API | Required — new service contract | `POST /v1/notes` replay, `PATCH /v1/notes/{itemID}` | Client DTOs match `sharedContracts/openapi.yaml`; shared scenarios driven on both platforms. Backend not independently reviewed or deployed (finding 6) | PASS (client side) |
| OBS | Required — safe diagnostics | New `Log.w` / `Logger` calls | New logs carry HTTP status, exception class or `DraftFailure` enum only; no note text, title, token or identifier | PASS |
| ANL | Not applicable — analytics: none | No analytics call in either diff | grep of both diffs: no analytics/event API added | PASS |
| SEC | Required — account, storage, network boundaries | Encrypted draft store changes, history container, session generation checks | AES/Keystore and Keychain stores unchanged in kind; history kept in the same per-account encrypted container; late responses dropped by session generation (`isBoundSessionCurrent`, `sessionChanged`); AI-security and full-source checks exit 0; fresh `AccountDraftIsolationTest` 3/3 | PASS |

## Requirement-to-Production Traceability

| Source ID | Required behavior | Production entry point | Completion / cleanup path | Test evidence | Result |
|---|---|---|---|---|---|
| FR-013 / AC-017 | Folders-created note opens in editor | Android `FoldersViewModel` create → `MainActivity` nav; iOS `FoldersViewModel` → `MainTabView` | Client id kept for Retry; created note opens | TC-US-2-01 fresh pass both | PASS |
| FR-014 / AC-018 | Save and reopen | `EditorViewModel.edit` → `NoteSyncUseCase.sync` / `synchronize()` | `acknowledge` deletes exact generation / `discardSaved` | TC-US-2-02 fresh pass both | PASS |
| AC-019 | Edit during save | Serialized send lock / `syncing` flag; newer text re-sent | `acknowledge` returns null → next exchange | TC-US-2-03 fresh pass both | PASS |
| AC-020 | Failure or unknown outcome, Retry, no duplicate create | Android `RemoteWrite.Unknown` keeps `pending`, `resume` reads and compares; iOS keeps `sync.sent` and replays | Android correct; iOS save replay skips the comparison read | TC-US-2-04 both; no test of a committed-but-unanswered save on iOS | REVISION REQUIRED (iOS) |
| AC-021 | Account change | Session generation keys and bound-session checks | Late results dropped | Android `AccountDraftIsolationTest` 3/3 fresh; iOS TC-US-2-05 | PASS |
| AC-024 | Exact-generation cleanup | Android `drafts.delete(noteId, generation)`; iOS `discard(id:generation:)` | Newer edit persisted | TC-US-2-06 (Partial on iOS) | PASS (code) |
| AC-025 / AC-026 / AC-027 | Conflict dialog, manual copy, latest unavailable | `showConflict`, `viewLatest`, `viewDraft`, copy | No overwrite after 409 | TC-US-2-07/08/09 fresh pass both | PASS |
| AC-042 | Conflict draft to history | Android `DraftStore.archiveKept` in `acknowledge`; iOS `archiveConflictDraft` before confirm | Failure keeps request pending | TC-US-2-22 fresh pass both | PASS |
| AC-040 / AC-041 | Classify content; save v1 paragraphs keeping ids | `NoteContentJsonCodec` / `NoteDocument` | Open without edit never writes | TC-US-2-10/11 fresh pass both | PASS |
| FR-018 / AC-032 | Eligible More actions | Android `publishTarget`; iOS `EditorViewModel+Actions` eligibility | `actionApplied` reloads | TC-US-2-12 fresh pass both | PASS |
| AC-034 | No race; no draft discarded; archive returns | Android `acceptsEdits` blocks edits while `actionRunning`; iOS `editable` false while `actionRunning` | Archive → leave editor (iOS `archiveLeavesTheEditorAfterTheMerge` unit) | Partial both platforms | PASS (code) / evidence gap in Test Review |
| AC-035 | Action failure | Existing item-action failure dialog | Draft intact | TC-US-2-14 fresh pass both | PASS |
| folders-tab AC-026–AC-030, AC-059, AC-060 | Add sheet, create, failure, session end, search actions | `FoldersViewModel` both platforms | Client id reuse; session discard | TC-US-2-15–21 fresh pass (AC-059 favorite Partial on iOS) | PASS |
| SC-001, SC-002, SC-004, SC-005 | Journey outcomes | Production entries | — | Journeys and rows above | PASS except the AC-020 iOS gap (SC-002) |

## State Completion and Reachability Audit

| Changed state, callback, job, or listener | Set / entry point | Production completion or cleanup call site | Test-only substitute? | Result |
|---|---|---|---|---|
| Android `PendingSave` (`sync.pending`) | `prepare()` before send | `acknowledge` / `conflicted` / `Rejected` clear it; `Unknown` keeps it for `resume` | No | PASS |
| iOS `sync.sent` (unconfirmed snapshot) | `synchronize()` | `.saved` / `.conflict` clear it; thrown error keeps it and replays unchanged | No | REVISION REQUIRED — replay path lacks reconciliation (finding 1) |
| Android `actionRunning` / `refreshing` | `actionRunning(true)`, `actionApplied()` | `finally` in `actionApplied` resets | No | PASS |
| iOS `actionRunning` (`items?.sheet` / `items?.move`) | Item action start | Item action completion clears sheet/move | No | PASS |
| Kept conflict draft → history | Save after conflict | Android `archiveKept`; iOS `archiveConflictDraft` | No | PASS |
| iOS `leaveError` guard in `drain()` | Failed leave write | `retry()` clears; Discard leaves | No | PASS |
| Android `acknowledged` cache (per session key) | `acknowledge` | Never pruned within process | No | PASS (bounded by notes edited; note only) |

## Build & Test Results

| Check | Exit code | Commit | Provenance | Result | Failure detail / scope |
|---|---:|---|---|---|---|
| Build (`assembleDebug` / `xcodebuild build`) | 0 / 0 | 8af3b2a / 29e1270 | Independently executed (iOS build inside the `xcodebuild test` runs) | PASS | `evidence/review-us2/android-gradle-env.log`, `ios-unit.log` |
| Unit + integration tests (`testDebugUnitTest` / `xcodebuild test`) | 1 then 0 / 0 | 8af3b2a / 29e1270 | Independently executed | FAIL (documented command) / PASS | Android documented command without `HARNESS_COMMON_ROOT`: 462 run, 1 failed (`CloneDispositionAuditTest`, env var missing; pre-existing, outside US-2) — `android-gradle.log`. With `HARNESS_COMMON_ROOT`: 462/0 — `android-gradle-env.log`. iOS unit target: 192 tests / 22 suites passed — `ios-unit.log` |
| Coverage overall ≥ 80%, new classes ≥ 90% (`koverLog` / xcresult) | 0 / 0 | 8af3b2a / 29e1270 | Independently executed | PASS | Android 82.74% (1898/2294); iOS non-UI 93.28% (3027/3245) |
| On-device UI tests (`run-android-instrumented-tests.sh` / XCUITest) | 1 / 65 | 8af3b2a / 29e1270 | Independently executed | FAIL | Android combined 6-class run: 67/68, `NoteEditorJourneyTest#editorTitleKeyboardKeepsTitleStatusAndBackVisible` `RootViewWithoutFocusException`, "Process crashed" (`android-instrumented.log`); that class alone 16/16 exit 0 (`android-instrumented-rerun/`). All 48 US-2 instrumented tests passed in the combined run. iOS 10-suite run: 48/49, TC-US-2-22 failed-save variant lost keyboard focus (`ios-ui.log`); conflict suite plus structure tests rerun 35/35 exit 0 (`ios-ui-rerun.log`). |
| Formatting and static analysis (`ktlintCheck`, `detekt` / `swiftlint`) | 0 / 0 | 8af3b2a / 29e1270 | Independently executed / up-to-date | PASS | SwiftLint: 26 warnings, 0 errors (finding 5) |
| Platform lint (`lintDebug` / Xcode warnings-as-errors) | 0 / 0 | 8af3b2a / 29e1270 | Independently executed | PASS | |
| `check-full-source-rules.sh` from each affected app root | 0 / 0 | 8af3b2a / 29e1270 | Independently executed | PASS | Complete source tree. iOS first run inside the sandbox exited 1 (SwiftPM manifest blocked by the sandbox); rerun outside the sandbox exit 0. `FAIL AISEC-*` lines are the contract tests' negative fixtures. |
| Suppression audit | 0 | 8af3b2a / 29e1270 | Independently executed (diff grep) | PASS | No new `@Suppress`, `@SuppressLint`, `tools:ignore`, ktlint/detekt disable, baseline, `swiftlint:disable`, `@preconcurrency`. New `#if DEBUG` only wraps `EditorReviewPreviews.swift`, matching every existing ReviewPreviews file. |

## Rule Detail Findings

- [x] ARCH: layer boundaries, DTO containment and state ownership hold; checkers exit 0.
- [ ] IMPL: iOS unknown-outcome save replay lacks the planned reconciliation (finding 1).
- [ ] TEST: acceptance rows Partial; combined instrumented run fails (Test Review).
- [x] No unrelated changes: None in the slice commits. Working tree: `UX/NotesApp.fig` (modified), `UX/NotesApp.note-editor-candidate.fig` (untracked), submodule pointers — not part of US-2, untouched.
- [ ] UI: 30/30 states approved with matching hashes; iOS artifact fails its validator (finding 4); accepted minor differences listed in `ui_verification.json`.
- [x] SEC: rule loaded; no secrets; no user content in logs; drafts and history encrypted per account.

## Release Risk

**Level**: high — the remote sync path depends on an unreviewed, undeployed backend branch
(`NotesAppBackend` `feature/note-editor-sync`), and iOS can show a false conflict after an unknown save
outcome. Backward compatible: yes (new route plus `409` where a race used to overwrite). Feature flag: no.
Force update: no. Backend dependency: yes.

## Required Findings

1. `ios/NotesTakingAppiOS/ViewModels/EditorViewModel+Sync.swift:42-53` with `ios/NotesTakingAppiOS/Domain/Notes/SyncEditorNote.swift:21-26` — after a save whose outcome is unknown (thrown `EditorNoteError.unavailable`: timeout, 5xx, malformed body), `sync.sent` is kept and replayed unchanged with the old `expectedVersion`. If the server had committed it, the replay gets `409` and the user is shown a conflict against their own saved text, and the text becomes a "conflicting draft". The approved plan (Phase 0, "Unknown create/save outcome") requires reconciling an unknown save by an authorized read and exact fields/revision; Android does this in `NoteSyncUseCase.resume`. Required: reconcile a replayed save on iOS (read; equal title/content → acknowledge; equal version → resend; else conflict) and add a unit test for the committed-but-unanswered case.
   > **Fix Status:** Fixed ✅ — `SyncEditorNote` takes `replay:`; a replayed save reads the stored note first (equal title and content acknowledges, same version resends, otherwise conflict); `EditorViewModel+Sync` marks a kept `sync.sent` as a replay. New `NoteEditorUnknownSaveTests` cover the committed-but-unanswered, moved-on conflict, failing reconciliation read and replay matrix cases. Android mirror-check: `NoteSyncUseCase.resume` already reconciles, so no Android change (commit `271515d` (ios); verified: `xcodebuild test -only-testing:NotesTakingAppiOSTests` exit 0, 196 passed, 0 failed (`evidence/fix-reverify/ios-unit.log`, 2026-12-18)).
2. `android/app/src/androidTest/java/com/example/notesapp/NoteEditorJourneyTest.kt` (`editorTitleKeyboardKeepsTitleStatusAndBackVisible`) — fails with `RootViewWithoutFocusException` and crashes the instrumentation process when run after the US-2 suites in one invocation (fresh run, exit 1); passes alone. `ios/NotesTakingAppiOSUITests/EditorConflictJourneyTests.swift` (`testFailedSaveAfterConflictKeepsDraftUnresolvedAndMoreBlocked`, via `EditorJourneyTestCase.swift:136`) failed in the fresh 10-suite run (keyboard focus lost on `editor_body`, exit 65) and passed on rerun. With the two FoldersSearch failures recorded at Test stage, that is four intermittent journey failures in this slice, none root-caused. Required: root-cause the focus loss on both platforms and make the combined runs pass.
   > **Fix Status:** Won't fix — see note. Note: waived by user 2026-12-18; residual risk accepted pending human review. Fixed on iOS: the title autosave (800 ms) answered with a conflict locked the body mid-typing; the conflict journey tests now hold the first save until both edits are typed (`EditorConflictJourneyTests` 5/5, `evidence/fix-pass/ios-ui-r3.log`). Android: `NoteEditorJourneyTest` no longer depends on Espresso window focus and the `NoteEditorSyncJourneyTest` autosave race is fixed (commit `45cbc31`). Still unverified: the original Android `RootViewWithoutFocusException` crash is not reproduced (combined six-class run 68/68 OK, exit 0, `evidence/fix-reverify/android-instrumented-combined-6class.log`; fix-pass runs 3 to 5 also 68/68), but its root cause (why the window lost input focus while the keyboard was up) is not proven. iOS Folders journeys stay intermittent under load and are not root-caused: `FoldersSearchJourneyTests/testResultRowsOpenAndCloseOpenSheetsAndKeepTheSharedLimits` failed in two combined runs (last error `evidence/fix-pass/ios-ui-r4-folders.log` line 41, `folders_search_results` missing after Back). Fix-Stage 4 iOS ten-suite run (`evidence/fix-reverify/ios-ui-10suite.log`): TEST SUCCEEDED, 49 tests, 0 failures, exit 0 (`evidence/fix-reverify/ios-ui-10suite.log`; the focus-loss and FoldersSearch intermittents did not recur in this run).
3. `.scratch/2026-12-13-note-editor/summary.md` US-1 Test Evidence — US-2 moved US-1 tests into new suites (`ColdRestartDraftJourneyTest`, `EditorExistingNoteJourneyTests`), but the US-1 evidence rows still cite the old suite commands, so `check-acceptance-test-traceability.sh --platform android|ios "$FEATURE_DIR" --evaluate` exits 1 (`TC-US-1-24` Android, `TC-US-1-42` iOS). Required: rerun and record suite-scoped evidence for every moved US-1 row.
   > **Fix Status:** Fixed ✅ — `evidence/scripts/android-draft-cold-restart.sh` targets `ColdRestartDraftJourneyTest`; TC-US-1-42..49 have a suite-scoped `EditorExistingNoteJourneyTests` row, and the Test Evidence rows cite these commands (common commit `9e01ee1`; verified: `check-acceptance-test-traceability.sh --platform android` and `--platform ios` `--evaluate` exit 0 (62 and 52 rows), `evidence/fix-reverify/traceability-{android,ios}.log`, 2026-12-18).
4. `.scratch/2026-12-13-note-editor/ui_verification.json` (`platforms.ios.build_and_static_checks`) — all entries are `NOT RUN (orchestrator)`; `check-ui-verification-artifact.sh "$FEATURE_DIR" ui_verification.json ios` exits 1. Required: record executed build, SwiftLint and SwiftUI-rule results (this review ran them: build/test exit 0, SwiftLint exit 0, full-source SwiftUI rules exit 0) by the owning tester stage, without changing approvals or capture hashes.
   > **Fix Status:** Fixed ✅ — `ui_verification.json` `platforms.ios.build_and_static_checks` records PASS from executed results (`xcodebuild test` exit 0, `swiftlint` exit 0, `check-swiftui-rules.sh` exit 0); approvals and capture hashes unchanged (common commit `9e01ee1`; verified: `check-ui-verification-artifact.sh` ios exit 0 and `check-visual-evidence-contract.sh --platform ios --evaluate` exit 0, `evidence/fix-reverify/ui-artifact-ios.log`, `visual-contract-ios.log`, 2026-12-18).
5. `ios/NotesTakingAppiOS/ViewModels/EditorViewModel+Sync.swift:22` (cyclomatic complexity 16, body 51 lines), `ios/NotesTakingAppiOS/ViewModels/FoldersViewModel.swift` (404 lines, type body 264), `ios/NotesTakingAppiOS/Domain/Notes/EditorNote.swift:60,93-94` — new SwiftLint warnings introduced by US-2 code. Required: split `synchronize()` and reduce the other warnings (non-blocking alone; included because finding 1 changes the same function).
   > **Fix Status:** Fixed ✅ — `synchronize()` split into `stage`, `exchange` and `adopt` (complexity and body-length warnings gone); `FoldersViewModel` row and target mapping moved to `FoldersUi.swift`; `EditorNote.swift` nesting and `String(bytes:encoding:)` warnings fixed; `MainTabView` line wrapped. SwiftLint 26 to 18 warnings, none in these four files (commit `271515d` (ios); verified: `swiftlint` exit 0, 0 errors, 18 warnings (`evidence/fix-reverify/ios-swiftlint.log`), `check-full-source-rules.sh` exit 0, 2026-12-18).
6. Backend dependency (`implementation-plan.md` Risk 1, `## Slices` US-2 "Depends on") — the backend branch has no independent review and is not deployed; mobile API evidence is fixture/loopback only. Required before release: complete the backend independent review and a compatibility check against the deployed service, or record the user's explicit acceptance of shipping on that basis.
   > **Fix Status:** Won't fix — see note. Note: waived by user 2026-12-18; residual risk accepted pending human review. Not fixable in the mobile repos. The backend branch `feature/note-editor-sync` (`NotesAppBackend`) has no independent review and is not deployed; mobile API evidence is fixture and loopback only, so server guarantees (atomic version-checked saves, retry-safe create) remain unverified by this change. Still required before release and not done here: backend independent review and a compatibility check against the deployed service.

7. `.scratch/2026-12-13-note-editor/summary.md` Test Evidence tables (both slices) — `check-evaluation-fix-contract.sh --platform android|ios "$FEATURE_DIR" --evaluation` exits 1: `passing evidence is missing fields, non-zero, or contradicts success`, listing historical US-1 rows (non-zero or "not run" runs, the iOS 18 exception row, superseded reruns) and US-2 rows TC-US-2-09, -13, -14, -20, -22 whose result text matches the contract's contradiction pattern ("failed", "blocked", "not run" — mostly descriptive wording such as "a failed latest load" or "More stays blocked", plus a recorded failed batch run). Required: move superseded and exception rows out of the acceptance evidence tables, reword descriptive results, and keep Partial rows explicitly non-passing, so the evaluation contract can reach its scoring checks. The tracker-routing check (`To be fixed`) will then also fail until the orchestrator transitions the tracker.
   > **Fix Status:** Fixed ✅ — 23 historical, superseded, not-run, exception and non-zero rows moved to `## Fix Pass — Historical and superseded runs removed from the acceptance evidence tables` (unchanged, none hidden); the five US-2 Android rows reworded to the fresh passing run; TC-US-2-13 stays Partial (common commit `9e01ee1`; verified: `check-evaluation-fix-contract.sh --platform android|ios --evaluation` exit 0, `evidence/fix-pass/evaluation-contract-*.log`; re-run in Stage 5, see `## Fix Pass` in `summary.md`, 2026-12-18).

## Verdict

**Fix pass complete; routed to human review.** The 2026-12-18 evaluator verdict (Revise) is superseded by this fix pass: Required Findings 1, 3, 4, 5 and 7 are fixed with re-verification evidence. Findings 2 and 6 are waived by user decision (`Won't fix — see note`), and their remaining gaps are stated in their findings above.

> **Fix Pass:** 5/7 findings fixed; 2 waived by user (`Won't fix — see note`: findings 2 and 6); 0 unresolved (2026-12-18).

# Test Review

## Review Scope and Evidence Provenance

| Item | Value |
|---|---|
| Change / slice; current commit | note-editor US-2; android `8af3b2a` (HEAD `0fc7ff2`, same source), ios `29e1270` (HEAD `cdbf373`, same source), common `c9b3ed2` |
| Baselines reviewed | Approved `specs/note-editor.md`, `specs/folders-tab.md`, `intent.md`; plan Verification Strategy, Acceptance Coverage and platform contract; `tasks.md` US-2; `summary.md` `### Tests — android/ios`, Production Journey and Test Evidence |
| Changed production and test files reviewed | Android: `NoteEditorSyncJourneyTest.kt`, `AccountDraftIsolationTest.kt`, `FoldersTreeJourneyTest.kt`, `FoldersSearchJourneyTest.kt`, `NoteEditorJourneyTest.kt`, `ColdRestartDraftJourneyTest.kt`, `NotesFixtureSupport.kt`, `NoteSyncUseCaseTest.kt`, `DefaultNoteSyncRepositoryTest.kt`, `EditorViewModelSyncTest.kt`, `NoteContentCodecTest.kt`, `FoldersViewModelTest.kt`, `NoteEditorStructureTest.kt`. iOS: `EditorSaveJourneyTests`, `EditorSaveAccountJourneyTests`, `EditorConflictJourneyTests`, `EditorMoreActionsJourneyTests`, `EditorFoldersCreateJourneyTests`, `FoldersTreeAddSheetJourneyTests`, `FoldersSearchActionJourneyTests`, `FoldersSearchJourneyTests`, `EditorJourneyTestCase*`, `NoteEditor*CoverageTests`, `FoldersTreeTests`, structure tests |

| Command | Exit code | Commit | Provenance | Result / failure detail |
|---|---:|---|---|---|
| `bash harness/scripts/check-acceptance-test-traceability.sh --platform android "$FEATURE_DIR" --evaluate` | 1 | 8af3b2a | Independently executed | `FAIL: TC-US-1-24 has no successful evidence command scoped to ColdRestartDraftJourneyTest` |
| same, `--platform ios` | 1 | 29e1270 | Independently executed | `FAIL: TC-US-1-42 has no successful evidence command scoped to EditorExistingNoteJourneyTests` |
| same, `--evaluate US-2` (android / ios) | 0 / 0 | both | Independently executed | `PASS: 32` / `PASS: 31` acceptance rows (against recorded Test-stage evidence) |
| Android: `HARNESS_COMMON_ROOT=… ./gradlew assembleDebug testDebugUnitTest ktlintCheck detekt lintDebug :app:koverXmlReportDebug` and `check-coverage.sh` | 0 / 0 | 8af3b2a | Independently executed | 462 tests, 0 failures; 82.74%. Without `HARNESS_COMMON_ROOT` the documented command exits 1 (finding T6) |
| Android: `run-android-instrumented-tests.sh --class NoteEditorSyncJourneyTest --class AccountDraftIsolationTest --class FoldersTreeJourneyTest --class FoldersSearchJourneyTest --class NoteEditorJourneyTest --class FolderCollectionsJourneyTest` (emulator-5554, API 33) | 1 | 8af3b2a | Independently executed | 67/68: US-2 classes 20/20, 3/3, 13/13, 12/12; `NoteEditorJourneyTest` 15/16; FolderCollections 4/4; process crashed |
| Android: `run-android-instrumented-tests.sh --class com.example.notesapp.NoteEditorJourneyTest` | 0 | 8af3b2a | Independently executed | 16/16 incl. TC-US-1-PLATFORM boundary test |
| Android: `./gradlew testDebugUnitTest --tests …FoldersViewModelTest` (TC-US-2-19) | 0 | 8af3b2a | Independently executed (inside full unit run) | Included in 462/0 |
| iOS: `xcodebuild test … -only-testing:NotesTakingAppiOSTests -enableCodeCoverage YES` + `check-coverage.sh <xcresult>` | 0 / 0 | 29e1270 | Independently executed | 192 tests, 22 suites passed; 93.28% |
| iOS: `xcodebuild test … -only-testing:` EditorFoldersCreate, EditorSaveAccount, EditorSave, EditorConflict, EditorMoreActions, FoldersTreeAddSheet, FoldersSearchAction, FoldersSearch, EditorDraft, EditorExistingNote journey suites (iPhone 16e, iOS 26.5) | 65 | 29e1270 | Independently executed | 48/49: `EditorConflictJourneyTests/testFailedSaveAfterConflictKeepsDraftUnresolvedAndMoreBlocked` failed at `EditorJourneyTestCase.swift:136` ("Neither element nor any descendant has keyboard focus" on `editor_body`); all other suites passed incl. TC-US-1-PLATFORM — `evidence/review-us2/ios-ui.log` |
| iOS: `xcodebuild test … -only-testing:` EditorConflictJourneyTests + the six `Editor*StateStructureTests` suites | 0 | 29e1270 | Independently executed | 35/35 (conflict suite 5/5 on rerun; 30 structural checks pass) — `evidence/review-us2/ios-ui-rerun.log` |

## Rule Applicability Test Reconciliation

| Rule ID | Approved decision / rationale | Trigger or planned evidence checked | Test / static-check evidence | Result |
|---|---|---|---|---|
| ARCH | Required | Review of state ownership and wiring | Full-source architecture checks exit 0; use-case and repository unit tests | PASS |
| IMPL | Required | Behavioral tests for every recovery path | No iOS test for a committed-but-unanswered save replay (Code Review finding 1) | REVISION REQUIRED |
| TEST | Required | Unit, integration, UI, boundary, coverage | Coverage passes; Partial acceptance rows; combined instrumented run fails; feature-wide traceability fails | REVISION REQUIRED |
| SUI | Required | Captures, structure, conformance | 30/30 approved, hashes match, visual-evidence `--evaluate` exit 0 both; iOS artifact validator exit 1 | REVISION REQUIRED |
| L10N | Required | Resource checker | Localization full-source checks exit 0 both | PASS |
| NAV | Required | Production journey entry, back, return | TC-US-2-01 / TC-US-2-02 journeys pass fresh both; registry `--validate` exit 0 both; archive-return from editor not covered at UI | PASS (gap in T1) |
| API | Required | Shared JSON scenarios per endpoint; backend PostgreSQL separately | `note-editor-sync-save.json`, `note-editor-create-replay.json`, `note-editor-content-classification.json` driven on both platforms; backend evidence recorded only in the backend repo | PASS (client side) |
| OBS | Required | No note data in logs | Diff review of new log calls | PASS |
| ANL | Not applicable — analytics: none | No trigger in diff | None needed | PASS |
| SEC | Required | Security tests, real secure-storage boundary | `AccountDraftIsolationTest` 3/3, draft-store coverage tests, boundary tests pass on API 33 / iOS 26.5 | PASS |

## Requirement-to-Test Traceability

| Source ID | Acceptance Test ID | Required behavior | Test file + method | Production trigger exercised | Observable assertion | Evidence status | Result |
|---|---|---|---|---|---|---|---|
| note-editor AC-017 | TC-US-2-01 | Create from Folders opens editor | A: `NoteEditorSyncJourneyTest#createdNoteInFolderSendsParentNameAndClientIdAndOpensEditor`; i: `EditorSaveAccountJourneyTests/testCreateFromFolderOpensNoteInSelectedFolderAndBlankTitleStaysPending`, `EditorFoldersCreateJourneyTests` | Folders add sheet → Create | Request body parent/name/id; editor title | A fresh pass; i see iOS run | PASS |
| AC-018, SC-001 | TC-US-2-02 | Save and reopen | A: `savedEditSendsBaseVersionTitleAndBody`, `productionJourneyEditedTitleAndBodyReturnToHomeAndReopenWithoutDraft`; i: `EditorSaveJourneyTests` | Real typing, Back, reopen | PATCH body; reopened text; no draft | A fresh pass | PASS |
| AC-019 | TC-US-2-03 | Edit during save | A: `olderSaveAnswerDoesNotReplaceNewerEdit`; i: `testEditDuringPendingSaveKeepsNewerTextAndSavesIt` | Held PATCH | Newer text on screen and in final save | A fresh pass | PASS |
| AC-020 | TC-US-2-04 | Failure and Retry | A: `rejectedSaveKeepsTextAndRetrySendsOneSave`; i: `testSaveFailureShowsRetryAndRetrySendsOneSave`, `testFailedSaveDraftSurvivesRelaunch` | Rejected PATCH, Retry | Dialog, draft persisted, one more save, no create | A fresh pass | PASS |
| AC-020 derived: unknown outcome | derived | Unknown outcome reconciled, not claimed saved | A: `NoteSyncUseCaseTest` unknown create/save, `DefaultNoteSyncRepositoryTest` 5xx/IOException; i: none for a committed-but-unanswered save | Unit | A: replay/read asserted; i: not covered | A fresh pass | REVISION REQUIRED (iOS) |
| AC-021 | TC-US-2-05 | Account change isolation, late result | A: `AccountDraftIsolationTest` (3 methods); i: `testAccountTwoSeesNoAccountOneDraftOrLateResponse` | Sign-out / sign-in | No account-one text; late answer dropped | A fresh 3/3; tester recorded Android Partial (cross-process late answer not covered) | REVISION REQUIRED (Android Partial) |
| AC-024, SC-002 | TC-US-2-06 | Exact draft removed, newer edit kept | A: `savedGenerationDraftEndsAndNewerUnsavedEditStaysRecoverable`; i: `testNewerUnsavedEditSurvivesCleanupOfSavedDraft` | Real edits | A asserts draft null after save; i asserts only the newer text survives | A fresh pass; i Partial | REVISION REQUIRED (iOS Partial) |
| AC-024 derived: explicit discard | derived | Discard removes the draft | US-1 `localDraftWriteFailureCanBeDiscarded…` both; draft-store unit tests | Discard button | Draft absent | A fresh pass (NoteEditorJourneyTest) | PASS |
| AC-025 | TC-US-2-07 | Conflict stops overwrite | A: `conflictStopsSaveAndOffersDraftAndLatest`; i: `EditorConflictJourneyTests` | 409 | Dialog, one PATCH only (after a fixed 2 s sleep, T4) | A fresh pass | PASS |
| AC-026 | TC-US-2-08 | Manual copy, no merge | A: `copyDraftThenPasteIntoLatestAndSaveUsesLatestBaseVersion`, `viewLatestThenSaveUsesLatestBaseVersionWithoutMerge`; i: conflict suite | View latest, Copy, paste | Clipboard; save base version 3; no merge | A fresh pass | PASS |
| AC-027 | TC-US-2-09 | Latest unavailable, Retry | A: `failedLatestLoadKeepsDraftAndRetryLoadsLatest`; i: conflict suite | Failing GET | Error, draft, Retry loads | A fresh pass | PASS |
| AC-042 | TC-US-2-22 | Conflict draft becomes history | A: `savedLatestVersionEndsConflictDraftAndEnablesMoreActions`, `failedSaveAfterConflictKeepsDraftAndMoreStaysBlocked`; i: conflict suite | Save after conflict | View draft gone, More enabled; failure keeps block | A fresh pass | PASS |
| AC-040 | TC-US-2-10 | Classification | A: `storedContentOpensEditableOrReadOnlyByClass`; i: `EditorSaveJourneyTests` | Open each fixture case | Editable vs read-only and raw content | A fresh pass | PASS |
| AC-041 | TC-US-2-11 | v1 paragraphs, ids kept, no rewrite on open | A: `versionOneSaveKeepsParagraphIdsAndOpenWithoutEditSendsNothing`; i: save suite | Edit and reopen | Block ids, version 1, no PATCH | A fresh pass | PASS |
| AC-032 | TC-US-2-12 | Eligible More actions | A: `eligibleNoteMoreEnablesActionsAndFavoriteSendsRequest`; i: `testEligibleNoteMoreEnablesActionsAndFavoriteSendsRequest` | More → Favorite | Enabled; favorite PATCH | A fresh pass | PASS |
| AC-034 | TC-US-2-13 | Exclusive action; edits blocked; no draft discarded; archive returns | A: `heldMoreActionBlocksOtherActionsAndEditsUntilItCompletes`; i: `testHeldMoreActionBlocksOtherActionsAndEditsUntilItCompletes` | Held favorite | Other actions disabled; no extra save. Not asserted: editor text unchanged after the blocked edit, draft retained, archive-return (iOS edit attempt is conditional on `isHittable`) | A fresh pass; recorded Partial both | REVISION REQUIRED |
| AC-035 | TC-US-2-14 | Action failure | A: `failedMoreActionShowsFailureAndKeepsSavedNote`; i: `testFailedMoreActionShowsFailureAndKeepsSavedNote` | Failing favorite | Failure dialog; text intact; one request | A fresh pass | PASS |
| AC-035 derived: action conflict | derived | Conflicting action shows recovery | Unit `ItemActionsViewModelTest` / `NoteEditorActionsCoverageTests` failure paths; no conflict-specific UI test | Unit | Failure state | A fresh pass (unit) | PASS (unit layer; noted) |
| folders-tab AC-026 | TC-US-2-15 | Add sheet open/dismiss | A: `addSheetNamesItsTargetAndDismissesWithoutChange`; i: `FoldersTreeAddSheetJourneyTests` | Add button | Target name; no change | A fresh pass | PASS |
| folders-tab AC-027 | TC-US-2-16 | Name and create | A: `nameStepEnablesCreateOnlyForNonblankNameAndCancelSendsNothing`, `createNoteAtTopLevelSendsEmptyContent`; i: add-sheet suite | Type name | Create disabled when blank; placement | A fresh pass | PASS |
| folders-tab AC-028 | TC-US-2-17 | Created item appears | A: `createdNoteOpensEditorAndAppearsUnderItsFolderOnReturn`; i: `EditorFoldersCreateJourneyTests` | Create | Tree reload, expanded, editor opens | A fresh pass | PASS |
| folders-tab AC-029 | TC-US-2-18 | Create failure, Retry same id | A: `rejectedCreateKeepsSheetAndRetryReusesClientId`; i: create suite | Rejected POST, Retry | Error, same client id | A fresh pass | PASS |
| folders-tab AC-030 | TC-US-2-19 | Session ends while creating | A: `FoldersViewModelTest#sessionChangeWhile…` (2); i: `FoldersTreeTests` | ViewModel (approved exception 2026-12-16) | Sheet closes; late result dropped | A fresh pass; i fresh pass (unit run) | PASS |
| folders-tab AC-059 | TC-US-2-20 | Results after an action | A: `FoldersSearchJourneyTest` rename/move/favorite/archive; i: `FoldersSearchActionJourneyTests`, `FoldersSearchJourneyTests` | Actions from results | Query kept; rows updated (favorite request-level on iOS) | A fresh pass | REVISION REQUIRED (iOS favorite Partial) |
| folders-tab AC-060 | TC-US-2-21 | Add during search | A: `addNoteFromSearchResultClearsQueryAndShowsNewItem`; i: `FoldersSearchJourneyTests` | Add from result row | Query cleared; new item | A fresh pass | PASS |
| SC-004 / SC-005 | journeys | Entry points; More safety | Journeys and AC-032–AC-035 rows | Production entry | As above | A fresh pass | PASS except AC-034 |

Evidence status for iOS rows: every mapped XCUITest suite passed in the fresh 10-suite run except
`testFailedSaveAfterConflictKeepsDraftUnresolvedAndMoreBlocked` (TC-US-2-22), which failed there and passed
on the rerun; TC-US-2-19 passed in the fresh unit run (192/0).

## Fix Status Overlay

Fix pass 2026-12-18 (Fix-Stages 3 and 4). Commits: android `45cbc31`, ios `271515d`, common `9e01ee1`. Column order is Source ID, Fix Status, Acceptance Test ID, Note.

| Source ID / finding | Fix Status | Acceptance Test ID | Note |
|---|---|---|---|
| AC-020 derived: unknown outcome (iOS) | Fixed ✅ | derived | `NoteEditorUnknownSaveTests` (3 view-model tests, 1 `SyncEditorNote` replay matrix) added; unit run 196/0 exit 0 (Fix-Stage 4 re-run) |
| AC-021 / T2 (Android Partial) | Won't fix — see note | TC-US-2-05 | Waived by user 2026-12-18; residual risk accepted pending human review. Cross-process late answer not covered; needs a fixture capability to observe the app consuming a late answer. Last state: in-process `AccountDraftIsolationTest` 3/3 pass in the combined run (`evidence/fix-reverify/android-instrumented-combined-6class.log`) |
| AC-024 / T3 (iOS Partial) | Won't fix — see note | TC-US-2-06 | Waived by user 2026-12-18; residual risk accepted pending human review. The editor exposes no UI observable for removal of the saved generation's draft; draft-store unit tests cover it |
| AC-034 / T1 | Won't fix — see note | TC-US-2-13 | Waived by user 2026-12-18; residual risk accepted pending human review. Edit-blocking half fixed on both platforms. Still Partial: archive-returns-to-origin and retained-draft outcomes are asserted only at unit level (`archiveLeavesTheEditorAfterTheMerge`) |
| AC-059 favorite / T3 (iOS) | Won't fix — see note | TC-US-2-20 | Waived by user 2026-12-18; residual risk accepted pending human review. The results row has no favorite marker, so the check stays request-level |
| T4 fixed sleeps | Won't fix — see note | n/a | Waived by user 2026-12-18; residual risk accepted pending human review. Several sleeps were replaced by condition waits; five negative-wait sleeps remain: Android `AccountDraftIsolationTest.kt:165`, iOS `EditorSaveJourneyTests.swift:67`, `EditorSaveAccountJourneyTests.swift:85`, `:174`, `:202` |
| T5 feature-wide traceability | Fixed ✅ | n/a | `--evaluate` exit 0 on both platforms (Fix-Stage 4) |
| T6 `CloneDispositionAuditTest` | Fixed ✅ | n/a | `app/build.gradle.kts` defaults `HARNESS_COMMON_ROOT`; `./gradlew testDebugUnitTest` exit 0 without the variable (commit `45cbc31`) |


## Test Quality Findings

- [x] Names describe the real Given / When / Then behavior.
- [x] Each mapped test drives a production trigger (MainActivity / app launch, real gestures, loopback fixture).
- [ ] Each mapped test has a direct observable assertion: AC-034 tests leave the edit outcome and draft retention unasserted; the iOS edit attempt runs only `if reachable`, so the edit-blocking half can pass without being exercised.
- [ ] Test isolation fits its layer: fixed sleeps used as negative-wait windows — Android `NoteEditorSyncJourneyTest.kt:339`, `AccountDraftIsolationTest.kt:165`; iOS `EditorSaveJourneyTests.swift:67,145`, `EditorConflictJourneyTests.swift:19,167`, `EditorSaveAccountJourneyTests.swift:85` and a 1.5 s sleep in `testNewerUnsavedEditSurvivesCleanupOfSavedDraft` (rule `RUNTIME-EVIDENCE`: never sleep for a fixed time).
- [x] Loopback-boundary tests drive the shipped client and record request receipts.
- [x] Import hygiene passes (full-source test assertion and lint checks exit 0).

| Conditional category | In scope? | Coverage / N/A reason | Result |
|---|---|---|---|
| Runtime permissions | No | No permission added | N/A |
| Asynchronous callbacks and animation | Yes | Held responses, late answers, serialized sends | PASS |
| Lifecycle and navigation cleanup | Yes | Back, reopen, relaunch, account switch; archive-return from editor not covered at UI | REVISION REQUIRED |
| Error, retry, and API/data error matrix | Yes | Android repository: 4xx/409/5xx/IOException/malformed; iOS: no committed-but-unanswered save replay test | REVISION REQUIRED |
| UI conformance review | Yes | 30/30 approved, hashes match, structural checks; iOS artifact validator fails | REVISION REQUIRED |

Findings (blocking unless marked):

- T1 — AC-034 Partial on both platforms (TC-US-2-13): assert the editor text is unchanged after the blocked edit, that no draft is discarded, and the archive-returns-to-origin outcome; make the iOS edit attempt unconditional or assert why it cannot be made. Fix status: edit-blocking half fixed on both platforms; archive-return and retained-draft outcomes remain unasserted at UI level. **Won't fix — see note** (waived by user 2026-12-18; residual risk accepted pending human review).
- T2 — AC-021 Android Partial (TC-US-2-05): cross-process late answer uncovered; teardown race recorded but not resolved. **Won't fix — see note** (waived by user 2026-12-18; residual risk accepted pending human review; cross-process late answer still not covered).
- T3 — AC-024 iOS Partial (TC-US-2-06) and AC-059 iOS favorite Partial (TC-US-2-20). **Won't fix — see note** (waived by user 2026-12-18; residual risk accepted pending human review; no UI observable for draft removal or favorite marker).
- T4 — Fixed sleeps in UI tests (files and lines above); replace with condition waits or a fixture-side "no further request" receipt check. **Won't fix — see note** (waived by user 2026-12-18; residual risk accepted pending human review; five negative-wait sleeps remain).
- T5 — Feature-wide traceability `--evaluate` exit 1 (stale US-1 evidence, Code Review finding 3). Fixed ✅ (`--evaluate` exit 0 on both platforms).
- T6 (non-blocking, pre-existing) — `android/app/src/test/java/com/example/notesapp/CloneDispositionAuditTest.kt:14` requires `HARNESS_COMMON_ROOT`, so the documented `./gradlew … testDebugUnitTest` in `android/AGENTS.md` exits 1 when run as written. Fixed ✅ (commit `45cbc31`).

## Coverage and Regression

| Item | Evidence | Result |
|---|---|---|
| Overall project coverage | Android 82.74%, iOS 93.28% (fresh) | PASS |
| New ViewModel / use case coverage | Android `NoteSyncUseCaseTest`, `EditorViewModelSyncTest`; iOS `NoteEditorSyncCoverageTests`, `NoteEditorActionsCoverageTests`; overall gates pass, per-class thresholds not separately reported | PASS |
| Reproduction test red before the fix, green after (bug fixes) | Not a bug fix | N/A |
| No uncontrolled timing or threading | Fixed sleeps (T4); order-dependent IME crash (Code Review finding 2) | REVISION REQUIRED |

## Fix Pass Summary

8 overlay rows: 3 Fixed ✅ (AC-020 derived unknown-outcome row, T5, T6); 5 `Won't fix — see note` (waived by user 2026-12-18: AC-021/T2, AC-024/T3, AC-034/T1, AC-059/T3, T4); 0 Unresolved ⚠️. Every other traceability row is PASS (unchanged). Waived rows and their residual gaps:

- T1 TC-US-2-13: archive-return and retained-draft UI assertions missing; unit-level evidence only.
- T2 TC-US-2-05 (Android): cross-process late answer not covered.
- T3 TC-US-2-06 and TC-US-2-20 (iOS): no UI observable for draft removal; favorite check stays request-level.
- T4: five negative-wait sleeps remain (listed in the overlay).


## Verdict

**Fix pass complete; routed to human review.** The 2026-12-18 test-review verdict (T1 to T5 blocking, T6 non-blocking) is superseded: T5, T6 and the iOS unknown-save test are fixed. T1 to T4 are waived by user decision (`Won't fix — see note`), and their verification gaps are stated in the overlay above and in the Code Review.

