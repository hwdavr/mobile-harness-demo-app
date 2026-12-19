# Retrospective — iOS simulator test runtime

## Incident

The original Note Editor and the Note Editor Formatting follow-up both spent substantial time in iOS simulator testing. They exposed different problems.

| Session | Observed result |
|---|---|
| Original Note Editor | The US-1 quality gate timed out at 1,500 seconds when it included UI tests. A retry completed in 2,211 seconds with 176 UI tests and 10 failures. Several failures came from fixture accounts reusing durable drafts. The US-2 review also reproduced a conflict arriving during typing and locking the editor body. The final focused rerun passed 49 tests in 955 seconds of test execution. |
| Note Editor Formatting | The US-2 iOS follow-up ran from 20:00:29 to 22:27:34 SGT on December 19. This 2h 27m log window includes fixes, test runs, waits and retries. The session contained repeated UI-run restarts and no successful iOS US-2 Implement or Test receipt. The logs do not establish one cause for the stalls. |

The formatting log came from Claude session `5bb0edbe-ab1d-472a-9878-ab343e41cb43`, subagent `a06c930cf48dd4cbe`. [Original Note Editor summary](../../../.scratch/2026-12-13-note-editor/summary.md) · [Review findings](../../../.scratch/2026-12-13-note-editor/review.md) · [49-test run](../../../.scratch/2026-12-13-note-editor/evidence/fix-reverify/ios-ui-10suite.log) · [Formatting stage receipts](../../../.scratch/2026-12-19-note-editor-formatting/evidence/stage-receipts.jsonl)

## Classification

**WORKFLOW_GAP.** For the formatting incident, the observed retry sequence did not consistently isolate the blocked test or bound the wait for each invocation. The original broad coverage-run cost already has a [unit-only coverage fix](../harness-retro-2026-12-17-ios-coverage-unit-only/retrospective.md). The editor conflict and remaining journey intermittents belong with the relevant app tests. Simulator-service access failed during this retrospective's sandboxed preflight, so live destination behavior and parallel capacity remain unmeasured.

## Proposed invariant

Every iOS UI test invocation used for stage evidence records its selected tests, build identity, simulator and relevant settings, elapsed time, exit status and result path. A timeout remains a failed run even if a partial result bundle is available.

## Experiment

1. **Reuse one build per revision.** Run `build-for-testing` once and use `test-without-building -only-testing` for focused reruns. Record build time separately. During iteration, run changed and directly affected cases. On the final revision, run the required US-2 tests and the recorded 102-test regression set.
2. **Isolate simulator boundaries.** Run Pinyin and copy/paste individually first. Capture the Pinyin accessibility tree once on the selected runtime and locale. Use the motion wrapper with explicit static or animated mode, pre-run readback and restoration on exit. Add a per-test limit and a suite-sized process deadline. Retain the log and any diagnostic result bundle on timeout.
3. **Measure concurrency with equal coverage.** Compare serial execution, two explicit destinations for viewport-independent classes, and three Xcode workers on an iPhone 16e destination. The adapter's `HARNESS_IOS_PARALLEL_WORKERS=3` configures three clone workers for journey commands. It applies neither a machine-wide cap nor a split across different device models. Keep 390 × 844 pt tests on the approved viewport and keyboard or motion tests on explicitly configured destinations. Use unique result paths and isolated fixture state. Compare identical test IDs, counts, failures, retries and elapsed time before choosing a default.
4. **Review classification coverage before trimming UI rows.** Check all 37 scenarios against the approved shared-scenario layer. Evaluate three UI representatives for editable plain text, editable formatted text and unsupported read-only content. Retain any separate runtime claim or traceability row that those cases do not prove.
5. **Scope host access to the test command.** Where persistent approval is available, use a narrowly scoped simulator or test-wrapper invocation. Record an unavailable simulator service or rejected permission as blocked evidence.

The first comparison should measure the build once, then time the same regression selectors with serial and parallel execution against that build. Compare build time, test wall time, timeout and retry counts, and the passing test IDs. Require matching test IDs and outcomes before adopting a faster configuration.

## Verification and handoff

- `bash harness/scripts/check-feature-lifecycle.sh` passed. No tracker transition was needed.
- `python3 harness/scripts/tests/ios-quality-gate-contract-test.py` passed, including serial and opt-in parallel journey command generation. The sandboxed viewport check failed to connect to CoreSimulator. The simulator benchmark remains pending.
- This retrospective records the evidence and experiment. Workflow, test and gate changes are deferred until after measurement. Instruction-file changes, if proposed, require the harness-retrospective skill's exact-file approval.
