# Rigorous refactor workflow proposal

- **Incident:** The workflow proposal in `.scratch/2026-12-12-rigorous-refactor-retro/workflow-proposal.patch` identifies gaps in routing, planning, and evaluation for behavior-preserving refactors.
- **Classification:** `WORKFLOW_GAP` — existing instructions do not describe the rigorous refactor path consistently.
- **Intended invariant:** A behavior-preserving refactor retains the verification and security gates appropriate to its risk without inventing a product behavior change.
- **Change:** The workflow and its gates accept an explicitly declared rigorous refactor with approved intent and plan, without a requirement delta or artifact hash. The spec and archive gates still require deltas where applicable. Tests may tag intent success criteria as `intent#SC-###`, and the sliced test gate checks that planned criteria have test rows.
- **Verification:** The lifecycle and diff checks passed, along with the plan consistency, archive, product documentation, test tag, sliced layout, and Android and iOS stage artifact contract tests. The fixtures cover approved refactors without deltas or hashes, missing approvals, missing criterion tests, and unknown existing requirement references.
- **Remaining risk:** With hash verification removed for rigorous refactors, approval status does not detect edits to intent. Scope changes still require re-approval under `PRODUCT-DOCS`.
- **Scope:** No app source or app build gates were changed; app compilation and device checks were not relevant to these instruction edits.
