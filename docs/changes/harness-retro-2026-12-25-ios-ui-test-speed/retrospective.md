# Harness retrospective — faster, steadier iOS UI tests

- **Incident**: the iOS UI suite took about 20 minutes and had failing and flaky tests. The work of 2026-12-25 cut a full
  run to 13 min 34 s with no failures, but the iOS instructions still asked for the slow wait, and three checks did not fit
  the new tests.
- **Classification**: `WORKFLOW_GAP`.
- **Invariants**:
  - A journey may prove its result with `appears(within:)`, as with `waitForExistence`.
  - A keyboard or journey test may launch the app through a helper in its base class, only if the test reaches that helper and it does
    not select an isolated screen host or skip.
  - A quick change, other than `config`, may edit `project.pbxproj` only to register or remove files of the test targets.
- **Instructions** (approved by the user, 2026-12-25), in `harness-core`:
  - `platforms/ios/.agents/rules/testing-runtime-evidence.md`: which wait to use.
  - `platforms/ios/.agents/skills/ios-ui-test/SKILL.md`: layer choice, launches, keyboard, replacing a test.
  - `platforms/ios/.agents/skills/ios-testing/SKILL.md`: which tests to run for which change.
  - `platforms/ios/.agents/skills/ui-verification/SKILL.md`: what in-process tests cannot show.
  - `.agents/skills/android-to-ios-ui-migration/SKILL.md`: points to the iOS rule.
- **Checks**, in `harness-core`: `swift_contract_checker.py`, `platform_adapter.py` (iOS) and `check-quick-change.sh`.
- **Regression tests**: added to `journey-test-contract-test.sh`, `ime-state-boundary-contract-test.py` and
  `quick-change-contract-test.sh`; each failed before the fix and passes after it.
- **Pitfall**: `docs/knowledge/pitfalls/ios-simulator-keyboard.md`, a long press or paste straight after a tap.

## Verification

- 90 contract tests, before and after: 79 pass and the same 11 fail. Two of the 11 are the instruction budget (iOS L1
  25471 bytes, limit 25000) and the length of the `design-to-ui` description. The causes of the other nine were not
  investigated.
- Keyboard check on the 17 tagged test and transition pairs: 15 passed before, 17 pass now.
- Journey check on all 318 UI test methods: 69 met it before, 107 after following base classes. None that met it before is
  rejected now. Most of the others are not journeys.
- The project-file rule on the last 25 commits that edited `project.pbxproj`: 4 accepted, whose edits only registered test
  files. One of them, `248da21`, also changed app code, which the gate rejects separately.
- No app source changed, so no app build or test was run for the harness change.

## Not made a rule

- **Temporary**: three Reduce Motion tests skip when the simulator has the setting off (iOS commit `560c76c`), at the user's
  request. This departs from the rule that missing settings fail loudly, so it is to be undone. Until then, run them with
  the setting on before a release or after a change to the loading screens.

## Remaining risk

- Nothing blocks a new slow wait; review has to catch it.
- The choice of tests for an everyday run is a judgement; no gate checks it.
- The checker trusts the name `appears(within:)`; it does not check what the helper does.
