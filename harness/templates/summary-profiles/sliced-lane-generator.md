# Stage Profile — Sliced-Lane Generator

`record-stage.py` lists these rows once per slice in the `implementation-plan.md` `## Slices` table
(Scope = slice id), after the `harness-planning` rows. A slice passes when its Update State row is
complete on every platform.

| Stage | Status | Timestamp | Notes | Role |
|---|---|---|---|---|
| Orient | Pending | — | | orchestrator |
| Setup | Pending / N/A | — | Runtime readiness when required. | orchestrator |
| Verify Baseline | Pending | — | | orchestrator |
| Implement | Pending | — | Runs before Test. | implementer |
| Test | Pending | — | Writes the slice's `### Tests` in `summary.md`; post-implementation GREEN verification. | tester |
| Code Quality Fix | Pending | — | | implementer |
| Update State | Pending | — | | orchestrator |
| Clean Exit | Pending | — | | orchestrator |
| Install App To Device | Pending / N/A | — | Required for UI/instrumented/platform scope or explicit request. | orchestrator |

`Role` names who runs the stage ([delegation](../../../.agents/agents/delegation.md)): a role is a fresh
subagent for that stage; `orchestrator` is the main session, with no subagent.
