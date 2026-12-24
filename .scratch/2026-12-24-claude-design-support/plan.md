# Plan: Claude Design As A Supported Design Tool

**Status**: Approved — user, 2026-12-24. Phase 0 answered; Phases 1–3 built. Phase 4 trial passed; Claude Design is this repo's default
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

Approval stays in `UI_contract.md`.

## How designs are stored

Each product keeps its own copies in its own repository:

```
UX/
├── design-system/              the four layers
├── design-tool.json            selected tool and canvas link
└── claude-design/
    ├── manifest.json           where each file came from
    ├── NotesList.dc.html       a screen
    ├── NotesList.png           a picture of it, for review
    ├── NoteCard.dc.html        a shared component
    ├── tokens.css              a shared stylesheet
    ├── support.js              Claude Design's display script
    ├── _blob/<id>              uploaded images
    └── fonts/                  font files and their licenses
```

- **Keep it flat.** Screens find components and stylesheets by relative path, so subfolders would mean editing the
  links, and a copy would no longer match its canvas hash.
- **Store finished screens only.** The canvas holds drafts. Copy a screen when it is ready for approval, with every
  component, stylesheet, image and font it uses.
- **Never edit a copy.** Change the canvas, copy the screen again, and approve it again.
- **Images** keep their canvas path (`/_blob/<id>`), which the extractor serves from `_blob/`.
- **Fonts:** screens link to Google Fonts, which is unreachable offline. The extractor supplies the same families
  from `fonts/` while rendering, without changing the screen file.
- **`support.js`** is needed to display a screen, so a copy keeps working if Claude Design changes. Update it on
  purpose, then extract every screen again. Check its license terms before committing it to a public repository.
- **`manifest.json`** records each file's canvas path, SHA-256 and freeze time, and which files each screen uses.
- **A canvas link is not a copy.** The canvas can change or be deleted.

Until Phase 1 exists, the agent can copy the files and compare hashes by hand, but no gate checks the copies.

## Phases

### Phase 0 — Open questions, answered 2026-12-24 (scratch only, no repo change)

| Question | Answer | Tested with |
|---|---|---|
| Does a `data-node` attribute survive edits made on the canvas? | **Yes** | Four hand edits (text, color, duplicate, move); every ID was kept |
| Can imported components and an installed design system be rendered offline? | **Components: yes. Design system: not tested** | Three imported cards and a shared stylesheet, network off; the account has no design system to install |
| Are downloaded files byte-identical to the canvas hashes? | **Yes** | Four files on the test canvas and two notes app screens |
| Do two extractions give the same JSON? | **Yes, once fonts are handled** | Test screen with a font served from a file: 20 of 20 runs identical. Three notes app screens with this Mac's own fonts: 5 of 5 each |

What the tests showed, and where the plan handles it:

| Finding | Handled in |
|---|---|
| Duplicating an element on the canvas duplicates its IDs | Phase 1: unique IDs |
| An ID on an imported component is dropped when rendered, and the IDs inside it repeat for every copy | Phase 1: unique IDs |
| Measuring before the font loaded gave wrong text widths in 6 of 10 runs | Phase 1: fonts |
| Without stored fonts, a screen silently uses whatever the computer has | Phase 1: fonts |
| A color edit on the canvas replaced `var(--primary)` with a raw value (`#A6AEFF`) | Phase 2: raw color check |

**Not tested**: an installed design system, uploaded images, components that run their own scripts, grouping or
deleting elements, and edits inside a shared component. Phase 1 tests each one or refuses it.

### Phase 1 — Extractor

- New `harness/scripts/design_adapters/claude_design_layout.py`: takes a frozen screen and node, writes the
  version 1 layout JSON and a scale-1 PNG.
- Gives every element in the layout a unique ID: tells duplicated elements apart, and adds the component copy to the
  IDs inside it ("second card, title"). It never changes the screen file.
- Loads fonts only from `UX/claude-design/fonts/`, waits until they have loaded before measuring, and refuses the
  screen if a font it uses is missing or fails to load.
- Handles gradients with direction, separate corner radii and borders, shadows, letter spacing, italic,
  underline, strikethrough and mixed text styles without duplicating text.
- Lists every file the screen depends on with its hash, so changing a shared component makes the screens that use
  it stale.
- Treats the file as untrusted: network off, reads only inside `UX/claude-design/`, and keeps Chromium's own sandbox
  on (the pilot had turned it off).
- Fails clearly for a missing browser, a missing font, an unsupported feature or a frame size that differs from the
  viewport. It never writes a partial file.
- New `claude_design_freeze.py`: verifies downloaded files against the canvas hashes, refuses a screen when a file it
  uses is missing, and updates the manifest. The agent does the download itself, because scripts have no canvas access.

**Done when** the pilot's three screens still match OpenPencil within the contract tolerance, and tests cover each
failure above.

**Result (2026-12-24)**: built, with 12 tests in `harness/scripts/tests/claude-design-adapter-contract-test.py`.

