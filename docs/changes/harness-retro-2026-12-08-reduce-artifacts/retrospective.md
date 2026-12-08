# Fewer planning and execution artifacts

**Classification**: `WORKFLOW_GAP`. The approved plan is in [proposal.md](proposal.md) (approved by the user, 2026-12-08: all phases and the listed files).

## Problem

Rigorous planning wrote up to about twenty files per feature. The approved `test-plan.md` and `feature_list.json` fixed test files, methods, commands, and task file paths before any code existed. So a routine change during implementation meant re-planning and re-approval. Several files also held copies of the same fact:

- story metadata in `design.md`, `feature_list.json`, and `tasks.md`;
- review results in four report files;
- acceptance evidence in a JSON file and in the summary.

The gates then checked those copies against each other instead of reading one owning file.

## Invariants

1. Approval covers only decisions that stay true during implementation: what is proven, by which test layer, and in which slice. Implementation details are written once they are known and can change without re-approval.
2. Each fact has one owning file.
3. Slice status comes from stage receipts.
4. Each gate keeps one output per scope and platform, and a rerun overwrites it.
5. The raw output of a Complete workspace, including `.xcresult` bundles, can be pruned.

## What changed

**Planning**

| Before | After |
|---|---|
| Rigorous mode approved `implementation-plan.md` + `test-plan.md` + `tasks.md` + `feature_list.json` | It approves `implementation-plan.md`, which now holds `## Slices`, `## Verification Strategy` (Rule Verification, Acceptance Coverage), and `## Platform Capability & Environment Contract` (with the capability matrix) |
| Two `tasks.md` formats | One format ([tasks-template.md](../../../harness/templates/tasks-template.md)) for standard and rigorous mode: outcome tasks, not approved, each with its commit hash |
| Stories and decisions in a separate `design.md` | `intent.md` holds them, and `UI_contract.md` alone owns screen states |

**Execution**

- **Tests**: each slice writes its `### Tests`, `### Production Journey`, `### UI State Verification`, `### Test Evidence`, and `### Completion Checks` in its `summary.md` section during the Test stage.
- **Single-change evidence**: a single-change plan records its run evidence in `summary.md` `## Test Evidence`.
- **Gate output**: `record-stage.py` writes one log per stage, scope, and platform (`evidence/logs/<scope>/<stage>[.<platform>].log`).
- **Review**: one `review.md` replaces the rubric file and the separate code and test review files, and holds three parts. One template, `review-template.md`, holds all three; the code and test review templates are deleted. The `code-review-and-quality` skill was approved separately by the user on 2026-12-09.
- **Fix-gate headings**: the Code Review part now has `## Required Findings` (with the `> **Fix Status:**` line format) and `## Verdict`, and the Test Review part has `## Fix Status Overlay` and `## Fix Pass Summary`, the headings `check-evaluation-fix-contract.sh --fix` reads. The old templates lacked them. `review-lifecycle-contract-test.sh` now checks the template for every heading the gates read.
- **UI verification**: one `ui_verification.json`, keyed by platform when both apps change.
- **Removed**: the session handoff and clean-state checklist files.
- **Approvals**: they are recorded in Status lines, not in separate approval files.

[lib/slice_plan.py](../../../harness/scripts/lib/slice_plan.py) reads the owning files, and existing gate logic still runs unchanged:

- It renders `feature_list.json`-shaped and `test-plan.md`-shaped views, which [lib/sliced-plan.sh](../../../harness/scripts/lib/sliced-plan.sh) passes to the gates.
- It derives slice status from receipts.
- It checks the approved decisions:
  - every Required rule has a planned verification;
  - NAV Required means some slice needs a production journey;
  - exactly one visual-verification slice exists, and it is the last UI slice.

A workspace that still has `feature_list.json` keeps the legacy path. Bug fixes and API updates keep their single-change `test-plan.md`.

**Fixed along the way**: `check-journey-planning-contract.sh`, `check-acceptance-test-traceability.sh`, and `check-evaluation-fix-contract.sh` compared a symlink-resolved workspace path with an unresolved project root. Under a symlinked root (macOS temp directories, for example), the sliced lane's analyze stage would have failed with "feature directory must stay under .scratch/". They now accept both forms.

## Verification

- `.agents/agents/designer.md` (approved by the user, 2026-12-09) now takes its input from `intent.md` and `specs/`; screen states belong to the UI contract.
- Contract suite (`harness/scripts/tests/`, including `platform/`): 84 pass, 1 fails. The failure is `platform/android/journey-registry-contract-test.sh`, which was already failing before this change: the fixture build has no `output-metadata.json`.
- New-layout coverage:

  | Test | What it covers |
  |---|---|
  | `slice-layout-gates-contract-test.sh` (new) | The views; traceability; journey planning; AC coverage and test naming; status from receipts; the context index loading only the current slice; a symlinked project root |
  | `spec-plan-consistency-contract-test.sh` | The analyze gate on a sliced plan with no `test-plan.md` or `feature_list.json`: ten rejection cases, plus receipt status and overwritten stage logs |
  | `platform/*/stage-artifacts-lanes-contract-test.sh` | The analyze, implementation-plan, and orient stages for a sliced UI feature |
  | `platform/*/platform-evidence-contract-test.sh` | The capability matrix and platform contract owned by the plan |
  | `platform/*/review-lifecycle-contract-test.sh` | `review.md` |
  | `platform/*/ui-verification-artifact-contract-test.sh` and `visual-evidence-contract-test.sh` | The keyed UI report |
  | `platform/*/acceptance-test-traceability-contract-test.sh` | `summary.md` `## Test Evidence` |

