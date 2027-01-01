# UI Contract — Web bookmarks in notes

**Project design system**: [Notes App Design System](../../UX/design-system/README.md)
**Related spec**: [intent](intent.md), [Web bookmarks](specs/web-bookmarks.md), [Note editor](specs/note-editor.md), [Document blocks](specs/document-blocks.md), and [retained bookmark requirements](../../docs/product/requirements/web-bookmarks.md)
**Reference status**: Approved — user, 2027-01-02
**Screen list**: Confirmed — user, 2027-01-01

## Research Decisions

- Editor chrome, toolbar, disabled actions, block panel, modal scrim and draft recovery follow the existing Android and iOS editor patterns and the approved NotesApp editor and Mermaid frames. The native browser is outside the editor; app states before handoff, on return and after a failed open are represented here.
- Shared layout references use Add as the visible fixture for ready, invalid, and preview states. Edit uses its own heading, prefilled address, and existing card behind the scrim. One saved-card reference covers all four metadata outcomes. Its optional description row is part of the same layout.
- Input inventory: `bookmark_address` (Add and Edit), `editor_body`, and `editor_title`. Shared designs use one full-window authentic keyboard asset. Native chrome, dynamic type, safe areas, reader semantics and browser handoff require later conformance evidence on both platforms.
- Design-system exceptions: None. Light is the reference; Dark uses the semantic Dark tokens and native keyboard. The bookmark card and its controls are specific to this editor.
- Reused registered components: Sheet cancel button on both platforms. Android also reuses Sheet heading for both bookmark sheets and the actions sheet; the shared artwork uses an instance of that component for the visually equivalent centered iOS heading.
- Fixtures use “Field journal”, “Reference for our next field visit.”, “Add trail conditions below.” and controlled address/preview outcomes. `guide.example` is fixture-only; usable live preview content is represented by seeded plain text. Undo, Redo, reopen, offline skip, recovery, retry and return from the browser reuse a reference when the view is equivalent.

## Screen States

| Platform | Screen | State ID | Design source | Design node ID | Design node role | Design image | Viewport | Required regions | State controls | Reused components | Runtime fixture | Plan stage |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| both | Editor | bookmark-panel | UX/NotesApp.fig | 0:24818 | screen-frame | design/mockup_bookmark-panel.png | 390x844 | primary-content; state-controls; persistent-controls | Add selected; Code, Web bookmark and Mermaid enabled; Bar chart, Line chart and Pie chart disabled | None — editor-specific controls | bookmark_advanced_catalog | UI-01 |
| both | Bookmark address sheet | bookmark-add-empty-keyboard | UX/NotesApp.fig | 0:24919 | screen-frame | design/mockup_bookmark-add-empty-keyboard.png | 390x844 | primary-content; state-controls; persistent-controls; system-ime | Bookmark address field; Cancel; Save disabled | Sheet cancel button | bookmark_add_empty_keyboard | UI-03 |
| both | Bookmark address sheet | bookmark-address-invalid-keyboard | UX/NotesApp.fig | 0:24985 | screen-frame | design/mockup_bookmark-address-invalid-keyboard.png | 390x844 | primary-content; state-controls; persistent-controls; system-ime | Bookmark address field; Cancel; Save disabled; validation message | Sheet cancel button | bookmark_address_invalid_keyboard | UI-05 |
| both | Bookmark address sheet | bookmark-address-ready | UX/NotesApp.fig | 0:25053 | screen-frame | design/mockup_bookmark-address-ready.png | 390x844 | primary-content; state-controls; persistent-controls | Bookmark address field; Cancel; Save enabled | Sheet cancel button | bookmark_address_ready | UI-06 |
| both | Bookmark address sheet | bookmark-preview | UX/NotesApp.fig | 0:25118 | screen-frame | design/mockup_bookmark-preview.png | 390x844 | primary-content; state-controls; persistent-controls | Address read-only during lookup; Cancel; disabled Save with progress | Sheet cancel button | bookmark_preview_wait | UI-08 |
| both | Editor | bookmark-card-saved | UX/NotesApp.fig | 0:25186 | screen-frame | design/mockup_bookmark-card-saved.png | 390x844 | primary-content; state-controls; persistent-controls | Tappable bookmark card; Bookmark actions; bottom toolbar | None — editor-specific controls | bookmark_card_saved | UI-09 |
| both | Bookmark card | bookmark-actions | UX/NotesApp.fig | 0:25254 | screen-frame | design/mockup_bookmark-actions.png | 390x844 | primary-content; state-controls; persistent-controls | Edit; Delete; dismiss sheet | None — no shared registered component applies to the actions sheet | bookmark_actions | UI-10 |
| both | Bookmark card | bookmark-delete | UX/NotesApp.fig | 0:25332 | screen-frame | design/mockup_bookmark-delete.png | 390x844 | primary-content; state-controls; persistent-controls | Cancel; Delete bookmark | None — editor-specific controls | bookmark_delete_confirm | UI-11 |
| both | Editor | bookmark-readonly | UX/NotesApp.fig | 0:25408 | screen-frame | design/mockup_bookmark-readonly.png | 390x844 | primary-content; state-controls; persistent-controls | Tappable bookmark card; editor editing tools disabled | None — editor-specific controls | bookmark_reader | UI-12 |
| both | Bookmark card | bookmark-browser-error | UX/NotesApp.fig | 0:25476 | screen-frame | design/mockup_bookmark-browser-error.png | 390x844 | primary-content; state-controls; persistent-controls | OK button | None — editor-specific controls | bookmark_browser_unavailable | UI-13 |
| both | Editor | bookmark-unsupported | UX/NotesApp.fig | 0:25550 | screen-frame | design/mockup_bookmark-unsupported.png | 390x844 | primary-content; state-controls; persistent-controls | Back and existing allowed note actions; all editing tools disabled | None — editor-specific controls | bookmark_invalid_stored_address | UI-14 |
| both | Editor | bookmark-body-keyboard | UX/NotesApp.fig | 0:16047 | screen-frame | design/mockup_bookmark-body-keyboard.png | 390x844 | primary-content; state-controls; persistent-controls; system-ime | Focused body and bottom toolbar directly above the keyboard; bookmark card and Bookmark actions in document flow | None — editor-specific controls | bookmark_body_ime | UI-15 |
| both | Editor | bookmark-title-keyboard | UX/NotesApp.fig | 0:14348 | screen-frame | design/mockup_bookmark-title-keyboard.png | 390x844 | primary-content; state-controls; persistent-controls; system-ime | Focused note title; editor tools hidden | None — editor-specific controls | bookmark_title_ime | UI-16 |
| both | Editor | bookmark-save-error | UX/NotesApp.fig | 0:11820 | screen-frame | design/mockup_bookmark-save-error.png | 390x844 | primary-content; state-controls; persistent-controls | Retry; existing note navigation, editing and card actions | None — editor-specific controls | bookmark_note_save_error | UI-17 |
| both | Editor | bookmark-conflict | UX/NotesApp.fig | 0:13962 | screen-frame | design/mockup_bookmark-conflict.png | 390x844 | primary-content; state-controls; persistent-controls | Back and existing conflict recovery actions; bookmark visible in draft | None — editor-specific controls | bookmark_conflict_draft | UI-18 |

