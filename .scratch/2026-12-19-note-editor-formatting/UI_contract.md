# UI Contract — Note editor formatting toolbar

**Project design system**: `docs/product/design_system.md`
**Related spec**: `intent.md` and `specs/note-editor.md` in this workspace
**Reference status**: Approved — user, 2026-12-19 (design, state IDs, shared iPhone keyboard asset, icons, plain-fill reduced-motion look, and the nine-tool 40x48 touch-target exception requested)

## Research Decisions

- Existing runtime and design inspected: delivered contract `.scratch/2026-12-13-note-editor/UI_contract.md` (unedited history), `UX/NotesApp.fig` frames `editor-ready` (0:11616), `editor-readonly` (0:11893), `editor-unsupported` (0:11962), `editor-conflict-draft` (0:12037), `editor-draft-write-error` (0:13138), the approved row "Note Edit - Text Format" (0:363) and the loading design `note-reader-loading` (0:3464), all read through exports; Android `HomeScreen.kt` (`HomeLoading`) and iOS `HomeScreen.swift` (`folderSkeletons`) for the shimmer sweep and reduced-motion behavior.
- Revision (2026-12-19, after the user re-approved the amended `intent.md` and `specs/note-editor.md`): the skeleton gets a plain title bar (Q15, AC-084, AC-106); "Read-only" and "Editing unavailable" are top-bar statuses with an icon, not banners (Q16, FR-025, AC-107 to AC-109; A19, A20; AC-097 retired), so the delivered inline-banner frames `editor-readonly` and `editor-unsupported` are no longer used by this change and their delivered originals stay untouched in the file; the inline banner remains only for "Draft not saved locally" with Retry (FR-026); each keyboard-open state is one shared frame for both platforms.
- Product questions resolved before design: `intent.md` A12 (banner versus dialogs), A13 (announcements), A14 (status copy "Saving…" and "Pending sync"), A15 (More stays, no title placeholder text), A19 (status copy), A20 (precedence), AC-098 (Retry on both platforms). The user approved the amended `intent.md` and `specs/note-editor.md` on 2026-12-19.
- Editable input inventory: `editor_title` and `editor_body` on both platforms; each has closed, keyboard-open (one shared frame with the keyboard image) and dismissed states in `## IME State Coverage`. The conflict draft is selectable for copying and not editable. Read-only and unsupported notes have no editable input and no keyboard state.
- Interactive identifiers: `editor_back`, `editor_more`, `editor_sync_status` (noninteractive text; it carries "Saving…", "Pending sync", "Read-only" and "Editing unavailable", one at a time), `editor_draft_banner`, `editor_retry`, `editor_loading_skeleton`, `editor_tool_<action>` (add, format, checklist, link, mention, comment, smile, undo, redo), `editor_format_body`, `editor_format_bold`, `editor_format_italic`, `editor_format_underline`, `editor_format_strike`, `editor_format_link`, `editor_format_code`, `editor_format_formula`, `editor_format_collapse`, `editor_copy_draft`, `editor_view_latest`.
- Design-system exceptions: Requested, not yet approved — see "Touch targets of the toolbar and format row" below and report question 2. Everything else uses design-system tokens only (`primary`, `background`, `surface`, `textPrimary`, `textSecondary`, `neutralFill`, `accentPurple`, `error`, `onPrimary`).
- Reused registered components: none applies (the registry holds only sheet components). The shared shimmer is proposed as a new entry (see Component Registry Proposal).
- Supersedes for this change: the status-above-the-title frames `editor-ready`, `editor-new`, `editor-pending-sync`, `editor-new-pending-sync`, the loading frame `editor-loading`, and the inline-banner read-only and unsupported frames of the delivered contract. Other delivered frames (load error, save error, draft write error dialogs, conflict dialogs, More, Rename, Move) are unchanged and not repeated; their top bars show no passive status (AC-095, AC-100).
- Slice mapping: US-1 = UI-01 to UI-13 (skeleton, top-bar statuses, draft banner, keyboard with the title focused; all toolbars disabled, as delivered); US-2 = UI-14 to UI-23 (formatting); US-3 = UI-24 to UI-26 (history). Frames of a later slice never show a control an earlier slice has not enabled: editor-toolbar-format and all US-2 frames show Undo and Redo disabled.
- Touch targets of the toolbar and format row: the delivered rail uses 36 wide tiles. Format, Undo and Redo become enabled, so the 48 x 48 minimum applies. Nine controls cannot be 48 wide inside the 358 rail or in the approved format row, so the design keeps the approved compact rows with a touch target of about 40 x 48 (full row height, half the gap each side). This needs the user's approval as a design-system exception (question 2); the recommendation is to approve it, because the alternative is a scrolling toolbar that hides Undo, Redo and the inline code mark.
- Keyboard asset: one authentic asset for both platforms, `docs/product/reference_components/iPhone 16/keyboard_light.png`, scaled to the 390 frame width (305.9 high) at the same full-window 390x844 viewport, docked at the bottom, in a layer named `system-ime`. It is a reference image, not app UI. The Android keyboard has another height at runtime; the IME Production Boundary tests verify the required tags relative to the real keyboard's top edge on each platform.

## Screen States

Design source is a new candidate, `UX/NotesApp.note-editor-formatting-candidate.fig`, a copy of `UX/NotesApp.fig` with every original record preserved and only new top-level frames added; it is not promoted. Frames sit below the existing artboards in the candidate. All states are shared by Android and iOS; the keyboard-open states are single shared frames.

