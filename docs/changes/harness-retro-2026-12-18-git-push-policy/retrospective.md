# Harness Retrospective — Never pre-approve git push, instead of always denying it

## Incident

`claude-hooks-contract-test.sh` failed on `main` (2026-12-18). It asserted a `Bash(git push*)` deny
rule in `.claude/settings.json`, and the user removed that rule (commits `a8a6871`, `9275a57`) so
agents can push when the user asks. The user chose to keep that and update the test.

## Classification and invariant

`HARNESS_ENVIRONMENT`: the test pinned one configuration choice, not the safety property.

Invariant: `git push` is never pre-approved. No allow rule may match it (`Bash`, `Bash(*)`,
`Bash(git *)`, `Bash(git:*)`, `Bash(git push*)` and similar), so an interactive session asks the
user and the headless launcher (`--permission-prompts none`, `HARNESS_UNATTENDED=1`) refuses it.
A deny rule stays allowed.

## Change

`harness/scripts/tests/claude-hooks-contract-test.sh`: the deny-rule assertion becomes a check that
no allow rule pre-approves `git push`. The hook-wiring assertions are unchanged.

## Verification

- `bash harness/scripts/tests/claude-hooks-contract-test.sh`: PASS.
- The matcher flags `Bash(git push*)`, `Bash(git push:*)`, `Bash(git *)`, `Bash(git:*)`, `Bash`,
  `Bash(*)` and `Bash(git p*)`. It passes the current allow rules (`git status`, `diff`, `log`,
  `show`, `add`, `commit`).

## Remaining risk

The Antigravity launcher (`agy-harness-generator.sh`) runs with `--dangerously-skip-permissions`,
so no permission rule applies to it. It was outside this test before and is unchanged.
