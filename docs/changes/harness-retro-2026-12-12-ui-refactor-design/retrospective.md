# Reusing approved designs for UI refactors

The jscpd refactor initially declared `UI scope: No` and required `SUI`. It included rendered UI code and aimed to preserve appearance and states. Both UX Design gates stopped. The later inventory passed the inventory check, but the full gate reported `state loading has unresolved state inventory: Reused components`. The original command was `bash harness/scripts/check-stage-artifacts.sh --platform <android|ios> harness-planning ux-design .scratch/2026-12-12-jscpd-refactor`. See the workspace's `evidence/android-ux-design-inventory.log` and `evidence/ios-ux-design-inventory.log`.

Classification is `WORKFLOW_GAP`. The gate already checks the reference data and accepts an existing frame. The instructions gave mixed signals about whether a preservation refactor has UI scope and whether completing its contract requires generating a new design. The draft inventory maps 52 historical states and still needs reconciliation against the actual UI findings before use.

A refactor that can affect rendered UI declares UI scope and verifies every affected state against a complete approved design reference. For an existing frame, the source, node, layout, export, viewport and registered components must validate under the same UX gate. Later conformance review still requires a production capture and structural evidence. App screenshots can support manual comparison.

The approved instructions in `.agents/workflows/harness-planning.md` and `.agents/skills/ux-design/SKILL.md` now explain how to declare UI scope and complete the contract with approved references. States without approved coverage follow the existing design process.

The Android and iOS fixtures in `harness/scripts/tests/platform/<platform>/ux-design-stage-contract-test.py` now cover a rigorous refactor with no requirement delta. Both pass with an existing complete reference and reject a missing contract, pending components, or a layout extracted from an older design source.

Both fixture commands and the lifecycle check exited 0. The tests exercise the common artifact gate. App compilation and runtime tests do not apply to this harness change.

The affected-state inventory, existing frame mappings, and keyboard coverage still need verification when the UI follow-up is specified. A new or changed visual requirement returns to normal design review.
