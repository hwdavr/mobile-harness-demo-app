# UI Contract — note-editor-blocks

**Project design system**: `UX/design-system/README.md`
**Related spec**: `intent.md`, `specs/note-editor.md` and `specs/document-blocks.md` in this workspace
**Reference status**: Approved — user, 2026-12-25

## Research Decisions

- Existing screens inspected: the checklist editor frames (ready, keyboard, read-only) in `UX/NotesApp.fig`, and the earlier app's blocks panel (screenshot supplied by the user, 2026-12-25).
- Product decisions (user, 2026-12-25): all eleven types; a type changes the touched lines; no nesting; a closed toggle hides the Body lines below it; the picker is a panel below the toolbar; advanced blocks are shown disabled.
- Editable input inventory: `editor_body` (existing).
- Design-system exceptions: approved by user, 2026-12-25 — a toggle arrow target of 44 x 32 instead of 48 x 48.
- Reused registered components: none apply.
- The frames are in `UX/NotesApp.fig`.

## Screen States

| Screen | State ID | Design source | Design node ID | Design node role | Design image | Viewport | Required regions | State controls | Reused components | Runtime fixture | Plan stage |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Editor | editor-blocks-ready | UX/NotesApp.fig | 0:15878 | screen-frame | design/mockup_editor-blocks-ready.png | 390x844 | primary-content; state-controls; persistent-controls | `editor_tool_add` enabled; `editor_body`; bottom toolbar | None — no registered common component applies | blocks-ready | UI-01 |
| Editor | editor-blocks-more | UX/NotesApp.fig | 0:15961 | screen-frame | design/mockup_editor-blocks-more.png | 390x844 | primary-content; state-controls; persistent-controls | ticked and unticked `editor_checkbox`; open and closed `editor_toggle`; `editor_body`; bottom toolbar | None — no registered common component applies | blocks-more | UI-02 |
| Editor | editor-blocks-panel | UX/NotesApp.fig | 0:16194 | screen-frame | design/mockup_editor-blocks-panel.png | 390x844 | primary-content; state-controls; persistent-controls | open-state `editor_tool_add`; `basic_blocks_panel` with `editor_block_text` to `editor_block_callout` tiles; bottom toolbar | None — no registered common component applies | blocks-panel | UI-03 |
| Editor | editor-blocks-panel-advanced | UX/NotesApp.fig | 0:16325 | screen-frame | design/mockup_editor-blocks-panel-advanced.png | 390x844 | primary-content; state-controls; persistent-controls | scrolled `basic_blocks_panel`: `editor_block_quote` and six disabled advanced tiles; open-state `editor_tool_add` | None — no registered common component applies | blocks-panel-scrolled | UI-06 |
| Editor | editor-blocks-keyboard | UX/NotesApp.fig | 0:16047 | screen-frame | design/mockup_editor-blocks-keyboard.png | 390x844 | primary-content; state-controls; persistent-controls; keyboard-open; system-ime | focused `editor_body` with the cursor in a blank bulleted line; `editor_tool_add` enabled; bottom toolbar | None — no registered common component applies | blocks-typing | UI-04 |
| Editor | editor-blocks-readonly | UX/NotesApp.fig | 0:16118 | screen-frame | design/mockup_editor-blocks-readonly.png | 390x844 | primary-content; state-controls; persistent-controls | `editor_toggle` enabled; disabled `editor_checkbox`; all nine tools disabled | None — no registered common component applies | blocks-readonly | UI-05 |

## System Chrome

- Status bar height: 62 dp, as in the stored editor screens.
- Dim scrim states: None

## IME State Coverage

| Screen | Input tag | Window viewport | Keyboard closed state | Keyboard open state | Dismissed state | Layout policy | Keyboard behavior | Required visible tags |
|---|---|---|---|---|---|---|---|---|
| Editor | editor_body | 390x844 | editor-blocks-ready | editor-blocks-keyboard | editor-blocks-ready | resize | screen-toolbar-stays-visible | editor_body; editor_tool_add |