## Frame Plan

The list has 15 states. The 11 new frames are in the review candidate. The four reused states use an approved frame in `UX/NotesApp.fig`. The seven frames of the earlier 18-frame round that this list replaces were removed from the candidate.

| State ID | Design | Also covers |
|---|---|---|
| bookmark-panel | New frame | Existing Advanced tiles and the enabled Web bookmark entry. |
| bookmark-add-empty-keyboard | New frame | Initial Add, paste entry, and the empty sheet with the keyboard down, which has the `bookmark-address-ready` layout with the placeholder and Save disabled. |
| bookmark-address-invalid-keyboard | New frame | Add and Edit validation, with the keyboard up or down. |
| bookmark-address-ready | New frame | Valid Add, prefilled Edit, changed and unchanged Edit, with the keyboard down or up. |
| bookmark-preview | New frame | Add and changed Edit looking up details, repeated Save, and cancellation. |
| bookmark-card-saved | New frame | All four metadata outcomes, plus insert, edit, reopen, undo, redo, and successful browser return. |
| bookmark-actions | New frame | Edit, Delete, and dismissal from the same actions sheet. |
| bookmark-delete | New frame | Confirm, cancel, and dismiss the deletion prompt. |
| bookmark-readonly | New frame | Opening the card as a note reader with no bookmark mutation controls. |
| bookmark-browser-error | New frame | Browser failure feedback and dismissal to the preserved card. |
| bookmark-unsupported | New frame | Unsupported bookmark data or invalid stored address, with the card not tappable. |
| bookmark-body-keyboard | Reused from `editor-blocks-keyboard` (0:16047) | Adjacent body edits, with the editor toolbar above the IME. |
| bookmark-title-keyboard | Reused from `editor-title-kb` (0:14348) | Note title edits, with the editor toolbar hidden. |
| bookmark-save-error | Reused from `editor-save-error` (0:11820) | Failed or uncertain note save and retry with the pending bookmark. |
| bookmark-conflict | Reused from `editor-conflict-draft-formatted` (0:13962) | A recoverable draft containing the edited bookmark. |

