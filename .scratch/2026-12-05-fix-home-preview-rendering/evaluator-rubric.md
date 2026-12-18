# Evaluator Rubric — Home Preview Rendering Corrections

| Category | Question | Score (0-5) | Notes |
| --- | --- | --- | --- |
| Correctness | Does the implemented behavior match the requested feature? | 3 | Reported folder geometry and body-preview behavior pass, but both mappers can erase valid JSON-like legacy text. See `code_review.md`. |
| Verification | Did the required checks actually run, with evidence? | 4 | Fresh Android 142-unit suite, 2 emulator checks, iOS 49 integration/unit tests, 11 UI/flow tests, and both UI evidence contracts passed. Broader boundary cases and skill-tool invocation remain unavailable/incomplete. |
| Scope discipline | Did the session stay inside the chosen feature scope? | 5 | Implementation stays within the approved fix plan; broader parent-feature gaps are called out separately. |
| Reliability | Does the result survive restart or rerun without repair? | 3 | Repeated tested scenarios pass, but the legacy JSON-like body case does not preserve its content. |
| Maintainability | Is the code and documentation clear enough for the next session? | 4 | Mapper separation and detailed plans/reports are present; the JSON-envelope discriminator needs correction. |
| Handoff readiness | Can a fresh session continue work from repo artifacts only? | 3 | Plans, reports, runtime evidence, and approvals are on disk. Blocking handoff gap under Feature Review Stage 1: the bug-fix intentionally has no local intent/design/spec delta per its workflow, while the generic review wording requires them. The Skill tool interface is unavailable. |
| Code & Test Review | Do platform format/static-analysis/lint checks, full-source rules, and comprehensive test reviews pass? | 2 | Test and code reviews are REVISION REQUIRED. User instructed lint to be skipped; no lint pass is claimed. Code review found a reproducible compatibility gap. |
| Rule Applicability | Does every approved rule decision have diff-trigger reconciliation and evidence in both review reports? | 4 | Both reports include all ten rules and justify N/A decisions; some broader parent Home behavior still lacks production-path evidence. |

### Overall: 3.5 / 5

## Platform Hard Gate

- Platform capability matrix present and linked from `feature_list.json`: **No** — the approved bug-fix lane is single-change and has no `feature_list.json`; the matrix is present and linked from `implementation-plan.md`.
- Minimum, target, and important API boundaries explicitly tested: **No** — fresh runtime evidence covers Android API 33 and iOS 26.5, not every declared minimum/target boundary.
- Unsupported environment policy is `fail_loudly`: **Yes** — `platform-capability-matrix.md` records this policy.
- Real instrumented platform-boundary test passed: **Yes** — Android emulator boundary test and iOS production-app simulator boundary test passed.
- Fake-only or JVM-only evidence used as the sole platform proof: **No**.

## Rule Applicability Hard Gate

- Complete approved matrix exists in the feature specification: **Yes** — this single bug-fix lane uses its approved `implementation-plan.md#rule-applicability`, as required by the bug-fixing workflow.
- Code review includes all ten reconciliation rows: **Yes**.
- Test review includes all ten reconciliation rows: **Yes**.
- Every `Not applicable` / exception decision is supported by the diff and cited approval: **Yes** — no unapproved exceptions are recorded.

## UI Conformance Review Hard Gate

- Every UI contract state has a review capture at its declared viewport: **Yes** — six states per platform are recorded.
- Every state's structural check passes: **Yes** — recorded state checks and fresh Android/iOS structure tests passed.
- User approved each state beside its design in `ui_verification.json`: **Yes** — all twelve state decisions are approved.
- `ui_verification` artifacts pass their checker and no screenshot golden is used: **Yes** — both artifact checks passed.
- Registered component and UI-framework checks: **Yes** — the contract records no reusable registered common component for these states; applicable platform source checks were recorded as passing.
- `check-visual-evidence-contract.sh ... --evaluate`: **Yes** — passed for Android and iOS.
- Rich-text inline-formatting appearance claims: **N/A** — previews contain plain extracted text only.

## Harness File Assessment

| File | Present | Quality | Notes |
|------|---------|---------|-------|
| `implementation-plan.md` | Yes | Complete | Approved scope, all ten rule decisions, design reference, and plan amendments. |
| `test-plan.md` | Yes | Complete with review findings | Approved test cases and UI verification; Stage 2 identifies additional parent-feature evidence gaps. |
| `platform-capability-matrix.md` | Yes | Complete | Both real runtime boundaries and fail-loudly policy are declared. |
| `summary.md` | Yes | Complete | Stage evidence, approval, runtime and review findings are recorded. |
| `test_review.md` | Yes | Revision required | Traceability and assertion gates pass; review identifies missing baseline handoff and broader behavior evidence. |
| `code_review.md` | Yes | Revision required | Identifies mapper compatibility defect; its initial local environment failures are superseded for test execution by `evidence/runtime-review.md`. |
| `evidence/runtime-review.md` | Yes | Complete | Fresh Android and iOS runtime results and conformance checks. |
| `intent.md`, `design.md`, `specs/` | No | N/A for bug-fix lane | `.agents/skills/bug-fixing/SKILL.md` directs behavior-restoring fixes to cite the existing requirement without adding these files. Feature Review Stage 1 nevertheless treats the absence as a blocking handoff gap; its generic rule conflicts with the bug-fix-specific workflow. The approved parent spec and Home UI contract remain in `.scratch/2026-12-04-home-recent-previews/`. |
| `feature_list.json`, `session-handoff.md`, `clean-state-checklist.md` | No | N/A for single-change lane | These are sliced-lane handoff artifacts, not required by the bug-fixing workflow. |
| `evaluator-rubric.md` | Yes | Complete | This rubric; user decision and tracker transition are pending. |

## Verdict

**Revise**

## Required Follow-Up

- Missing evidence: Production-path assertions for the unchanged parent requirements flagged in `test_review.md`; declared minimum/target API coverage; Skill-tool invocation is unavailable in this session.
- Required fixes: Correct both mapper envelope discriminators so unrelated legacy text containing JSON-like `version` or `blocks` fields is preserved, with regression tests on Android and iOS. Then rerun the approved review checks. The user may separately decide whether to resolve the unchanged parent-feature evidence gaps in this fix workspace or keep them with the blocked parent feature.
- Next review trigger: User decision on this Stage 5 rubric; after fixes and green checks, rerun Test Review, Code Review, and Runtime Verification.

Tracker status remains **In Progress** pending the required user decision. The below-5 score proposes routing to **To be fixed** if the user chooses the required-fix path; no tracker transition was made here.


## Post-review Fix Addendum — 2026-12-05

The Stage 5 score and **Revise** verdict above are the assessment at the required user-decision checkpoint, before the follow-up implementation. The user selected the targeted mapper correction. That finding is now verified as fixed in `code_review.md` and `evidence/json-like-legacy-fix.md`. The rubric has not been independently rescored: Test Review's broader parent-feature evidence gaps and the Stage 1 baseline-workflow conflict remain open. The tracker remains `In Progress` pending the remaining review decision; no transition or commit was made.