| Platform | Screen | State ID | Design source | Design node ID | Design node role | Design image | Viewport | Required regions | State controls | Reused components | Runtime fixture | Plan stage |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| both | Editor | editor-skeleton-shimmer | UX/NotesApp.note-editor-formatting-candidate.fig | 0:14200 | screen-frame | design/mockup_editor-skeleton-shimmer.png | 390x844 | primary-content; state-controls; persistent-controls; progress | `editor_back`; `editor_more` (visible, inert while loading); `editor_loading_skeleton` (title bar and seven body lines with shimmer); no title text, no label, no toolbar | None — the shared shimmer is a new registry entry proposed below and registered at Stage 3 | fixture-editor-skeleton-shimmer | UI-01 |
| both | Editor | editor-skeleton-static | UX/NotesApp.note-editor-formatting-candidate.fig | 0:14220 | screen-frame | design/mockup_editor-skeleton-static.png | 390x844 | primary-content; state-controls; persistent-controls; progress | `editor_back`; `editor_more` (visible, inert); `editor_loading_skeleton` (title bar and seven body lines without motion) | None — the shared shimmer is a new registry entry proposed below and registered at Stage 3 | fixture-editor-skeleton-static | UI-02 |
| both | Editor | editor-status-saving | UX/NotesApp.note-editor-formatting-candidate.fig | 0:13529 | screen-frame | design/mockup_editor-status-saving.png | 390x844 | primary-content; state-controls; persistent-controls; status | `editor_back`; `editor_sync_status` ("Saving…" with sync icon); `editor_more`; `editor_title`; `editor_body`; disabled bottom toolbar (all nine tools disabled) | None — no registered common component applies | fixture-editor-status-saving | UI-03 |
| both | Editor | editor-status-pending | UX/NotesApp.note-editor-formatting-candidate.fig | 0:13584 | screen-frame | design/mockup_editor-status-pending.png | 390x844 | primary-content; state-controls; persistent-controls; status | `editor_back`; `editor_sync_status` ("Pending sync" with clock icon); `editor_more`; `editor_title`; `editor_body`; disabled bottom toolbar (all nine tools disabled) | None — no registered common component applies | fixture-editor-status-pending | UI-04 |
| both | Editor | editor-status-none | UX/NotesApp.note-editor-formatting-candidate.fig | 0:14151 | screen-frame | design/mockup_editor-status-none.png | 390x844 | primary-content; state-controls; persistent-controls; status | `editor_back`; `editor_more`; `editor_title`; `editor_body`; disabled bottom toolbar (all nine tools disabled); no status | None — no registered common component applies | fixture-editor-status-none | UI-05 |
| both | Editor | editor-status-truncated | UX/NotesApp.note-editor-formatting-candidate.fig | 0:14696 | screen-frame | design/mockup_editor-status-truncated.png | 390x844 | primary-content; state-controls; persistent-controls; status | `editor_back`; `editor_sync_status` (long-text test cut with an ellipsis; copy is not product copy); `editor_more`; `editor_title`; `editor_body`; disabled bottom toolbar (all nine tools disabled) | None — no registered common component applies | fixture-editor-status-truncated | UI-06 |
| both | Editor | editor-new-status-pending | UX/NotesApp.note-editor-formatting-candidate.fig | 0:14098 | screen-frame | design/mockup_editor-new-status-pending.png | 390x844 | primary-content; state-controls; persistent-controls; status | `editor_back`; `editor_sync_status` ("Pending sync"); `editor_more`; empty `editor_title`; empty `editor_body`; disabled bottom toolbar (all nine tools disabled) | None — no registered common component applies | fixture-editor-new-status-pending | UI-07 |
| both | Editor | editor-status-readonly | UX/NotesApp.note-editor-formatting-candidate.fig | 0:14240 | screen-frame | design/mockup_editor-status-readonly.png | 390x844 | primary-content; state-controls; persistent-controls; status | `editor_back`; `editor_sync_status` ("Read-only" with lock icon, plain text); `editor_more`; read-only `editor_title`; read-only `editor_body`; disabled bottom toolbar (all nine tools disabled) | None — no registered common component applies | fixture-editor-status-readonly | UI-08 |
| both | Editor | editor-status-unsupported | UX/NotesApp.note-editor-formatting-candidate.fig | 0:14295 | screen-frame | design/mockup_editor-status-unsupported.png | 390x844 | primary-content; state-controls; persistent-controls; status | `editor_back`; `editor_sync_status` ("Editing unavailable" with circle-slash icon, plain text); `editor_more`; read-only `editor_title`; read-only `editor_body` (original content preserved); disabled bottom toolbar (all nine tools disabled) | None — no registered common component applies | fixture-editor-status-unsupported | UI-09 |
| both | Editor | editor-draft-banner | UX/NotesApp.note-editor-formatting-candidate.fig | 0:13637 | screen-frame | design/mockup_editor-draft-banner.png | 390x844 | primary-content; state-controls; persistent-controls; banner | `editor_back`; `editor_more`; `editor_draft_banner` with `editor_retry`; `editor_title`; `editor_body`; disabled bottom toolbar (all nine tools disabled) | None — no registered common component applies | fixture-editor-draft-banner | UI-10 |
| both | Editor | editor-title-kb | UX/NotesApp.note-editor-formatting-candidate.fig | 0:14348 | screen-frame | design/mockup_editor-title-kb.png | 390x844 | primary-content; state-controls; persistent-controls; keyboard-open; system-ime | `editor_back`; `editor_sync_status` ("Pending sync"); `editor_more`; focused `editor_title` with caret; `editor_body`; bottom toolbar dismissed; shared keyboard image | None — no registered common component applies | fixture-editor-title-kb | UI-11 |
| both | Editor | editor-body-kb-dismissed | UX/NotesApp.note-editor-formatting-candidate.fig | 0:14370 | screen-frame | design/mockup_editor-body-kb-dismissed.png | 390x844 | primary-content; state-controls; persistent-controls; keyboard-open; system-ime | `editor_back`; `editor_sync_status` ("Pending sync"); `editor_more`; `editor_title`; focused `editor_body` with caret; bottom toolbar dismissed; the shared keyboard image (`system-ime`) | None — no registered common component applies | fixture-editor-body-kb-dismissed | UI-12 |
| both | Editor | editor-draft-banner-kb | UX/NotesApp.note-editor-formatting-candidate.fig | 0:14392 | screen-frame | design/mockup_editor-draft-banner-kb.png | 390x844 | primary-content; state-controls; persistent-controls; keyboard-open; system-ime | `editor_back`; `editor_more`; `editor_draft_banner` with `editor_retry`; `editor_title`; focused `editor_body`; bottom toolbar dismissed (US-1 behavior); the shared keyboard image (`system-ime`) | None — no registered common component applies | fixture-editor-draft-banner-kb | UI-13 |
| both | Editor | editor-toolbar-format | UX/NotesApp.note-editor-formatting-candidate.fig | 0:13696 | screen-frame | design/mockup_editor-toolbar-format.png | 390x844 | primary-content; state-controls; persistent-controls; toolbar | `editor_back`; `editor_sync_status`; `editor_more`; `editor_title`; `editor_body`; bottom toolbar (Format enabled; Add, Checklist, Link, Mention, Comment, Smile disabled; Undo and Redo disabled) | None — no registered common component applies | fixture-editor-toolbar-format | UI-14 |
| both | Editor | editor-format-row-cursor | UX/NotesApp.note-editor-formatting-candidate.fig | 0:13749 | screen-frame | design/mockup_editor-format-row-cursor.png | 390x844 | primary-content; state-controls; persistent-controls; toolbar | `editor_back`; `editor_sync_status`; `editor_more`; `editor_title`; `editor_body` with caret; bottom format row (Body, bold, italic, underline, strikethrough, link and formula disabled, inline code, collapse), no mark active | None — no registered common component applies | fixture-editor-format-row-cursor | UI-15 |
| both | Editor | editor-format-row-bold-cursor | UX/NotesApp.note-editor-formatting-candidate.fig | 0:13800 | screen-frame | design/mockup_editor-format-row-bold-cursor.png | 390x844 | primary-content; state-controls; persistent-controls; toolbar | `editor_back`; `editor_sync_status`; `editor_more`; `editor_title`; `editor_body` with caret in bold text; bottom format row with bold active | None — no registered common component applies | fixture-editor-format-row-bold-cursor | UI-16 |
| both | Editor | editor-format-row-selection | UX/NotesApp.note-editor-formatting-candidate.fig | 0:13851 | screen-frame | design/mockup_editor-format-row-selection.png | 390x844 | primary-content; state-controls; persistent-controls; toolbar | `editor_back`; `editor_sync_status`; `editor_more`; `editor_title`; `editor_body` with selected word updated (underlined) and handles; bottom format row with underline active | None — no registered common component applies | fixture-editor-format-row-selection | UI-17 |
| both | Editor | editor-format-row-disabled | UX/NotesApp.note-editor-formatting-candidate.fig | 0:14420 | screen-frame | design/mockup_editor-format-row-disabled.png | 390x844 | primary-content; state-controls; persistent-controls; toolbar | `editor_back`; `editor_sync_status` ("Read-only" with lock icon); `editor_more`; `editor_title`; `editor_body` read-only; bottom format row with every control disabled | None — no registered common component applies | fixture-editor-format-row-disabled | UI-18 |
| both | Editor | editor-formatted-body | UX/NotesApp.note-editor-formatting-candidate.fig | 0:13906 | screen-frame | design/mockup_editor-formatted-body.png | 390x844 | primary-content; state-controls; persistent-controls; toolbar | `editor_back`; `editor_sync_status`; `editor_more`; `editor_title`; `editor_body` formatted; bottom toolbar (Format enabled; Add, Checklist, Link, Mention, Comment, Smile disabled; Undo and Redo disabled) | None — no registered common component applies | fixture-editor-formatted-body | UI-19 |
| both | Editor | editor-conflict-draft-formatted | UX/NotesApp.note-editor-formatting-candidate.fig | 0:13962 | screen-frame | design/mockup_editor-conflict-draft-formatted.png | 390x844 | primary-content; state-controls; persistent-controls; draft | `editor_back`; `editor_more`; Your draft label; formatted read-only draft; `editor_copy_draft`; `editor_view_latest` | None — no registered common component applies | fixture-editor-conflict-draft-formatted | UI-20 |
| both | Editor | editor-body-kb-toolbar | UX/NotesApp.note-editor-formatting-candidate.fig | 0:14472 | screen-frame | design/mockup_editor-body-kb-toolbar.png | 390x844 | primary-content; state-controls; persistent-controls; keyboard-open; system-ime | `editor_back`; `editor_sync_status`; `editor_more`; `editor_title`; focused `editor_body` with caret; bottom toolbar (Format enabled; Add, Checklist, Link, Mention, Comment, Smile disabled; Undo and Redo disabled) directly above the shared keyboard image (`system-ime`) | None — no registered common component applies | fixture-editor-body-kb-toolbar | UI-21 |
| both | Editor | editor-format-kb-cursor | UX/NotesApp.note-editor-formatting-candidate.fig | 0:14530 | screen-frame | design/mockup_editor-format-kb-cursor.png | 390x844 | primary-content; state-controls; persistent-controls; keyboard-open; system-ime | `editor_back`; `editor_sync_status`; `editor_more`; `editor_title`; focused `editor_body` with caret; bottom format row directly above the shared keyboard image (`system-ime`), no mark active | None — no registered common component applies | fixture-editor-format-kb-cursor | UI-22 |
| both | Editor | editor-format-kb-selection | UX/NotesApp.note-editor-formatting-candidate.fig | 0:14582 | screen-frame | design/mockup_editor-format-kb-selection.png | 390x844 | primary-content; state-controls; persistent-controls; keyboard-open; system-ime | `editor_back`; `editor_sync_status`; `editor_more`; `editor_title`; focused `editor_body` with selection on roadmap (bold); bottom format row with bold active, directly above the shared keyboard image (`system-ime`) | None — no registered common component applies | fixture-editor-format-kb-selection | UI-23 |
| both | Editor | editor-history-undo | UX/NotesApp.note-editor-formatting-candidate.fig | 0:13986 | screen-frame | design/mockup_editor-history-undo.png | 390x844 | primary-content; state-controls; persistent-controls; toolbar | `editor_back`; `editor_sync_status`; `editor_more`; `editor_title`; `editor_body`; bottom toolbar (Format and Undo enabled; Redo and the six other tools disabled) | None — no registered common component applies | fixture-editor-history-undo | UI-24 |
| both | Editor | editor-history-undo-redo | UX/NotesApp.note-editor-formatting-candidate.fig | 0:14042 | screen-frame | design/mockup_editor-history-undo-redo.png | 390x844 | primary-content; state-controls; persistent-controls; toolbar | `editor_back`; `editor_sync_status`; `editor_more`; `editor_title`; `editor_body`; bottom toolbar (Format, Undo and Redo enabled; the six other tools disabled) | None — no registered common component applies | fixture-editor-history-undo-redo | UI-25 |
| both | Editor | editor-history-kb | UX/NotesApp.note-editor-formatting-candidate.fig | 0:14638 | screen-frame | design/mockup_editor-history-kb.png | 390x844 | primary-content; state-controls; persistent-controls; keyboard-open; system-ime | `editor_back`; `editor_sync_status`; `editor_more`; `editor_title`; focused `editor_body` with caret; bottom toolbar (Format, Undo, Redo enabled) directly above the shared keyboard image (`system-ime`) | None — no registered common component applies | fixture-editor-history-kb | UI-26 |