**Total**: 11 new, 0 generated, 4 reused

The address sheet keeps three entry references: empty with the keyboard, invalid with the keyboard, and ready without it. Other combinations change only the text, Save availability or sheet position, and are checked by behavior. Preview wait, read-only, unsupported, actions and the two bookmark dialogs each have their own controls, so each keeps a frame.

Address sheet spacing: 16 units between the buttons and the field, error or progress row above them, in all four address-sheet frames.

## Data Needs

| State ID | Data shown or submitted | Source | Gap |
|---|---|---|---|
| bookmark-panel | Access, selection and enabled block tools | `getItem` → `Item.accessRole`; local editor selection and block catalog | None |
| bookmark-add-empty-keyboard | Blank draft, insertion target, focus and keyboard inset | Local address session, editor selection and operating system IME | Add address session state. |
| bookmark-address-invalid-keyboard | Draft address, validation result, field focus and keyboard inset | Local address session; validation under `web-bookmarks.md#FR-001`; Edit prefill from saved block in `Item.content`; operating system IME | Add local address validation and bookmark decoding. |
| bookmark-address-ready | Trimmed address and insert/update target | Local address session and editor document; existing bookmark identity for Edit | Add bookmark insert/update support in the editor document. |
| bookmark-preview | Validated address, bounded lookup progress, optional title and description | Local preview session and eligible public HTTPS page response | Add preview retrieval and bounded outcomes. No Notes API field is needed. |
| bookmark-card-saved | Ordered block identity, address, display title and optional description | `getItem` → `Item.content`; local document/draft; `createNote` → `CreateNoteRequest.content` and `saveNote` → `SaveNoteRequest.content` | Add bookmark encoding and decoding inside the existing content field. |
| bookmark-actions | Active bookmark, its title and edit permission | Local ordered editor document and `Item.accessRole` | None beyond bookmark decoding. |
| bookmark-delete | Chosen bookmark and confirmation result | Local editor document; resulting content uses the existing note save flow | Add deletion by bookmark identity and history support. |
| bookmark-readonly | Bookmark details and read-only access | `getItem` → `Item.content`, `Item.accessRole` | None beyond bookmark decoding. |
| bookmark-browser-error | Saved address and failed opening result | Local stored bookmark and operating system browser handoff | Add native handoff and failure feedback. |
| bookmark-unsupported | Original content, safe placeholder that cannot be opened | `getItem` → original `Item.content`; local content classification | Add safe bookmark recognition and address validation. |
| bookmark-body-keyboard | Body selection, bookmark content, toolbar and keyboard inset | Local editor document, selection and existing IME integration | None beyond bookmark decoding. |
| bookmark-title-keyboard | Note name, bookmark content and keyboard inset | `getItem` → `Item.name`, `Item.content`; local title draft and operating system IME | None beyond bookmark decoding. |
| bookmark-save-error | Pending bookmark draft and note save result | Android `AndroidDraftStore`, iOS `EditorDraftStore`, and existing `saveNote` result handling | Preserve bookmark content through the existing draft store. |
| bookmark-conflict | Local draft, latest note version and recovery actions | Local draft stores, `saveNote` HTTP 409, and `getItem` → `Item.content`, `Item.version` | Preserve bookmark content in both the draft and saved document. |

- Feasibility: The existing note API already transports ordered editor content through its string `content` field, so the proposed UI needs no new Notes API endpoint or field. The approved preview behavior depends on implementing and verifying public HTTPS eligibility, redirected destinations and the three-second deadline on both platforms. Host-only fallback covers unavailable or ineligible details. Browser return and native keyboard behavior need platform boundary evidence during implementation.

## System Chrome

- Status bar height: 62 dp in the shared review frames. The existing Back and More targets begin below this inset. Platform-native status and navigation chrome are represented for review.
- Dim scrim states: bookmark-add-empty-keyboard, bookmark-address-invalid-keyboard, bookmark-address-ready, bookmark-preview, bookmark-actions, bookmark-delete, bookmark-browser-error, bookmark-save-error.

## IME State Coverage

| Screen | Input tag | Window viewport | Keyboard closed state | Keyboard open state | Dismissed state | Layout policy | Keyboard behavior | Required visible tags |
|---|---|---|---|---|---|---|---|---|
| Bookmark address sheet | bookmark_address | 390x844 | bookmark-address-ready | bookmark-add-empty-keyboard | bookmark-address-ready | resize | sheet-stays-open | bookmark_address; bookmark_cancel; bookmark_save |
| Editor | editor_body | 390x844 | bookmark-card-saved | bookmark-body-keyboard | bookmark-card-saved | resize | screen-toolbar-stays-visible | editor_body; editor_tool_add |
| Editor | editor_title | 390x844 | bookmark-card-saved | bookmark-title-keyboard | bookmark-card-saved | resize | screen-toolbar-dismissed | editor_title |

