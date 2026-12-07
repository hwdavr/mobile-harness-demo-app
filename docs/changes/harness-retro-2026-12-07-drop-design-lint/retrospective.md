# Harness retrospective — design lint removed from the design check

## Incident
User direction, 2026-12-07: the harness gate must not check the design tool's linter.
Affected stage: UX design verification (`harness/scripts/design_adapters/design_check.py`).
For pen.dev the `lint` step was always `UNAVAILABLE`, which failed the whole check.

## Classification
`WORKFLOW_GAP`: the gate enforced a check the project owner does not want. Not a false positive in lint itself.

## Invariant
The design check reports reopen, export, and diff only; a design lint finding never fails it.

## Harness change
- `design_check.py`: removed the `lint` step for both tools and the `--variant` option that only served it.
- `make_variants.py`: the printed next command no longer passes `--variant`.
- Contract tests: `design-check-contract-test.py`, `design-variants-contract-test.py`.
- Skill text, approved by user 2026-12-07: `ux-design/SKILL.md`, `ui-design-tool/references/openpencil.md`, `ui-design-tool/references/pen-dev.md`.

## Verification
- `python3 harness/scripts/tests/design-check-contract-test.py`
- `python3 harness/scripts/tests/design-variants-contract-test.py`
- `git diff --check`
No app source changed, so app build, unit, lint, and device gates are not relevant.

## Out of scope
ktlint, detekt, Android Lint, and SwiftLint gates are unchanged.

## Remaining risk
Defects lint used to report in new design frames (hardcoded colors, spacing scale, contrast, touch
targets, default layer names) are now caught only by visual inspection of the exports.