## Variant States

| State ID | Base state | Changes |
|---|---|---|
| editor-status-none | editor-status-pending | hide editor_sync_status |
| editor-status-truncated | editor-status-pending | text statusText=Long-text test, not product copy: this wording only shows the one-line ellipsis cut |
| editor-new-status-pending | editor-status-pending | text docTitle=Untitled note; text para=Start writing |

## Component Registry Proposal

- **Shared shimmer** (new; Pending until Stage 3 registers it in `docs/product/design_system.md` and both platform registries, which this stage does not edit): one component per platform that draws a loading placeholder fill with a diagonal highlight sweep (Home today: 1.4 s Android, 1.5 s iOS linear repeat) and its static look when motion is reduced; reused by the Home folder strip (appearance unchanged, AC-104) and the editor skeleton (neutral fill #E6EAF2 with a `surface` highlight; body lines 14 high with 7 corners, title bar 28 high with 8 corners). Required test identifier: caller supplies it (`editor_loading_skeleton` for the editor). Android composable and iOS view names are decided in the implementation plan.

## System Chrome

- Status bar height: 62 dp, taken from the design frames' first content row.
- Dim scrim states: None (the dialogs of the save-failure, draft-write-failure and conflict states are unchanged from the delivered contract and not redrawn here).

## IME State Coverage

Closed, open and dismissed states use the full-window 390x844 viewport. Each keyboard-open state is one frame shared by Android and iOS: it includes the one keyboard image (`system-ime`) scaled to the frame width, and the Android and iOS rows below point at the same shared states. The dismissed state reuses the closed state. Required tag positions in open states are relative to the top edge of the real keyboard on each platform, so the check does not depend on the asset's height.

| Platform | Screen | Input tag | Window viewport | Keyboard closed state | Keyboard open state | Dismissed state | Layout policy | Keyboard behavior | Required visible tags |
|---|---|---|---|---|---|---|---|---|---|
| android | Editor | editor_title | 390x844 | editor-status-pending | editor-title-kb | editor-status-pending | resize | screen-toolbar-dismissed | editor_title; editor_sync_status; editor_back |
| android | Editor | editor_body | 390x844 | editor-toolbar-format | editor-body-kb-toolbar | editor-toolbar-format | resize | screen-toolbar-stays-visible | editor_body; editor_sync_status; editor_back; editor_tool_format; editor_tool_undo; editor_tool_redo |
| ios | Editor | editor_title | 390x844 | editor-status-pending | editor-title-kb | editor-status-pending | resize | screen-toolbar-dismissed | editor_title; editor_sync_status; editor_back |
| ios | Editor | editor_body | 390x844 | editor-toolbar-format | editor-body-kb-toolbar | editor-toolbar-format | resize | screen-toolbar-stays-visible | editor_body; editor_sync_status; editor_back; editor_tool_format; editor_tool_undo; editor_tool_redo |

- Toolbar stays visible (editor_body): the toolbar or the format row stays directly above the keyboard while the body is edited because formatting and Undo are used mid-typing (FR-017 AC-030); it is dismissed only when the title is focused.
- The title keeps `screen-toolbar-dismissed` (A6). Extra open states for a banner (editor-draft-banner-kb) and the transitional US-1 body state (editor-body-kb-dismissed, valid until US-2) are listed in Screen States for their slices; they are not the final input rows above. Format and history keyboard states (editor-format-kb-cursor, editor-format-kb-selection, editor-history-kb) belong to US-2 and US-3.
- The IME Production Boundary tests still open the real keyboard for both fields on both platforms.

## State Details

### UI-01 — editor-skeleton-shimmer

- Requirements: note-editor FR-012 AC-084, AC-086, AC-087, AC-088, AC-106; FR-027 AC-103.
- Entry/exit and selected controls: Enter when a note starts loading; exit when the note or its error replaces it (editor-load-error keeps its delivered design with Retry); Back returns to the origin.
- Primary content and deterministic values: In the content area below the top bar, one plain title bar above seven body lines (no text anywhere). Title bar 150 x 28 with 8 corners, 28 below the top bar, narrower than every body line (the shortest is 208) and taller than a body line. Body lines 14 high with 7 corners in two paragraphs (four lines, then three), 20 below the title bar, lines of 100/90/95/58 and 79/100/69 percent of the 358 content width, 16 side insets. All blocks `neutralFill` #E6EAF2; a soft `surface` highlight crosses the title bar and the lines diagonally as one shared sweep (frozen mid-sweep in this frame). The body lines follow the approved `note-reader-loading` design; the title bar is a deliberate addition (Q15). No ring, no label, no title or body field.
- State controls: `editor_back`; `editor_more` (visible, inert while loading); `editor_loading_skeleton` (title bar and seven body lines with shimmer); no title text, no label, no toolbar.
- Persistent controls: Back and More at the top bar edges, as in every editor state; no toolbar or format row while loading.
- Exact copy and interactions: No visible text. Screen readers hear "Loading note…" once; the title bar and line blocks are hidden from the reader; Back is read with its label. No real title is shown early (AC-106). Android reduced motion keeps this frame's fixed highlight (Home's static look today, assumption A16).
- Accessibility/responsive behavior: Skeleton is not focusable; Back keeps its 48 x 48 target; the title bar and lines stay inside the content width and safe areas and mirror in RTL (AC-088). Labels are localized with stable test identifiers; text scales; the status and banners wrap or truncate as specified; RTL mirrors Back, More and the skeleton.
- Visual anchors and icon identities: Back chevron and More ellipsis exactly as editor-status-pending; blocks start at x 16; the highlight is a diagonal band about 210 wide across the title bar and all seven lines.
- Design-system exception: None
- Pen export check: Candidate frame rendered and viewed; no missing glyphs; icon identities checked.