- For both Add and Edit, check the closed → open → dismissed sequence with an empty, an invalid and a valid address. All three use the sheet references above; the keyboard moves the sheet and does not change its content. On Android and on iOS, enter through Add → Web bookmark and separately through Bookmark actions → Edit. Verify the mode heading, Edit prefill, address and controls above the real IME, and draft retention across keyboard dismissal in both entry journeys.
- Toolbar stays visible (editor_body): The existing note editor keeps its editing tools anchored above the body keyboard.
- Use real safe-area and keyboard insets. Keep sheet actions reachable 12 units above the keyboard. On dismissal, use iOS bottom safe area and Android navigation inset plus 12 per design-system Bottom Buttons. Back with IME raised first dismisses the IME where that platform consumes it. Cancel dismisses the sheet and discards the address draft.

## Interaction and identifiers

| Area | Identifiers and behavior |
|---|---|
| Editor | Existing `editor_back`, `editor_more`, `editor_tool_add`, `editor_title`, `editor_body`, and undo/redo identifiers. The existing catalog panel is `basic_blocks_panel` and its Web bookmark tile is `editor_block_web_bookmark`. |
| Address sheet | `bookmark_address_sheet`, `bookmark_address_heading`, `bookmark_address`, `bookmark_validation`, `bookmark_cancel`, `bookmark_save`, `bookmark_preview_progress`. Label the single-line input “Web address” with URL keyboard traits, auto-capitalization and auto-correction off. Preserve paste and selection. Keep empty Save disabled and expose validation for nonblank invalid text. Associate that feedback with the input. Announce progress once without indicating note sync. Editing is locked during the lookup and Cancel remains enabled. |
| Card | `bookmark_block`, `bookmark_title`, `bookmark_description`, `bookmark_saved_address`, `bookmark_more`, with stable block identity when multiple cards appear. Tapping `bookmark_block` outside `bookmark_more` opens the address. Expose the card as one link named by its title, optional description and saved address, with the action “Open in browser”, followed by `bookmark_more` as a separate 48-unit button. The arrow beside the address is decorative. Expose full saved address to assistive technology even when visual layout wraps or truncates. Apply plain-text rendering, avoid icons as the sole access to an action, and label overflow “Bookmark actions”. |
| Actions | `bookmark_actions_sheet`, `bookmark_actions_heading`, `bookmark_action_edit`, `bookmark_action_delete`. Restore focus to the invoking card on dismiss and trap focus within the active sheet while open. |
| Confirm and feedback | `bookmark_delete_dialog`, `bookmark_delete_cancel`, `bookmark_delete_confirm`, `bookmark_browser_error`, `bookmark_browser_error_ok`. Cancel or outside dismissal keeps the bookmark. The title and described consequence are announced before either action. |
| Existing recovery | Existing Retry and conflict recovery identifiers. Preserve the bookmark in the recovery document and keep the existing draft ownership and permissions. |

## Saved card content fixtures

All four fixtures use `bookmark-card-saved`. The exported reference uses title plus description. Each fixture independently verifies the stored URL, inline position, and opening from the card across save and reopen. When the description is absent, verify that the URL sits directly below the title, the card gets shorter, and the following paragraph moves up. Keep the standard metadata spacing between adjacent rows.

| Fixture | Preview outcome | Expected title | Expected description |
|---|---|---|---|
| `bookmark_card_details` | Usable title and description | Field notes | A short guide to recording observations outdoors. |
| `bookmark_card_title_only` | Usable title only | Field notes | The description row collapses. |
| `bookmark_card_description_only` | Usable description only | guide.example | A short guide to recording observations outdoors. |
| `bookmark_card_host` | Ineligible, failed, empty, offline or timed-out preview | guide.example | The description row collapses. |

## State Details

### UI-01 — bookmark-panel

- Requirements: document-blocks AC-001; note-editor AC-160, AC-162, AC-163, AC-187, AC-188; INV-2
- Entry/exit and selected controls: Choose Add in an editable note and scroll to Advanced blocks. Web bookmark closes the panel and opens the empty address sheet. Add, Back, a body tap or another tool closes the panel with existing behavior.
- Primary content and deterministic values: bookmark_advanced_catalog.
- State controls: Add selected; Code, Web bookmark and Mermaid enabled; Bar chart, Line chart and Pie chart disabled.
- Persistent controls: Back and note More; editor bottom toolbar with access and history controls as applicable.
- Exact copy and interactions: “Advanced blocks”, “Code”, “Web bookmark”, “Mermaid”, “Bar chart”, “Line chart”, “Pie chart”.
- Accessibility/responsive behavior: Use the applicable identifiers and grouping below. Keep targets and text readable through wrapping, growth, or scrolling.
- Visual anchors and icon identities: The existing scrollable two-column panel shows all six Advanced tiles. The globe icon and label have the enabled treatment.
- Design-system exception: None.
- OpenPencil export: inspected at scale 1. Screen States maps the image and source-bound layout.

