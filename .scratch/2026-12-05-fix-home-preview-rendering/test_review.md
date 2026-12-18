# Test Review — fix-home-preview-rendering

## Review Scope and Evidence Provenance

| Item | Value |
|---|---|
| Feature / slice | Bug fix, Android and iOS; Stage 2 only |
| Current commit | Android `706f9871b5fa7b04d8ebb6000459e1d5a716eabd`; iOS `d74a9f55b2d67f42ce06aedded237f46f814c1a4`; both working trees contain uncommitted feature and fix changes. |
| Baselines reviewed | Fix summary, approved implementation/test plans, copied UI contract, testing evidence and receipts; original `.scratch/2026-12-04-home-recent-previews/{intent.md,design.md,specs/home-tab.md}` and living Home requirement. Fix workspace intentionally lacks its own intent, design and spec delta. The feature-review Stage 1 explicitly makes these missing files a blocking handoff gap; the original baseline provides context but does not remove that rule. |
| Changed production files reviewed | Both `DefaultNoteTitleRepository` and `HomePreviewContentMapper`, Home screens and ViewModels, folder count resources and shared iOS header/colors. |
| Changed test files reviewed | Both `NotesSessionIntegrationTest(s)`, `HomeViewModelTest(s)`, `AppTabsStructureTest(s)`, `AuthenticatedHomeJourneyTest(s)`, Android `HomePreviewBoundaryTest`, tab journeys and shared scenarios. |

Platform test-review skills were read in full; the required Skill invocation interface is unavailable in this session. Under the workflow's stricter invocation wording this is a stage limitation, not a claimed invocation.

### Command Evidence

| Command | Exit code | Timestamp | Commit | Provenance | Result / failure detail |
|---|---:|---|---|---|---|
| `bash harness/scripts/check-acceptance-test-traceability.sh --platform android .scratch/2026-12-05-fix-home-preview-rendering --evaluate` | 0 | 2026-12-05 13:30 +0800 | Android 706f987, dirty | Independently executed | One TC-01 row valid. |
| Same command `--platform ios` | 0 | 2026-12-05 13:30 +0800 | iOS d74a9f5, dirty | Independently executed | One TC-01 row valid. |
| `bash harness/scripts/check-test-assertions-quality.sh` from each platform root | 0 / 0 | 2026-12-05 13:30 +0800 | respective bases, dirty | Independently executed | Both passed; common-root attempt exit 127 because script is platform-owned. |
| Android targeted TC-01, structure, instrumented boundary and journey commands | 0 reported | 2026-12-05, testing receipt 13:02 +0800; later refresh per testing report | 706f987, dirty | Recorded testing-stage evidence; `evidence/testing-report.md`, XML and folder-count-fix logs | 1, 8, 1 and 1 tests reported respectively; not rerun in this stage. |
| Android Kover and coverage checker | 0 reported | 2026-12-05, exact time not recorded in report | 706f987, dirty | Recorded `evidence/android-coverage.log` | 512/616; mapper 19/19. |
| iOS `xcodebuild test` integration, UI boundary, journey and full suite | 0 reported | 2026-12-05, testing receipt 13:02 +0800; later refresh per testing report | d74a9f5, dirty | Recorded testing-stage evidence and xcresult summaries | 6, 1, 1 and 124 tests reported; not rerun in this stage. |
| iOS coverage checker | 0 reported | 2026-12-05, exact time not recorded in report | d74a9f5, dirty | Recorded `evidence/ios-coverage.log` | 714/814; mapper 30/30. |
| Lint | Android failed / iOS skipped | 2026-12-05 | respective bases, dirty | Recorded `evidence/code-quality-exception.md` | User-directed exception; neither is a lint PASS. |

Runtime execution is assigned to Stage 4; no recorded results are represented as freshly executed. Receipt source hashes are recorded in `evidence/stage-receipts.jsonl`.

## Rule Applicability Test Reconciliation

| Rule ID | Approved decision / rationale | Trigger or planned evidence checked | Test / static-check evidence | Result |
|---|---|---|---|---|
| ARCH | Required: mapping in Data | Repository mapper and UI separation | TC-01 exercises repository; recorded source rules | PASS |
| IMPL | Required: real parsing and legacy | Structured and fallback mapping | TC-01 fixture asserts six bodies | PASS |
| TEST | Required: regression and runtime | Both platforms and original behavior | Missing production retry/return and deep recursion proof below | REVISION REQUIRED |
| SUI | Required: folder layout | 96 × 103, 12 state captures | Boundary tests and approved visual files; some structural checks are state-hosted | PASS for scoped geometry |
| L10N | Required: counts and accessibility | 1,234 compact and exact; plural labels | Boundary tests, localization logs; English only exercised | PASS for planned English fixture |
| NAV | N/A: no route change | Diff changes Home presentation, not routes for this fix | Tab-return baseline still needs journey proof | N/A |
| API | Required: existing content mapping | GET `/v1/items` | Shared fixture and real client/repository assertions | PASS for TC-01 |
| OBS | N/A: no new recovery/logging | Mapper is synchronous; retry remains existing behavior | No new logging shown | N/A |
| ANL | N/A: no events | No changed event semantics | Source review | N/A |
| SEC | N/A: no new auth/storage/transport boundary | Existing response data parsed locally, no new logging | TC-01 malformed/unsupported fallback; no new security boundary identified | N/A |