### UI-02 — editor-skeleton-static

- Requirements: note-editor FR-012 AC-085, AC-084; FR-027 AC-105.
- Entry/exit and selected controls: Same entry and exit as editor-skeleton-shimmer, shown when the operating system reduces motion (iOS Reduce Motion; Android animators off).
- Primary content and deterministic values: The same title bar and seven lines in the plain `neutralFill` #E6EAF2, no highlight and no motion (the iOS static look; see the Android question in the report).
- State controls: `editor_back`; `editor_more` (visible, inert); `editor_loading_skeleton` (title bar and seven body lines without motion).
- Persistent controls: Back and More at the top bar edges, as in every editor state; no toolbar or format row while loading.
- Exact copy and interactions: No visible text; announcement as editor-skeleton-shimmer.
- Accessibility/responsive behavior: The setting is read when the skeleton appears (A17). Labels are localized with stable test identifiers; text scales; the status and banners wrap or truncate as specified; RTL mirrors Back, More and the skeleton. Touch targets 48 x 48.
- Visual anchors and icon identities: Identical geometry to editor-skeleton-shimmer, title bar included; only the fill differs.
- Design-system exception: None
- Pen export check: Candidate frame rendered and viewed; no missing glyphs; icon identities checked.

### UI-03 — editor-status-saving

- Requirements: note-editor FR-025 AC-090, AC-091, AC-093, AC-096; FR-015 AC-022.
- Entry/exit and selected controls: Entered while a local draft write is in progress after an edit; moves to editor-status-pending when the write is stored, or to editor-draft-banner when it fails.
- Primary content and deterministic values: Meeting notes / Discuss roadmap for the next release. Confirm priorities and share the updated timeline. The status sits between Back and More.
- State controls: `editor_back`; `editor_sync_status` ("Saving…" with sync icon); `editor_more`; `editor_title`; `editor_body`; disabled bottom toolbar (all nine tools disabled).
- Persistent controls: Back and More at the top bar edges; the toolbar or format row as listed in State controls.
- Exact copy and interactions: Top bar text "Saving…" with a 16 sync icon (two circular arrows) in `textSecondary`, one line, 13 medium. Not announced by screen readers (A13).
- Accessibility/responsive behavior: The status is plain text, not a control; it has no touch target. Labels are localized with stable test identifiers; text scales; the status and banners wrap or truncate as specified; RTL mirrors Back, More and the skeleton. Touch targets 48 high; the toolbar and row use the compact width exception (question 2).
- Visual anchors and icon identities: Back (48 x 48 at the left), status (fills the space between), More (48 x 48 at the right); title and body positions equal editor-status-none, so nothing moves when the status appears.
- Design-system exception: None
- Pen export check: Candidate frame rendered and viewed; no missing glyphs; icon identities checked.

### UI-04 — editor-status-pending

- Requirements: note-editor FR-025 AC-090–AC-094, AC-096; FR-015 AC-089.
- Entry/exit and selected controls: Entered once the draft is durably stored on this device with sync pending; leaves when a banner or dialog applies (AC-100), when the note becomes read-only ("Read-only" replaces it, AC-108), or when the note is saved to the service.
- Primary content and deterministic values: Meeting notes / Discuss roadmap for the next release. Confirm priorities and share the updated timeline.
- State controls: `editor_back`; `editor_sync_status` ("Pending sync" with clock icon); `editor_more`; `editor_title`; `editor_body`; disabled bottom toolbar (all nine tools disabled).
- Persistent controls: Back and More at the top bar edges; the toolbar or format row as listed in State controls.
- Exact copy and interactions: Top bar text "Pending sync" with a 16 clock icon in `textSecondary`, one line, 13 medium. The accessibility label is "Saved on this device, pending sync", announced politely once when reached.
- Accessibility/responsive behavior: Exposed as plain text named by its full wording in the reading order between Back and More; a polite live region on Android and a polite announcement on iOS. Labels are localized with stable test identifiers; text scales; the status and banners wrap or truncate as specified; RTL mirrors Back, More and the skeleton. Touch targets 48 high; the toolbar and row use the compact width exception (question 2).
- Visual anchors and icon identities: Same geometry as editor-status-saving; the clock icon replaces the sync icon.
- Design-system exception: None
- Pen export check: Candidate frame rendered and viewed; no missing glyphs; icon identities checked.

### UI-05 — editor-status-none

- Requirements: note-editor FR-025 AC-095.
- Entry/exit and selected controls: Shown when no edit has been made on an editable note, and while loading has failed or conflict recovery is shown. A read-only or unsupported note shows its own status (editor-status-readonly, editor-status-unsupported).
- Primary content and deterministic values: Meeting notes / Discuss roadmap for the next release. Confirm priorities and share the updated timeline.
- State controls: `editor_back`; `editor_more`; `editor_title`; `editor_body`; disabled bottom toolbar (all nine tools disabled); no status.
- Persistent controls: Back and More at the top bar edges; the toolbar or format row as listed in State controls.
- Exact copy and interactions: The top bar shows only Back and More; nothing is rendered between them.
- Accessibility/responsive behavior: No announcement. Labels are localized with stable test identifiers; text scales; the status and banners wrap or truncate as specified; RTL mirrors Back, More and the skeleton. Touch targets 48 high; the toolbar and row use the compact width exception (question 2).
- Visual anchors and icon identities: Back and More stay at the edges with the status removed; title and body positions equal editor-status-pending.
- Design-system exception: None
- Pen export check: Candidate frame rendered and viewed; no missing glyphs; icon identities checked.