### UI-03 — bookmark-add-empty-keyboard

- Requirements: web-bookmarks AC-001, AC-002, AC-005, AC-006, AC-008, AC-018; note-editor AC-188; INV-1, INV-2
- Shared scenario checks: dismiss the keyboard with no text → the sheet stays open, the placeholder returns and Save stays disabled.
- Entry/exit and selected controls: Choose Web bookmark in the Advanced blocks panel. Tap the field to focus it. System keyboard dismissal keeps the text and the sheet. Cancel or backing out of the sheet returns to the originating note and discards the draft. In Edit, the saved card retains its position and details. Recreating the sheet in the same edit session restores the draft.
- Primary content and deterministic values: bookmark_add_empty_keyboard.
- State controls: Bookmark address field; Cancel; Save disabled.
- Persistent controls: Originating note and its chrome behind the scrim; background controls are unavailable.
- Exact copy and interactions: “Add web bookmark”. “Web address”, “Cancel”, “Save”. Placeholder “https://example.com”. Save is disabled.
- Accessibility/responsive behavior: Use the applicable identifiers and grouping below. Keep targets and text readable through wrapping, growth, or scrolling.
- Visual anchors and icon identities: A surface sheet with centered heading, labeled address field, and adjoining equal-width Cancel and Save buttons. The focused field and actions stay above the authentic keyboard. The button row ends 12 units above the IME.
- Design-system exception: None.
- OpenPencil export: inspected at scale 1. Screen States maps the image and source-bound layout.

### UI-05 — bookmark-address-invalid-keyboard

- Requirements: web-bookmarks AC-001, AC-002, AC-005, AC-006, AC-008, AC-018; note-editor AC-188; INV-1, INV-2; web-bookmarks AC-004, AC-007
- Shared scenario checks: dismiss the keyboard → the text, error and disabled Save stay. Edit → “Edit web bookmark” heading.
- Entry/exit and selected controls: Start an Add from the Advanced blocks panel, or choose Edit from the saved bookmark actions. Edit opens with the saved address populated. Both modes use this reference with their heading and originating note. Tap the field to focus it. System keyboard dismissal keeps the text and the sheet. Cancel or backing out of the sheet returns to the originating note and discards the draft. In Edit, the saved card retains its position and details. Recreating the sheet in the same edit session restores the draft.
- Primary content and deterministic values: bookmark_address_invalid_keyboard.
- State controls: Bookmark address field; Cancel; Save disabled; validation message.
- Persistent controls: Originating note and its chrome behind the scrim; background controls are unavailable.
- Exact copy and interactions: “Add web bookmark” for Add and “Edit web bookmark” for Edit. “Web address”, “Cancel”, “Save”. Representative value “guide.example/field-notes”. “Enter a valid HTTP or HTTPS address.” is shown below nonblank invalid input. Save is disabled.
- Accessibility/responsive behavior: Use the applicable identifiers and grouping below. Keep targets and text readable through wrapping, growth, or scrolling.
- Visual anchors and icon identities: A surface sheet with centered heading, labeled address field, and adjoining equal-width Cancel and Save buttons. The focused field and actions stay above the authentic keyboard. The button row ends 12 units above the IME.
- Design-system exception: None.
- OpenPencil export: inspected at scale 1. Screen States maps the image and source-bound layout.

### UI-06 — bookmark-address-ready

- Requirements: web-bookmarks AC-001, AC-002, AC-005, AC-006, AC-008, AC-018; note-editor AC-188; INV-1, INV-2; web-bookmarks AC-004, AC-007
- Shared scenario checks: focus the field → the same content and enabled Save sit 12 units above the keyboard. Edit → “Edit web bookmark” heading and the saved address prefilled.
- Entry/exit and selected controls: Start an Add from the Advanced blocks panel, or choose Edit from the saved bookmark actions. Edit opens with the saved address populated. Both modes use this reference with their heading and originating note. The keyboard is hidden. Cancel or backing out of the sheet returns to the originating note and discards the draft. In Edit, the saved card retains its position and details. Recreating the sheet in the same edit session restores the draft.
- Primary content and deterministic values: bookmark_address_ready.
- State controls: Bookmark address field; Cancel; Save enabled.
- Persistent controls: Originating note and its chrome behind the scrim; background controls are unavailable.
- Exact copy and interactions: “Add web bookmark” for Add and “Edit web bookmark” for Edit. “Web address”, “Cancel”, “Save”. Representative value “https://guide.example/field-notes”. Save trims surrounding whitespace. Add inserts after the focused block or appends when no block was focused. Edit updates the existing block in place and retains its details without a lookup when the address is unchanged.
- Accessibility/responsive behavior: Use the applicable identifiers and grouping below. Keep targets and text readable through wrapping, growth, or scrolling.
- Visual anchors and icon identities: A surface sheet with centered heading, labeled address field, and adjoining equal-width Cancel and Save buttons.
- Design-system exception: None.
- OpenPencil export: inspected at scale 1. Screen States maps the image and source-bound layout.

