---
description: Implement an approved complex Android and/or iOS feature slice through sliced-lane-generator stages.
---

# Workflow: Sliced-Lane Generator

The orchestrator (the main session) runs each slice. The Role column of the
[stage profile](../../harness/templates/summary-profiles/sliced-lane-generator.md) names who runs each
stage: a fresh `implementer` for Implement and Code Quality Fix, a fresh `tester` for Test, and the
orchestrator for the rest. An `evaluator` reviews completed evidence through
[harness-evaluation](harness-evaluation.md).
Delegate one fresh subagent per stage and follow [delegation](../agents/delegation.md).

**One slice per session.** Run each slice in a session that has not already run planning or another
slice. If this one has, stop before Orient and ask the user to open a new session with
`Continue <feature-id> with sliced-lane-generator`. Continue here only if the user says so. The
receipts, `tasks.md`, and `summary.md` carry all the state.

Read and follow Product documentation flow (rule `PRODUCT-DOCS`). Load affected living capability
requirements before scoping or reviewing this change. Dated complex-change contracts and evidence
belong under `.scratch/`.

## When to use

The next slice of a sliced-lane feature whose package the user approved at `harness-planning`
Stage 3, in one dated `.scratch/<YYYY-MM-DD>-<feature-id>/` workspace: `intent.md`,
`specs/` deltas where required by `PRODUCT-DOCS`, `implementation-plan.md`, and `tasks.md`. That approval authorizes the slice; never
generate or request approval for a duplicate plan. The slice's row in the plan's `## Slices` table,
the plan's Verification Strategy (its Acceptance Coverage rows), its `## US-n` section in `tasks.md`,
and the design are the plan of record. The Test stage writes the slice's test rows in its
`summary.md` section; they need no re-approval. Slice status is derived from
stage receipts (`python3 harness/scripts/lib/slice_plan.py status "$FEATURE_DIR"`); never edit it.
A legacy workspace that has `feature_list.json` keeps its `test-plan.md` and `feature_list.json`.
Carry the approved Rule Applicability decisions
into the slice evidence, and each Required row into its implementation and verification records.

If the tracker status is `To be fixed`, stop: follow [harness-fix](harness-fix.md) instead.

## Stage recording and gates

`summary.md`'s Stage Progress table is generated from receipts with the
[stage profile](../../harness/templates/summary-profiles/sliced-lane-generator.md); never edit it.
A stage gate records its stage when it passes; record every other stage with
`python3 harness/scripts/record-stage.py "$FEATURE_DIR" --slice "$FEATURE_ID" --stage "<Stage>"
--platform <android|ios> -- <verifying command>` (recorded only on exit 0), or `--evidence <path>`,
`--na "<reason>"`, `--blocked "<reason>"`. Write each stage's evidence lines under
`## Slice $FEATURE_ID` in `summary.md`.

Every required stage gate is a hard stop. A gate advances only after its command exits `0` and its
evidence is recorded. Any failure or unavailable prerequisite is recorded `⚠️ Blocked` or
non-passing, and the workflow must stop before the next stage.

```text
Orient → Setup → Verify Baseline → Implement → Test → Code Quality Fix → Update State → Clean Exit
```

---

### Stage 1 — Orient

**INVOKE** `feature-orient`. Run `bash harness/scripts/check-feature-lifecycle.sh`, select the
approved workspace from the Harness Feature Tracker by status, and run
`bash harness/scripts/print-context-index.sh --platform <android|ios> --feature-dir "$FEATURE_DIR" --slice "$FEATURE_ID"`.
`implementation-plan.md` and the slice's `tasks.md` section are the change-scope and execution
authorities; linked capability requirements give product intent. Load only the slice's
`## Slice $FEATURE_ID` section of `summary.md`; it records their paths and hashes as Context
Provenance and does not duplicate scope, acceptance criteria, or the Rule Applicability matrix.
Platform-bound features (`platform_validation.required: true`) read the plan's Platform Capability
Matrix. When the index reports `affects_ui: true`, read `docs/product/design_system.md`, `UI_contract.md`, and each
state's `design/*.layout.json` (`check-ui-contract.py` rejects a stale one); PNG exports are a
review aid only.
Gate: `bash harness/scripts/check-stage-artifacts.sh --platform <android|ios> sliced-lane-generator orient "$FEATURE_DIR" "$FEATURE_ID"`
(records Orient; it requires the `## Slice $FEATURE_ID` section). On failure record
`--stage Orient --blocked "<reason>"`.