### UI-06 — editor-status-truncated

- Requirements: note-editor FR-025 AC-092.
- Entry/exit and selected controls: A long translation, a large text size or a narrow screen makes the status text longer than the space between Back and More.
- Primary content and deterministic values: Meeting notes / Discuss roadmap for the next release. Confirm priorities and share the updated timeline.
- State controls: `editor_back`; `editor_sync_status` (long-text test cut with an ellipsis; copy is not product copy); `editor_more`; `editor_title`; `editor_body`; disabled bottom toolbar (all nine tools disabled).
- Persistent controls: Back and More at the top bar edges; the toolbar or format row as listed in State controls.
- Exact copy and interactions: Status text on one line cut with an ellipsis before More; it never wraps or overlaps Back or More. This frame is a long-text test only: its wording ("Long-text test, not product copy: …") is not product copy and is replaced by the real translation at runtime; the screen reader still reads the full wording.
- Accessibility/responsive behavior: Full text is the accessibility label. Labels are localized with stable test identifiers; text scales; the status and banners wrap or truncate as specified; RTL mirrors Back, More and the skeleton. Touch targets 48 high; the toolbar and row use the compact width exception (question 2).
- Visual anchors and icon identities: The status area keeps its 48 high row; Back and More do not shift.
- Design-system exception: None
- Pen export check: Candidate frame rendered and viewed; no missing glyphs; icon identities checked.

### UI-07 — editor-new-status-pending

- Requirements: note-editor FR-013 AC-015–AC-017; FR-025 AC-090.
- Entry/exit and selected controls: A new note after its first nonblank edit has been stored locally.
- Primary content and deterministic values: Untitled note / Start writing (placeholders), status Pending sync.
- State controls: `editor_back`; `editor_sync_status` ("Pending sync"); `editor_more`; empty `editor_title`; empty `editor_body`; disabled bottom toolbar (all nine tools disabled).
- Persistent controls: Back and More at the top bar edges; the toolbar or format row as listed in State controls.
- Exact copy and interactions: Same status copy as editor-status-pending; placeholders as in the delivered editor-new.
- Accessibility/responsive behavior: As editor-status-pending. Labels are localized with stable test identifiers; text scales; the status and banners wrap or truncate as specified; RTL mirrors Back, More and the skeleton. Touch targets 48 high; the toolbar and row use the compact width exception (question 2).
- Visual anchors and icon identities: Identical to editor-status-pending apart from the placeholder texts.
- Design-system exception: None
- Pen export check: Candidate frame rendered and viewed; no missing glyphs; icon identities checked.

### UI-08 — editor-status-readonly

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

### UI-09 — editor-status-unsupported

- Requirements: note-editor FR-025 AC-090, AC-091, AC-107, AC-108, AC-109; FR-017 AC-028.
- Entry/exit and selected controls: Entered when an editable-permission note holds content the editor cannot safely edit; the original content is preserved and the status stays fixed. "Read-only" takes precedence when the note is also read-only (AC-108). Not an inline banner (AC-097 is retired).
- Primary content and deterministic values: Same layout as editor-status-readonly; the content is shown unchanged and cannot be edited.
- State controls: `editor_back`; `editor_sync_status` ("Editing unavailable" with circle-slash icon, plain text); `editor_more`; read-only `editor_title`; read-only `editor_body` (original content preserved); disabled bottom toolbar (all nine tools disabled).
- Persistent controls: Back and More at the top bar edges; the disabled toolbar (all nine tools at 38 percent).
- Exact copy and interactions: Top bar text "Editing unavailable" with a 16 circle-slash icon in `textSecondary`, one line, 13 medium (A19 shortens "Editing unavailable for this note."). Plain text, not a control.
- Accessibility/responsive behavior: Exposed as plain text named by its full wording "Editing unavailable for this note.", announced once, politely, without moving focus (AC-109). Labels are localized with stable test identifiers; text scales; the status and banners wrap or truncate as specified; RTL mirrors Back, More and the skeleton. Touch targets 48 high on Back and More.
- Visual anchors and icon identities: Same geometry as editor-status-readonly; the circle-slash icon replaces the lock icon.
- Design-system exception: None
- Pen export check: Candidate frame rendered and viewed; no missing glyphs; icon identities checked.

### UI-10 — editor-draft-banner

- Requirements: note-editor FR-026 AC-098, AC-100, AC-101, AC-102; FR-015 AC-037.
- Entry/exit and selected controls: Appears when persisting the local draft fails while the user edits; Retry retries persisting the current text; the banner is removed when the draft is stored. No passive status while it shows.
- Primary content and deterministic values: Meeting notes / Discuss roadmap for the next release. Confirm priorities and share the updated timeline. The banner sits directly below the top bar, between it and the title. It is the only banner the editor shows: read-only and unsupported are top-bar statuses (editor-status-readonly, editor-status-unsupported).
- State controls: `editor_back`; `editor_more`; `editor_draft_banner` with `editor_retry`; `editor_title`; `editor_body`; disabled bottom toolbar (all nine tools disabled).
- Persistent controls: Back and More at the top bar edges; the toolbar or format row as listed in State controls.
- Exact copy and interactions: Banner "Draft not saved locally" (14 semibold) / "Your unsaved changes are still here." (12 `textSecondary`), an `error`-colored alert icon, and a Retry button on both platforms (`primary` fill, white 14 bold, 72 x 48). The banner announces assertively once per failure and takes no focus from the field being edited.
- Accessibility/responsive behavior: Plain text banner with an assertive announcement; Retry is a button with the label "Retry"; banner text wraps (AC-102). Labels are localized with stable test identifiers; text scales; the status and banners wrap or truncate as specified; RTL mirrors Back, More and the skeleton. Touch targets 48 high; the toolbar and row use the compact width exception (question 2).
- Visual anchors and icon identities: Banner card `background` fill, 12 radius, 12 padding, directly below the top bar and above the title in a fixed band; Retry 72 x 48 at the right.
- Design-system exception: None
- Pen export check: Candidate frame rendered and viewed; no missing glyphs; icon identities checked.

### UI-11 — editor-title-kb

- Requirements: note-editor FR-025 AC-096; FR-017 AC-030.
- Entry/exit and selected controls: The title is focused and the keyboard opens; the toolbar is dismissed; hiding the keyboard returns to editor-status-pending.
- Primary content and deterministic values: Meeting notes / Discuss roadmap for the next release. Confirm priorities and share the updated timeline. Caret after the title.
- State controls: `editor_back`; `editor_sync_status` ("Pending sync"); `editor_more`; focused `editor_title` with caret; `editor_body`; bottom toolbar dismissed; the shared keyboard image (`system-ime`).
- Persistent controls: Back and More at the top bar edges; the toolbar or format row as listed in State controls.
- Exact copy and interactions: Top bar and status stay in place; no toolbar while the title is focused (A6).
- Accessibility/responsive behavior: Positions of the required tags are relative to the real keyboard top. Labels are localized with stable test identifiers; text scales; the status and banners wrap or truncate as specified; RTL mirrors Back, More and the skeleton. Touch targets 48 high; the toolbar and row use the compact width exception (question 2).
- Visual anchors and icon identities: The shared keyboard image (iPhone 16 `keyboard_light.png`, one asset for both platforms) is scaled to the 390 frame width (305.9 high) and docked to the bottom in the `system-ime` layer; the content area ends at the keyboard top; the real keyboard is verified relative to its top edge.
- Design-system exception: Requested for compact 40 x 48 touch targets (not approved)
- Pen export check: Candidate frame rendered and viewed; no missing glyphs; icon identities checked.