### UI-08 — bookmark-preview

- Requirements: web-bookmarks AC-005, AC-006, AC-007, AC-015, AC-016, AC-017, AC-025, AC-030, AC-031, AC-032; INV-1, INV-3
- Entry/exit and selected controls: Save a new or changed eligible public HTTPS address to enter the bounded wait. In Edit, the original card remains visible behind the sheet until the change commits. Cancel or backing out drops the pending submission and draft and preserves the original card in Edit. A result can commit only in the originating edit session. Repeated submission while waiting cannot start a second lookup or commit.
- Primary content and deterministic values: bookmark_preview_wait.
- State controls: Address read-only during lookup; Cancel; disabled Save with progress.
- Persistent controls: Originating note and its chrome behind the scrim; background controls are unavailable.
- Exact copy and interactions: “Add web bookmark” or “Edit web bookmark”, “Web address”, “Cancel”, “Save” and “Looking up page details…”. The Edit fixture uses changed address “https://guide.example/trail-log”. A completed lookup or three-second deadline closes the sheet and commits one insertion or one in-place update. The note then uses its normal save and sync states.
- Accessibility/responsive behavior: Use the applicable identifiers and grouping below. Keep targets and text readable through wrapping, growth, or scrolling.
- Visual anchors and icon identities: The progress arc and its label sit below the field. Save stays disabled. The keyboard is dismissed when Save starts.
- Design-system exception: None.
- OpenPencil export: inspected at scale 1. Screen States maps the image and source-bound layout.

### UI-09 — bookmark-card-saved

- Requirements: web-bookmarks AC-003, AC-004, AC-005, AC-006, AC-007, AC-013, AC-014, AC-015, AC-016, AC-017, AC-019, AC-020, AC-021, AC-026, AC-027, AC-029, AC-033, AC-034; note-editor AC-040, AC-041; INV-1, INV-2, INV-3
- Entry/exit and selected controls: After saving or reopening a bookmark with any saved metadata outcome in the table below. Add inserts after the focused block or appends when no block was focused. Tapping the card opens the saved address in the browser. The overflow opens bookmark actions. One Undo and Redo restore the whole edit. Adjacent ordinary text edits preserve the card.
- Primary content and deterministic values: bookmark_card_saved.
- State controls: tappable bookmark card; Bookmark actions; bottom toolbar.
- Persistent controls: Back and note More; editor bottom toolbar with access and history controls as applicable.
- Exact copy and interactions: The representative preview shows “Field notes”, “A short guide to recording observations outdoors.”, and “https://guide.example/field-notes”. Returning from the browser restores the same note with its draft. Reopening never fetches details. A late result cannot update the card.
- Accessibility/responsive behavior: Use the applicable identifiers and grouping below. Keep targets and text readable through wrapping, growth, or scrolling.
- Visual anchors and icon identities: One inline card uses the supplied title or falls back to the address host. Show the plain-text description only when present. With no description, collapse that row with no gap, move the URL directly below the title at the normal metadata spacing, and let the next paragraph move up in document flow. Keep the URL on one line, shortened at the end when long, with the small external-link arrow always visible after it. Preserve the globe, URL, arrow and overflow.
- Design-system exception: None.
- OpenPencil export: inspected at scale 1. Screen States maps the image and source-bound layout.

### UI-10 — bookmark-actions

- Requirements: web-bookmarks AC-007, AC-009, AC-012; INV-1, INV-2
- Entry/exit and selected controls: Choose Bookmark actions to open the sheet. Edit opens the populated address editor and Delete opens confirmation. Back or tapping outside dismisses the sheet.
- Primary content and deterministic values: bookmark_actions.
- State controls: Edit; Delete; dismiss sheet.
- Persistent controls: Originating note and its chrome behind the scrim; background controls are unavailable.
- Exact copy and interactions: “Field notes”, “Bookmark options”, “Edit”, “Delete”.
- Accessibility/responsive behavior: Use the applicable identifiers and grouping below. Keep targets and text readable through wrapping, growth, or scrolling.
- Visual anchors and icon identities: White bottom sheet with a centered title and subtitle. Pencil for Edit and error-tinted trash for Delete.
- Design-system exception: None.
- OpenPencil export: inspected at scale 1. Screen States maps the image and source-bound layout.