## Requirement-to-Test Traceability

R = recorded testing evidence, not independent runtime execution. A test proving a component or ViewModel alone is supplemental for a production interaction claim. FR-001/AC-001 is the applicable living requirement; AC-002–011 and FR-002–006 are outside this approved read-only correction.

| Source ID | Acceptance Test ID | Required behavior | Test file + method | Production trigger exercised | Observable assertion | Evidence status | Result |
|---|---|---|---|---|---|---|---|
| FR-001/AC-001; FR-008/AC-017 | TC-01; journey | Real title and readable body | Both `NotesSessionIntegrationTest(s).homePreviewExtractsReadableBody` / `testHomePreviewExtractsReadableBody`; both `AuthenticatedHomeJourneyTest(s).testNoteManagementDisplayAvailableNoteTitles` | GET repository and authenticated Home | Six expected ID/title/body triples; journey visible excerpts | R | PASS |
| JSON/legacy/null/empty/unsupported/malformed | TC-01 | Parse paragraphs, retain plain/empty/null, suppress malformed/unsupported metadata | Same TC-01 both platforms; `home-preview-rich-content.json` | Production GET mapping | Expected six bodies, request receipt | R | PASS |
| FR-007/AC-012; FR-008/AC-016 | UI-01 | Single shared loading | `AppTabsStructureTest.loading`, `AppTabsStructureTests.testLoading` | Android supplied state; iOS held production response | Progress visible; Android body count zero, iOS receipt one | R | REVISION REQUIRED: Android state-only check does not establish single indicator from production loading. |
| FR-007/AC-013 | — | Actual folders newest first | Both `NotesSessionIntegrationTest(s)` mixed-items test; `HomeViewModelTest(s).foldersNewestFirst` | Repository mapping; ViewModel load | IDs/order and names asserted | R | PASS |
| AC-014 | UI-03 | Empty folders without samples | `AppTabsStructureTest.emptyFolders`, `AppTabsStructureTests.testEmptyFolders` | State host / production GET | Empty folder UI and note list | R | PASS for empty rendering |
| AC-015 | UI-05 | One shared failure and Retry | `HomeViewModelTest.sharedFailure`; `AppTabsStructureTests.testLoadError` | Error result / production failed GET | Android one error and retry; iOS failure and hittable Retry | R | PASS for failure rendering |
| AC-024 | — | Count notes recursively at any depth once, pluralized | Mixed-items repository test on both; `HomeViewModelTest(s).recursiveCounts` | GET mapping; iOS direct mapper | Fixture asserts `[0,2,1]`, one nesting level; Android VM test preloads expected counts | R | REVISION REQUIRED: no test demonstrates depth greater than one or duplicate/cycle behavior supporting “any depth” and once. |
| AC-025 | — | Empty subtree zero count | Same mixed-items repository test and `zeroCount` | GET mapping / rendered state | Zero in repository; Android `0 notes`, iOS localized `0 notes` | R | PASS for fixture |
| AC-018 | UI-04 | Empty notes, no illustrative cards | `AppTabsStructureTest.emptyNotes`; `AppTabsStructureTests.testEmptyNotes` | State host / GET | Empty text, no list | R | PASS for rendering |
| AC-019 | — | Real Retry reloads, loading then content/empty/failure | Both `HomeViewModelTest(s).retrySharedLoad`; `AppTabsStructureTests.testLoadError` | Direct `model.retry()`; iOS UI checks button only | Two repository calls and loaded content; button hittable | R | REVISION REQUIRED: no real Retry gesture through production wiring, loading transition or empty/failure retry outcome asserted. |
| AC-020 | — | Clear prior previews and reject pending results on session end/change | `HomeViewModelTest.sessionChangeRejectsStale`; iOS `HomeViewModelTests.sessionChangeRejectsStale`; both `NotesSessionIntegrationTest(s).testAuthenticationIgnoreStaleSessionResults` | Android generation change; iOS mocked sessionChanged and repository stale request | Android old absent/new visible; iOS stale repository throws and model idle | R | REVISION REQUIRED: iOS lacks a Home production/session transition proving visible and pending prior-account previews cleared. |
| AC-021 | UI-06 | No invented empty-body preview | Both structure `emptyBody` and ViewModel `emptyBody` | State / iOS GET | Title and absent body excerpt | R | PASS |
| AC-022 | journey | Blank title fallback | Both authenticated journey methods; ViewModel `blankTitle` | Authenticated GET | Untitled fallback shown | R | PASS |
| AC-023 | — | Same-session content survives tab return | Both `AppTabsJourneyTest(s)` | Tab gestures | Tab selection/shell; not populated same-account content through return | R | REVISION REQUIRED: production return with actual prior content not asserted. |
| UI-02/count boundary | — | Uniform 96 × 103 cards, compact 1,234 and exact accessible count | Android `HomePreviewBoundaryTest.folderPreviewCardsHaveConsistentHeightOnDevice`; iOS `AppTabsStructureTests.testFolderPreviewCardsHaveConsistentHeight` | Real device Compose host / production iOS app | Bounds, `1.2K notes`, `1,234 notes`; Android checks text overflow | R | PASS for tested locale/device |
| UI-01–06 visual | — | Approved appearance in each state | `ui_verification.android.json`, `ui_verification.ios.json` | Captures and conformance | User approval of six states each | R | PASS recorded; independent visual verification belongs to Stage 4 |