### UI-12 — editor-body-kb-dismissed

- Requirements: note-editor FR-025 AC-096; FR-017 AC-030 (before US-2).
- Entry/exit and selected controls: Used by the US-1 slice only: the body is focused and the toolbar is dismissed, as delivered. US-2 supersedes this state with editor-body-kb-toolbar (toolbar stays above the keyboard).
- Primary content and deterministic values: Meeting notes / Discuss roadmap for the next release. Confirm priorities and share the updated timeline. Caret at the end of the first line.
- State controls: `editor_back`; `editor_sync_status` ("Pending sync"); `editor_more`; `editor_title`; focused `editor_body` with caret; bottom toolbar dismissed; the shared keyboard image (`system-ime`).
- Persistent controls: Back and More at the top bar edges; the toolbar or format row as listed in State controls.
- Exact copy and interactions: Top bar status in place; no toolbar.
- Accessibility/responsive behavior: Superseded after US-2. Labels are localized with stable test identifiers; text scales; the status and banners wrap or truncate as specified; RTL mirrors Back, More and the skeleton. Touch targets 48 high; the toolbar and row use the compact width exception (question 2).
- Visual anchors and icon identities: As editor-title-kb with the caret in the body (same shared keyboard image).
- Design-system exception: Requested for compact 40 x 48 touch targets (not approved)
- Pen export check: Candidate frame rendered and viewed; no missing glyphs; icon identities checked.

### UI-13 — editor-draft-banner-kb

- Requirements: note-editor FR-026 AC-098; FR-017 AC-030.
- Entry/exit and selected controls: A local draft failure while typing: the banner appears without taking focus or moving the selection; no passive status. After US-2 the toolbar also stays above the keyboard (editor-body-kb-toolbar shows that layout).
- Primary content and deterministic values: Meeting notes / Discuss roadmap for the next release. Confirm priorities and share the updated timeline. Caret in the body.
- State controls: `editor_back`; `editor_more`; `editor_draft_banner` with `editor_retry`; `editor_title`; focused `editor_body`; bottom toolbar dismissed (US-1 behavior); the shared keyboard image (`system-ime`).
- Persistent controls: Back and More at the top bar edges; the toolbar or format row as listed in State controls.
- Exact copy and interactions: Banner as editor-draft-banner; Retry stays reachable above the keyboard.
- Accessibility/responsive behavior: Banner announced assertively once. Labels are localized with stable test identifiers; text scales; the status and banners wrap or truncate as specified; RTL mirrors Back, More and the skeleton. Touch targets 48 high; the toolbar and row use the compact width exception (question 2).
- Visual anchors and icon identities: Banner fixed below the top bar; the body keeps its caret; keyboard docked at the bottom.
- Design-system exception: Requested for compact 40 x 48 touch targets (not approved)
- Pen export check: Candidate frame rendered and viewed; no missing glyphs; icon identities checked.

### UI-14 — editor-toolbar-format

- Requirements: note-editor FR-017 AC-029; FR-019 AC-058.
- Entry/exit and selected controls: The editable note with the body not focused; Format opens the format row (editor-format-row-cursor).
- Primary content and deterministic values: Meeting notes / Discuss roadmap for the next release. Confirm priorities and share the updated timeline.
- State controls: `editor_back`; `editor_sync_status`; `editor_more`; `editor_title`; `editor_body`; bottom toolbar (Format enabled; Add, Checklist, Link, Mention, Comment, Smile disabled; Undo and Redo disabled).
- Persistent controls: Back and More at the top bar edges; the toolbar or format row as listed in State controls.
- Exact copy and interactions: Format (Aa) is full ink; the six disabled tools and Undo and Redo are at 38 percent opacity. Tools keep the delivered order.
- Accessibility/responsive behavior: Each tool keeps a stable identifier `editor_tool_<action>` and announces enabled or disabled. Labels are localized with stable test identifiers; text scales; the status and banners wrap or truncate as specified; RTL mirrors Back, More and the skeleton. Touch targets 48 high; the toolbar and row use the compact width exception (question 2).
- Visual anchors and icon identities: Toolbar geometry as delivered (nine tools in a flat 358 x 48 white rail at the bottom).
- Design-system exception: Requested for compact 40 x 48 touch targets (not approved)
- Pen export check: Candidate frame rendered and viewed; no missing glyphs; icon identities checked.

### UI-15 — editor-format-row-cursor

- Requirements: note-editor FR-019 AC-058–AC-061; FR-020 AC-063.
- Entry/exit and selected controls: Format on the toolbar opens the row in place of the tools; collapse returns the tools; the row stays open when the keyboard hides and shows and closes when the editor reopens (A7).
- Primary content and deterministic values: Meeting notes / Discuss **roadmap** for the next release. Confirm *priorities* and share the <u>updated</u> ~~timeline~~. Run `release-check` before shipping. (bold, italic, underline, strikethrough and inline code in one note) Caret before the word roadmap in plain text.
- State controls: `editor_back`; `editor_sync_status`; `editor_more`; `editor_title`; `editor_body` with caret; bottom format row (Body, bold, italic, underline, strikethrough, link and formula disabled, inline code, collapse), no mark active.
- Persistent controls: Back and More at the top bar edges; the toolbar or format row as listed in State controls.
- Exact copy and interactions: Row from the approved "Note Edit - Text Format" (0:363): Body, B, I, U, S, link, code, fx, collapse. Link and fx at 38 percent opacity. Marks inactive have no tile and `textSecondary` glyphs.
- Accessibility/responsive behavior: Each mark control announces its name and whether it is active (AC-066). Labels are localized with stable test identifiers; text scales; the status and banners wrap or truncate as specified; RTL mirrors Back, More and the skeleton. Touch targets 48 high; the toolbar and row use the compact width exception (question 2).
- Visual anchors and icon identities: Row is a flat 358 x 52 white rail with 16 corners at the bottom; collapse at the right end; the caret is a 2-wide `primary` bar.
- Design-system exception: Requested for compact 40 x 48 touch targets (not approved)
- Pen export check: Candidate frame rendered and viewed; no missing glyphs; icon identities checked.

### UI-16 — editor-format-row-bold-cursor

