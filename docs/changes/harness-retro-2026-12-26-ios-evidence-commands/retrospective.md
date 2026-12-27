# Harness retrospective — iOS evidence commands (2026-12-26)

## Incident

Affected stages: Testing and Evaluation evidence on iOS.

- `TEST_TAGS.command` rendered Swift Testing tests without `()`. `xcodebuild -only-testing` then runs
  nothing and exits 0: a false pass.
- Every `-only-testing` check took the suite from the file name. Methods in
  `ios/NotesTakingAppiOSUITests/EditorFormulaReviewStructureTests.swift`
  (`extension EditorReviewStructureTests`) could only pass with a suite that does not exist, and the
  correct command was rejected.

## Classification and root cause

`HARNESS_ENVIRONMENT`. `platforms/ios/harness/platform_adapter.py` guessed the test identifier from the
file path and method name instead of reading the declaration.

## Invariant

A command or result counts for a test only under the identifier xcodebuild gives its declaration: the
declaring type or extension, and `method()` / `method(_:label:)` for Swift Testing.

## Harness change (`harness-core`, uncommitted)

- `platforms/ios/harness/scripts/swift_test_source.py`: reads each method's suite and identifier from
  source with comments and strings blanked.
- `platforms/ios/harness/platform_adapter.py`: command checks, xcresult / JUnit result checks (acceptance,
  bug-fix, UI state, IME) and `TEST_TAGS.command` use it. Commands with parentheses are quoted.
- A method not written yet (planning) joins the file's type, or the types the file extends.
- The command checks now take the project root: `check-acceptance-test-traceability.sh`,
  `check-single-lane-traceability.py`, `check-ui-contract.py`, `lib/test_tags.py` and the Android adapter
  signatures changed with them. Android behaviour is unchanged.
- New `harness/scripts/tests/platform/ios/evidence-command-contract-test.py`.
- `acceptance-test-traceability-contract-test.sh`: its `@Test` fixture command now needs `()`.
- `ui-cross-platform-contract-test.py`: passes the new root argument.

## Verification

- `evidence-command-contract-test.py`: 4 tests pass. Against the old adapter, checker and tag scanner
  (old signatures wrapped to accept the root argument), all 4 fail.
- All iOS platform gate tests, plus the test-tags, cross-platform, standard-change, slice, stage and
  Claude / Codex hook contract tests: PASS.
- Real app sources (741 tests): every rendered command is accepted; for the extension file
  `EditorReviewStructureTests` is accepted and `EditorFormulaReviewStructureTests` is rejected.
- `claude_hooks.standard_record_failures()`: 0 failures. `check-feature-lifecycle.sh`: valid.
- `git -C harness-core diff --check`: clean.
- xcodebuild itself was not run, and no app source changed, so app build and lint gates were not relevant.

## Remaining risk

- Older plans or evidence that list a Swift Testing method without `()` are now rejected if their gate is
  run again. Such a command never ran the test.
- A free `@Test` function or a nested suite would still get a wrong rendered command from `TEST_TAGS`
  (file or innermost type as suite). The app has neither pattern at top level or in `*Tests` types today.