- `bash -n` passes on every changed shell script, `check-feature-lifecycle.sh` reports the tracker valid, and `git diff --check` is clean here and in both app repositories.
- No app source changed. The app build, test, and lint gates are unaffected.

## Remaining risk

- **Legacy acceptance**: gates accept the legacy layout whenever its files exist, not only for Complete tracker rows as the proposal says. So a new plan that writes `feature_list.json` would take the legacy path. `check-spec-plan-consistency.py` fails a plan that has `## Slices` together with `test-plan.md`, but a plan that has `feature_list.json` and no `## Slices` is still checked as legacy.
- **Two evidence tables**: a slice's `### Test Evidence` has four columns, but a single-change `## Test Evidence` has five (Test count and Result report), because the single-lane check reads result reports.
- **App repository tests**: `visual-comparison-contract-test.sh` (both apps) now expects the updated `ux-design` wording, but still fails because it reads `single-lane-generator.md`, which an earlier commit retired. It failed at that same check before this change. `reference-components` (missing Python `PIL`), iOS `localization-rules` (missing fixture), and `android-instrumented-runner` (fixture build) fail for reasons unrelated to this change.
- **App repositories**: the Android and iOS instruction and test changes are in those repositories and need their own commits and PRs.

## Follow-up (2026-12-09): bug fixes, `api-contract-update`, UI State Verification

Approved by the user in this session ("Ok, approve"). The invariant is the same: approval covers what stays true during implementation, so test names never sit in an approved file.

- **`api-contract-update` removed.** Removed: the skill, its `.claude/skills` link, the summary profile, the gate alias, and the `**Type**: api` workspace type. Its mentions in `AGENTS.md`, `standard-change`, `android-to-ios-migration`, `implementation-plan`, the platform skills, and the iOS `ci-checks.md` are gone. API changes route through `harness-router` like any other change. The testing-stage contract test is renamed `single-change-testing-stage-contract-test.sh`.
- **A bug fix writes two files**, `implementation-plan.md` and `summary.md`, and has no `test-plan.md`.
  - The plan's bug fragment holds Root Cause & Reproduction, with `### Reproduction Test` (RED) and `### Exploratory QA Handoff`. It also holds `## Screen States` and `## Verification`: the reproduction test, related tests, regression outcomes, and the affected `UI_contract.md` states.
  - `summary.md` takes `## Tests`, `## UI State Verification`, `## Production Journey Boundary`, and `## Test Evidence`, written during Testing.
  - `bug-fixing` now has six stages and three recording gates:
    - `bug-reproduction` records Root Cause & Reproduction;
    - `implementation-plan` records Fix Plan Approval (after `analyze`);
    - `testing` records Testing and, for UI bugs, includes the conformance review.
  - The new `bug-fixing` summary profile has six rows. `Code Quality Fix` keeps its name because `run-stage-gate.py` runs it automatically after Testing. The Independent Review decision stays in `summary.md`, as before.
- **Legacy bug workspaces** (those with `test-plan.md`) keep the old gates (`bug-context`, `ui-verification`), the old receipt names, and the `bug-fixing-legacy` profile. Both Complete fix workspaces still pass `record-stage.py --check`.
- **UI State Verification placement.** `check-visual-evidence-contract.sh` reads the table from wherever the mode keeps it:
  - a legacy `test-plan.md`;
  - a bug fix's `summary.md`;
  - otherwise `intent.md` `### UI State Verification` (fast and standard, including `design-to-ui`).
  - `check-ui-contract.py` accepts the heading at level 2 or 3. Both intent templates gained the table, and `design-to-ui` no longer creates `test-plan.md`. This closes the gap the archive-home-note-option change found: its standard change had no `test-plan.md`, so the evaluate gate could not run.
- **Other readers moved to the plan or summary:**
  - `check-single-lane-traceability.py` reads `summary.md` `## Tests[ — platform]`;
  - `read-qa-bug-context.py` reads the handoff from the plan;
  - the analyze check validates a bug plan's Reproduction Test and `## Verification` instead of a test plan.
- **Deviation from the approved scope:** `test-plan-template.md` is kept, because `test-design` uses it for feature-acceptance QA plans in `.qa-artifacts/`. Its intro now says no change workspace writes `test-plan.md`. `test-plan-fragments/bug.md` is deleted; its fields moved to the plan's bug fragment. The `nav-journey`, `ime`, and `ephemeral-qa` fragments now say they are written in `summary.md`.

### Verification (follow-up)

- Common suite: 84 pass. The one failure is `platform/android/journey-registry-contract-test.sh` (missing APK `output-metadata.json`), which was failing before this change.
- New or extended coverage:
  - the current-layout bug lane in `platform/*/stage-artifacts-lanes-contract-test.sh`: three gates and their receipts, `bug-context` folded into `bug-reproduction`, RED enforcement, a missing `## Verification` rejected, and a legacy `test-plan.md` workspace kept;
  - `single-change-testing-stage-contract-test.sh`: the current layout, and the journey boundary read from `summary.md`;
  - `visual-evidence-contract-test.sh`: the table read from `intent.md` or `summary.md`;
  - `qa-bug-handoff-contract-test.py`: the handoff read from the plan;
  - `single-lane-cross-platform-contract-test.py`: `summary.md` `## Tests`;
  - `stage-progress-contract-test.sh`: both bug profiles;
  - `plan-template-fragments-contract-test.sh`: retired files.
- App repositories: only tests that were already failing still fail, for the same reasons (`android-instrumented-runner` now passes). `visual-comparison` reads the retired `single-lane-generator.md`; `ui-comparison` and `reference-components` need Pillow; iOS `localization-rules` is missing a fixture. `git diff --check` is clean in all three repositories, and the lifecycle tracker is valid.