| Check | Result |
|---|---|
| Tests | 12 of 12 pass, with the stand-in script and with Claude Design's real one |
| Notion disconnect, Editor format | Every text, font size and color matches OpenPencil. Every non-text box is within 1px and text starts within 1.5px |
| Folders tree | **Misses the 4px position tolerance.** Every text, font size and color matches and 68 of 83 non-text boxes are within 1px, but text is up to 8px off vertically, as in the pilot: the copied screen leaves line height to the browser, which uses less than OpenPencil |

- `support.js` is not committed here: its license is unchecked. The tests use a stand-in; set
  `HLS_CLAUDE_DESIGN_RUNTIME` to run them against the real script.
- Uploaded images are now tested. Refused: scripts, live data, blend modes, filters, list markers and other features
  the layout cannot describe. Still untested: an installed design system.
- Set an explicit line height on text in new designs, so both tools and both apps agree on text position.

### Phase 2 — Gates

- `check-ui-contract.py`: accept `.dc.html` sources as `claude-design`; check dependency hashes when present.
- Flag raw color values that should be design-system colors, before the user is asked to approve the screen.
- Update `design-tool-config-template.json`, `design-layout-template.json`, `UI_contract-template.md`,
  `visual-target-template.json`.
- Extend the `design-layout-adapter` and `ui-contract` contract tests (both platforms): a valid screen passes; a
  changed screen, changed dependency, raw color, wrong tool and wrong size each fail.
- Add the new tests to `.agents/gates/ci-checks.md` and the browser to `harness/tools/registry.yaml`.

**Done when** the new and existing OpenPencil and pen.dev contract tests pass.

**Result (2026-12-24)**: built. `claude-design-gate-contract-test.py` has 9 tests, each run for Android and iOS, and the
existing OpenPencil, pen.dev and UI contract tests still pass. A real screen went through copy, extract and gate on both
platforms: rejected with raw colors, accepted once they used variables.

- **Color rule**: screens and components use variables; a stored stylesheet defines them, only from colors listed in
  `UX/design-system/visual-rules.md`. Anything else fails before approval, unless `UI_contract.md` records the user's
  approval: `- Raw color allowed in <file>: <color> — approved by <user>, <YYYY-MM-DD>: <reason>`.
- `design_check.py` tells the user to use the copy and extract scripts for Claude Design; it compares `.fig` and `.pen` only.

### Phase 3 — Instructions

| File | Change |
|---|---|
| `.agents/skills/ui-design-tool/references/claude-design.md` (new) | Canvas setup, installing the design system, freeze, extract, verify, promote |
| `.agents/skills/ui-design-tool/SKILL.md` | Third row in the tool table; a folder of `.dc.html` files as a source; freeze before approval |
| `.agents/skills/design-to-ui/SKILL.md` | Extraction command for Claude Design |
| `.agents/skills/ux-design/SKILL.md` | Name the third tool in the load, variant and source lines |
| `.agents/workflows/harness-planning.md` | Name the third tool in Stage 2 |

Afterwards, update the README's design tool sections. The remaining skills are already tool-neutral.

**Result (2026-12-24)**: approved by the user and applied exactly as in [phase3-proposal.md](phase3-proposal.md); the README
is updated. No agent has followed the new instructions on a real screen yet; Phase 4 does that.

### Phase 4 — Trial, then default

1. Build one small screen with several states, including an open keyboard, in Claude Design and take it through every
   gate on both apps.
2. Set `claude-design` in the **new product's** `UX/design-tool.json` only if the trial passes. This repo keeps
   OpenPencil for the notes app.
3. Write the retrospective in `docs/changes/`.

**Done when** both apps pass the conformance review for that screen and you approve it.

**Progress (2026-12-24)**: in `.scratch/2026-12-24-claude-design-trial/`, approved by the user, who accepted
the sheet height differences. The user then made Claude Design this
repo's default too, which replaces step 2's "keeps OpenPencil". **Still to do**: the same setting in the new product's
repo, once it exists. Trial screen: the formula
sheet, four states, two with the keyboard open. Both apps already have it, so the trial changes no app code.

- Drawn on the test canvas, downloaded, copied and extracted; the design gate passes on Android and iOS.
- Sheet positions equal the approved OpenPencil frames. Structure tests pass: Android 4 of 4, iOS 4 of 4;
  the real-keyboard open and close tests pass on both.
- The delivered apps differ from both designs: the sheet top is 14–42 dp (Android) and 8.5–20 pt (iOS) away.
- The gate's color rule showed two app colors missing from `visual-rules.md`: the sheet's grab handle `#C7CCD9` and the
  Cancel button `#E6E8F5`. The drawing uses listed colors instead; the user has since added both to the table.
- Not covered: building new UI from a Claude Design layout. `support.js` is committed by the user's
  choice; its license is still unconfirmed.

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
| 4 | Whether to wait for this support | No: steps 1–5 of the new-product flow do not need it, so product and style work can start in parallel |
