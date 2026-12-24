# Harness Retrospective: set up a new project from this harness

## Incident

The user asked how others can reuse the harness. App names and routes were hardcoded in the common scripts
(`lib/journey_impact.py`, `lib/duplication.py`) and the app scripts (`kotlin_ast_checker.py`, `check-coverage.sh`,
`swift_api_client.py`, `check-android-test-http-boundary.sh`). Setup meant copying the platform harness by hand and
clearing the notes app's documents.

## Classification and root cause

`HARNESS_ENVIRONMENT`. The README said the common gates never hardcode app paths, but no check enforced it.

## Invariant

Harness code names the example app only in `<app>/harness/app.json`, and `init-project.py` creates a project that
contains none of its names.

## Harness change

- `android/harness/app.json`, `ios/harness/app.json`: app facts, read by each `platform_adapter.py`.
- `harness/scripts/init-project.py` and `harness/templates/project/`: a new project in a new folder.
- `harness/scripts/tests/project-setup-contract-test.py` and `.github/workflows/harness-setup.yml`: enforcement.
- Five tests used `mktemp -d` without `$TMPDIR` and failed in the agent sandbox; they now use it.

## Verification

- All contract tests, before and after: no new failure; four that failed in the sandbox now pass.
- Five tests that the sandbox blocks, and the iOS source-rule bundle, pass outside it. The Android bundle passes.
- `check-api-contract.py` passes for both apps with 0 mismatches.
- The full contract suite in a generated project: the workflow gate tests give the same results as here. Six other
  tests fail until the project has app code, submodules, a registered component, and an approved product.
- Both unit suites pass (Android 652, iOS 318), as do the tagged device tests of four features (35 and 44).

## Related incident: deleted evidence

A trial command cleaned a copy of this repository without stopping on errors. Creating the temporary folder failed, so
`rm -r .scratch docs/changes` ran here. Git restored the tracked files; about 6.9 GB of ignored output was lost.
Rebuilt since: test results of the four features whose completion checks failed, and the two baseline reports in
`.scratch/2026-12-12-jscpd-refactor/evidence/baseline-jscpd/`, which match all 71 recorded clone pairs. Other ignored
captures and logs are still missing. A cleanup script must use `set -eu` and check its folder before deleting.

## Outside this change

- The user asked to delete nothing and to keep the notes app here, so the repository was not split and the platform
  harness was not moved into it. A generated project is a copy and gets no later fixes.
- iOS instruction files under `ios/.agents/` still name `NotesTakingAppiOS`; the setup script renames them in the copy.

## Remaining risk

No real app has been built in a generated project, and the CI workflow has not run on GitHub.
