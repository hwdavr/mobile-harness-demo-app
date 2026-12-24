# UI Contract — note-editor-links

**Project design system**: `docs/product/design_system.md`
**Related spec**: `intent.md` and `specs/note-editor.md` in this workspace
**Reference status**: Approved — user, 2026-12-24

## Research Decisions

- Existing screens inspected: the editor toolbar and format row (Link drawn, disabled), the full-screen "Move to" picker (header reused), the search field on Home and Folders, the folders action-failed dialog.
- Product decisions (user, 2026-12-24): a tap on a link offers Open and Remove link (read-only notes open directly); a lost target keeps the link and says so; candidates are all non-archived notes including shared, searched by title and text.
- Editable input inventory: `link_picker_search` (new), `editor_body` (existing).
- Design-system exceptions: None
- State messages (UI-03 to UI-06) are centered in the free space, per the design system's State Messages rule
  (user, 2026-12-24); their frames were updated to match.
- Reused registered components: none apply; the existing search field, "Move to" header and dialog code are reused but are not in the registry.

## Screen States

| Screen | State ID | Design source | Design node ID | Design node role | Design image | Viewport | Required regions | State controls | Reused components | Runtime fixture | Plan stage |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Link picker | link-picker-results | UX/NotesApp.fig | 0:15347 | screen-frame | design/mockup_link-picker-results.png | 390x844 | primary-content; state-controls; persistent-controls | `link_picker_back`; empty `link_picker_search`; All Notes cards `link_picker_note` with title and two-line `link_picker_note_preview` | None — no registered common component applies | links-all | UI-01 |
| Link picker | link-picker-search-keyboard | UX/NotesApp.fig | 0:15391 | screen-frame | design/mockup_link-picker-search-keyboard.png | 390x844 | primary-content; state-controls; persistent-controls; keyboard-open; system-ime | focused `link_picker_search` with a query and clear button; matching rows | None — no registered common component applies | links-query-plan | UI-02 |
| Link picker | link-picker-no-matches | UX/NotesApp.fig | 0:15424 | screen-frame | design/mockup_link-picker-no-matches.png | 390x844 | primary-content; state-controls; persistent-controls; keyboard-open; system-ime | focused `link_picker_search`; `link_picker_message` | None — no registered common component applies | links-query-zebra | UI-03 |
| Link picker | link-picker-loading | UX/NotesApp.fig | 0:15440 | screen-frame | design/mockup_link-picker-loading.png | 390x844 | primary-content; state-controls; persistent-controls | `link_picker_loading`; `link_picker_message` | None — no registered common component applies | links-loading | UI-04 |
| Link picker | link-picker-empty | UX/NotesApp.fig | 0:15457 | screen-frame | design/mockup_link-picker-empty.png | 390x844 | primary-content; state-controls; persistent-controls | `link_picker_message` | None — no registered common component applies | links-none | UI-05 |
| Link picker | link-picker-failed | UX/NotesApp.fig | 0:15472 | screen-frame | design/mockup_link-picker-failed.png | 390x844 | primary-content; state-controls; persistent-controls | `link_picker_message`; `link_picker_retry` | None — no registered common component applies | links-load-failed | UI-06 |
| Editor | editor-link-ready | UX/NotesApp.fig | 0:15489 | screen-frame | design/mockup_editor-link-ready.png | 390x844 | primary-content; state-controls; persistent-controls | link label in link style; `editor_tool_link` enabled; `editor_body`; bottom toolbar | None — existing editor chrome, not registered | links-linked-note-idle | UI-07 |
| Editor | editor-link-cursor | UX/NotesApp.fig | 0:15543 | screen-frame | design/mockup_editor-link-cursor.png | 390x844 | primary-content; state-controls; persistent-controls; keyboard-open; system-ime | `editor_link_bar` with outlined `editor_link_remove` on the left and filled `editor_link_open` on the right; bottom toolbar | None — screen-specific link bar | links-linked-note-cursor | UI-08 |
| Editor | editor-link-unavailable | UX/NotesApp.fig | 0:15613 | screen-frame | design/mockup_editor-link-unavailable.png | 390x844 | primary-content; state-controls; persistent-controls | `editor_link_unavailable_dialog` with `editor_link_unavailable_ok` | None — reuses the existing dialog, not registered | links-target-gone | UI-09 |