### Stage 2 — Setup

Record `--stage Setup` per platform with the runtime check as its command (`-- adb devices`,
`-- xcrun simctl list devices booted`), or `--na "<reason>"` when no runtime is required.

### Stage 3 — Verify Baseline

Recording Setup triggers this gate per platform (agent hook; see `harness/scripts/lib/stage_gates.py`):
source rules, build, and unit tests, or reuse of the last green run on unchanged source. If Setup is
recorded but this stage is not, run
`python3 harness/scripts/run-stage-gate.py "$FEATURE_DIR" --stage "Verify Baseline" --platform <android|ios> --slice "$FEATURE_ID"`.
A broken baseline is `Blocked`: fix the existing regressions before the slice starts.

### Stage 4 — Implement

**INVOKE** the platform `implementation` skill (`android-implementation` / `ios-implementation`).
Implement only the layers and conditional rules the slice selects, including test-target
infrastructure when the slice owns a deterministic loopback boundary. UI follows
`docs/product/design_system.md` plus approved exceptions; production ViewModels/repositories stay
unaware of fixture selection. Implementation comes first: no feature-level RED/TDD stage.
Gate: the build, lint, source rules, and jscpd new-clone check pass before any device test. This
command runs them and records the stage, per platform:
`python3 harness/scripts/run-stage-gate.py "$FEATURE_DIR" --stage Implement --platform <android|ios> --slice "$FEATURE_ID"`.
Approved clones need `--jscpd-exceptions <manifest>` ([jscpd guide](../../harness/tools/harness-tools.md#jscpd)).
Without jscpd the receipt records the check as missing, never passed. Rerun the gate after every later
production-code fix, before retesting.

### Stage 5 — Test

**INVOKE** the platform `testing` skill (`android-testing` / `ios-testing`). Write the slice's
`### Tests` table in `summary.md` ([summary template](../../harness/templates/summary-template.md)):
one primary test per In scope `AC-###` that the plan's Acceptance Coverage gives this slice, at the
layer it names. Add `### Production Journey` when the slice's Journey required is Yes, then implement
every row. Rows name no test file, method, or command: tag each test with what it covers
(`harness/scripts/lib/test_tags.py`).

- Before the first device or simulator run, and again after editing test code, run the Implement gate
  with `--no-record` and fix its findings in the tests. A lint fix after a device run invalidates it.
- The primary acceptance test exercises the production entry point; an isolated helper or use-case
  test cannot substitute for user-visible or cross-layer behavior. A slice that owns a loopback HTTP
  server drives the shipped app HTTP client path, asserts redacted server receipts, and fails on
  listener/setup failure.
- Each real boundary test the plan's platform contract lists that is in the slice's Tests runs on
  the required runtime against the real shipped OS boundary — never a fake recognizer, off-device
  intent assertion, or manually emitted callback. An unavailable emulator, device, model, locale,
  permission, or service fails the command and records `Blocked`/`Revise`, never skipped or passing.
  A slice that does not own a real-boundary test is not blocked on a later slice's boundary.
- The slice whose Visual verification is Yes tags each state's tests `state:<State ID>` and **INVOKE**s
  `ui-verification` for every `UI_contract.md` state: capture at the state's Viewport, structural check, side-by-side review, and
  the user's decision in `$FEATURE_DIR/ui_verification.json`. No screenshot golden is recorded or
  compared. Then run `bash harness/scripts/check-visual-evidence-contract.sh --platform <android|ios> "$FEATURE_DIR" --evaluate`.
- An acceptance claim that rich text or an inline mark is visibly rendered needs a test that asserts
  style runs through the semantics/accessibility tree and passes
  `bash harness/scripts/check-rendered-output-contract.sh --platform <android|ios>`; a model assertion
  or screenshot alone is not rendered-output evidence.

Gate: `bash harness/scripts/check-journey-registry.sh --platform <android|ios> --run-all` passes, and
`bash harness/scripts/check-acceptance-test-traceability.sh --platform <android|ios> "$FEATURE_DIR" --test "$FEATURE_ID"`
resolves every selected acceptance row to its source method. Record `--stage Test` per platform with
the traceability check as its command (or `--blocked "<runtime>"`), and write each executed command
and exit status in the slice's `### Test Evidence` table, plus platform matrix results and any blocked
runtime. A
failure caused by production code goes through the
[Test-fix loop](../agents/delegation.md#test-fix-loop); the Strict Verification Gate's 3-retry limit
applies.

### Stage 6 — Code Quality Fix

Recording Test triggers this gate per platform (agent hook; see `harness/scripts/lib/stage_gates.py`):
lint, the full source-rule bundle (`check-full-source-rules.sh`, never a changed-file invocation), and
`check-coverage.sh` (80% overall). When it records `Code Quality Fix` for every affected platform, the
stage is done: spawn no implementer. Otherwise **INVOKE** `code-quality-fix`, fix root causes, and
rerun `python3 harness/scripts/run-stage-gate.py "$FEATURE_DIR" --stage "Code Quality Fix" --platform <android|ios> --slice "$FEATURE_ID"`.

### Stage 7 — Update State

> [!IMPORTANT]
> **Strict Verification Gate**: the slice passes only when `python3 harness/scripts/check-slice-passing.py --platform <android|ios> "$FEATURE_DIR" "$FEATURE_ID"` exits `0` on every affected platform. A failing acceptance test gets up to 3 fix retries; unresolved after 3 → record `--stage "Update State" --blocked "<reason>"`.

1. Check off the slice's tasks in `tasks.md` with their commit hashes and update its `summary.md`
   section. The Update State receipt below marks the slice passing; there is no status to edit.
2. Reconcile product requirements per rule `PRODUCT-DOCS` and record the
   `## Product Requirement Reconciliation` table in `summary.md`. Update overview links in
   `docs/product/product.md` only where navigation changes, and its `*Document last updated*` date.
   Relocation never renews approvals or runtime evidence. Do not edit capability
   requirements per slice: when every slice is `passing`, run
   `python3 harness/scripts/archive-change.py "$FEATURE_DIR"` once to merge the `specs/` deltas. Run
   `python3 harness/scripts/check-product-docs.py --change-dir "$FEATURE_DIR" --summary "$FEATURE_DIR/summary.md"`.
3. When every slice is `passing` (`slice_plan.py status`), set the Harness Feature Tracker to
   `To be reviewed` in place (never move or rename the workspace); otherwise keep it `In Progress`.
   **Never** set `To be human reviewed`: only the evaluator does that, through `harness-evaluation`.
4. When the slice's Journey required is Yes, register the journey in
   `docs/product/journey-registry.yaml` from the slice's `### Production Journey` table and
   run `bash harness/scripts/check-journey-registry.sh --platform <android|ios> --validate`.
5. Run `bash harness/scripts/check-feature-lifecycle.sh`; do not claim completion or commit if it
   fails. Commit only the slice's source, test, and product-documentation changes:
   `git commit -m "feat(<area>): <short description>"`.

Record `--stage "Update State" -- bash harness/scripts/check-feature-lifecycle.sh` (the receipt
stores the commit).

### Stage 8 — Clean Exit

Write `### Completion Checks` in the slice's `summary.md` section from the
[summary template](../../harness/templates/summary-template.md): each check cites fresh Test and Code
Quality evidence, and each conditional check that does not apply gives `N/A — <reason>`. Re-run only
a command invalidated by a later relevant change. The next session resumes from the receipts, the
first unchecked task in `tasks.md`, and this section; there is no handoff file. Record
`--stage "Clean Exit" --evidence "$FEATURE_DIR/summary.md"`. Then apply rule `RETENTION`: cite every
run the slice relies on by its full `.qa-artifacts/<run>` path in `summary.md`, and run
`python3 harness/scripts/prune-harness-artifacts.py --apply`. A prune failure is reported in the
slice section, not blocking.

Then stop. Tell the user what is next, and that it needs a new session: the next slice, or
[harness-evaluation](harness-evaluation.md) when every slice passes.