## Test Quality Findings

- TC-01 asserts the complete expected domain list and request receipts rather than merely checking a nonempty response. Android uses loopback; iOS uses a protocol stub at the repository integration layer. Both use shared JSON.
- Android `recursiveCounts` and `foldersNewestFirst` seed expected results; repository mixed-items integration is the production mapping evidence. It tests a single subfolder, not arbitrary depth.
- iOS `sessionChangeRejectsStale` injects a final error, and both retry tests directly call the ViewModel; neither is sufficient for the production UI claims identified above.
- Some iOS UI fixtures derive and mutate API payloads in code (`AppTabsStructureTests.contractItems`); shared base scenario exists but the generated payloads are not fully shared. Test names generally match their checks; the legacy authenticated journey name is documented in the plan. Platform assertion checkers passed; they do not prove complete behavior. Import hygiene and lint are not certified by these checkers.

### Conditional Categories

| Category | In scope? | Coverage / N/A reason | Result |
|---|---|---|---|
| Runtime permissions | No | No permission change | N/A |
| Asynchronous callbacks and animation | Yes | Pending session result covered incompletely on iOS | REVISION REQUIRED |
| Lifecycle and navigation cleanup | Yes, original AC-020/023 | Production return and account-change assertions missing as above | REVISION REQUIRED |
| Error and retry behavior | Yes | Error visible; real Retry and all outcomes not proven | REVISION REQUIRED |
| API/data error matrix | Existing endpoint | 200 and malformed document tested; existing auth temporary failure and renewal tested; no new endpoint/error contract | PASS for fix mapping; broader endpoint error coverage not established |
| UI conformance review | Yes | Twelve state approvals recorded; Stage 4 owns independent runtime review | PASS recorded, not independently rerun |

## Coverage Distribution

| Scope / class | Coverage | Branches or requirements not proven | Result |
|---|---:|---|---|
| Android overall non-UI / mapper | 83.12% (512/616) / 100% (19/19) | Coverage cannot establish retry wiring or deep recursion | PASS recorded |
| iOS overall non-UI / mapper | 87.71% (714/814) / 100% (30/30) | Coverage cannot establish session/return UI boundaries | PASS recorded |
| New ViewModel / use case | N/A | None introduced by this fix | N/A |

## Regression Verification

| Item | Evidence | Result |
|---|---|---|
| Reproduction test red before fix | `evidence/red-{android,ios}-{body,folder}.log`; specific assertions described in test plan | PASS recorded |
| Reproduction test green after fix | `evidence/testing-report.md`, Android XML and iOS xcresult summaries | PASS recorded |
| No uncontrolled timing or threading | Android deferred coroutine controls; iOS uses `settle` task-yield polling, not fixed sleep; real UI uses bounded waits | PASS for inspected cases |

## Verdict

**REVISION REQUIRED** — Blocking handoff baseline gap under feature-review Stage 1 and missing required traceability for AC-012/016 Android production loading, AC-024 deep recursion/once, AC-019 Retry gesture and outcomes, AC-020 iOS session boundary, and AC-023 production tab return. Return to Testing for evidence/tests; orchestrator must resolve the missing baseline and unavailable Skill interface under the workflow before advancing. Lint remains failed/skipped under the user's exception, not PASS.


## Post-review Fix Pass Summary — 2026-12-05

- **Fixed ✅ — JSON-like legacy note text:** added `{"version":"draft"}` and `{"blocks":"draft"}` to the approved shared TC-01 response. Both cases failed with empty preview bodies before the mapper correction and now pass unchanged through each production repository. Android TC-01: 1/1; iOS integration class: 6/6. See `evidence/json-like-legacy-fix.md`.
- Existing review gaps about production retry, arbitrary-depth recursive counts, iOS session transition, populated tab return, and Android production loading remain unchanged; they concern the broader parent Home feature rather than this mapper correction.
- The missing local intent/design/spec files remain a review-workflow mismatch: the bug-fixing skill intentionally omits new change specs when restoring specified behavior. This fix pass does not claim that handoff concern resolved.
