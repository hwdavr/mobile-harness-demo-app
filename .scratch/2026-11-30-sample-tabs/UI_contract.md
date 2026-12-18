# UI Contract — Sample tabs

**Project design system**: `docs/product/design_system.md`
**Related spec**: `design.md` Screen States and `specs/sample-tabs.md`
**Reference status**: Existing design references; review pending

## Research Decisions

- Android `MainActivity.kt` and iOS `ContentView.swift` currently display only Notes.
- The user explicitly directed use of existing Home, Folders and Settings frames from `UX/NotesApp.fig` rather than a new design.
- The approved Home comparison reference shows the create menu closed. Other than the tabs, visual affordances are inactive per user direction.
- Editable input inventory: the pictured search field is non-editable in this temporary experience; there are no editable inputs.
- Design-system exception: User approved on 2026-11-30 using the FIG’s colors and visual patterns for these three sample tabs.
- Reused registered components: none currently registered on either platform.

## Screen States

| Screen | State ID | Design source | Design node ID | Design node role | Design image | Viewport | Required regions | State controls | Reused components | Runtime fixture | Plan stage |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Home | sample-home-selected | UX/NotesApp.fig | 0:4100 | screen-frame | design/home-options-closed.png | 390x844 | primary-content; state-controls; persistent-controls | Home selected; read-only search, folders, note cards, closed create menu | None — no registered component applies | sample-home | UI-01 |
| Folders | sample-folders-selected | UX/NotesApp.fig | 0:4183 | screen-frame | design/folders-comparison.png | 390x844 | primary-content; state-controls; persistent-controls | Folders selected; read-only search, collections, folder tree, shared notes | None — no registered component applies | sample-folders | UI-02 |
| Settings | sample-settings-selected | UX/NotesApp.fig | 0:4008 | screen-frame | design/existing-settings.png | 390x844 | primary-content; state-controls; persistent-controls | Settings selected; static account, connected apps, general rows and banner | None — no registered component applies | sample-settings | UI-03 |

## System Chrome

- Status bar height: Home and Settings 62 dp to first content; Folders uses the scaled reference inset, as reference geometry requires; consume real safe-area insets.
- Dim scrim states: None.

## State Details

### UI-01 — sample-home-selected

- Requirements: sample-tabs.md#FR-001, FR-002; AC-001–AC-005.
- Entry/exit and selected controls: launch selects Home; tabs switch screens; reselect keeps Home.
- Primary content and deterministic values: existing Home frame's recent folders and sample notes, including Ideas and Project Synthesis: Phase 01.
- State controls: search, cards, create button are visual only and have no actions; create menu is closed. The "See all" link was removed at the user's request on 2026-11-30.
- Persistent controls: Home, Folders, Settings tabs, Home selected.
- Exact copy and interactions: retain copy from `UX/NotesApp.fig` node 0:4101; only the tabs act.
- Accessibility/responsive behavior: tabs expose labels, selected state, stable identifiers and 48 dp targets; visual-only controls have no action semantics; text scales, content scrolls and safe areas are respected.
- Visual anchors and icon identities: preserve the search header, recent-folder cards, note cards, floating create button and bottom bar from the existing frame.
- Design-system exception: Approved by user on 2026-11-30: use the FIG colors and visual patterns for these three sample tabs.
- Pen export check: Original frame strict-font export viewed.

### UI-02 — sample-folders-selected

- Requirements: sample-tabs.md#FR-001, FR-002; AC-002–AC-005.
- Entry/exit and selected controls: select Folders; tabs switch screens; reselect keeps Folders.
- Primary content and deterministic values: collections, My Notes tree and Shared entries from the original Folders frame.
- State controls: search, collection tiles, tree items, plus and more icons are visual only and have no actions.
- Persistent controls: Home, Folders, Settings tabs, Folders selected.
- Exact copy and interactions: retain copy from `UX/NotesApp.fig` node 0:4185; only the tabs act.
- Accessibility/responsive behavior: tabs expose labels, selected state, stable identifiers and 48 dp targets; visual-only controls have no action semantics; text scales, content scrolls and safe areas are respected.
- Visual anchors and icon identities: preserve the search header, three collection tiles, folder tree, Shared section and bottom bar from the existing frame.
- Design-system exception: Approved by user on 2026-11-30: use the FIG colors and visual patterns for these three sample tabs.
- Pen export check: Original frame strict-font export viewed.

### UI-03 — sample-settings-selected

- Requirements: sample-tabs.md#FR-001, FR-002; AC-002–AC-005.
- Entry/exit and selected controls: select Settings; tabs switch screens; reselect keeps Settings.
- Primary content and deterministic values: promotion, Guest account, Notion and General rows from the existing Settings frame.
- State controls: promotion, sign in, connect and general entries are visual only and have no actions.
- Persistent controls: Home, Folders, Settings tabs, Settings selected.
- Exact copy and interactions: retain copy from `UX/NotesApp.fig` node 0:4009; only the tabs act.
- Accessibility/responsive behavior: tabs expose labels, selected state, stable identifiers and 48 dp targets; visual-only controls have no action semantics; text scales, content scrolls and safe areas are respected.
- Visual anchors and icon identities: preserve Settings title, promotion, grouped rows and bottom bar from the existing frame.
- Design-system exception: Approved by user on 2026-11-30: use the FIG colors and visual patterns for these three sample tabs.
- Pen export check: Original frame strict-font export viewed.

## Planning Handoff

Plan UI-01, UI-02 and UI-03 with per-state visual conformance and structural verification on both platforms.
