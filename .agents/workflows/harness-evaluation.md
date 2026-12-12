---
description: Evaluate complex-feature code and test evidence in a post-implementation review.
---

# Workflow: Harness Evaluation

Use `evaluator` for code review, test review, and evaluation evidence.
Delegate one fresh subagent per stage and follow [delegation](../agents/delegation.md).

Read and follow Product documentation flow (rule `PRODUCT-DOCS`). Load affected living capability requirements before scoping or reviewing this change. Dated complex-change contracts and evidence belong under `.scratch/`.

## When to use
- Use this workflow when you are acting as the **Evaluator** agent.
- A change has been implemented and tested and is ready for review by the Generator agent.
- You want a **second-agent review** — a different model/agent reviews code it did not write
- Post-implementation self-review before presenting findings to the user

---
## 1. Core Operating Principles
Review independently and adversarially. Execute required static and runtime checks, score only from
observable evidence, and keep any missing boundary or acceptance proof non-passing. The canonical
review criteria live in the invoked review skills, the plans, and the review template (`review-template.md`).

---

## 2. Evaluation Step-by-Step Workflow
When a feature is submitted for review, execute these steps in order:

### Stage 1: Read the Baselines

Run the acceptance-test traceability validator in evaluation mode before review work.
It runs from each affected app's root and must prove every acceptance Test ID maps to a real test method, a suite-scoped
command, any declared shared scenario, and successful evidence:

    bash harness/scripts/check-acceptance-test-traceability.sh --platform <android|ios> "$FEATURE_DIR" --evaluate

