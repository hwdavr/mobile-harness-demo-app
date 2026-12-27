# Harness retrospective — a dark theme was designed screen by screen (2026-12-26)

## Incident

In UX Design for `note-editor-code-blocks`, app-wide dark mode led to 53 dark frames, one per distinct
screen or surface. The user asked that dark mode follow the design system instead.

## Classification and root cause

`WORKFLOW_GAP`. `ux-design` asks for a review reference for each distinct visual outcome and said nothing
about themes, so the stage brief asked for a dark frame per distinct screen.

## Invariant

A theme that only changes token values is covered by the design system's values, not by new frames.

## Harness change

`.agents/skills/ux-design/SKILL.md` (`harness-core`), approved by the user 2026-12-26: states that such a
theme is not a distinct visual outcome, and when a dark frame is still drawn.

## Verification

Instruction text only; no gate or validator changed, and no app source. `check-ui-contract.py` does not
require theme frames. The skill is not counted by `instruction-budget-contract-test.sh`, whose iOS UI review
profile failed on the same day for another reason: the dark values added to
`UX/design-system/visual-rules.md` by `note-editor-code-blocks`.

## Remaining risk

- A theme's screens are first seen in the built app, at conformance review.
- The frames already drawn for `note-editor-code-blocks` are kept.
