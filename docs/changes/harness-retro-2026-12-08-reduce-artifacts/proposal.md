# Proposal — Reduce planning and execution artifacts

**Status**: Approved — user, 2026-12-08 (all phases, file list as below)
**Classification**: `WORKFLOW_GAP` — planning fixes implementation details (test files, methods,
commands, task file paths) before code exists and locks them by approval, so routine changes during
implementation force re-planning; several artifacts duplicate each other and are cross-checked
instead of having one owner.

## Invariants

1. Approval covers decisions that stay true during implementation (what is proven, by which layer,
   in which slice); implementation details are written when known and change without re-approval.
2. Every fact has one owning file; no gate cross-checks two copies of the same fact.
3. Slice status is derived from stage receipts, never hand-edited.
4. A gate keeps one output per slice and platform; a rerun overwrites it, and the receipt keeps the history.
5. A Complete workspace's raw output, including `.xcresult` bundles, is prunable.

## Target layout

| Spec Kit | Rigorous | Standard | Approved |
|---|---|---|---|
| `spec.md` | `intent.md` (+ user stories, key entities, flow, product decisions) + `specs/*.md` | `intent.md` + `specs/*.md` | Yes |
| — | `UI_contract.md` (sole owner of screen states) + design frames | same, UI only | Yes |
| `plan.md` | `implementation-plan.md` (+ Verification Strategy, Slices table, platform capability matrix) | — | Yes |
| `tasks.md` | `tasks.md` (one format; slice headings in rigorous) | `tasks.md` when too big for one pass | No |
| — | `summary.md` (per-slice Tests, evidence, completion checks) + `review.md` + `ui_verification.json` | `intent.md` `## Result` | No |

Removed: `design.md`, rigorous `test-plan.md`, `feature_list.json`, `session-handoff.md`,
`us-N-clean-state-checklist.md`, `code_review.md`/`test_review.md`/`self-review.md`/`evaluator-rubric.md`
(→ `review.md`), `ui_verification.<platform>.json` (→ one file keyed by platform),
`acceptance-evidence-<platform>.json`, `platform-capability-matrix.md`, `evidence/*-approval.md`
(→ Status lines). Bug-fixing and api-contract-update keep their single-change `test-plan.md`.

**Legacy**: workspaces whose tracker row is `Complete` keep their layout; gates accept it only for
those rows. Open workspace `2026-12-07-archive-home-note-option` (Blocked) is migrated by hand in Phase 1.

## Phase 0 — done (scripts only, no approval needed)

- `harness/scripts/prune-harness-artifacts.py`: prune `*.xcresult` bundles of Complete workspaces as one unit.
- `harness/scripts/tests/prune-harness-artifacts-contract-test.sh`: RED on the old script
  (`FAIL: dry run omitted a Complete workspace xcresult bundle as one item`), GREEN on the fix.

## Phase 1 — `design.md` → `intent.md`; one `tasks.md` format

Instruction files (approval required):

| File | Change |
|---|---|
| `AGENTS.md` | Rigorous approval line: `intent.md` + `specs/` + `implementation-plan.md` (Phase 2 wording lands with Phase 2); structure row text |
| `.agents/skills/feature-specification/SKILL.md` | Write stories, key entities, flow, product decisions in `intent.md`; no `design.md`; no Screen States (UI_contract owns them) |
| `.agents/skills/harness-router/SKILL.md` | Artifact table: drop `design.md` |
| `.agents/skills/ux-design/SKILL.md` | Inputs from `intent.md`; UI_contract is the state inventory; keep only the final export log per state (Phase 3 item 5 lands here) |
| `.agents/skills/implementation-plan/SKILL.md` | Product Requirements rows without `design.md`; `tasks.md` in the unified format |
| `.agents/skills/feature-orient/SKILL.md`, `api-contract-update/SKILL.md`, `ui-verification/SKILL.md`, `ui-design-tool/references/pen-dev.md`, `harness-retrospective/SKILL.md`, `knowledge-capture/SKILL.md` | Replace `design.md` references |
| `.agents/workflows/harness-planning.md`, `sliced-lane-generator.md`, `harness-evaluation.md`, `android-to-ios-migration.md`, `standard-change.md` | Replace `design.md` references; link the one tasks template |
| `.agents/rules/product-documentation.md`, `implementation-rules.md` | Replace `design.md` / tasks references |
| `.agents/prompts/evaluator-negotiate.md`, `harness-evaluation.md`, `planner-negotiate.md`, `sliced-lane-generator.md` | Same |
| `android/.agents/gates/ci-checks.md`, `android/.agents/skills/{android-code-review,android-implementation,android-test-review,ui-verification}/SKILL.md` | Same (Android repo PR) |
| `ios/.agents/rules/swiftui-rules.md`, `ios/.agents/skills/{ios-code-review,ios-implementation}/SKILL.md` | Same (iOS repo PR) |

Templates and scripts: `intent-template.md` (+ User Scenarios, Key Entities, User Flow and
Navigation, Product Decisions); delete `design-template.md`; `standard-tasks-template.md` becomes
`tasks-template.md` (optional `## US-n` headings and `[RULE]` tags); `UI_contract-template.md`,
`implementation-plan-template.md`, `summary-template.md`, summary profiles; `check-spec-plan-consistency.{py,sh}`,
`check-stage-artifacts.sh`, `compose-feature-spec.py`, `spec_change.py`, `archive-change.py`,
`check-quick-change.sh`, `claude_hooks.py`, `print-context-index.sh`; their contract tests.

