# Harness retrospective — Claude Design trial

- **Trigger**: Phase 4 of `.scratch/2026-12-24-claude-design-support/plan.md`: take one small screen through every UI gate
  on both apps before a new product uses Claude Design by default.
- **Classification**: `WORKFLOW_GAP`. The harness accepted only pen.dev and OpenPencil designs.
- **Invariant**: a Claude Design screen passes the same design, layout, keyboard and approval checks as any other design.
- **Change**: Phases 1–3 added the layout extractor, gate support, the Claude Design reference and the workflow wording.
  The trial changed no gate and no app source.
- **Trial**: the delivered formula sheet, four states, two with the keyboard open. Workspace:
  `.scratch/2026-12-24-claude-design-trial/`; screens: `UX/claude-design/`.

## Result

The user approved the drawings and both apps' match on 2026-12-24.

| Check | Android | iOS |
|---|---|---|
| Design gate | PASS | PASS |
| Layout tests | 4 of 4 | 4 of 4 |
| Real keyboard open and close | PASS (emulator) | PASS (simulator) |
| Final gate with the approval recorded | PASS | PASS |

## What it showed

- **Sheet height**: the sheet top is 14–42 dp (Android) and 8.5–20 pt (iOS) from the drawing; the limit is 4. The
  approved OpenPencil frames have the same positions, so the difference is older than this trial. The user accepted it.
  The layout tests check that controls are present and visible, not their position, so they did not report it.
- **Unlisted colors**: the apps use `#C7CCD9` (grab handle) and `#E6E8F5` (Cancel button), which `visual-rules.md` does
  not list. The drawings use listed colors. The user added both the same day, as `sheetGrabber` and `sheetButton`; the
  approved drawings still use the earlier colors.
- **Workspace name**: the final gate finds tests by tag only in a workspace named `<YYYY-MM-DD>-<id>`. A nested `trial/`
  folder fell back to the older test-plan rules and failed with a misleading message.

## Remaining risk

- The screen already existed in both apps. Building a new screen from a Claude Design layout is untested; the new
  product's first screen is that test.
- No license was found for Claude Design's own code in `UX/claude-design/support.js`, which the saved screens need to
  open. The user was told and chose to commit it (2026-12-24). Confirm the terms before sharing the repo publicly.
- The Inter fonts were copied without their license file.
- A Claude design system installed on the canvas was not tried.

## Default tool

The user made Claude Design this repo's default on 2026-12-24, replacing the plan to stay on OpenPencil. Screens drawn
earlier stay in `UX/NotesApp.fig`. When the new product's repo exists, set these in its `UX/design-tool.json`:
`"tool": "claude-design"`, `"source": "UX/claude-design"` and `"canvas"`: the link to its canvas.