- Toolbar stays visible (editor_body): the editor keeps its toolbar above the keyboard (note-editor#AC-030).

## State Details

### UI-01 — editor-blocks-ready

- Requirements: AC-029, AC-040, AC-164, AC-165, AC-166
- Entry/exit and selected controls: Editable note, body not focused. Add opens editor-blocks-panel
- Primary content and deterministic values: as in the design frame, fixture `blocks-ready`
- State controls: `editor_tool_add` enabled; `editor_body`; bottom toolbar
- Persistent controls: top bar and bottom toolbar
- Exact copy and interactions: "Goals" (Heading 1), "Ship the update in January.", "Scope" (Heading 2), two bulleted lines, "Steps" (Heading 3), two numbered lines, "From the review" (Heading 4), one quote line
- Accessibility/responsive behavior: each typed line is read with its type; arrows announce "open" or "closed"; text scales and wraps beside the marker
- Visual anchors and icon identities: Heading 22 Bold, 19 Bold, 16 SemiBold, 14 SemiBold; marker column 20 with 8 gap; quote bar 3 wide in `textSecondary`; wrapped lines align with the text
- Design-system exception: None
- Pen export check: render viewed, no missing glyphs

### UI-02 — editor-blocks-more

- Requirements: AC-145, AC-166, AC-174, AC-175
- Entry/exit and selected controls: Tapping an arrow opens or closes that toggle without opening the keyboard
- Primary content and deterministic values: as in the design frame, fixture `blocks-more`
- State controls: ticked and unticked `editor_checkbox`; open and closed `editor_toggle`; `editor_body`; bottom toolbar
- Persistent controls: top bar and bottom toolbar
- Exact copy and interactions: a ticked and an unticked to-do, an open toggle "Open questions" with two Body lines, a closed toggle "Last year's notes", a callout, a two-line quote
- Accessibility/responsive behavior: each typed line is read with its type; arrows announce "open" or "closed"; text scales and wraps beside the marker
- Visual anchors and icon identities: toggle arrow in the marker column, toggle text SemiBold; hidden-line owners are Body lines and are not indented; callout `accentPurple` with radius 8 and a `primary` info icon; consecutive quote lines share one bar
- Design-system exception: approved by user, 2026-12-25 — a toggle arrow target of 44 x 32, as the checkbox has
- Pen export check: render viewed, no missing glyphs

### UI-03 — editor-blocks-panel

- Requirements: AC-001, AC-160, AC-161, AC-162
- Entry/exit and selected controls: Add opens the panel and hides the keyboard; Add again, Back, a tap on the text, another tool or a basic tile closes it
- Primary content and deterministic values: the note of editor-blocks-ready above the panel, fixture `blocks-panel`
- State controls: open-state `editor_tool_add`; eleven basic tiles, scrollable
- Persistent controls: top bar, and the toolbar directly above the panel
- Exact copy and interactions: "Basic blocks", Text, Heading 1 to Heading 4, Bulleted list, Numbered list, To-do list, Toggle list, Callout
- Accessibility/responsive behavior: each tile is a button named by its label; advanced tiles are announced as disabled; the panel scrolls
- Visual anchors and icon identities: panel 304 high on `surface`; two columns of 175 x 48 tiles with 8 gaps, `border` outline, radius 8, 20 icon in `textSecondary`, 14 SemiBold label; Quote spans both columns; disabled tiles at 0.38; open Add is a `primary` disc with a white plus
- Design-system exception: None
- Pen export check: render viewed, no missing glyphs

### UI-04 — editor-blocks-keyboard

- Requirements: AC-030, AC-169, AC-170, AC-171
- Entry/exit and selected controls: Typing in a bulleted list; Enter adds a bulleted line
- Primary content and deterministic values: as in the design frame, fixture `blocks-typing`
- State controls: focused `editor_body` with the cursor in a blank bulleted line; `editor_tool_add` enabled; bottom toolbar
- Persistent controls: top bar and bottom toolbar above the keyboard
- Exact copy and interactions: "Scope", "Both apps", "Shared content rules", a blank bulleted line with the cursor, "Notes from Monday are in the shared folder."
- Accessibility/responsive behavior: each typed line is read with its type; arrows announce "open" or "closed"; text scales and wraps beside the marker
- Visual anchors and icon identities: toolbar directly above the keyboard; caret at the text column
- Design-system exception: None
- Pen export check: render viewed, no missing glyphs

### UI-05 — editor-blocks-readonly

- Requirements: AC-148, AC-163, AC-179
- Entry/exit and selected controls: Read-only note; arrows open and close on screen only
- Primary content and deterministic values: as in the design frame, fixture `blocks-readonly`
- State controls: `editor_toggle` enabled; disabled `editor_checkbox`; all nine tools disabled
- Persistent controls: top bar and bottom toolbar
- Exact copy and interactions: "Scope", a bulleted, a numbered, an unticked to-do, a closed toggle and a callout line
- Accessibility/responsive behavior: each typed line is read with its type; arrows announce "open" or "closed"; text scales and wraps beside the marker
- Visual anchors and icon identities: "Read-only" status; disabled tools and checkbox
- Design-system exception: approved by user, 2026-12-25 — a toggle arrow target of 44 x 32, as the checkbox has
- Pen export check: render viewed, no missing glyphs

### UI-06 — editor-blocks-panel-advanced

- Requirements: AC-160, AC-187
- Entry/exit and selected controls: Add opens the panel and hides the keyboard; Add again, Back, a tap on the text, another tool or a basic tile closes it
- Primary content and deterministic values: the note of editor-blocks-ready above the panel, fixture `blocks-panel-scrolled`
- State controls: `editor_block_quote`; six disabled advanced tiles
- Persistent controls: top bar, and the toolbar directly above the panel
- Exact copy and interactions: Toggle list, Callout, Quote, "Advanced blocks", Code, Web bookmark, Mermaid, Bar chart, Line chart, Pie chart
- Accessibility/responsive behavior: each tile is a button named by its label; advanced tiles are announced as disabled; the panel scrolls
- Visual anchors and icon identities: panel 304 high on `surface`; two columns of 175 x 48 tiles with 8 gaps, `border` outline, radius 8, 20 icon in `textSecondary`, 14 SemiBold label; Quote spans both columns; disabled tiles at 0.38; open Add is a `primary` disc with a white plus
- Design-system exception: None
- Pen export check: render viewed, no missing glyphs

## Planning Handoff

Standard mode: no implementation plan. Tests are tagged `state:<State ID>`.

## Verification Quickstart

Gates `ui-contract` and `ux-design`, design approval, then the `ui-verification` conformance review per state.
