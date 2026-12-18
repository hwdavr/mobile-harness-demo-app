# Harness Retrospective — Sliced-lane exit gates instead of fixed build stages

## Incident

- **Trigger**: user question (2026-12-18) whether `sliced-lane-generator` should work like standard
  mode: a completion checklist instead of fixed stages, with the agent choosing implementation-first or
  test-first.
- **Observed evidence**: the lane forced `Implement → Test → Code Quality Fix` as separate stages, each
  in a fresh subagent (`implementer`, `tester`, `implementer`), and forbade test-first work
  (`Implementation comes first: no feature-level RED/TDD stage`). Standard mode requires new-behavior
  tests to fail first. The fixed order was the only thing ensuring the gates saw the final code:
  `check-slice-passing.py` checked freshness of the `Test` receipt only.
- **Affected stage**: sliced-lane-generator Stages 4–6.

## Classification

`WORKFLOW_GAP`. The invariant "every gate passed on the code that ships" was enforced by stage order
plus a Test-only freshness check, not at the exit gate. The order also cost one cold subagent per
stage and a separate test-fix loop between roles.

## Invariant

A slice passes only when its Implement, Test and Code Quality Fix receipts are all complete on the
app's current `source_sha256`, whatever order the slice was built in.

## Harness change

| Area | Change |
|---|---|
| Workflow | `.agents/workflows/sliced-lane-generator.md`: Stage 4 is **Build the slice** (any order; outcome list carries every former Implement/Test requirement); Stage 5 is **Exit gates** (Implement → Test → hook Code Quality Fix; a code change reruns from the first stale gate). Orient, Setup, Verify Baseline, one slice per session, the Strict Verification Gate, Update State and Clean Exit are unchanged. |
| Delegation | `.agents/agents/delegation.md`: the Test-fix loop applies in the sliced lane only when the orchestrator delegates part of the build; the fix is followed by the exit gates. |
| Profile | `harness/templates/summary-profiles/sliced-lane-generator.md`: Implement, Test, Code Quality Fix are orchestrator-run exit gates. Stage names and receipts unchanged, so existing workspaces need no migration. |
| Validator | `harness/scripts/check-slice-passing.py`: freshness check covers all three exit gates. |
| Regression | `harness/scripts/tests/slice-passing-contract-test.py`: stale Code Quality Fix, missing Implement, and test-first-then-gates cases. `agent-delegation-contract-test.sh`: orchestrator roles, no RED/TDD ban, Build stage and Strict Verification Gate present; role-mismatch fixtures moved to the designer's UX Design stage. `agent-routing-contract-test.sh`: the sliced lane links delegation without the per-stage sentence. `gate-failure-stop-contract-test.sh`: new stage and gate order. |
| Docs | `harness/scripts/lib/stage_gates.py` docstring only. |

## Verification

All exited 0 on 2026-12-18:

- `python3 harness/scripts/tests/slice-passing-contract-test.py` (10 tests, 3 new)
- `bash harness/scripts/tests/agent-delegation-contract-test.sh`
- `bash harness/scripts/tests/agent-routing-contract-test.sh` (run outside the sandbox: its `mktemp`
  writes under `/var/folders`)
- `bash harness/scripts/tests/gate-failure-stop-contract-test.sh` (order assertions moved to Build the
  slice → Exit gates, and Implement → Test → Code Quality Fix inside the exit gates)
- `sliced-lane-generator-artifacts`, `stage-progress`, `role-profile`, `description-routing`,
  `rule-applicability`, `instruction-budget`, `instruction-change-approval` contract tests;
  `stage-gate-hook` and `optional-tools` (Python); android and ios `stage-artifacts-lanes` and
  `review-lifecycle`
- `git diff --check`

No app source changed; app build, unit, lint and device gates are not affected.

## Routed items (outside this change)

- `.agents/gates/ci-checks.md` still says `check-slice-passing.py` "needs a Test receipt on the current
  `source_sha256`" — still true, now incomplete. Not edited: outside the approved file list.
- `note-editor` lifecycle failure (US-2 passing with unchecked tasks) belongs to its `harness-fix` pass.

## Remaining risk

- Code and tests are now usually written by one agent. Test quality relies on the independent
  evaluator in `harness-evaluation`, which stays required.
- An in-flight slice whose Implement receipt predates later code changes must rerun the Implement gate
  before `check-slice-passing.py` passes; the error names the stale gate.