- Requirements: note-editor FR-020 AC-063, AC-065.
- Entry/exit and selected controls: The cursor rests inside marked text, or a mark was toggled for new typing.
- Primary content and deterministic values: Meeting notes / Discuss **roadmap** for the next release. Confirm *priorities* and share the <u>updated</u> ~~timeline~~. Run `release-check` before shipping. (bold, italic, underline, strikethrough and inline code in one note) Caret inside roadmap (bold).
- State controls: `editor_back`; `editor_sync_status`; `editor_more`; `editor_title`; `editor_body` with caret in bold text; bottom format row with bold active.
- Persistent controls: Back and More at the top bar edges; the toolbar or format row as listed in State controls.
- Exact copy and interactions: Bold shows as active: `accentPurple` tile with `textPrimary` glyph (color plus shape); the other marks inactive.
- Accessibility/responsive behavior: Announces "Bold, active". Labels are localized with stable test identifiers; text scales; the status and banners wrap or truncate as specified; RTL mirrors Back, More and the skeleton. Touch targets 48 high; the toolbar and row use the compact width exception (question 2).
- Visual anchors and icon identities: Active tile is 36 x 36 with 8 corners behind the glyph.
- Design-system exception: Requested for compact 40 x 48 touch targets (not approved)
- Pen export check: Candidate frame rendered and viewed; no missing glyphs; icon identities checked.

### UI-17 — editor-format-row-selection

- Requirements: note-editor FR-020 AC-064; FR-001 AC-001.
- Entry/exit and selected controls: A selection whose every character carries a mark shows that mark active; a mark on only part of the selection shows inactive.
- Primary content and deterministic values: Meeting notes / Discuss **roadmap** for the next release. Confirm *priorities* and share the <u>updated</u> ~~timeline~~. Run `release-check` before shipping. (bold, italic, underline, strikethrough and inline code in one note) Selection on the word updated.
- State controls: `editor_back`; `editor_sync_status`; `editor_more`; `editor_title`; `editor_body` with selected word updated (underlined) and handles; bottom format row with underline active.
- Persistent controls: Back and More at the top bar edges; the toolbar or format row as listed in State controls.
- Exact copy and interactions: Underline active; selection highlight is `primary` at 28 percent with two handles.
- Accessibility/responsive behavior: Announces "Underline, active". Labels are localized with stable test identifiers; text scales; the status and banners wrap or truncate as specified; RTL mirrors Back, More and the skeleton. Touch targets 48 high; the toolbar and row use the compact width exception (question 2).
- Visual anchors and icon identities: Selection stays visible while the row has focus-free taps (AC-060).
- Design-system exception: Requested for compact 40 x 48 touch targets (not approved)
- Pen export check: Candidate frame rendered and viewed; no missing glyphs; icon identities checked.

### UI-18 — editor-format-row-disabled

- Requirements: note-editor FR-019 AC-062; FR-011 AC-011; FR-025 AC-107, AC-108.
- Entry/exit and selected controls: The note becomes read-only while the row is open; the top bar shows "Read-only" at once in place of any draft status (AC-108) and the row is disabled. Conflict recovery has no toolbar and no format row (editor-conflict-draft-formatted).
- Primary content and deterministic values: Meeting notes / Discuss **roadmap** for the next release. Confirm *priorities* and share the <u>updated</u> ~~timeline~~. Run `release-check` before shipping. (bold, italic, underline, strikethrough and inline code in one note)
- State controls: `editor_back`; `editor_sync_status` ("Read-only" with lock icon); `editor_more`; `editor_title`; `editor_body` read-only; bottom format row with every control disabled.
- Persistent controls: Back and More at the top bar edges; the toolbar or format row as listed in State controls.
- Exact copy and interactions: The whole row at 38 percent opacity; controls cannot change the note.
- Accessibility/responsive behavior: Controls announce as disabled. Labels are localized with stable test identifiers; text scales; the status and banners wrap or truncate as specified; RTL mirrors Back, More and the skeleton. Touch targets 48 high; the toolbar and row use the compact width exception (question 2).
- Visual anchors and icon identities: Same geometry as editor-format-row-cursor.
- Design-system exception: Requested for compact 40 x 48 touch targets (not approved)
- Pen export check: Candidate frame rendered and viewed; no missing glyphs; icon identities checked.

### UI-19 — editor-formatted-body

- Requirements: note-editor FR-021 AC-067, AC-068; FR-001 AC-001.
- Entry/exit and selected controls: A saved note reopens with its formatting; the same note shows the same formatting on both platforms.
- Primary content and deterministic values: Meeting notes / Discuss **roadmap** for the next release. Confirm *priorities* and share the <u>updated</u> ~~timeline~~. Run `release-check` before shipping. (bold, italic, underline, strikethrough and inline code in one note)
- State controls: `editor_back`; `editor_sync_status`; `editor_more`; `editor_title`; `editor_body` formatted; bottom toolbar (Format enabled; Add, Checklist, Link, Mention, Comment, Smile disabled; Undo and Redo disabled).
- Persistent controls: Back and More at the top bar edges; the toolbar or format row as listed in State controls.
- Exact copy and interactions: Bold is Inter bold, italic is Inter medium italic, underline and strikethrough are line decorations, inline code is monospace (Roboto Mono on the design; platform monospace at runtime).
- Accessibility/responsive behavior: The screen reader reads text, not marks, in this change. Labels are localized with stable test identifiers; text scales; the status and banners wrap or truncate as specified; RTL mirrors Back, More and the skeleton. Touch targets 48 high; the toolbar and row use the compact width exception (question 2).
- Visual anchors and icon identities: Lines are paragraphs at 14 / 21; the title stays 24 bold.
- Design-system exception: Requested for compact 40 x 48 touch targets (not approved)
- Pen export check: Candidate frame rendered and viewed; no missing glyphs; icon identities checked.

### UI-20 — editor-conflict-draft-formatted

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

### UI-21 — editor-body-kb-toolbar

- Requirements: note-editor FR-017 AC-030; FR-025 AC-096.
- Entry/exit and selected controls: The body is focused and the keyboard is open; the toolbar stays directly above the keyboard; when the title is focused the toolbar is dismissed (editor-title-kb).
- Primary content and deterministic values: Meeting notes / Discuss **roadmap** for the next release. Confirm *priorities* and share the <u>updated</u> ~~timeline~~. Run `release-check` before shipping. (bold, italic, underline, strikethrough and inline code in one note) Caret at the end of the last line.
- State controls: `editor_back`; `editor_sync_status`; `editor_more`; `editor_title`; focused `editor_body` with caret; bottom toolbar (Format enabled; Add, Checklist, Link, Mention, Comment, Smile disabled; Undo and Redo disabled) directly above the shared keyboard image (`system-ime`).
- Persistent controls: Back and More at the top bar edges; the toolbar or format row as listed in State controls.
- Exact copy and interactions: Toolbar tiles as editor-toolbar-format; the toolbar bottom edge meets the keyboard top.
- Accessibility/responsive behavior: Required tags positioned relative to the keyboard top. Labels are localized with stable test identifiers; text scales; the status and banners wrap or truncate as specified; RTL mirrors Back, More and the skeleton. Touch targets 48 high; the toolbar and row use the compact width exception (question 2).
- Visual anchors and icon identities: The content area shrinks to end at the toolbar top; no overlap with the keyboard.
- Design-system exception: Requested for compact 40 x 48 touch targets (not approved)
- Pen export check: Candidate frame rendered and viewed; no missing glyphs; icon identities checked.

### UI-22 — editor-format-kb-cursor

