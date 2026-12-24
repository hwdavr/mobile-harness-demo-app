# UI Contract — Screen readers can follow links in read-only notes

**Project design system**: `docs/product/design_system.md`
**Related spec**: `intent.md` and `specs/note-editor.md` in this workspace
**Reference status**: Approved — user, 2026-12-19 (both frames, reused unchanged from `.scratch/2026-12-19-note-editor-formatting/UI_contract.md`)

## Research Decisions

- This change adds no visible element: it adds screen-reader nodes over links. The two states are the screens it edits, checked to look as approved.
- Editable input inventory: none (read-only note and read-only draft).
- Design-system exceptions: None.
- Reused registered components: none applies.

## Screen States

| Platform | Screen | State ID | Design source | Design node ID | Design node role | Design image | Viewport | Required regions | State controls | Reused components | Runtime fixture | Plan stage |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| both | Editor | editor-status-readonly | UX/NotesApp.fig | 0:14240 | screen-frame | design/mockup_editor-status-readonly.png | 390x844 | primary-content; state-controls; persistent-controls; status | `editor_back`; `editor_sync_status` ("Read-only" with lock icon, plain text); `editor_more`; read-only `editor_title`; read-only `editor_body`; disabled bottom toolbar (all nine tools disabled) | None — no registered common component applies | fixture-editor-status-readonly | UI-01 |
| both | Editor | editor-conflict-draft-formatted | UX/NotesApp.fig | 0:13962 | screen-frame | design/mockup_editor-conflict-draft-formatted.png | 390x844 | primary-content; state-controls; persistent-controls; draft | `editor_back`; `editor_more`; Your draft label; formatted read-only draft; `editor_copy_draft`; `editor_view_latest` | None — no registered common component applies | fixture-editor-conflict-draft-formatted | UI-02 |

## System Chrome

- Status bar height: 62 dp, taken from the design frames' first content row.
- Dim scrim states: None (the dialogs of the save-failure, draft-write-failure and conflict states are unchanged from the delivered contract and not redrawn here).

## State Details

### UI-01 — editor-status-readonly

- Requirements: note-editor FR-025 AC-090, AC-091, AC-107, AC-108, AC-109; FR-012 AC-014; FR-011 AC-011.
- Entry/exit and selected controls: Entered when a note without edit permission opens, or when an open note becomes read-only (then "Read-only" replaces any draft status at once, AC-108). The status is present from the first frame the note is shown and never appears, changes or disappears while scrolling or selecting. Not an inline banner (AC-097 is retired).
- Primary content and deterministic values: Meeting notes / Discuss roadmap for the next release. Confirm priorities and share the updated timeline, read-only. The status sits between Back and More; nothing is shown above the title.
- State controls: `editor_back`; `editor_sync_status` ("Read-only" with lock icon, plain text); `editor_more`; read-only `editor_title`; read-only `editor_body`; disabled bottom toolbar (all nine tools disabled).
- Persistent controls: Back and More at the top bar edges; the disabled toolbar (all nine tools at 38 percent).
- Exact copy and interactions: Top bar text "Read-only" with a 16 lock icon in `textSecondary`, one line, 13 medium, same slot and geometry as the other statuses. Plain text, not a control: it cannot be focused or tapped and starts no action.
- Accessibility/responsive behavior: Exposed as plain text named "Read-only" in the reading order between Back and More and announced once, politely, without moving focus (a polite live region on Android, a polite announcement on iOS); not announced again on scroll, selection, rotation or text-size change (AC-109). Labels are localized with stable test identifiers; text scales; the status and banners wrap or truncate as specified; RTL mirrors Back, More and the skeleton. Touch targets 48 high on Back and More.
- Visual anchors and icon identities: Same geometry as editor-status-pending; the lock icon replaces the clock icon; title and body positions equal editor-status-none.
- Design-system exception: None
- Pen export check: Candidate frame rendered and viewed; no missing glyphs; icon identities checked.

### UI-02 — editor-conflict-draft-formatted

- Requirements: note-editor FR-023 AC-077, AC-078.
- Entry/exit and selected controls: Conflict recovery after View draft; the draft keeps its formatting and cannot be edited; Copy draft copies plain text; no toolbar, no format row and no history.
- Primary content and deterministic values: Meeting notes / Discuss **roadmap** for the next release. Confirm *priorities* and share the <u>updated</u> ~~timeline~~. Run `release-check` before shipping. (bold, italic, underline, strikethrough and inline code in one note)
- State controls: `editor_back`; `editor_more`; Your draft label; formatted read-only draft; `editor_copy_draft`; `editor_view_latest`.
- Persistent controls: Back and More at the top bar edges; the toolbar or format row as listed in State controls.
- Exact copy and interactions: Label "Your draft" above the title, formatted text, Copy (primary) and View latest (neutral) as in the delivered editor-conflict-draft.
- Accessibility/responsive behavior: Draft text is selectable for copying but not editable. Labels are localized with stable test identifiers; text scales; the status and banners wrap or truncate as specified; RTL mirrors Back, More and the skeleton. Touch targets 48 x 48.
- Visual anchors and icon identities: As the delivered frame with formatted text; buttons 173 x 48 with 12 corners.
- Design-system exception: None
- Pen export check: Candidate frame rendered and viewed; no missing glyphs; icon identities checked.