Read the active feature specification and independently reconcile its complete Rule
Applicability matrix against the submitted diff. Missing rows, triggered Not applicable
decisions, and unapproved exceptions are review failures.
- Run `bash harness/scripts/check-feature-lifecycle.sh`; stop if lifecycle state is invalid.
- Select the active non-complete `FEATURE_DIR` from the Harness Feature Tracker in `docs/product/product.md`. Do not infer lifecycle state by scanning product directories.
- For a rigorous refactor, verify the approved scope, preserved behavior, and regression evidence, including every required security check.
- Read the approved change artifacts (`intent.md` and any `specs/` deltas) in `$FEATURE_DIR` (requirements, scenarios, out of scope), `$FEATURE_DIR/implementation-plan.md` (Rule Applicability, design, file list, the slice's `## Slices` row and Acceptance Coverage rows), the slice's `## US-n` section in `tasks.md`, and its `## Slice US-n` section in `summary.md` (Tests, Production Journey, UI State Verification, Test Evidence). A legacy workspace reads `test-plan.md` and `feature_list.json` instead.
- Verify the slice's status from receipts: `python3 harness/scripts/lib/slice_plan.py status "$FEATURE_DIR"`.
- Validate the platform contract with `bash harness/scripts/check-platform-evidence.sh --platform <android|ios> "$FEATURE_DIR" --evaluate`. The Platform Capability Matrix (in the plan's platform contract) exists only for platform-bound features; for those, a missing matrix, missing required API row, pending/unavailable/skipped environment, or non-zero real-boundary test is a review failure. Non-platform features declare `- **Platform-bound**: No — <reason>` in the plan. Do not convert any failure into a pass because the environment is inconvenient.
- When the plan's `## Slices` makes this slice the conformance-review owner (Visual verification Yes), run `bash harness/scripts/check-visual-evidence-contract.sh --platform <android|ios> "$FEATURE_DIR" --evaluate`: every `UI_contract.md` state needs a review capture at its Viewport, a passing structural check, its registered components called from the changed UI files, and the user's approval. Rich-text appearance rows must pass the rendered-output (span-style) contract. A screenshot golden recorded from the implementation is a review finding, not evidence.
- If the change affects UI, read `docs/product/design_system.md`, `$FEATURE_DIR/UI_contract.md`, its canonical Pen source, and mapped exports. Treat unexplained deviations from the global design system as review findings.

---

### Stage 2: Test Review
The test review report must include the Rule Applicability Test Reconciliation table.
**INVOKE** the platform `test-review` skill via the Skill tool (`android-test-review` / `ios-test-review`, for each affected platform). Reading the SKILL.md manually is not a substitute — the Skill tool is the required mechanism. Evaluate test coverage, assertions, and shared JSON scenario completeness. Do not stop after this stage — proceed immediately to Stage 3.

**Output**:
- The `# Test Review` part of `$FEATURE_DIR/review.md` ([`review-template.md`](../../harness/templates/review-template.md))

---

### Stage 3: Code Review
The code review report must include the Rule Applicability Reconciliation table.
**INVOKE** the platform `code-review` skill via the Skill tool (`android-code-review` / `ios-code-review`, for each affected platform). Reading the SKILL.md manually is not a substitute — the Skill tool is the required mechanism. Perform static analysis and identify logic/architectural flaws. Do not stop after this stage — proceed immediately to Stage 4.

The skill MUST run the repository-wide source-rule bundle:

    bash harness/scripts/check-full-source-rules.sh

Run it from each affected app's root. It forces full scans for architecture, the UI framework rules, and localization,
checks all test sources for assertion quality, and runs navigation checks. It runs
every checker and aggregates failures; record its complete output and treat any
non-zero result as a review failure, including pre-existing findings.

**Output**:
- The `# Code Review` part of `$FEATURE_DIR/review.md`

---

### Stage 4: Execute Runtime Verification
- Execute local unit and integration tests on each affected platform (commands in each platform `AGENTS.md`: Android `./gradlew testDebugUnitTest`; iOS `xcodebuild … test`).
- Run on-device UI tests to check interactivity and transitions with the platform runner (Android `harness/scripts/run-android-instrumented-tests.sh`; iOS XCUITest via `xcodebuild … test`) as documented by the `android-testing` / `ios-testing` skill. This runtime command does not satisfy the visual-comparison gate.
- **If the feature touches the UI**, **INVOKE** the `ui-verification` skill via the Skill tool (name: `ui-verification`) to review the implemented UI against the approved design as a conformance review (side-by-side captures, structural checks, registered-component reuse). Reading the SKILL.md manually is not a substitute when the Skill tool is available.
- Execute the real platform boundary tests that the plan's platform contract declares (`Real boundary tests`). The test must exercise the shipped OS API/resource boundary on each affected platform and produce successful direct-runner evidence from the platform runner. Fake recognizers, fake callbacks, off-device-only intent tests, and tests that merely instantiate a seam are supplemental and cannot close the finding.
- If the required runtime, device, model, locale, permission, or service is missing, record the command as failed/blocked and keep the verdict `Revise` or `Block`. Never record a skip, warning, or absent result as evidence of support.

---

### Stage 5: Quality Assessment ⛔ STOP

After recording the score-based tracker transition, run the evaluation/fix lifecycle
contract as a hard gate:

    bash harness/scripts/check-evaluation-fix-contract.sh --platform <android|ios> "$FEATURE_DIR" --evaluation

Do not claim an evaluation pass if this command rejects the arithmetic score,
contradictory evidence, acceptance traceability, hard-gate routing, or required
review artifacts.

The Evaluator's primary deliverable is the final quality assessment report.

*   **The `# Evaluation` part of `review.md`**: Generated strictly by following the structure defined in **[`review-template.md`](../../harness/templates/review-template.md)**.

Fill every category, hard-gate answer, verdict, and follow-up field defined by
the template. Its arithmetic and hard-gate routing are binding and are enforced by
`check-evaluation-fix-contract.sh`; do not maintain a second scoring policy in this workflow.

**⛔ STOP — present `review.md` (all three parts) to the user.**
The findings are presented for transparency, but the status transition is **driven automatically by the overall score** (see the rule below), not by a manual accept/fix decision.

After presenting the evaluation results, update the Harness Feature Tracker in `docs/product/product.md` with a **score-based transition**:
*   **If the overall score is `5.0 / 5` (perfect)** → transition the feature status from `To be reviewed` → `To be human reviewed`.
*   **If the overall score is less than `5.0 / 5` (not perfect)** → transition the feature status from `To be reviewed` → `To be fixed`. This routes the feature to the **harness-fix workflow** (`.agents/workflows/harness-fix.md`): the Generator resolves every finding in the Code Review and Test Review parts of `$FEATURE_DIR/review.md`, updates the per-finding status inside them, and then transitions to `To be human reviewed`.
*   Update the date to today and add the evaluation verdict (`Accept` / `Revise` / `Block`) and overall score to the notes column.
*   Run `bash harness/scripts/check-feature-lifecycle.sh` after the tracker update. Do not claim completion if it fails.
*   Then apply rule `RETENTION`: run `python3 harness/scripts/prune-harness-artifacts.py --apply`. It prunes only raw output of `Complete` workspaces and stale QA runs no open workspace cites, never the workspace under review. Report what it deleted; a prune failure is reported, not blocking.

---

## Human-in-the-Loop Confirmation Points

1. **After Stage 5 (Quality Assessment)** — user sees `review.md`: code findings, test findings, and the evaluation *(mandatory)*. The evaluator then applies the score-based transition automatically: `5.0 / 5` → `To be human reviewed`; `< 5.0 / 5` → `To be fixed` (the Generator then runs the **harness-fix workflow** — `.agents/workflows/harness-fix.md` — and transitions to `To be human reviewed`).
2. **Nit/Optional findings** — user decides which to accept *(optional but recommended)*