## Phase 2 — rigorous `test-plan.md` out of planning; `feature_list.json` removed

Instruction files (approval required):

| File | Change |
|---|---|
| `AGENTS.md` | Rigorous approval = `implementation-plan.md` (SHA-256 recorded) + `tasks.md`; drop `test-plan.md`/`feature_list.json` |
| `.agents/workflows/harness-planning.md` | Stage 3 writes `implementation-plan.md` + `tasks.md` |
| `.agents/workflows/sliced-lane-generator.md` | Plan of record = plan Slices table + slice tasks; Test stage writes the slice's `### Tests` in `summary.md`; status from receipts |
| `.agents/workflows/harness-evaluation.md`, `harness-fix.md`, `feature-acceptance.md`, `quick-change.md`, `android-to-ios-migration.md` | Read tests and evidence from `summary.md`; no `feature_list.json` |
| `.agents/skills/implementation-plan/SKILL.md` | Verification Strategy (AC → story → layer → journey; Rule → verification; UI state → capture/structure method name only) and Slices table; no `test-plan.md`/`feature_list.json` in the sliced lane |
| `.agents/skills/{feature-orient,harness-router,test-design,exploratory-qa,ui-verification,knowledge-capture,design-to-ui}/SKILL.md`, `exploratory-qa/references/{artifact-layout,scenario-sources}.md`, `test-design/examples/node-sharing.md` | Point to the plan's Verification Strategy and the slice Tests section |
| `.agents/rules/implementation-rules.md`, `product-documentation.md`, `testing-runtime-evidence.md` | Same |
| `.agents/prompts/` (5 files) | Same |
| `android/.agents/gates/ci-checks.md`, `android/.agents/skills/{android-testing,android-test-review,android-implementation,android-code-review,ui-verification}/SKILL.md` | Same (Android repo PR) |
| `ios/.agents/skills/{ios-testing,ios-test-review,ios-implementation,ios-code-review,ui-verification}/SKILL.md` | Same (iOS repo PR) |

Templates and scripts: `implementation-plan-template.md` (+ Verification Strategy, Slices table);
`test-plan-fragments/sliced.md` becomes the slice Tests section of `summary-template.md`; delete
`feature_list_template.json`; `lib/stage_progress.py` derives slice status; `harness-generator-common.sh`,
`auto-harness-generator.sh`, `check-slice-passing.py`, `check-feature-lifecycle.sh`, `lib/sliced-plan.sh`,
`check-spec-plan-consistency.py`, `check-acceptance-test-traceability.sh`, `check-journey-planning-contract.sh`,
`check-visual-evidence-contract.sh`, `check-platform-evidence.sh`, `check-ui-contract.py`,
`check-ui-verification-artifact.sh`, `check-declared-assets.sh`, `check-evaluation-fix-contract.sh`,
`print-context-index.sh`, `claude_hooks.py`, `prune-harness-artifacts.py`, `android/harness/platform_adapter.py`;
about 40 contract tests.

## Phase 3 — execution files and evidence

| Item | Instruction files | Templates / scripts |
|---|---|---|
| 1. Remove `session-handoff.md` | `workflows/harness-fix.md`, `sliced-lane-generator.md`, `prompts/harness-evaluation.md`, `prompts/harness-fix.md` | delete `session-handoff-template.md`; `evaluator-rubric-template.md` |
| 2. Clean-state checklist → `summary.md` slice section (N/A reasons only) | `gates/ci-checks.md`, `workflows/harness-fix.md`, `sliced-lane-generator.md` | `clean-state-checklist-template.md` → summary section; 3 contract tests |
| 3. One `review.md` | `agents/evaluator.md`, `workflows/harness-evaluation.md`, `harness-fix.md`, `skills/feature-orient`, `skills/knowledge-capture`, platform `*-code-review` / `*-test-review` skills | `code-review-template.md` + `test-review-template.md` + `evaluator-rubric-template.md` → `review-template.md`; `check-evaluation-fix-contract.sh`; 5 contract tests |
| 4. One `ui_verification.json` keyed by platform | common and platform `ui-verification` skills | `ui-verification-template.json`, `check-ui-verification-artifact.sh` |
| 5. Final design logs only | `skills/ux-design/SKILL.md` | — |
| 6. Acceptance evidence → `summary.md` | — | `check-single-lane-traceability.py`, `test-plan-template.md`; 2 contract tests |
| 7. Capability matrix → `implementation-plan.md` section | `skills/implementation-plan`, `workflows/harness-fix.md`, `sliced-lane-generator.md`, `skills/harness-retrospective` | `implementation-plan-fragments/platform.md`, `platform-capability-matrix-template.md` (deleted), `check-platform-evidence.sh`; 3 contract tests |
| 8. Approval files → Status lines | `skills/ux-design`, `skills/ui-verification`, `skills/implementation-plan` | — |
| 9. One output per gate, overwritten | `rules/artifact-retention.md` (+ `.xcresult` in the raw-output list), rule `TEST` § Evidence Invariants file | `record-stage.py` (fixed output path per stage/slice/platform) |
| 10. Load `summary.md` per slice | `skills/feature-orient/SKILL.md` | `print-context-index.sh` (prints only the current slice section) |

## Validation per phase

`bash -n` on changed shell scripts; every changed contract test plus the full
`harness/scripts/tests/` suite; `check-feature-lifecycle.sh`; `git diff --check`; a fixture rigorous
workspace walked through `check-stage-artifacts.sh` for each planning and slice stage on both
platforms. No app source changes; app build and test gates are not affected.
