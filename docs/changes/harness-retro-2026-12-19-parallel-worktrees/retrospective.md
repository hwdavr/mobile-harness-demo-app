# Harness Retrospective — One feature per worktree

## Incident

- **Trigger**: user question (2026-12-19) on whether the workflows let several features run at
  once in different worktrees.
- **Observed evidence**:
  - Tracker lifecycle rules (`docs/product/product.md`) say: "Several features may be `In Progress`
    at once when their workspaces and files do not overlap". `check-feature-lifecycle.sh` and two
    contract tests enforce that.
  - `.agents/skills/feature-orient/SKILL.md` step 1 said the opposite: "never … start a second
    feature while one is `In Progress`". It was the only copy of that rule.
  - A fresh worktree has empty app submodules. `.claude/worktrees/strange-mclean-59196c` showed
    `-00677163… android` and `-f9bdcf54… ios` in `git submodule status`. Nothing reported it, and
    `resolve-rules.py`, builds and app gates cannot run there.
  - `harness-generator-common.sh` took the first `In Progress` sliced-lane row, so with two such
    rows a second session could pick up another session's feature.
  - No guidance existed on tracker merge conflicts, on untracked `.scratch/` evidence lost with a
    worktree, or on shared devices and WireMock servers.
- **Affected stage**: Orient (`feature-orient`) and unattended generator selection.

## Classification

`WORKFLOW_GAP`. The parallel-work rule existed in the tracker but was contradicted by a skill, and
no setup step or mechanical check was attached to starting work in a worktree.

## Invariant

A worktree whose app submodule is not checked out says so at session start, and
`setup-worktree.sh` either leaves each affected app on `feature/<id>` with resolvable rules or fails
loudly. An unattended generator never selects a row it was not pinned to when several sliced-lane
rows are `In Progress`.

## Harness change

| Area | Change |
|---|---|
| Skill `feature-orient` | Step 1: several rows may be `In Progress`; continue only the row this session was given (user or `HARNESS_FEATURE_ID`); one feature per worktree via `setup-worktree.sh`. Approved by the user 2026-12-19. |
| `AGENTS.md` | One Non-negotiable bullet: one feature per worktree, the setup command, and the pitfall link. Approved by the user 2026-12-19. |
| New `harness/scripts/setup-worktree.sh` | `--feature <id> --platform <android\|ios\|both>`: checks out each empty app submodule, checks out or creates `feature/<id>` in it, and proves `resolve-rules.py --platform <app> ARCH`. Refuses a dirty app; exit 1 on any failure, 64 on usage errors. Does not run `git submodule update` on an app already checked out, which would detach it from its branch (found by the regression test). |
| `harness/scripts/claude_hooks.py` | Session start adds `App checkouts: <app> ok \| NOT CHECKED OUT`, naming the setup command when one is missing. |
| `harness/scripts/harness-generator-common.sh` | `HARNESS_FEATURE_ID` pins the row; unpinned with more than one `In Progress` sliced-lane row fails (exit 1) and lists them. Usage noted in `auto-harness-generator.sh`. |
| New `docs/knowledge/pitfalls/parallel-worktrees.md` | Setup, row ownership, tracker and requirements merge conflicts, untracked evidence, shared devices and mock servers. |
| `.agents/gates/ci-checks.md` | Lists the new contract test. |
| Regression | New `harness/scripts/tests/worktree-setup-contract-test.sh` (fixture superproject with two app submodules and a linked worktree). New cases in `generator-lane-selection-contract-test.sh` and `claude-hooks-contract-test.sh`. |

## Verification

All exited 0 on 2026-12-19:

- `bash harness/scripts/tests/worktree-setup-contract-test.sh`. Its first run failed on "re-running
  must keep the current branch", which exposed the detach bug fixed above.
- `bash harness/scripts/tests/generator-lane-selection-contract-test.sh`. Against the old
  `harness-generator-common.sh` it fails with "the refusal must ask for HARNESS_FEATURE_ID".
- `claude-hooks`, `codex-hooks`, `feature-lifecycle`, `instruction-budget` and
  `instruction-change-approval` contract tests; `stage-gate-hook-contract-test.py`.
- `python3 harness/scripts/resolve-rules.py --check`; `bash harness/scripts/check-feature-lifecycle.sh`
  (tracker valid, 15 features); `git diff --check`; `bash -n` on every changed shell script.

The generator and hooks tests create temp directories with plain `mktemp`, which the local
sandbox refuses, so they were run outside it. No app source changed, so no app build, lint or
device gate applies.

## Routed items (outside this change)

- Whether to merge app `feature/<id>` branches and how superproject submodule pointers are bumped
  stays with each app repo's own review; this change only creates the branch.

## Remaining risk

- Row ownership for interactive sessions is by instruction, not mechanically checked; only the
  unattended generator is enforced.
- Device isolation (one emulator or simulator and one WireMock session per worktree) is guidance;
  no probe detects two worktrees driving the same device.
