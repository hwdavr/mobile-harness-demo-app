# Harness retrospective — standard-mode impact analysis and tasks (2026-12-06)

## Incident

In standard mode, missing pieces of a change (other screens using the same code, related requirements in
other capability files, contracts, existing tests) surfaced only mid-implementation. Large but low-risk
features could not be done step by step in standard mode, and the router sent work that "must ship as
ordered slices" to Rigorous even without a risk trigger.

## Classification and root cause

`WORKFLOW_GAP`.

- `standard-change.md` loaded only the capability files assumed to be affected. The 25 requirement files
  do not cross-reference each other, so related criteria were never opened.
- The router's Clarify "Facts first" step had no defined depth and no recorded output. The intent
  template had no current-state section, and the gate checked structure only.
- Standard mode had no resumable unit of progress below "the whole change", so size forced Rigorous.

## Invariants

1. A standard contract is approved only after a recorded impact sweep that cites code and requirements.
2. A large standard change records progress outside the approved contract, one green, committed task at
   a time, and cannot complete with an unfinished or uncommitted task.

## Harness change

| Layer | Change |
|---|---|
| New skill | `.agents/skills/impact-analysis/SKILL.md`: a read-only, mode-neutral sweep (anchors; all requirement files; code and its other users per app; contracts; existing tests; `docs/knowledge/`; sorting into Impact / Open Questions / mode re-check) that writes `## Impact`. Standalone, so `feature-specification` can be replaced later. Linked for Claude Code via `sync-agent-skills.py`. |
| Workflow | `standard-change.md`: run `impact-analysis` before the contract; show `## Impact` at approval; related `AC-###` covered under Verification; a new "Large changes" section (optional `tasks.md` delivered together, or a chain of standard changes with `**Depends on**`); `tasks.md` complete at close; a mid-way finding reruns the sweep for that area: within scope, continue; a behavior or scope change, ask. |
| Router | `harness-router/SKILL.md`: Clarify links the skill as the full sweep; "ordered slices" removed from Rigorous ("Size alone is never Rigorous"); Standard names large features (tasks or chain). |
| Index | `AGENTS.md`: `impact-analysis` in the Skills Index; the bug row shortened to stay within the L1 budget. |
| Templates | `standard-change-intent-template.md`: `## Impact`, `**Depends on**`, Chain, a related-AC Verification row. New `standard-tasks-template.md`: outcome-sized `T###` tasks mapped to `AC-###`, commit per checked task (deliberately not the rigorous `tasks-template.md`). |
| Gate | `check-quick-change.sh` (standard): `## Impact` required unless the record is already Archived; its Code line must cite a source path and its Related requirements line a `<capability>.md#AC-###`/`FR-###`, or `none — <reason>`. `--complete`: a present `tasks.md` needs at least one task, none unchecked, each checked task with a commit hash. |
| Tests | `standard-change-contract-test.sh` (missing, placeholder, `none —`, legacy-archived Impact; unchecked, hashless, empty, complete `tasks.md`); `description-routing-contract-test.sh` (skill, wiring, no size-based Rigorous); `claude-hooks-contract-test.sh` fixture gains `## Impact`. |

`tasks.md` in a standard workspace does not affect rigorous checks: the lifecycle and analyze gates key on
`feature_list.json`; the session hook only lists the file; `archive-change.py` already warns on unchecked
`T###` tasks.

## Verification

- `standard-change-contract-test.sh`, `description-routing-contract-test.sh`,
  `instruction-budget-contract-test.sh`, `claude-hooks-contract-test.sh`, `codex-hooks-contract-test.sh`,
  `agent-skills-registration-contract-test.sh` → PASS; every other harness contract test → PASS except
  the pre-existing `tests/platform/android/journey-registry-contract-test.sh` failure (fails identically
  without these changes).
- Existing standard records (`home-selected-folder-border-title`, `android-device-tests`,
  `lint-gates-green`) still pass `check-quick-change.sh --complete` on their platforms.
- `check-feature-lifecycle.sh` valid; `git diff --check` clean. No app source changed.

## Routed items / remaining risk

- `.agents/workflows/harness-planning.md` "When to use" listed "several user stories" and "root
  navigation" among Rigorous reasons; fixed afterwards (user-approved 2026-12-07) to match the router,
  and `description-routing-contract-test.sh` now rejects the old wording.
- The gate proves the Impact section cites sources, not that the sweep was thorough. Recording
  `Found during implementation` under `## Result` makes misses visible for a later retrospective.
- No representative agent run of the new flow was performed.
