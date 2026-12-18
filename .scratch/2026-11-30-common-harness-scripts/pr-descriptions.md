# PR descriptions — move workflow gates to the common harness

Branch in all three repos: `harness/common-workflow-gates` → `main`.
Merge order: **android** and **ios** first, then **mobile-harness-engineering** (it bumps both
submodules to those branch commits). An app PR merged alone leaves that app without workflow gates.

---

## hwdavr/NoteEditorAndroid

**Title:** Move workflow gates to the common harness; add platform adapter

The workflow and evidence gates now live once in `mobile-harness-engineering/harness/scripts/`
and run from that root with `--platform android`. This PR removes the Android copies and their
contract tests, and adds the facts the common gates need.

- **New `harness/platform_adapter.py`**: source sets, Gradle / AndroidJUnitRunner commands, JUnit
  parsing, the Kotlin AST checker, quick-change scope, and Compose screen-frame capture rules.
- **Removed**: 16 gate scripts (stage artifacts, quick change, traceability, journeys, UI contract,
  platform/visual evidence, declared assets, …) and 26 contract tests; they are now common.
- **Kept here**: source-rule checks (architecture, Compose, localization, navigation, coverage,
  AI security, test assertions), runners, and their tests.
- `compose-ui-comparison.py` loads the UI-contract parser from the common harness.
- CI checks, review checklist, testing rule, and skills run the common gates from the parent root.

**Testing**: the remaining app contract tests pass as before (pre-existing failures: Pillow missing
for `reference-components` and `ui-comparison`). The moved tests run in the common PR.

Depends on: the mobile-harness-engineering PR (merge together).

🤖 Generated with [Claude Code](https://claude.com/claude-code)

---

## hwdavr/NoteEditorIOS

**Title:** Move workflow gates to the common harness; read Xcode names from one place

The workflow and evidence gates now live once in `mobile-harness-engineering/harness/scripts/`
and run from that root with `--platform ios`. This PR removes the iOS copies and their contract
tests, and makes the app's Xcode names a single definition.

- **New `harness/platform_adapter.py`**: test targets, `xcodebuild -only-testing` selectors,
  xcresult / JUnit parsing, the Swift source checker, quick-change scope, and XCUITest screen-frame
  capture rules. It is the only place `NotesTakingAppiOS` (and its test targets, project, scheme)
  is written.
- **New `harness/scripts/ios-targets.sh`**: the source-rule scripts, their tests, and
  `swift_contract_checker.py` read the names from the adapter instead of hardcoding them.
- **Swift AST checker** requires `--source-root` instead of guessing the target directory (the
  wrappers already pass it); its parser test is updated.
- `ui-comparison.py` loads the UI-contract parser from the common harness.
- CI checks, testing rule, skills, and `AGENTS.md` run the common gates from the parent root.

**Testing**: AST checker `swift test` 9/9 pass. App contract tests pass except pre-existing failures
(stale localization/navigation fixtures; Pillow missing for `ui-comparison`). `ast-rule-checker`
passes with a fresh build directory; the local `harness/ast-checker/.build` cache was compiled at an
old path and needs deleting.

Depends on: the mobile-harness-engineering PR (merge together).

🤖 Generated with [Claude Code](https://claude.com/claude-code)

---

## hwdavr/mobile-harness-engineering

**Title:** Move the workflow gates into the common harness with --platform

The workflow and evidence gates were copied into `android/` and `ios/` and had drifted. They now
live once in `harness/scripts/` and take `--platform <android|ios>`; each app's facts come from its
`<app>/harness/platform_adapter.py`.

- **Moved gates**: `check-stage-artifacts`, `check-quick-change`,
  `check-acceptance-test-traceability` (+ `check-single-lane-traceability.py`),
  `check-platform-evidence`, `check-journey-planning-contract`, `check-journey-registry`,
  `check-journey-test-contract`, `check-rendered-output-contract`, `check-evaluation-fix-contract`,
  `check-visual-evidence-contract`, `check-keyboard-mockup-contract`,
  `check-ui-verification-artifact`, `check-ui-contract.py`, `check-declared-assets`,
  `compose-feature-spec.py`.
- **Loader**: `harness/scripts/lib/harness_platform.py` loads and validates an adapter;
  `lib/platform.sh` gives bash gates `--platform` parsing. Missing or unknown platforms fail loudly.
- **Paths**: relative `.scratch/` workspaces resolve against this root, test sources against the
  app; `HARNESS_PROJECT_ROOT` still points both at a fixture.
- **Tests**: per-platform contract tests in `harness/scripts/tests/platform/<p>/`, run with
  `bash harness/scripts/tests/run-platform-gate-tests.sh`; six identical tests merged and run once
  per platform. Fixtures read app names from the adapters.
- **Fixed while porting**: iOS declared-assets read retired `spec.md`; `compose-feature-spec` and
  several tests resolved the common root one level too high; `gate-failure-stop` checked the testing
  skill at a wrong path (passed vacuously); quick-change test used bare `mktemp -d`.
- **Docs**: workflows, skills, gates, templates, and `AGENTS.md` invoke the gates from this root
  with `--platform` (instruction-file changes approved 2026-11-30).
- Bumps `android` and `ios` to their `harness/common-workflow-gates` commits.

**Testing**: `run-platform-gate-tests.sh` 37/38 pass (Android `journey-registry` fails as before:
the fixture has no built APK metadata); the six merged tests pass for both platforms. Common suite
passes except `feature-lifecycle` (the tracker has no rows; unchanged here). Tests that call bare
`mktemp` need a writable default temp dir.

**Merge order**: merge the NoteEditorAndroid and NoteEditorIOS PRs, then this one.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