### UI-11 — bookmark-delete

- Requirements: web-bookmarks AC-012, AC-020; INV-1, INV-2
- Entry/exit and selected controls: Choose Delete in the bookmark actions. Cancel or dismiss to keep the bookmark. Confirm to remove just that bookmark. Undo restores it at its former position.
- Primary content and deterministic values: bookmark_delete_confirm.
- State controls: Cancel; Delete bookmark.
- Persistent controls: Originating note and its chrome behind the scrim; background controls are unavailable.
- Exact copy and interactions: “Delete bookmark?”, “This bookmark will be removed from the note.”, “Cancel”, “Delete”.
- Accessibility/responsive behavior: Use the applicable identifiers and grouping below. Keep targets and text readable through wrapping, growth, or scrolling.
- Visual anchors and icon identities: Centered dialog with the existing editor scrim and destructive confirm treatment.
- Design-system exception: None.
- OpenPencil export: inspected at scale 1. Screen States maps the image and source-bound layout.

### UI-12 — bookmark-readonly

- Requirements: web-bookmarks AC-009, AC-010, AC-029; note-editor AC-029, AC-163; INV-2
- Entry/exit and selected controls: Open a shared read-only note. Tap the card to open the saved address. Edit and delete controls are absent on the card. Back returns through the existing editor navigation.
- Primary content and deterministic values: bookmark_reader.
- State controls: tappable bookmark card; editor editing tools disabled.
- Persistent controls: Back and note More; editor bottom toolbar with access and history controls as applicable.
- Exact copy and interactions: “Read-only”, “Field notes”.
- Accessibility/responsive behavior: Use the applicable identifiers and grouping below. Keep targets and text readable through wrapping, growth, or scrolling.
- Visual anchors and icon identities: The card retains its hierarchy and external-link action, while the editor chrome shows its access status.
- Design-system exception: None.
- OpenPencil export: inspected at scale 1. Screen States maps the image and source-bound layout.

### UI-13 — bookmark-browser-error

- Requirements: web-bookmarks AC-010, AC-011, AC-029; INV-2
- Entry/exit and selected controls: Tap the card when browser handoff fails. Dismiss feedback and return to the same note and bookmark.
- Primary content and deterministic values: bookmark_browser_unavailable.
- State controls: OK button.
- Persistent controls: Originating note and its chrome behind the scrim; background controls are unavailable.
- Exact copy and interactions: “Couldn’t open bookmark”, “The address couldn’t be opened in a browser.”, “OK”.
- Accessibility/responsive behavior: Use the applicable identifiers and grouping below. Keep targets and text readable through wrapping, growth, or scrolling.
- Visual anchors and icon identities: Centered feedback dialog with the preserved card behind it.
- Design-system exception: None.
- OpenPencil export: inspected at scale 1. Screen States maps the image and source-bound layout.

### UI-14 — bookmark-unsupported

- Requirements: web-bookmarks AC-024, AC-028, AC-033; note-editor AC-028, AC-040, AC-041; INV-1, INV-2
- Entry/exit and selected controls: Open a note containing a bookmark whose stored address or data cannot be safely preserved on edit. Continue to render safely readable surrounding content. The invalid address is never an actionable target.
- Primary content and deterministic values: bookmark_invalid_stored_address.
- State controls: Back and existing allowed note actions; all editing tools disabled.
- Persistent controls: Back and note More; editor bottom toolbar with access and history controls as applicable.
- Exact copy and interactions: “Editing unavailable”, “Bookmark unavailable”.
- Accessibility/responsive behavior: Use the applicable identifiers and grouping below. Keep targets and text readable through wrapping, growth, or scrolling.
- Visual anchors and icon identities: Existing protected editor status, with a neutral bookmark placeholder in document order without the arrow, and not tappable.
- Design-system exception: None.
- OpenPencil export: inspected at scale 1. Screen States maps the image and source-bound layout.

### UI-15 — bookmark-body-keyboard

