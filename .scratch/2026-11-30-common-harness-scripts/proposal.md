# Proposal — move workflow gate scripts into the common harness

Status: Approved by the user (2026-11-30, "Approve, proceed"); implemented — see "As built" at the end.

## Problem
Workflow and evidence gates (stage artifacts, quick change, platform evidence, traceability,
journeys, UI contract, visual evidence) are copied into `android/harness/scripts/` and
`ios/harness/scripts/`. Five copies are byte-identical; the rest differ only in platform facts
(source/test paths, file suffixes, runner commands, string/asset paths). Workflows in this repo
call them, so each fix must be made twice in two submodules and the copies drift
(e.g. iOS `check-declared-assets.sh` still reads retired `spec.md` / `sprint-contract.md`).

## Split
**Move to `harness/scripts/` (common), one copy, taking `--platform <android|ios>`:**

| Script | Today |
|---|---|
| check-evaluation-fix-contract.sh, check-ui-verification-artifact.sh, check-visual-evidence-contract.sh, check-keyboard-mockup-contract.sh, compose-feature-spec.py | identical |
| check-stage-artifacts.sh, check-platform-evidence.sh, check-journey-planning-contract.sh | path-only diffs |
| check-quick-change.sh, check-acceptance-test-traceability.sh, check-journey-registry.sh, check-single-lane-traceability.py, check-ui-contract.py, check-declared-assets.sh | platform patterns + drift to reconcile |
| check-journey-test-contract.sh, check-rendered-output-contract.sh | gate entry point moves; it dispatches to the app's source checker |
| matching `tests/*-contract-test.*` | one test per gate, run for both platforms |

`harness-common.sh` is deleted (its only job is finding the common root from an app).

**Stay in each app** (they inspect Kotlin/Swift source or drive the toolchain/device):
architecture / compose / swiftui / localization / navigation / full-source rules,
ai-security-rules, coverage, test-assertions-quality, `kotlin_ast_checker.py`,
`swift_contract_checker.py`, `swift_test_source.py`, `run-ast-checker.sh`,
`run-android-instrumented-tests.sh`, edge-to-edge, test HTTP boundary, reference components,
keyboard reference generation, keyboard-visual-method contract, UI comparison,
`prepare-visual-runtime.sh` (adb vs simctl), and their tests/fixtures.

## Platform facts
Each app owns `<app>/harness/platform-profile.json` (paths, suffixes, regexes for
production/test/string/asset files, accepted test-runner commands, source-checker entry point).
Common gates load it via `--platform`, so a new path convention is an app-repo change, not a
script fork. The profile is validated on load; a missing key fails loudly.

## Invocation change
Before: `cd ios && bash harness/scripts/check-stage-artifacts.sh …`
After (from this root): `bash harness/scripts/check-stage-artifacts.sh --platform ios …`
`HARNESS_PROJECT_ROOT` keeps pointing gates at a fixture app root.

## Instruction files to edit (require approval)
Common: AGENTS.md; .agents/gates/ci-checks.md; .agents/rules/testing-runtime-evidence.md;
.agents/workflows/{harness-planning, sliced-lane-generator, harness-evaluation,
android-to-ios-migration, single-lane-generator, harness-fix, quick-change}.md;
.agents/skills/{ui-design-tool/SKILL.md, ui-design-tool/references/pen-dev.md, harness-router,
harness-retrospective, bug-fixing, design-to-ui, implementation-plan, api-contract-update,
feature-specification, ui-verification, ux-design}/SKILL.md;
harness/templates/{clean-state-checklist, quick-change-intent, UI_contract, evaluator-rubric}-template.md,
harness/templates/test-plan-fragments/nav-journey.md.
Android: AGENTS.md; .agents/gates/{review-checklist, ci-checks}.md;
.agents/rules/testing-runtime-evidence.md; .agents/skills/{android-testing, android-test-review, ui-verification}/SKILL.md.
iOS: AGENTS.md; .agents/gates/ci-checks.md; .agents/rules/testing-runtime-evidence.md;
.agents/skills/{ios-testing, ios-test-review, ui-verification}/SKILL.md.
Edits are path/invocation updates only (no rule changes).

## Delivery
Three PRs, merged in order: android + ios (add profile, delete moved scripts/tests, update
indexes) and common (add gates + tests, bump submodule pointers). Done when every moved
contract test passes for both platforms from this root, the app-side contract tests still pass,
and `grep` finds no reference to a moved script under an app path.

## As built (2026-11-30)

Differences from the proposal, and why:
- **Platform facts are a Python adapter, not JSON**: `<app>/harness/platform_adapter.py`. Several
  checks are behavior, not data (JUnit vs `xcresult` parsing, the Compose vs XCUITest screen-frame
  capture rules, Gradle vs `xcodebuild` journey commands), so a data file could not hold them.
  `harness/scripts/lib/harness_platform.py` loads it and fails loudly if a required name is missing;
  `harness/scripts/lib/platform.sh` gives bash gates `--platform` parsing and `harness_platform get|call`.
- **`harness-common.sh` stays in each app**: app-side scripts (`check-reference-components.sh` and two
  app contract tests) still use it to find the common product docs.
- **Tests**: per-platform fixtures live in `harness/scripts/tests/platform/<android|ios>/` and run with
  `bash harness/scripts/tests/run-platform-gate-tests.sh`. Six tests that were identical across the apps
  are merged into `harness/scripts/tests/` and loop over both platforms themselves.
- **Fixed while porting**: iOS `check-declared-assets.sh` read retired `spec.md`/`sprint-contract.md`
  (now `implementation-plan.md`/`test-plan.md`); `compose-feature-spec.py` and the Python tests resolved
  the common root one directory too high; `gate-failure-stop` checked the testing skill under the wrong
  root (passed vacuously); quick-change test used bare `mktemp -d`.

Invocation: `bash harness/scripts/<gate> --platform <android|ios> …` from this root. Relative workspaces
resolve against this root; test sources against the app; `HARNESS_PROJECT_ROOT` points both at a fixture.
