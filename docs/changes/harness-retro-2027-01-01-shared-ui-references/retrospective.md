# Harness retrospective · Shared UI design references

The original Web bookmarks UX candidate mapped 26 UI contract rows to 26 artboards. User review identified duplicate Add and Edit references and separate cards for metadata combinations. Consolidation brought the design to 18 references. `UI_contract.md` still specifies the Add and Edit journeys, all four saved-card metadata fixtures, and `INV-1` through `INV-3` where those invariants affect visible behavior.

**Classification** `WORKFLOW_GAP`. The `ux-design` skill already recommends grouping scenarios with the same visual outcome. Its inventory also calls for enumerating every state, and its variant guidance starts after an individual row is already assumed. The template does not show how several behavior states and fixtures can live under one visual row. Both the larger and the consolidated designs could pass the UX gate. The checker compares visual rows with a legacy screen inventory when one exists. It does not equate acceptance criteria or invariants with artboards.

**Invariant** Every user flow, acceptance criterion, and invariant retains its verification coverage. Scenarios governed by one visible layout and control model share a representative design reference, with their observable differences and fixture checks recorded in State Details.

## Approved change

For Web bookmarks, the designer authored the contract under UX Design Stage 2, ran the inventory gates, and then drew the frames. The implementation-plan skill was not invoked. Its current workflow starts after UX Design and consumes the design-approved contract.

The user approved the original two-file proposal on 2027-01-01. UX Design applies the grouping rule before the inventory gate, then draws the references. Implementation Plan & Analyze follows UX Design.

- `harness-core/.agents/skills/ux-design/SKILL.md` requires a consolidation pass across flows, acceptance scenarios and invariants. It defines when to share a reference and when to draw a separate one, and retains each scenario's checks.
- `harness-core/harness/templates/UI_contract-template.md` defines Screen States as the visual reference inventory and illustrates how several behavior fixtures map through State Details to one saved-card reference.

The isolated review branch `fix/shared-ui-references` contains commit `bef7949`. At the user's request, the same patch was applied to the active `harness-core` branch `fix/journey-gate-preflight` as `fa6bcb1`. The project reads those files through its `.agents/` and `harness/` links. The PR awaits publication because the harness reserves branch pushes for the user.

## Verification

- The Web bookmarks Android and iOS full UX gate logs under `.scratch/2027-01-01-web-bookmarks/evidence/ux/` each report `PASS: 18 complete UI state(s)`; `retained-render-check.log` confirms that all 18 retained PNGs match the prior reviewed bytes and that all scenario references remain in the contract. The saved-card reference is `UI-09`.
- `bash harness/scripts/check-feature-lifecycle.sh` exited 0 with 25 tracked features and zero in progress.
- On the branch, `python3 harness/scripts/tests/ui-cross-platform-contract-test.py` passed all four tests. `bash harness/scripts/tests/instruction-budget-contract-test.sh`, including its routing contract test, and `git diff --check` exited 0.
- Using the branch's `check-ui-contract.py` with the consumer app adapters and Component Registry, the Web bookmarks inventory and full reference checks exited 0 on Android and iOS. Each reported 18 references. Design equivalence remains a review judgment. App build and runtime gates were outside this documentation patch's scope.
- After applying the patch in the project checkout, the instruction budget and routing tests, four cross-platform UI contract tests, lifecycle validator, and `git diff --check` all passed.
