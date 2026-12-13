# Harness Retrospective — sliced-lane generator token cost (2026-12-13)

## Incident

- **Trigger**: user request to reduce the tokens `sliced-lane-generator` uses.
- **Observed evidence** (agent session logs, all token kinds, mostly cached input):
  - `jscpd-refactor`: the generator used about 348M of 565M tokens. The main session used 243M of it:
    517 calls (90M) only waited on commands or subagents, typically every 30 s, and it carried about
    155k tokens per call because one session ran planning, both slices, evaluation, and fixes.
  - The same run recorded US-2 Test on Android three times. Four ktlint violations in test
    annotations and added clones were found only after device tests had passed.
  - `onboarding-authentication`: one subagent captured both platforms' screens, averaged 338k tokens
    per call, and used 47M.
- **Affected stages**: Implement, Test, Code Quality Fix, and delegation between stages.

## Classification

`WORKFLOW_GAP` — no rule covered waiting or context size, and lint, source rules, and the clone check
ran only after the device tests they could invalidate.

## Invariant

In the sliced lane, Implement stays complete only when the harness has run the build, lint, source
rules, and new-clone check on that source; without jscpd the receipt records the clone check as missing.

## Harness change

- Instructions (approved by the user, 2026-12-13): `AGENTS.md` ("Wait once, don't poll", with wording
  trims to stay within the L1 budget), `.agents/agents/delegation.md` (orchestrator hands failures over
  instead of diagnosing, one Test subagent per platform, context size, waiting),
  `.agents/workflows/sliced-lane-generator.md` (one slice per session, Implement gate, check of new test
  code before device runs).
- `harness/scripts/lib/stage_gates.py`: Implement is a harness-run gate. The hook runs it when the stage
  was recorded complete any other way; a failure records `blocked`, so a build-only receipt cannot stand.
- `harness/scripts/run-stage-gate.py`: `--stage Implement`, with `--jscpd-exceptions` and `--no-record`.
- Docs: the sliced-lane stage profile, `harness/tools/harness-tools.md#new-clone-gate`, `README.md`.
- Regression tests: `stage-gate-hook-contract-test.py` (seven Implement cases),
  `agent-delegation-contract-test.sh` (instruction anchors).
- Fixed in passing: `slice-passing-contract-test.py` did not copy `spec_change.py` into its fixture, so
  all seven cases failed since `3ee14ce`.

## Verification

- `python3 harness/scripts/tests/stage-gate-hook-contract-test.py`: 20 tests OK.
  `optional-tools`, `ios-quality-gate`, `slice-passing`, `agent-delegation`, and `instruction-budget`
  contract tests: PASS. `instruction-budget` failed before this change (24054 of 24000 bytes).
- The other `harness/scripts/tests/*contract-test.*` files pass; five need to run outside the sandbox
  (`mktemp`, worktrees, lock handling). `run-platform-gate-tests.sh` was not run.
- Real apps, `run-stage-gate.py .scratch/2026-12-12-jscpd-refactor --stage Implement --slice US-2
  --no-record`: Android exit 0 in 10 s. iOS exit 1 in 20 s on the four clones the user already approved;
  exit 0 with `--jscpd-exceptions evidence/jscpd-exceptions-ios.json`. Receipts unchanged. Builds were
  incremental, so a clean build takes longer.
- No app source changed, so app unit, coverage, and device tests were not relevant.

## Remaining risk

- Waiting, session, and context rules are instructions; no script enforces them. Compare polling and
  peak context in the next sliced feature with the figures above.
- The token savings (about 40% for a run like `jscpd-refactor`) are an estimate, not a measurement.
- `harness-fix` still runs its checks in its own order; it was not part of this change.
