# Plan: Claude Design As A Supported Design Tool

**Status**: Proposed — awaiting user approval; nothing here is built
**Date**: 2026-12-24
**Kind**: Harness change (no app source, no product requirement)
**Requested by**: user, for a new product that will be designed in Claude Design

## Goal

`UX/design-tool.json` can select `claude-design`, and a screen designed there passes the same gates as an
OpenPencil screen: approved frame → layout JSON → Android and iOS code → conformance review.

**Out of scope**: moving the notes app's existing screens; removing OpenPencil or pen.dev; changing how
approval, conformance review or the layout JSON format works; automating style exploration.

## Do we still need the layout JSON?

Yes. Implementation skills and structure tests on both apps read sizes, gaps, text and colors from it, and
`check-ui-contract.py` uses it to reject stale designs. Only the way it is produced changes.

## What we know

| Finding | Source | Effect on the plan |
|---|---|---|
| Three screens extracted well: text, font sizes and colors matched, and nearly all boxes were within 1px on two screens (up to about 8px of vertical text difference on Folders tree) | Pilot, 2026-12 | The approach is sound; build it properly |
| A screen is one `.dc.html` file with its own SHA-256 in the canvas file list | Canvas file list | Freeze and check each screen separately |
| The canvas version changed while all 10 screen files stayed byte-identical | Checked 2026-12-24 | Compare file hashes, never the canvas version |
| Screens can import other screens as components, load an installed design system, loop, branch and run scripts | Claude Design format guide | The pilot ignored all of these; the extractor must render them or refuse them |
| The pilot numbered elements by position, so adding one element renumbers the rest | Pilot code | Stable IDs are needed |
| The pilot rendered with a cached headless Chromium, which cannot start in the agent sandbox | Pilot | The browser becomes a declared tool, with a clear failure when it is missing |

## How it will work

1. **The canvas is the draft.** You and the agent edit freely in Claude Design.
2. **Freeze first, approve second.** The agent downloads the finished screens to
   `UX/claude-design/<Screen>.dc.html`, checks each hash against the canvas file list, and exports the PNG and
   layout from that copy. You approve that copy, so a later canvas edit cannot change what you approved.
3. **The repo copy is the source.** `UI_contract.md` points at it. Code, tests and gates never read the canvas,
   so Codex and offline runs work too.
4. **Changing an approved screen** means editing the canvas and repeating step 2. Only that screen's layout
   becomes stale. With one `.fig` file, any edit makes every layout stale.

```json
{ "version": 1, "tool": "claude-design", "source": "UX/claude-design", "canvas": "<canvas URL>" }
```

`UX/claude-design/manifest.json` records each frozen file's SHA-256, its canvas path and when it was frozen.
Approval stays in `UI_contract.md`.

## Phases

### Phase 0 — Answer the open questions (scratch only, no repo change)

| Question | How to test | If the answer is no |
|---|---|---|
| Does a `data-node` attribute survive edits made on the canvas? | You edit a test screen by hand; compare the file before and after | Assign IDs when freezing and match them to the previous copy by structure |
| Can imported components and an installed design system be rendered offline? | Freeze one screen that uses both | Allow only plain markup in approved screens, and refuse the rest |
| Are downloaded files byte-identical to the canvas hashes? | Hash one downloaded screen | Stop: without this there is no trustworthy copy |
| Do two extractions give the same JSON, with fonts loaded from the repo? | Extract twice with the network off | Fix the font set and rounding before continuing |

⛔ **Stop**: report the answers. A "no" may change the phases below.

### Phase 1 — Extractor

- New `harness/scripts/design_adapters/claude_design_layout.py`: takes a frozen screen and node, writes the
  version 1 layout JSON and a scale-1 PNG.
- Handles gradients with direction, separate corner radii and borders, shadows, letter spacing, italic,
  underline, strikethrough and mixed text styles without duplicating text.
- Lists every file the screen depends on with its hash, so changing a shared component makes the screens that use
  it stale.
- Treats the file as untrusted: network off, reads only inside `UX/claude-design/`, and keeps Chromium's own sandbox
  on (the pilot had turned it off).
- Fails clearly for a missing browser, a missing font, an unsupported feature or a frame size that differs from the
  viewport. It never writes a partial file.
- New `claude_design_freeze.py`: verifies downloaded files against the canvas hashes and updates the manifest. The
  agent does the download itself, because scripts have no canvas access.

**Done when** the pilot's three screens still match OpenPencil within the contract tolerance, and tests cover each
failure above.

### Phase 2 — Gates

- `check-ui-contract.py`: accept `.dc.html` sources as `claude-design`; check dependency hashes when present.
- Update `design-tool-config-template.json`, `design-layout-template.json`, `UI_contract-template.md`,
  `visual-target-template.json`.
- Extend the `design-layout-adapter` and `ui-contract` contract tests (both platforms): a valid screen passes; a
  changed screen, changed dependency, wrong tool and wrong size each fail.
- Add the new tests to `.agents/gates/ci-checks.md` and the browser to `harness/tools/registry.yaml`.

**Done when** the new and existing OpenPencil and pen.dev contract tests pass.

### Phase 3 — Instructions ⛔ needs approval of this list

| File | Change |
|---|---|
| `.agents/skills/ui-design-tool/references/claude-design.md` (new) | Canvas setup, installing the design system, freeze, extract, verify, promote |
| `.agents/skills/ui-design-tool/SKILL.md` | Third row in the tool table; a folder of `.dc.html` files as a source; freeze before approval |
| `.agents/skills/design-to-ui/SKILL.md` | Extraction command for Claude Design |
| `.agents/skills/ux-design/SKILL.md` | Name the third tool in the load, variant and source lines |
| `.agents/workflows/harness-planning.md` | Name the third tool in Stage 2 |

Afterwards, update the README's design tool sections. The remaining skills are already tool-neutral.

### Phase 4 — Trial, then default

1. Build one small screen with several states, including an open keyboard, in Claude Design and take it through every
   gate on both apps.
2. Set `claude-design` in the **new product's** `UX/design-tool.json` only if the trial passes. This repo keeps
   OpenPencil for the notes app.
3. Write the retrospective in `docs/changes/`.

**Done when** both apps pass the conformance review for that screen and you approve it.

## Risks

| Risk | Handling |
|---|---|
| Claude Design's file format or runtime changes | Frozen copies keep working; the extractor refuses what it does not know |
| Canvas and repo copies drift apart | The agent compares hashes before editing an approved screen and reports differences |
| Browser and native text metrics differ | Same tolerance and side-by-side review as today; never compare pixels |
| Canvas tools are missing (Codex, offline) | Build and review from the frozen copy; report design editing as unavailable |
| Variants: `make_variants.py` supports OpenPencil only | Design each state in full at first; add variants only if that proves slow |

## Decisions For You

| # | Decision | Recommendation |
|---|---|---|
| 1 | Where the new product lives | A new repository made from this harness, so its product docs, design system and apps start clean |
| 2 | Where Claude Design support is built | Here, before creating the new repository, so it inherits the support |
| 3 | What approved screens may contain | Plain markup plus shared components; no scripts or live data |
| 4 | Whether to wait for this support | No: steps 1–4 of the new-product flow do not need it, so product and style work can start in parallel |