## System Chrome

- Status bar height: 57 dp, as in the source frames the states are built from.
- Dim scrim states: editor-link-unavailable.

## IME State Coverage

| Screen | Input tag | Window viewport | Keyboard closed state | Keyboard open state | Dismissed state | Layout policy | Keyboard behavior | Required visible tags |
|---|---|---|---|---|---|---|---|---|
| Link picker | link_picker_search | 390x844 | link-picker-results | link-picker-search-keyboard | link-picker-results | resize | screen-no-toolbar | link_picker_search; link_picker_note |
| Editor | editor_body | 390x844 | editor-link-ready | editor-link-cursor | editor-link-ready | resize | screen-toolbar-stays-visible | editor_body; editor_link_bar; editor_tool_link |

- Toolbar stays visible (editor_body): the editor keeps its toolbar above the keyboard (note-editor#AC-030).

## State Details

### UI-01 — link-picker-results

- Requirements: AC-006, AC-124, AC-127
- Entry/exit and selected controls: Link on the toolbar or format row opens it; a row inserts the link and returns; back returns unchanged
- Primary content and deterministic values: as in the design frame, fixture `links-all`
- State controls: `link_picker_back`; empty `link_picker_search`; All Notes cards `link_picker_note` with title and two-line `link_picker_note_preview`
- Persistent controls: back button, title, search field
- Exact copy and interactions: "Link to note", current note title, "Search notes", "Untitled note"
- Accessibility/responsive behavior: every control has a label and a target of at least 44 pt / 48 dp; lists scroll; text scales
- Visual anchors and icon identities: picker cards match the All Notes collection cards (frame 0:6551); link text uses `primary` with an underline
- Design-system exception: None
- Pen export check: render viewed, no missing glyphs

### UI-02 — link-picker-search-keyboard

- Requirements: AC-125
- Entry/exit and selected controls: Typing filters the list; rows stay scrollable above the keyboard
- Primary content and deterministic values: as in the design frame, fixture `links-query-plan`
- State controls: focused `link_picker_search` with a query and clear button; matching rows
- Persistent controls: back button, title, search field
- Exact copy and interactions: "Link to note", "plan"
- Accessibility/responsive behavior: every control has a label and a target of at least 44 pt / 48 dp; lists scroll; text scales
- Visual anchors and icon identities: picker cards match the All Notes collection cards (frame 0:6551); link text uses `primary` with an underline
- Design-system exception: None
- Pen export check: render viewed, no missing glyphs

### UI-03 — link-picker-no-matches

- Requirements: AC-125
- Entry/exit and selected controls: Shown when nothing matches the query
- Primary content and deterministic values: as in the design frame, fixture `links-query-zebra`
- State controls: focused `link_picker_search`; `link_picker_message`
- Persistent controls: back button, title, search field
- Exact copy and interactions: "No matching notes"
- Accessibility/responsive behavior: every control has a label and a target of at least 44 pt / 48 dp; lists scroll; text scales
- Visual anchors and icon identities: picker cards match the All Notes collection cards (frame 0:6551); link text uses `primary` with an underline
- Design-system exception: None
- Pen export check: render viewed, no missing glyphs

### UI-04 — link-picker-loading

- Requirements: AC-126
- Entry/exit and selected controls: While candidates load; back cancels
- Primary content and deterministic values: as in the design frame, fixture `links-loading`
- State controls: `link_picker_loading`; `link_picker_message`
- Persistent controls: back button, title, search field
- Exact copy and interactions: "Loading notes…"
- Accessibility/responsive behavior: every control has a label and a target of at least 44 pt / 48 dp; lists scroll; text scales
- Visual anchors and icon identities: picker cards match the All Notes collection cards (frame 0:6551); link text uses `primary` with an underline
- Design-system exception: None
- Pen export check: render viewed, no missing glyphs

### UI-05 — link-picker-empty

- Requirements: AC-126
- Entry/exit and selected controls: The account has no other note
- Primary content and deterministic values: as in the design frame, fixture `links-none`
- State controls: `link_picker_message`
- Persistent controls: back button, title, search field
- Exact copy and interactions: "No notes to link to yet"
- Accessibility/responsive behavior: every control has a label and a target of at least 44 pt / 48 dp; lists scroll; text scales
- Visual anchors and icon identities: picker cards match the All Notes collection cards (frame 0:6551); link text uses `primary` with an underline
- Design-system exception: None
- Pen export check: render viewed, no missing glyphs

### UI-06 — link-picker-failed

- Requirements: AC-126
- Entry/exit and selected controls: Retry loads again; back returns unchanged
- Primary content and deterministic values: as in the design frame, fixture `links-load-failed`
- State controls: `link_picker_message`; `link_picker_retry`
- Persistent controls: back button, title, search field
- Exact copy and interactions: "Couldn’t load notes. Check your connection and try again.", "Retry"
- Accessibility/responsive behavior: every control has a label and a target of at least 44 pt / 48 dp; lists scroll; text scales
- Visual anchors and icon identities: picker cards match the All Notes collection cards (frame 0:6551); link text uses `primary` with an underline
- Design-system exception: None
- Pen export check: render viewed, no missing glyphs

### UI-07 — editor-link-ready

- Requirements: AC-133, AC-135
- Entry/exit and selected controls: Editor with a linked note, body not focused
- Primary content and deterministic values: as in the design frame, fixture `links-linked-note-idle`
- State controls: link label in link style; `editor_tool_link` enabled; `editor_body`; bottom toolbar
- Persistent controls: top bar and bottom toolbar
- Exact copy and interactions: Note text with the link "Quarterly roadmap"
- Accessibility/responsive behavior: every control has a label and a target of at least 44 pt / 48 dp; lists scroll; text scales
- Visual anchors and icon identities: picker cards match the All Notes collection cards (frame 0:6551); link text uses `primary` with an underline
- Design-system exception: None
- Pen export check: render viewed, no missing glyphs

### UI-08 — editor-link-cursor

- Requirements: AC-135, AC-136, AC-137
- Entry/exit and selected controls: Cursor inside a link label shows the bar above the toolbar (or format row); it goes when the cursor leaves
- Primary content and deterministic values: as in the design frame, fixture `links-linked-note-cursor`
- State controls: `editor_link_bar` with outlined `editor_link_remove` on the left and filled `editor_link_open` on the right; bottom toolbar
- Persistent controls: top bar and bottom toolbar
- Exact copy and interactions: "Remove link", "Open note"
- Accessibility/responsive behavior: every control has a label and a target of at least 44 pt / 48 dp; lists scroll; text scales
- Visual anchors and icon identities: picker cards match the All Notes collection cards (frame 0:6551); link text uses `primary` with an underline
- Design-system exception: None
- Pen export check: render viewed, no missing glyphs

### UI-09 — editor-link-unavailable

- Requirements: AC-139, AC-140
- Entry/exit and selected controls: OK dismisses and leaves the note unchanged. AC-140 uses the same dialog with "Couldn’t open note" / "Check your connection and try again."
- Primary content and deterministic values: as in the design frame, fixture `links-target-gone`
- State controls: `editor_link_unavailable_dialog` with `editor_link_unavailable_ok`
- Persistent controls: top bar and bottom toolbar
- Exact copy and interactions: "Note unavailable", "It was archived, deleted or is no longer shared with you.", "OK"
- Accessibility/responsive behavior: every control has a label and a target of at least 44 pt / 48 dp; lists scroll; text scales
- Visual anchors and icon identities: picker cards match the All Notes collection cards (frame 0:6551); link text uses `primary` with an underline
- Design-system exception: None
- Pen export check: render viewed, no missing glyphs

## Planning Handoff

Standard mode: no implementation plan. Tests are tagged `state:<State ID>`.

## Verification Quickstart

Gates `ui-contract` and `ux-design`, design approval, then the `ui-verification` conformance review per state.