- Requirements: note-editor FR-019 AC-058, AC-060; FR-017 AC-030.
- Entry/exit and selected controls: Format opened with the keyboard open; the keyboard and selection are unchanged; collapse returns the toolbar.
- Primary content and deterministic values: Meeting notes / Discuss **roadmap** for the next release. Confirm *priorities* and share the <u>updated</u> ~~timeline~~. Run `release-check` before shipping. (bold, italic, underline, strikethrough and inline code in one note) Caret before roadmap.
- State controls: `editor_back`; `editor_sync_status`; `editor_more`; `editor_title`; focused `editor_body` with caret; bottom format row directly above the shared keyboard image (`system-ime`), no mark active.
- Persistent controls: Back and More at the top bar edges; the toolbar or format row as listed in State controls.
- Exact copy and interactions: Row as editor-format-row-cursor above the keyboard.
- Accessibility/responsive behavior: Controls announce name and state. Labels are localized with stable test identifiers; text scales; the status and banners wrap or truncate as specified; RTL mirrors Back, More and the skeleton. Touch targets 48 high; the toolbar and row use the compact width exception (question 2).
- Visual anchors and icon identities: Row bottom edge meets the keyboard top.
- Design-system exception: Requested for compact 40 x 48 touch targets (not approved)
- Pen export check: Candidate frame rendered and viewed; no missing glyphs; icon identities checked.

### UI-23 — editor-format-kb-selection

- Requirements: note-editor FR-020 AC-064; FR-019 AC-060.
- Entry/exit and selected controls: A bold selection with the keyboard open; using a row control keeps focus and the selection.
- Primary content and deterministic values: Meeting notes / Discuss **roadmap** for the next release. Confirm *priorities* and share the <u>updated</u> ~~timeline~~. Run `release-check` before shipping. (bold, italic, underline, strikethrough and inline code in one note) Selection on roadmap.
- State controls: `editor_back`; `editor_sync_status`; `editor_more`; `editor_title`; focused `editor_body` with selection on roadmap (bold); bottom format row with bold active, directly above the shared keyboard image (`system-ime`).
- Persistent controls: Back and More at the top bar edges; the toolbar or format row as listed in State controls.
- Exact copy and interactions: Bold active; selection highlight and handles.
- Accessibility/responsive behavior: Controls announce name and state. Labels are localized with stable test identifiers; text scales; the status and banners wrap or truncate as specified; RTL mirrors Back, More and the skeleton. Touch targets 48 high; the toolbar and row use the compact width exception (question 2).
- Visual anchors and icon identities: Row bottom edge meets the keyboard top.
- Design-system exception: Requested for compact 40 x 48 touch targets (not approved)
- Pen export check: Candidate frame rendered and viewed; no missing glyphs; icon identities checked.

### UI-24 — editor-history-undo

- Requirements: note-editor FR-009 AC-009, AC-052.
- Entry/exit and selected controls: An edit exists: Undo is enabled and Redo disabled; after an undo, Redo becomes enabled.
- Primary content and deterministic values: Meeting notes / Discuss **roadmap** for the next release. Confirm *priorities* and share the <u>updated</u> ~~timeline~~. Run `release-check` before shipping. (bold, italic, underline, strikethrough and inline code in one note)
- State controls: `editor_back`; `editor_sync_status`; `editor_more`; `editor_title`; `editor_body`; bottom toolbar (Format and Undo enabled; Redo and the six other tools disabled).
- Persistent controls: Back and More at the top bar edges; the toolbar or format row as listed in State controls.
- Exact copy and interactions: Format and Undo at full ink; Redo and the six other tools at 38 percent opacity.
- Accessibility/responsive behavior: Undo announces enabled; Redo announces disabled. Labels are localized with stable test identifiers; text scales; the status and banners wrap or truncate as specified; RTL mirrors Back, More and the skeleton. Touch targets 48 high; the toolbar and row use the compact width exception (question 2).
- Visual anchors and icon identities: Toolbar geometry as editor-toolbar-format.
- Design-system exception: Requested for compact 40 x 48 touch targets (not approved)
- Pen export check: Candidate frame rendered and viewed; no missing glyphs; icon identities checked.

### UI-25 — editor-history-undo-redo

- Requirements: note-editor FR-009 AC-009, AC-052.
- Entry/exit and selected controls: After an undo both history directions exist.
- Primary content and deterministic values: Meeting notes / Discuss **roadmap** for the next release. Confirm *priorities* and share the <u>updated</u> ~~timeline~~. Run `release-check` before shipping. (bold, italic, underline, strikethrough and inline code in one note)
- State controls: `editor_back`; `editor_sync_status`; `editor_more`; `editor_title`; `editor_body`; bottom toolbar (Format, Undo and Redo enabled; the six other tools disabled).
- Persistent controls: Back and More at the top bar edges; the toolbar or format row as listed in State controls.
- Exact copy and interactions: Format, Undo and Redo at full ink.
- Accessibility/responsive behavior: Both announce enabled. Labels are localized with stable test identifiers; text scales; the status and banners wrap or truncate as specified; RTL mirrors Back, More and the skeleton. Touch targets 48 high; the toolbar and row use the compact width exception (question 2).
- Visual anchors and icon identities: As editor-history-undo.
- Design-system exception: Requested for compact 40 x 48 touch targets (not approved)
- Pen export check: Candidate frame rendered and viewed; no missing glyphs; icon identities checked.

### UI-26 — editor-history-kb

- Requirements: note-editor FR-009 AC-052; FR-017 AC-030.
- Entry/exit and selected controls: Keyboard open with history available; the toolbar stays above the keyboard and the keyboard Undo and Redo shortcuts work.
- Primary content and deterministic values: Meeting notes / Discuss **roadmap** for the next release. Confirm *priorities* and share the <u>updated</u> ~~timeline~~. Run `release-check` before shipping. (bold, italic, underline, strikethrough and inline code in one note) Caret at the end of the last line.
- State controls: `editor_back`; `editor_sync_status`; `editor_more`; `editor_title`; focused `editor_body` with caret; bottom toolbar (Format, Undo, Redo enabled) directly above the shared keyboard image (`system-ime`).
- Persistent controls: Back and More at the top bar edges; the toolbar or format row as listed in State controls.
- Exact copy and interactions: As editor-body-kb-toolbar with Undo and Redo enabled.
- Accessibility/responsive behavior: Controls announce name and state. Labels are localized with stable test identifiers; text scales; the status and banners wrap or truncate as specified; RTL mirrors Back, More and the skeleton. Touch targets 48 high; the toolbar and row use the compact width exception (question 2).
- Visual anchors and icon identities: Toolbar bottom edge meets the keyboard top.
- Design-system exception: Requested for compact 40 x 48 touch targets (not approved)
- Pen export check: Candidate frame rendered and viewed; no missing glyphs; icon identities checked.

## Planning Handoff

Copy every Plan stage ID (UI-01 to UI-26) into `### UI State Stages` in `implementation-plan.md` with the same reused components (none; the shared shimmer is registered at Stage 3). Slice US-1 owns UI-01 to UI-13, US-2 owns UI-14 to UI-23 and US-3 owns UI-24 to UI-26. No plan names tests of a state: tests are tagged `state:<State ID>`; iOS uses a `#Preview` named by the state ID as the capture. The shared keyboard states are one state ID per platform test (`state:editor-title-kb` and so on) with the real keyboard verified relative to its top edge. The Home folder-strip placeholders are unchanged and covered by AC-104 (no new frame).

## Verification Quickstart

1. `bash harness/scripts/check-stage-artifacts.sh --platform <android|ios> harness-planning ui-contract "$FEATURE_DIR"` (inventory).
2. `bash harness/scripts/check-stage-artifacts.sh --platform <android|ios> harness-planning ux-design "$FEATURE_DIR"` (full design gate).
3. After implementation render each state at 390x844, place it beside its frame, run the structural checks and record the user's approval in `ui_verification.json`. No screenshot golden is recorded.
