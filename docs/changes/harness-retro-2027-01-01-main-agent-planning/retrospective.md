# Harness retrospective: the main session plans; one designer finishes UX Design

Date: 2027-01-01

## Incident

- **Trigger:** the user asked for a retro of the mermaid-diagrams planning session (Codex) and whether the planner and designer subagents should be removed.
- **Evidence** (`session-report.py --agent codex` on that session): about 29M tokens in 43 minutes, from request to 19 screens ready for review.

| Agent | Tokens | Model calls | Result |
|---|---|---|---|
| Main session | 5.3M | 87 | Relayed questions and waited; 36 identical one-minute waits |
| Planner | 1.9M | 29 | Specify gates passed; re-read files the main session had read; three answer rounds relayed |
| Designer 1 | 2.1M | 39 | Reported `Blocked` at a 64k peak context with work unfinished |
| Designer 2 | 1.5M | 28 | Reported `Blocked` at a 68k peak context with work unfinished |
| Designer 3 | 18.0M | 172 | Finished 19 screens at a 150k peak; about a quarter of its tokens were spent on one-second polls |

- **Status bug:** UX Design stayed `Blocked` after both platform gates passed.
- **Affected stages:** `harness-planning` Stages 1–3.

## Classification and root cause

`WORKFLOW_GAP`. Specify is a conversation with the user, but ran in a subagent. The delegation contract let a subagent report unfinished work as `Blocked`. Also, `stage_progress.py` never ended an all-platform block when each platform was recorded after it.

## Invariant

Specify and Implementation Plan run in the main session. A designer works until its gates pass. An all-platform block ends once every platform in the workspace has a newer receipt, and not before.

## Harness change

Approved by the user on 2027-01-01, with the Codex designer's model added to the proposal.

| File (`harness-core`) | Change |
|---|---|
| `.agents/workflows/harness-planning.md` | Main session runs Specify and Implementation Plan; one designer; implementation starts in a fresh session. |
| `.agents/agents/delegation.md` | Finish the stage; `Unfinished` is separate from `Blocked`; early handoff only past about 150k tokens (aim for 100k); one long wait, not short polls. |
| `.agents/agents/designer.md` | Questions go to the main agent; batch frame and export work. |
| `.codex/agents/designer.toml` | `gpt-6.1-terra` → `gpt-6.2-sol`, still medium effort. |
| `harness/templates/summary-profiles/harness-planning.md` | Both planner stages are `orchestrator`. |
| `harness/scripts/lib/stage_progress.py` | `latest_receipts()` ends a superseded all-platform block. |
| `harness/scripts/lib/slice_plan.py` | Slice status uses `latest_receipts()`, so it follows the same rule as the table. |
| `.agents/agents/generator.md`, `harness/scripts/claude_hooks.py` | Scope, spec and plan changes go to the main agent, not the planner. |

## Regression fixtures

- `stage-progress-contract-test.sh`: all-platform block, then one platform (still Blocked), then both (Complete). Fails on the old code with `expected row: UX Design [—] Complete`.
- `update-slice-state-contract-test.py`: the same sequence for a slice, and a newer block still holds. Fails on the old code with `'blocked' != 'passing'`.
- `agent-delegation-contract-test.sh`: workflow sentence, fresh-session handoff, `Unfinished` rule, profile roles, Codex designer model.
- `agent-routing-contract-test.sh`: harness-planning names `designer` only.

## Verification

- All 65 contract tests in `harness/scripts/tests/` were run. Two cannot work in the command sandbox and were rerun outside it: `run-evals` (creates a git worktree) and `claude-design-adapter` (starts Chromium).
- Stage and slice status of every existing workspace is the same before and after the slice-status change.
- `check-feature-lifecycle.sh`, `check-product-docs.py` and `git diff --check`: pass.

No app source changed, so app build, test and lint gates were not run.

## Routed items

- The `planner` role stays for `feature-acceptance`.

## Remaining risk

- Evidence is one session that stopped before Implementation Plan. Compare the next rigorous feature's `session-report.py` output.
- One `gpt-6.2-sol` medium redesign of the same screens used 8.5M tokens in 74 calls, against 21.7M for the three earlier designers. It started from an existing contract, so this is not a like-for-like comparison.
- A design-approval hold recorded with `--blocked` now ends when both platform gates are rerun. The gates do not check that approval, so the main session must record the hold again or keep waiting for the user.
- Finishing the stage and waiting once are instructions; no hook enforces them.

## Second change: plans stop repeating approved artifacts (approved by the user, 2027-01-01)

- **Incident**: the generated Mermaid plan (4,990 words) copied 62 requirement summaries from `specs/`,
  19 UI states from `UI_contract.md` and the rule table a second time, and listed every file to change.
- **Classification**: `WORKFLOW_GAP`. The template and the gates required the copies.
- **Invariant**: each fact has one owning file, and no gate requires a second copy of it.
- **Change**: Acceptance Coverage groups requirement IDs by story and test layer; the Rule Applicability row
  holds the planned verification; `UI_contract.md` alone owns UI states; feature plans have Design Decisions
  instead of a file list. Bug-fix plans keep the file list. Reused components are checked in the app source
  files changed since the workspace's first receipt, now also in `check-visual-evidence-contract.sh --evaluate`.
- **Compatibility**: plans in the earlier format are still read. The plan checks and the generated test-plan
  view gave identical output before and after for every workspace in `.scratch/` that has a plan.
- **Result**: the Mermaid plan has the same 62 requirements with the same stories.
- **Verification**: 97 of 99 contract tests pass in the sandbox; `run-evals` and `claude-design-adapter`
  pass outside it. New cases cover grouped, missing, duplicate, unreadable and out-of-scope requirements, and
  a changed or unchanged file calling a component, on both platforms. App builds were not run: no app source changed.
- **Follow-up** (approved by the user, 2027-01-01): `platforms/android` and `platforms/ios`
  `ui-verification/SKILL.md` and the Android `ci-checks.md` no longer mention the removed sections.