- Requirements: web-bookmarks AC-026; note-editor AC-029, AC-030; INV-1
- Entry/exit and selected controls: Tap the paragraph next to the bookmark and type. Dismissing the IME restores the normal toolbar position and preserves the card.
- Primary content and deterministic values: bookmark_body_ime.
- State controls: Focused body and bottom toolbar directly above the keyboard; bookmark card and Bookmark actions in document flow.
- Persistent controls: Back and note More; editor bottom toolbar with access and history controls as applicable.
- Exact copy and interactions: “Reference for our next field visit.” remains editable. The bookmark is excluded from ordinary text edits.
- Accessibility/responsive behavior: Use the applicable identifiers and grouping below. Keep targets and text readable through wrapping, growth, or scrolling.
- Visual anchors and icon identities: Caret in the surrounding paragraph and bookmark card above the toolbar and authentic keyboard.
- Design-system exception: None.
- Design reference: reuse the approved `editor-blocks-keyboard` frame (0:16047) in `UX/NotesApp.fig`. It shows no bookmark; verify the card in this state by behavior and layout tests. Exported at scale 1 from the approved frame.

### UI-16 — bookmark-title-keyboard

- Requirements: note-editor AC-030, AC-040; INV-1
- Entry/exit and selected controls: Tap the note title and type. Dismissing the IME restores the toolbar and preserves the card.
- Primary content and deterministic values: bookmark_title_ime.
- State controls: Focused note title; editor tools hidden.
- Persistent controls: Back and note More; editor bottom toolbar with access and history controls as applicable.
- Exact copy and interactions: “Field journal” is the title fixture.
- Accessibility/responsive behavior: Use the applicable identifiers and grouping below. Keep targets and text readable through wrapping, growth, or scrolling.
- Visual anchors and icon identities: Title caret and card remain visible above the authentic keyboard, with the toolbar hidden.
- Design-system exception: None.
- Design reference: reuse the approved `editor-title-kb` frame (0:14348) in `UX/NotesApp.fig`. It shows no bookmark; verify the card in this state by behavior and layout tests. Exported at scale 1 from the approved frame.

### UI-17 — bookmark-save-error

- Requirements: web-bookmarks AC-022, AC-029; INV-1
- Entry/exit and selected controls: The existing note save flow fails after a bookmark edit. Retry retains the same pending card. Unknown outcome uses existing recovery.
- Primary content and deterministic values: bookmark_note_save_error.
- State controls: Retry; existing note navigation, editing and card actions.
- Persistent controls: Back and note More; editor bottom toolbar with access and history controls as applicable.
- Exact copy and interactions: “Couldn’t save changes”, “Your draft is kept.”, “Retry”.
- Accessibility/responsive behavior: Use the applicable identifiers and grouping below. Keep targets and text readable through wrapping, growth, or scrolling.
- Visual anchors and icon identities: The existing failure dialog appears over the note, and the bookmark remains inline.
- Design-system exception: None.
- Design reference: reuse the approved `editor-save-error` frame (0:11820) in `UX/NotesApp.fig`. It shows no bookmark; verify the card in this state by behavior and layout tests. Exported at scale 1 from the approved frame.

### UI-18 — bookmark-conflict

- Requirements: web-bookmarks AC-021, AC-023; INV-1, INV-2
- Entry/exit and selected controls: View a draft after a conflict. The draft retains its bookmark details and surrounding content. Use the existing recovery actions to copy the draft or view the latest saved version.
- Primary content and deterministic values: bookmark_conflict_draft.
- State controls: Back and existing conflict recovery actions; bookmark visible in draft.
- Persistent controls: Existing conflict-draft header and recovery actions.
- Exact copy and interactions: “Your draft”, “Copy”, “View latest”.
- Accessibility/responsive behavior: Use the applicable identifiers and grouping below. Keep targets and text readable through wrapping, growth, or scrolling.
- Visual anchors and icon identities: The card appears in the recovery document, and existing conflict actions remain below it.
- Design-system exception: None.
- Design reference: reuse the approved `editor-conflict-draft-formatted` frame (0:13962) in `UX/NotesApp.fig`. It shows no bookmark; verify the card in this state by behavior and layout tests. Exported at scale 1 from the approved frame.

## Planning Handoff

State IDs and fixtures above identify conformance captures at 390×844 (Android and iOS). Native IME open/dismiss and external-browser handoff require on-device evidence on each platform. Follow the existing shared design system for larger fonts, narrow widths, landscape, tablets and RTL.

- `INV-1` retains its tests for ordered content, history, pending drafts, retries, conflict recovery and unsupported data. The existing editor recovery surfaces cover their distinct visible outcomes.
- `INV-2` retains its tests for read-only access, address validation, opening only on a card tap, browser return and access loss during preview. Access loss cannot apply an edit to a different note or account.
- `INV-3` retains its tests for preview eligibility, redirected destinations, request privacy, the deadline and late results. Request privacy is verified at the request and diagnostics boundary. Eligible, ineligible and failed preview outcomes do not need separate saved-card frames.
