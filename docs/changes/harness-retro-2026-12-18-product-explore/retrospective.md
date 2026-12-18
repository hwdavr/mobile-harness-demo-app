# Product Explore retrospective

## Incident and root cause

**Classification**: `WORKFLOW_GAP`

The harness had routes for delivery, capability documentation, and installed app QA. It lacked
an entry point for agreeing on product direction and carrying that context into feature planning.
The baseline validators required at least one capability file and one tracker row, preventing a
new product from validating before its first feature.

**Invariant**: An approved product specification and roadmap can exist before delivery begins.
An empty tracker still requires the standard marked table and a product with no delivered
capabilities. Feature approval and delivery evidence come from the owning workflow.

## Change

- `.agents/skills/product-explore/SKILL.md` defines repository-first discovery, approval and
  persistence, and a handoff once the user selects a roadmap item.
- `harness/templates/product-spec-template.md` adds a roadmap with `ID`, `Description`,
  `Priority`, `Platforms`, `Dependencies`, `Milestone`, and `Expected Outcome` alongside the
  existing six-column tracker.
- `AGENTS.md`, the router and the `PRODUCT-DOCS` rule establish discovery as pre-delivery.
  Feature specification and implementation planning use the approved product context and ADRs.
- `check-product-docs.py` verifies an approved specification and a populated roadmap when no
  capability exists. `check-feature-lifecycle.sh` invokes that validation for the empty tracker case.
  Existing lifecycle rows continue through the existing checks.

## Verification

| Command | Result |
|---|---|
| `python3 harness/scripts/tests/product-docs-contract-test.py` | 19 passed, including greenfield, first feature planning, and mature capability checks. |
| `bash harness/scripts/tests/feature-lifecycle-contract-test.sh` | Passed valid empty and populated trackers and rejected malformed, unapproved, and missing evidence cases. |
| `bash harness/scripts/check-feature-lifecycle.sh` and `python3 harness/scripts/check-product-docs.py` | Passed on the Notes App with 15 tracked features and 24 capability documents. |
| Contract tests for registration, rule registry, instruction budget, instruction approval, context index, archiving, and cross-platform sliced planning | Passed. |
| `python3 harness/scripts/run-evals.py --validate` | All six task definitions valid, including both Product Explore tasks. |
| `bash harness/scripts/tests/run-evals-contract-test.sh` | Passed in a temporary checkout with the existing tracker evidence copied into the snapshot. The primary checkout disallows writes to Git worktree metadata. |
| `bash -n harness/scripts/check-feature-lifecycle.sh harness/scripts/tests/feature-lifecycle-contract-test.sh` and `git diff --check` | Passed. |

The live model evaluations produced no usable session evidence. The reports at
`results/20261218-213251-codex-rerkpr7t/report.md` and
`results/20261218-213332-claude-wcr5wtn2/report.md` in the temporary verification directory
record both attempts. Codex failed to initialize its local state with `Operation not permitted`.
Claude reported `Not logged in`. The optional standalone skill creator validator could not import
`yaml`; the repository skill registration contract passed.

The initial completion hook reported existing stage drift for Home Folders Search, JSCPD Refactor,
and Note Editor. Repairing those feature records is outside this change. Product Explore changes
common harness instructions and validators, so app builds, coverage checks, and device gates were
outside the verification scope.
