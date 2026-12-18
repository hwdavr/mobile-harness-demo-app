# UI Contract — Note editor

**Project design system**: `docs/product/design_system.md`
**Related spec**: `intent.md`, `specs/note-editor.md`, `specs/folders-tab.md`
**Reference status**: Approved for US-1 — user, 2026-12-14; US-2-dependent references remain pending

## Research Decisions

- Existing runtime controls: Android `android/app/src/main/res/values/strings.xml` has existing editor labels; source design `UX/NotesApp.fig` has `Note Edit - Bottom Bar` (0:288). Its active rich actions do not match this scoped disabled state; approval coverage is unverified.
- Entry points retain existing Home and Folders appearance; only note navigation changes. Archive items remain inert. Folder creation displays its existing sheet until success.
- Editable inputs: `editor_title`, `editor_body`; both use the platform keyboard. Conflict draft is selectable for copying, not an editable field. Interactive identifiers: `editor_more` (enabled appearance; behavior pending), `editor_document_outline` (disabled where shown), `editor_back`, `editor_retry`, `editor_view_draft`, `editor_view_latest`, `editor_copy_draft`, and distinct `editor_tool_<action>` tags for disabled toolbar actions. The noninteractive `editor_sync_status` announces local-write progress and pending sync.
- Copy, selection and manual transfer must preserve both versions without automatic merge. Recovery controls are a visual proposal implementing the specified manual transfer; they remain unapproved.
- Design-system exceptions: None. Reused registered components: Sheet cancel button on Rename; Android Sheet heading on More and Rename uses the existing approved heading layers, and iOS uses its existing ItemSheetContent heading. See State Details.
- The original nine-icon rail retains its compact geometry; all its controls are disabled and have no touch interaction. The 48 × 48 minimum applies to enabled controls; future enablement must revisit geometry and targets.
- More opens the eight-row sheet, per FR-018; Share, Add comment, View comments and Export remain disabled. Favorite, Move, Rename and Archive are enabled only for an editable, remotely saved note with no pending or conflicting changes or unresolved draft. In US-1 they remain disabled while the backend mutation contract is pending. Existing reference frame `UX/NotesApp.fig` node `0:406` supplies the original sheet. The Home/Folders item-sheet pattern uses the approved centered title/subtitle and 52-point rows.
- The pending-sync frames `editor-pending-sync` and `editor-new-pending-sync` were approved by the user on 2026-12-14; all previously approved frames remain unchanged.
- The structured unsupported-content fixture retains the original Document outline as disabled visual context. Plain-text notes omit it; no outline action is inferred.

## Screen States

| Platform | Screen | State ID | Design source | Design node ID | Design node role | Design image | Viewport | Required regions | State controls | Reused components | Runtime fixture | Plan stage |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| both | Editor | editor-loading | UX/NotesApp.note-editor-candidate.fig | 0:11622 | screen-frame | design/mockup_editor-loading.png | 390x844 | primary-content; state-controls; persistent-controls; progress; back | progress; back | None — no registered common component applies | fixture-editor-loading | UI-01 |
| both | Editor | editor-ready | UX/NotesApp.note-editor-candidate.fig | 0:11555 | screen-frame | design/mockup_editor-ready.png | 390x844 | primary-content; state-controls; persistent-controls; title; body; optional pending-sync status; disabled toolbar; back | title; body; `editor_sync_status` after edit; disabled toolbar; back | None — no registered common component applies | fixture-editor-ready | UI-02 |
| both | Editor | editor-new | UX/NotesApp.note-editor-candidate.fig | 0:13152 | screen-frame | design/mockup_editor-new.png | 390x844 | primary-content; state-controls; persistent-controls; empty title; empty body; optional pending-sync status; disabled toolbar; back | empty title; empty body; `editor_sync_status` after first edit; disabled toolbar; back | None — no registered common component applies | fixture-editor-new | UI-03 |
| both | Editor | editor-load-error | UX/NotesApp.note-editor-candidate.fig | 0:11690 | screen-frame | design/mockup_editor-load-error.png | 390x844 | primary-content; state-controls; persistent-controls; error; Retry; back | error; Retry; back | None — no registered common component applies | fixture-editor-load-error | UI-04 |
| both | Editor | editor-save-error | UX/NotesApp.note-editor-candidate.fig | 0:11759 | screen-frame | design/mockup_editor-save-error.png | 390x844 | primary-content; state-controls; persistent-controls; scrim; failure dialog; retained note | save failure dialog; Retry; system back leaves with persisted draft | None — no registered common component applies | fixture-editor-save-error | UI-05 |
| both | Editor | editor-readonly | UX/NotesApp.note-editor-candidate.fig | 0:11832 | screen-frame | design/mockup_editor-readonly.png | 390x844 | primary-content; state-controls; persistent-controls; read-only title; body; disabled toolbar; back | read-only title; body; disabled toolbar; back | None — no registered common component applies | fixture-editor-readonly | UI-06 |
| both | Editor | editor-unsupported | UX/NotesApp.note-editor-candidate.fig | 0:11901 | screen-frame | design/mockup_editor-unsupported.png | 390x844 | primary-content; state-controls; persistent-controls; read-only content; notice; disabled toolbar; back | read-only content; notice; disabled toolbar; back | None — no registered common component applies | fixture-editor-unsupported | UI-07 |
| both | Editor | editor-conflict | UX/NotesApp.note-editor-candidate.fig | 0:12196 | screen-frame | design/mockup_editor-conflict.png | 390x844 | primary-content; state-controls; persistent-controls; conflict dialog; View draft; View latest; back | conflict dialog; View draft; View latest; back | None — no registered common component applies | fixture-editor-conflict | UI-08 |
| both | Editor | editor-conflict-draft | UX/NotesApp.note-editor-candidate.fig | 0:11976 | screen-frame | design/mockup_editor-conflict-draft.png | 390x844 | primary-content; state-controls; persistent-controls; draft content; Copy; View latest; back | draft content; Copy; View latest; back | None — no registered common component applies | fixture-editor-conflict-draft | UI-09 |
| both | Editor | editor-conflict-latest | UX/NotesApp.note-editor-candidate.fig | 0:12050 | screen-frame | design/mockup_editor-conflict-latest.png | 390x844 | primary-content; state-controls; persistent-controls; latest title; body; View draft; disabled toolbar; back | latest title; body; View draft; disabled toolbar; back | None — no registered common component applies | fixture-editor-conflict-latest | UI-10 |
| both | Editor | editor-conflict-error | UX/NotesApp.note-editor-candidate.fig | 0:12121 | screen-frame | design/mockup_editor-conflict-error.png | 390x844 | primary-content; state-controls; persistent-controls; scrim; failure dialog; retained draft | latest version failure dialog; View draft; Retry; draft visible behind scrim | None — no registered common component applies | fixture-editor-conflict-error | UI-11 |


| both | Editor | editor-more-sheet | UX/NotesApp.note-editor-candidate.fig | 0:12272 | screen-frame | design/mockup_editor-more-sheet.png | 390x844 | primary-content; state-controls; persistent-controls; sheet; Favorite; Move; Rename; Archive enabled; four deferred rows disabled | sheet; Favorite; Move; Rename; Archive enabled; four deferred rows disabled | None — no common cross-platform registry entry; Android sheet heading reused as detailed below | fixture-editor-more-sheet | UI-12 |
| both | Editor | editor-more-favorite | UX/NotesApp.note-editor-candidate.fig | 0:13219 | screen-frame | design/mockup_editor-more-favorite.png | 390x844 | primary-content; state-controls; persistent-controls; sheet; Remove from Favorites; Move; Rename; Archive enabled; four deferred rows disabled | sheet; Remove from Favorites; Move; Rename; Archive enabled; four deferred rows disabled | None — no common cross-platform registry entry; Android sheet heading reused as detailed below | fixture-editor-more-favorite | UI-13 |
| both | Editor | editor-more-guarded | UX/NotesApp.note-editor-candidate.fig | 0:12385 | screen-frame | design/mockup_editor-more-guarded.png | 390x844 | primary-content; state-controls; persistent-controls; sheet; all eight actions disabled | sheet; all eight actions disabled | None — no common cross-platform registry entry; Android sheet heading reused as detailed below | fixture-editor-more-guarded | UI-14 |
| both | Editor | editor-more-favorite-pending | UX/NotesApp.note-editor-candidate.fig | 0:12498 | screen-frame | design/mockup_editor-more-favorite-pending.png | 390x844 | primary-content; state-controls; persistent-controls; sheet; Favorite progress; remaining rows disabled; dismissal disabled | sheet; Favorite progress; remaining rows disabled; dismissal disabled | None — no common cross-platform registry entry; Android sheet heading reused as detailed below | fixture-editor-more-favorite-pending | UI-15 |
| both | Editor | editor-more-archive-pending | UX/NotesApp.note-editor-candidate.fig | 0:12612 | screen-frame | design/mockup_editor-more-archive-pending.png | 390x844 | primary-content; state-controls; persistent-controls; sheet; Archive progress; remaining rows disabled; dismissal disabled | sheet; Archive progress; remaining rows disabled; dismissal disabled | None — no common cross-platform registry entry; Android sheet heading reused as detailed below | fixture-editor-more-archive-pending | UI-16 |
| both | Editor | editor-more-favorite-error | UX/NotesApp.note-editor-candidate.fig | 0:12726 | screen-frame | design/mockup_editor-more-favorite-error.png | 390x844 | primary-content; state-controls; persistent-controls; error dialog; OK; editor behind scrim | error dialog; OK; editor behind scrim | None — no registered common component applies | fixture-editor-more-favorite-error | UI-17 |
| both | Editor | editor-more-archive-error | UX/NotesApp.note-editor-candidate.fig | 0:12799 | screen-frame | design/mockup_editor-more-archive-error.png | 390x844 | primary-content; state-controls; persistent-controls; error dialog; OK; editor behind scrim | error dialog; OK; editor behind scrim | None — no registered common component applies | fixture-editor-more-archive-error | UI-18 |
| both | Editor | editor-rename | UX/NotesApp.fig | 0:10152 | screen-frame | design/mockup_editor-rename.png | 390x844 | primary-content; state-controls; persistent-controls; rename sheet; current title field; Cancel; Save disabled | rename sheet; current title field; Cancel; Save disabled | Sheet cancel button | fixture-editor-rename | UI-19 |
| both | Editor | editor-rename-changed | UX/NotesApp.note-editor-candidate.fig | 0:12872 | screen-frame | design/mockup_editor-rename-changed.png | 390x844 | primary-content; state-controls; persistent-controls; rename sheet; changed field; Cancel; Save enabled | rename sheet; changed field; Cancel; Save enabled | Sheet cancel button | fixture-editor-rename-changed | UI-20 |
| both | Editor | editor-rename-pending | UX/NotesApp.note-editor-candidate.fig | 0:12952 | screen-frame | design/mockup_editor-rename-pending.png | 390x844 | primary-content; state-controls; persistent-controls; rename sheet; field and controls disabled; progress | rename sheet; field and controls disabled; progress | Sheet cancel button | fixture-editor-rename-pending | UI-21 |
| both | Editor | editor-rename-error | UX/NotesApp.fig | 0:9339 | screen-frame | design/mockup_editor-rename-error.png | 390x844 | primary-content; state-controls; persistent-controls; rename sheet; changed field; error; Cancel; Retry | rename sheet; changed field; error; Cancel; Retry | Sheet cancel button | fixture-editor-rename-error | UI-22 |
| both | Editor | editor-move-ready | UX/NotesApp.fig | 0:10213 | screen-frame | design/mockup_editor-move-ready.png | 390x844 | primary-content; state-controls; persistent-controls; Move to picker; Back; folder tree; current location disabled; Move | Move to picker; Back; folder tree; current location disabled; Move | None — no registered common component applies | fixture-editor-move-ready | UI-23 |
| both | Editor | editor-move-loading | UX/NotesApp.fig | 0:10258 | screen-frame | design/mockup_editor-move-loading.png | 390x844 | primary-content; state-controls; persistent-controls; Move to picker; Back; progress; Move disabled | Move to picker; Back; progress; Move disabled | None — no registered common component applies | fixture-editor-move-loading | UI-24 |
| both | Editor | editor-move-empty | UX/NotesApp.fig | 0:10315 | screen-frame | design/mockup_editor-move-empty.png | 390x844 | primary-content; state-controls; persistent-controls; Move to picker; Back; My Notes current location; Move disabled | Move to picker; Back; My Notes current location; Move disabled | None — no registered common component applies | fixture-editor-move-empty | UI-25 |
| both | Editor | editor-move-pending | UX/NotesApp.note-editor-candidate.fig | 0:13032 | screen-frame | design/mockup_editor-move-pending.png | 390x844 | primary-content; state-controls; persistent-controls; Move to picker; selected destination; progress; controls disabled | Move to picker; selected destination; progress; controls disabled | None — no registered common component applies | fixture-editor-move-pending | UI-26 |
| both | Editor | editor-move-error | UX/NotesApp.fig | 0:10269 | screen-frame | design/mockup_editor-move-error.png | 390x844 | primary-content; state-controls; persistent-controls; Move to picker; selected destination; error; Retry | Move to picker; selected destination; error; Retry | None — no registered common component applies | fixture-editor-move-error | UI-27 |

| both | Editor | editor-draft-write-error | UX/NotesApp.note-editor-candidate.fig | 0:13077 | screen-frame | design/mockup_editor-draft-write-error.png | 390x844 | primary-content; state-controls; persistent-controls; scrim; local draft failure dialog; retained note | local draft failure dialog; Retry; Discard; unsaved note behind scrim | None — no registered common component applies | fixture-editor-draft-write-error | UI-28 |
| both | Editor | editor-pending-sync | UX/NotesApp.note-editor-candidate.fig | 0:13332 | screen-frame | design/mockup_editor-pending-sync.png | 390x844 | primary-content; state-controls; persistent-controls; pending-sync status; title; body; disabled toolbar; back | `editor_title`; `editor_body`; `editor_sync_status`; `editor_tool_*` (all disabled); `editor_more`; `editor_back` | None — no registered common component applies | fixture-editor-pending-sync | UI-29 |
| both | Editor | editor-new-pending-sync | UX/NotesApp.note-editor-candidate.fig | 0:13400 | screen-frame | design/mockup_editor-new-pending-sync.png | 390x844 | primary-content; state-controls; persistent-controls; pending-sync status; title; body; disabled toolbar; back | `editor_title`; `editor_body`; `editor_sync_status`; `editor_tool_*` (all disabled); `editor_more`; `editor_back` | None — no registered common component applies | fixture-editor-new-pending-sync | UI-30 |

## Variant States

| State ID | Base state | Changes |
|---|---|---|
| editor-new | editor-ready | text docTitle=Untitled note; text para=Start writing |
| editor-more-favorite | editor-more-sheet | text favT=Remove from favorites |

## System Chrome

- Status bar height: 62 dp in the shared design frame; platform safe areas must adapt at runtime.
- Dim scrim states: editor-conflict-error; editor-save-error; editor-draft-write-error; editor-conflict; editor-more-sheet; editor-more-favorite; editor-more-guarded; editor-more-favorite-pending; editor-more-archive-pending; editor-more-favorite-error; editor-more-archive-error; editor-rename; editor-rename-changed; editor-rename-pending; editor-rename-error.

## IME State Coverage

| Platform | Screen | Input tag | Window viewport | Keyboard closed state | Keyboard open state | Dismissed state | Layout policy | Keyboard behavior | Required visible tags |
|---|---|---|---|---|---|---|---|---|
| android | Editor | editor_title | 390x844 | editor-ready | instrumented-only | editor-ready | resize | screen-toolbar-dismissed | editor_title; editor_sync_status; editor_back |
| android | Editor | editor_body | 390x844 | editor-ready | instrumented-only | editor-ready | resize | screen-toolbar-dismissed | editor_body; editor_sync_status; editor_back |
| ios | Editor | editor_title | 390x844 | editor-ready | instrumented-only | editor-ready | resize | screen-toolbar-dismissed | editor_title; editor_sync_status; editor_back |
| ios | Editor | editor_body | 390x844 | editor-ready | instrumented-only | editor-ready | resize | screen-toolbar-dismissed | editor_body; editor_sync_status; editor_back |
| both | Editor | sheet_rename_field | 390x844 | editor-rename | instrumented-only | editor-rename | resize | sheet-stays-open | sheet_rename_field; sheet_save; sheet_cancel |
IME open states are instrumented-only: platform production-boundary tests must show the authentic system keyboard, focused field, and back action at the full-window viewport with the toolbar dismissed. The supplied keyboard assets have different native viewport sizes and are not resized.

## State Details

### UI-01 — editor-loading

- Requirements: note-editor FR-012 AC-012.
- Entry/exit and selected controls: Enter from the applicable editor transition; back returns to the origin, retaining any unsaved account-scoped draft. No toolbar action is selected.
- Primary content and deterministic values: Loading note….
- State controls: progress; back.
- Persistent controls: Back; no bottom toolbar in this state.
- Exact copy and interactions: Loading note…. Input changes autosave; no disabled tool invokes an action.
- Accessibility/responsive behavior: announce state, error and disabled controls; localized labels and stable test identifiers, 48 × 48 targets, scalable text, scrollable content, safe areas and RTL.
- Visual anchors and icon identities: centered loading group contains a 24-point progress ring and a centered label with 16 points of separation; back and More remain in the top bar.
- Design-system exception: None.
- Pen export check: Candidate rendered and inspected; frame-scoped strict font export passed.

### UI-02 — editor-ready

- Requirements: note-editor FR-012 AC-012; FR-014 AC-018–019; FR-015 AC-022–024; FR-017 AC-029.
- Entry/exit and selected controls: Enter from the applicable editor transition; back returns to the origin, retaining any unsaved account-scoped draft. No toolbar action is selected.
- Primary content and deterministic values: Meeting notes / Discuss roadmap for the next release. Confirm priorities and share the updated timeline..
- State controls: title; body; disabled toolbar; back.
- Persistent controls: Back; disabled formatting and history toolbar when keyboard is closed and the state shows the editor.
- Exact copy and interactions: Meeting notes / Discuss roadmap for the next release. Confirm priorities and share the updated timeline. On edit, `editor_sync_status` announces “Saving draft locally…” until the secure local write succeeds, then transitions to the pending-sync state. US-1 performs no remote write; no disabled tool invokes an action.
- Accessibility/responsive behavior: announce state, error and disabled controls; localized labels and stable test identifiers, 48 × 48 targets, scalable text, scrollable content, safe areas and RTL.
- Visual anchors and icon identities: back arrow and enabled More ellipsis in top bar; 24 bold title above body; flat original nine-icon rail including Undo and Redo, no overlap with the system keyboard. Action labels use 14 semibold.
- Design-system exception: None.
- Pen export check: Candidate rendered and inspected; frame-scoped strict font export passed.

### UI-03 — editor-new

- Requirements: note-editor FR-013 AC-015–017.
- Entry/exit and selected controls: Enter from the applicable editor transition; back returns to the origin, retaining any unsaved account-scoped draft. No toolbar action is selected.
- Primary content and deterministic values: Untitled note / Start writing.
- State controls: empty title; empty body; disabled toolbar; back.
- Persistent controls: Back; disabled formatting and history toolbar when keyboard is closed and the state shows the editor.
- Exact copy and interactions: Untitled note / Start writing. Leaving blank creates no remote note. The first nonblank edit is stored locally; after the secure write succeeds the editor shows “Saved on this device · Pending sync”. US-1 performs no remote create; no disabled tool invokes an action.
- Accessibility/responsive behavior: announce state, error and disabled controls; localized labels and stable test identifiers, 48 × 48 targets, scalable text, scrollable content, safe areas and RTL.
- Visual anchors and icon identities: back arrow and enabled More ellipsis in top bar; 24 bold title above body; flat original nine-icon rail including Undo and Redo, no overlap with the system keyboard. Action labels use 14 semibold.
- Design-system exception: None.
- Pen export check: Candidate rendered and inspected; frame-scoped strict font export passed.

### UI-04 — editor-load-error

- Requirements: note-editor FR-012 AC-013.
- Entry/exit and selected controls: Enter from the applicable editor transition; back returns to the origin, retaining any unsaved account-scoped draft. No toolbar action is selected.
- Primary content and deterministic values: Could not load note. / Please try again. / Retry.
- State controls: error; Retry; back; retry repeats the failed operation without overwriting data.
- Persistent controls: Back; no bottom toolbar in this state.
- Exact copy and interactions: Could not load note. / Please try again. / Retry. Input changes autosave; no disabled tool invokes an action.
- Accessibility/responsive behavior: announce state, error and disabled controls; localized labels and stable test identifiers, 48 × 48 targets, scalable text, scrollable content, safe areas and RTL.
- Visual anchors and icon identities: back arrow and enabled More ellipsis in top bar; 24 bold title above body; flat original nine-icon rail including Undo and Redo, no overlap with the system keyboard. Action labels use 14 semibold.
- Visual feedback: centered Retry is a 48-point target, primary fill with bold on-primary centered label.
- Design-system exception: None.
- Pen export check: Candidate rendered and inspected; frame-scoped strict font export passed.

### UI-05 — editor-save-error

- Requirements: note-editor FR-014 AC-020 and FR-015 AC-022–023.
- Entry/exit and selected controls: Failed or unknown remote save opens a blocking failure dialog; Retry retries the current changes. System back leaves the editor with the successfully persisted local draft retained, returning to its origin. The error cannot disappear while the editor remains open without recovery.
- Primary content and deterministic values: Meeting notes / Discuss roadmap for the next release. Confirm priorities and share the updated timeline. / Couldn’t save changes / Your draft is kept.
- State controls: centered failure dialog with Retry; note visible behind scrim. No actions behind the modal are active.
- Persistent controls: editor content remains visible but inactive behind the scrim; toolbar actions remain disabled.
- Exact copy and interactions: “Couldn’t save changes”, “Your draft is kept.” and “Retry”. Retry preserves edits made since the failed request and does not duplicate a new note.
- Accessibility/responsive behavior: modal receives focus and announces the failure; Retry has a localized label, stable `editor_retry` identifier and 48 × 48 target; dynamic type wraps or scrolls.
- Visual anchors and icon identities: reuse Action Failure Dialog surface, 12-point corners, centered scrim, title, supporting message and compact centered Retry action in primary with bold on-primary label.
- Dialog action geometry: 8-point button corners, 24-point outer and bottom inset; paired actions have equal widths and a 16-point gap.
- Design-system exception: None.
- Pen export check: Candidate rendered and inspected; strict font export and layout extraction recorded.


### UI-06 — editor-readonly

- Requirements: note-editor FR-012 AC-014.
- Entry/exit and selected controls: Enter from the applicable editor transition; back returns to the origin, retaining any unsaved account-scoped draft. No toolbar action is selected.
- Primary content and deterministic values: Read-only / Meeting notes / Discuss roadmap for the next release. Confirm priorities and share the updated timeline..
- State controls: read-only title; body; disabled toolbar; back.
- Persistent controls: Back; disabled formatting and history toolbar when keyboard is closed and the state shows the editor.
- Exact copy and interactions: Read-only / Meeting notes / Discuss roadmap for the next release. Confirm priorities and share the updated timeline.. Content is read-only; no disabled tool invokes an action.
- Accessibility/responsive behavior: announce state, error and disabled controls; localized labels and stable test identifiers, 48 × 48 targets, scalable text, scrollable content, safe areas and RTL.
- Visual anchors and icon identities: back arrow and enabled More ellipsis in top bar; 24 bold title above body; flat original nine-icon rail including Undo and Redo, no overlap with the system keyboard. Action labels use 14 semibold.
- Design-system exception: None.
- Pen export check: Candidate rendered and inspected; frame-scoped strict font export passed.

### UI-07 — editor-unsupported

- Requirements: note-editor FR-017 AC-028.
- Entry/exit and selected controls: Enter from the applicable editor transition; back returns to the origin, retaining any unsaved account-scoped draft. No toolbar action is selected.
- Primary content and deterministic values: Editing unavailable for this note. / Meeting notes / Document outline / Discuss roadmap for the next release. Confirm priorities and share the updated timeline..
- State controls: read-only structured content; notice; disabled Document outline; disabled toolbar; back.
- Persistent controls: Back; disabled formatting and history toolbar when keyboard is closed and the state shows the editor.
- Exact copy and interactions: Editing unavailable for this note.. Content is read-only; no disabled tool invokes an action.
- Accessibility/responsive behavior: announce state, error and disabled controls; localized labels and stable test identifiers, 48 × 48 targets, scalable text, scrollable content, safe areas and RTL.
- Visual anchors and icon identities: back arrow and enabled More ellipsis in top bar; 24 bold title above body; flat original nine-icon rail including Undo and Redo, no overlap with the system keyboard. Action labels use 14 semibold.
- Design-system exception: None.
- Pen export check: Candidate rendered and inspected; frame-scoped strict font export passed.

### UI-08 — editor-conflict

- Requirements: note-editor FR-016 AC-025.
- Entry/exit and selected controls: Enter from the applicable editor transition; back returns to the origin, retaining any unsaved account-scoped draft. No toolbar action is selected.
- Primary content and deterministic values: Changes conflict / Your draft and the latest saved version are both kept. / View draft / View latest.
- State controls: conflict dialog; View draft; View latest; back.
- Persistent controls: Back; disabled formatting and history toolbar when keyboard is closed and the state shows the editor.
- Exact copy and interactions: Changes conflict / Your draft and the latest saved version are both kept. / View draft / View latest. View latest is the primary action; View draft is secondary. Input changes autosave; no disabled tool invokes an action.
- Accessibility/responsive behavior: announce state, error and disabled controls; localized labels and stable test identifiers, 48 × 48 targets, scalable text, scrollable content, safe areas and RTL.
- Visual anchors and icon identities: back arrow and enabled More ellipsis in top bar; 24 bold title above body; flat original nine-icon rail including Undo and Redo, no overlap with the system keyboard. Action labels use 14 semibold.
- Design-system exception: None.
- Pen export check: Candidate rendered and inspected; frame-scoped strict font export passed.

### UI-09 — editor-conflict-draft

- Requirements: note-editor FR-016 AC-026.
- Entry/exit and selected controls: Enter from the applicable editor transition; back returns to the origin, retaining any unsaved account-scoped draft. No toolbar action is selected.
- Primary content and deterministic values: Your draft / Meeting notes / Discuss launch timeline for the next release. Confirm priorities and share the updated plan. / Copy / View latest.
- State controls: draft content; Copy; View latest; back.
- Persistent controls: Back; no bottom toolbar in this state.
- Exact copy and interactions: Your draft / Copy / View latest. Content is read-only; no disabled tool invokes an action.
- Accessibility/responsive behavior: announce state, error and disabled controls; localized labels and stable test identifiers, 48 × 48 targets, scalable text, scrollable content, safe areas and RTL.
- Visual anchors and icon identities: back arrow and enabled More ellipsis in top bar; 24 bold title above body; flat original nine-icon rail including Undo and Redo, no overlap with the system keyboard. Action labels use 14 semibold.
- Action styling: Copy is primary; View latest is secondary, with centered labels.
- Heading layout: fixed 58-point group with 12 points between label and title; body begins 12 points below the title.
- Action layout: Copy and View latest share the 358-point content width equally (171 each) with a 16-point gap; labels are centered.
- Design-system exception: None.
- Pen export check: Candidate rendered and inspected; frame-scoped strict font export passed.

### UI-10 — editor-conflict-latest

- Requirements: note-editor FR-016 AC-026.
- Entry/exit and selected controls: Enter from the applicable editor transition; back returns to the origin, retaining any unsaved account-scoped draft. No toolbar action is selected.
- Primary content and deterministic values: Latest saved version / View draft.
- State controls: latest title; body; View draft; disabled toolbar; back.
- Persistent controls: Back; disabled formatting and history toolbar when keyboard is closed and the state shows the editor.
- Exact copy and interactions: Latest saved version / View draft. Input changes autosave; no disabled tool invokes an action.
- Accessibility/responsive behavior: announce state, error and disabled controls; localized labels and stable test identifiers, 48 × 48 targets, scalable text, scrollable content, safe areas and RTL.
- Visual anchors and icon identities: back arrow and enabled More ellipsis in top bar; 24 bold title above body; flat original nine-icon rail including Undo and Redo, no overlap with the system keyboard. Action labels use 14 semibold.
- Action styling: View draft is primary with a centered label.
- Heading layout: fixed 58-point group with 12 points between label and title; body begins 12 points below the title.
- Action layout: View draft spans the 358-point content width; its label is centered.
- Design-system exception: None.
- Pen export check: Candidate rendered and inspected; frame-scoped strict font export passed.

### UI-11 — editor-conflict-error

- Requirements: note-editor FR-016 AC-027.
- Entry/exit and selected controls: When latest saved content cannot load, retain the draft. Retry attempts the load again; View draft returns to the available draft for manual copying.
- Primary content and deterministic values: Meeting notes / Discuss launch timeline for the next release. Confirm priorities and share the updated plan. / Couldn’t load latest version / Your draft is kept.
- State controls: centered failure dialog with Retry and View draft; draft remains visible behind the scrim.
- Persistent controls: editor content is visible but inactive behind the modal; no bottom toolbar appears in this recovery state.
- Exact copy and interactions: “Couldn’t load latest version”, “Your draft is kept.”, “View draft”, “Retry”. Retry is primary; View draft is secondary.
- Accessibility/responsive behavior: modal receives focus and announces the failure; controls use stable `editor_retry_latest` and `editor_view_draft` identifiers and 48 × 48 targets; wrap or scroll for larger text.
- Visual anchors and icon identities: Action Failure Dialog surface, centered scrim, title, message, secondary View draft and primary Retry with centered labels.
- Dialog action geometry: 8-point button corners, 24-point outer and bottom inset; paired actions have equal widths and a 16-point gap.
- Design-system exception: None.
- Pen export check: Candidate rendered and inspected; strict font export and layout extraction recorded.

### UI-12 — editor-more-sheet

- Requirements: note-editor FR-018 AC-031–032, AC-036; existing Home actions and folders-tab FR-011, FR-012 and FR-014.
- Entry/exit and selected controls: Open More on the editor; dismiss without change when idle. A pending action serializes changes and prevents dismissal. Success updates the editor or returns to origin after Archive; failures preserve the draft and saved content.
- Primary content and deterministic values: Note options / Add to Favorites / Share / Add comment / View comments / Move to / Rename / Export / Archive.
- State controls: sheet; Favorite; Move; Rename; Archive enabled; four deferred rows disabled.
- Persistent controls: editor back and More; the sheet or picker owns focus while open.
- Exact copy and interactions: Note options / Add to Favorites / Share / Add comment / View comments / Move to / Rename / Export / Archive. Favorite toggles; Move opens destination picker; Rename accepts changed nonblank title; Archive returns to origin after success. Failure retains state and offers existing recovery.
- Accessibility/responsive behavior: localized labels, stable test IDs, announce progress, disabled state and errors; enabled controls at least 48 × 48; dynamic type wraps or scrolls; sheet stays open with the keyboard.
- Visual anchors and icon identities: More sheet retains original eight icons and order in Home/Folders style, 52-point row spacing; Archive uses error tint; enabled and disabled states differ in opacity and semantics.
- Platform components: Android Sheet heading uses the existing approved heading layer; iOS uses ItemSheetContent heading. 
- Design-system exception: None.
- Pen export check: Candidate strict font export rendered and inspected.

### UI-13 — editor-more-favorite

- Requirements: note-editor FR-018 AC-031–032; existing Home actions and folders-tab FR-011, FR-012 and FR-014.
- Entry/exit and selected controls: Open More on the editor; dismiss without change when idle. A pending action serializes changes and prevents dismissal. Success updates the editor or returns to origin after Archive; failures preserve the draft and saved content.
- Primary content and deterministic values: Note options / Remove from Favorites.
- State controls: sheet; Remove from Favorites; Move; Rename; Archive enabled; four deferred rows disabled.
- Persistent controls: editor back and More; the sheet or picker owns focus while open.
- Exact copy and interactions: Note options / Remove from Favorites. Favorite toggles; Move opens destination picker; Rename accepts changed nonblank title; Archive returns to origin after success. Failure retains state and offers existing recovery.
- Accessibility/responsive behavior: localized labels, stable test IDs, announce progress, disabled state and errors; enabled controls at least 48 × 48; dynamic type wraps or scrolls; sheet stays open with the keyboard.
- Visual anchors and icon identities: More sheet retains original eight icons and order in Home/Folders style, 52-point row spacing; Archive uses error tint; enabled and disabled states differ in opacity and semantics.
- Platform components: Android Sheet heading uses the existing approved heading layer; iOS uses ItemSheetContent heading. 
- Design-system exception: None.
- Pen export check: Candidate strict font export rendered and inspected.

### UI-14 — editor-more-guarded

- Requirements: note-editor FR-018 AC-031, AC-033; existing Home actions and folders-tab FR-011, FR-012 and FR-014.
- Entry/exit and selected controls: Open More on the editor; dismiss without change when idle. A pending action serializes changes and prevents dismissal. Success updates the editor or returns to origin after Archive; failures preserve the draft and saved content.
- Primary content and deterministic values: Note options / Add to Favorites.
- State controls: sheet; all eight actions disabled.
- Persistent controls: editor back and More; the sheet or picker owns focus while open.
- Exact copy and interactions: Note options / Add to Favorites. Favorite toggles; Move opens destination picker; Rename accepts changed nonblank title; Archive returns to origin after success. Failure retains state and offers existing recovery.
- Accessibility/responsive behavior: localized labels, stable test IDs, announce progress, disabled state and errors; enabled controls at least 48 × 48; dynamic type wraps or scrolls; sheet stays open with the keyboard.
- Visual anchors and icon identities: More sheet retains original eight icons and order in Home/Folders style, 52-point row spacing; Archive uses error tint; enabled and disabled states differ in opacity and semantics.
- Platform components: Android Sheet heading uses the existing approved heading layer; iOS uses ItemSheetContent heading. 
- Design-system exception: None.
- Pen export check: Candidate strict font export rendered and inspected.

### UI-15 — editor-more-favorite-pending

- Requirements: note-editor FR-018 AC-034; existing Home actions and folders-tab FR-011, FR-012 and FR-014.
- Entry/exit and selected controls: Open More on the editor; dismiss without change when idle. A pending action serializes changes and prevents dismissal. Success updates the editor or returns to origin after Archive; failures preserve the draft and saved content.
- Primary content and deterministic values: Note options / Add to Favorites.
- State controls: sheet; Favorite progress; remaining rows disabled; dismissal disabled.
- Persistent controls: editor back and More; the sheet or picker owns focus while open.
- Exact copy and interactions: Note options / Add to Favorites. Favorite toggles; Move opens destination picker; Rename accepts changed nonblank title; Archive returns to origin after success. Failure retains state and offers existing recovery.
- Accessibility/responsive behavior: localized labels, stable test IDs, announce progress, disabled state and errors; enabled controls at least 48 × 48; dynamic type wraps or scrolls; sheet stays open with the keyboard.
- Visual anchors and icon identities: More sheet retains original eight icons and order in Home/Folders style, 52-point row spacing; Archive uses error tint; enabled and disabled states differ in opacity and semantics.
- Platform components: Android Sheet heading uses the existing approved heading layer; iOS uses ItemSheetContent heading. 
- Design-system exception: None.
- Pen export check: Candidate strict font export rendered and inspected.

### UI-16 — editor-more-archive-pending

- Requirements: note-editor FR-018 AC-034; existing Home actions and folders-tab FR-011, FR-012 and FR-014.
- Entry/exit and selected controls: Open More on the editor; dismiss without change when idle. A pending action serializes changes and prevents dismissal. Success updates the editor or returns to origin after Archive; failures preserve the draft and saved content.
- Primary content and deterministic values: Note options / Archive.
- State controls: sheet; Archive progress; remaining rows disabled; dismissal disabled.
- Persistent controls: editor back and More; the sheet or picker owns focus while open.
- Exact copy and interactions: Note options / Archive. Favorite toggles; Move opens destination picker; Rename accepts changed nonblank title; Archive returns to origin after success. Failure retains state and offers existing recovery.
- Accessibility/responsive behavior: localized labels, stable test IDs, announce progress, disabled state and errors; enabled controls at least 48 × 48; dynamic type wraps or scrolls; sheet stays open with the keyboard.
- Visual anchors and icon identities: More sheet retains original eight icons and order in Home/Folders style, 52-point row spacing; Archive uses error tint; enabled and disabled states differ in opacity and semantics.
- Platform components: Android Sheet heading uses the existing approved heading layer; iOS uses ItemSheetContent heading. 
- Design-system exception: None.
- Pen export check: Candidate strict font export rendered and inspected.

### UI-17 — editor-more-favorite-error

- Requirements: note-editor FR-018 AC-035; existing Home actions and folders-tab FR-011, FR-012 and FR-014.
- Entry/exit and selected controls: Open More on the editor; dismiss without change when idle. A pending action serializes changes and prevents dismissal. Success updates the editor or returns to origin after Archive; failures preserve the draft and saved content.
- Primary content and deterministic values: Couldn’t update favorite / Nothing was changed. Try again. / OK.
- State controls: error dialog; OK; editor behind scrim.
- Persistent controls: editor back and More; the sheet or picker owns focus while open.
- Exact copy and interactions: Couldn’t update favorite / Nothing was changed. Try again. / OK. Favorite toggles; Move opens destination picker; Rename accepts changed nonblank title; Archive returns to origin after success. Failure retains state and offers existing recovery.
- Accessibility/responsive behavior: localized labels, stable test IDs, announce progress, disabled state and errors; enabled controls at least 48 × 48; dynamic type wraps or scrolls; sheet stays open with the keyboard.
- Visual anchors and icon identities: More sheet retains original eight icons and order in Home/Folders style, 52-point row spacing; Archive uses error tint; enabled and disabled states differ in opacity and semantics.
- Dialog action geometry: 8-point button corners, 24-point outer and bottom inset; paired actions have equal widths and a 16-point gap.
- Design-system exception: None.
- Pen export check: Candidate strict font export rendered and inspected.

### UI-18 — editor-more-archive-error

- Requirements: note-editor FR-018 AC-035; existing Home actions and folders-tab FR-011, FR-012 and FR-014.
- Entry/exit and selected controls: Open More on the editor; dismiss without change when idle. A pending action serializes changes and prevents dismissal. Success updates the editor or returns to origin after Archive; failures preserve the draft and saved content.
- Primary content and deterministic values: Couldn’t archive note / Nothing was changed. Try again. / OK.
- State controls: error dialog; OK; editor behind scrim.
- Persistent controls: editor back and More; the sheet or picker owns focus while open.
- Exact copy and interactions: Couldn’t archive note / Nothing was changed. Try again. / OK. Favorite toggles; Move opens destination picker; Rename accepts changed nonblank title; Archive returns to origin after success. Failure retains state and offers existing recovery.
- Accessibility/responsive behavior: localized labels, stable test IDs, announce progress, disabled state and errors; enabled controls at least 48 × 48; dynamic type wraps or scrolls; sheet stays open with the keyboard.
- Visual anchors and icon identities: More sheet retains original eight icons and order in Home/Folders style, 52-point row spacing; Archive uses error tint; enabled and disabled states differ in opacity and semantics.
- Dialog action geometry: 8-point button corners, 24-point outer and bottom inset; paired actions have equal widths and a 16-point gap.
- Design-system exception: None.
- Pen export check: Candidate strict font export rendered and inspected.

### UI-19 — editor-rename

- Requirements: note-editor FR-018 AC-032, AC-035; existing Home actions and folders-tab FR-011, FR-012 and FR-014.
- Entry/exit and selected controls: Open More on the editor; dismiss without change when idle. A pending action serializes changes and prevents dismissal. Success updates the editor or returns to origin after Archive; failures preserve the draft and saved content.
- Primary content and deterministic values: Rename / Nested / Cancel / Save.
- State controls: rename sheet; current title field; Cancel; Save disabled.
- Persistent controls: editor back and More; the sheet or picker owns focus while open.
- Exact copy and interactions: Rename / Nested / Cancel / Save. Favorite toggles; Move opens destination picker; Rename accepts changed nonblank title; Archive returns to origin after success. Failure retains state and offers existing recovery.
- Accessibility/responsive behavior: localized labels, stable test IDs, announce progress, disabled state and errors; enabled controls at least 48 × 48; dynamic type wraps or scrolls; sheet stays open with the keyboard.
- Visual anchors and icon identities: More sheet retains original eight icons and order in Home/Folders style, 52-point row spacing; Archive uses error tint; enabled and disabled states differ in opacity and semantics.
- Platform components: Android Sheet heading uses the existing approved heading layer; iOS uses ItemSheetContent heading. Both platforms reuse Sheet cancel button.
- Design-system exception: None.
- Pen export check: Candidate strict font export rendered and inspected.

### UI-20 — editor-rename-changed

- Requirements: note-editor FR-018 AC-032; existing Home actions and folders-tab FR-011, FR-012 and FR-014.
- Entry/exit and selected controls: Open More on the editor; dismiss without change when idle. A pending action serializes changes and prevents dismissal. Success updates the editor or returns to origin after Archive; failures preserve the draft and saved content.
- Primary content and deterministic values: Rename / Project notes / Cancel / Save.
- State controls: rename sheet; changed field; Cancel; Save enabled.
- Persistent controls: editor back and More; the sheet or picker owns focus while open.
- Exact copy and interactions: Rename / Project notes / Cancel / Save. Favorite toggles; Move opens destination picker; Rename accepts changed nonblank title; Archive returns to origin after success. Failure retains state and offers existing recovery.
- Accessibility/responsive behavior: localized labels, stable test IDs, announce progress, disabled state and errors; enabled controls at least 48 × 48; dynamic type wraps or scrolls; sheet stays open with the keyboard.
- Visual anchors and icon identities: More sheet retains original eight icons and order in Home/Folders style, 52-point row spacing; Archive uses error tint; enabled and disabled states differ in opacity and semantics.
- Platform components: Android Sheet heading uses the existing approved heading layer; iOS uses ItemSheetContent heading. Both platforms reuse Sheet cancel button.
- Design-system exception: None.
- Pen export check: Candidate strict font export rendered and inspected.

### UI-21 — editor-rename-pending

- Requirements: note-editor FR-018 AC-034; existing Home actions and folders-tab FR-011, FR-012 and FR-014.
- Entry/exit and selected controls: Open More on the editor; dismiss without change when idle. A pending action serializes changes and prevents dismissal. Success updates the editor or returns to origin after Archive; failures preserve the draft and saved content.
- Primary content and deterministic values: Rename / Project notes / Saving….
- State controls: rename sheet; field and controls disabled; progress.
- Persistent controls: editor back and More; the sheet or picker owns focus while open.
- Exact copy and interactions: Rename / Project notes / Saving…. Favorite toggles; Move opens destination picker; Rename accepts changed nonblank title; Archive returns to origin after success. Failure retains state and offers existing recovery.
- Accessibility/responsive behavior: localized labels, stable test IDs, announce progress, disabled state and errors; enabled controls at least 48 × 48; dynamic type wraps or scrolls; sheet stays open with the keyboard.
- Visual anchors and icon identities: More sheet retains original eight icons and order in Home/Folders style, 52-point row spacing; Archive uses error tint; enabled and disabled states differ in opacity and semantics.
- Platform components: Android Sheet heading uses the existing approved heading layer; iOS uses ItemSheetContent heading. Both platforms reuse Sheet cancel button.
- Design-system exception: None.
- Pen export check: Candidate strict font export rendered and inspected.

### UI-22 — editor-rename-error

- Requirements: note-editor FR-018 AC-035; existing Home actions and folders-tab FR-011, FR-012 and FR-014.
- Entry/exit and selected controls: Open More on the editor; dismiss without change when idle. A pending action serializes changes and prevents dismissal. Success updates the editor or returns to origin after Archive; failures preserve the draft and saved content.
- Primary content and deterministic values: Rename / Personal / Personal Trips / Couldn’t rename it. Check your connection and try again. / Cancel / Retry.
- State controls: rename sheet; changed field; error; Cancel; Retry.
- Persistent controls: editor back and More; the sheet or picker owns focus while open.
- Exact copy and interactions: Rename / Personal / Personal Trips / Couldn’t rename it. Check your connection and try again. / Cancel / Retry. Favorite toggles; Move opens destination picker; Rename accepts changed nonblank title; Archive returns to origin after success. Failure retains state and offers existing recovery.
- Accessibility/responsive behavior: localized labels, stable test IDs, announce progress, disabled state and errors; enabled controls at least 48 × 48; dynamic type wraps or scrolls; sheet stays open with the keyboard.
- Visual anchors and icon identities: More sheet retains original eight icons and order in Home/Folders style, 52-point row spacing; Archive uses error tint; enabled and disabled states differ in opacity and semantics.
- Platform components: Android Sheet heading uses the existing approved heading layer; iOS uses ItemSheetContent heading. Both platforms reuse Sheet cancel button.
- Design-system exception: None.
- Pen export check: Candidate strict font export rendered and inspected.

### UI-23 — editor-move-ready

- Requirements: note-editor FR-018 AC-032; existing Home actions and folders-tab FR-011, FR-012 and FR-014.
- Entry/exit and selected controls: Open More on the editor; dismiss without change when idle. A pending action serializes changes and prevents dismissal. Success updates the editor or returns to origin after Archive; failures preserve the draft and saved content.
- Primary content and deterministic values: Move to / Hong Kong Itinerary / My Notes / Move.
- State controls: Move to picker; Back; folder tree; current location disabled; Move.
- Persistent controls: Move to heading, Back and destination list; Move or Retry in footer.
- Exact copy and interactions: Move to / Hong Kong Itinerary / My Notes / Move. Favorite toggles; Move opens destination picker; Rename accepts changed nonblank title; Archive returns to origin after success. Failure retains state and offers existing recovery.
- Accessibility/responsive behavior: localized labels, stable test IDs, announce progress, disabled state and errors; enabled controls at least 48 × 48; dynamic type wraps or scrolls; sheet stays open with the keyboard.
- Visual anchors and icon identities: More sheet retains original eight icons and order in Home/Folders style, 52-point row spacing; Archive uses error tint; enabled and disabled states differ in opacity and semantics.
- Design-system exception: None.
- Pen export check: Candidate strict font export rendered and inspected.

### UI-24 — editor-move-loading

- Requirements: note-editor FR-018 AC-032; existing Home actions and folders-tab FR-011, FR-012 and FR-014.
- Entry/exit and selected controls: Open More on the editor; dismiss without change when idle. A pending action serializes changes and prevents dismissal. Success updates the editor or returns to origin after Archive; failures preserve the draft and saved content.
- Primary content and deterministic values: Move to / Hong Kong Itinerary / Loading folders… / Move.
- State controls: Move to picker; Back; progress; Move disabled.
- Persistent controls: Move to heading, Back and destination list; Move or Retry in footer.
- Exact copy and interactions: Move to / Hong Kong Itinerary / Loading folders… / Move. Favorite toggles; Move opens destination picker; Rename accepts changed nonblank title; Archive returns to origin after success. Failure retains state and offers existing recovery.
- Accessibility/responsive behavior: localized labels, stable test IDs, announce progress, disabled state and errors; enabled controls at least 48 × 48; dynamic type wraps or scrolls; sheet stays open with the keyboard.
- Visual anchors and icon identities: More sheet retains original eight icons and order in Home/Folders style, 52-point row spacing; Archive uses error tint; enabled and disabled states differ in opacity and semantics.
- Design-system exception: None.
- Pen export check: Candidate strict font export rendered and inspected.

### UI-25 — editor-move-empty

- Requirements: note-editor FR-018 AC-032; existing Home actions and folders-tab FR-011, FR-012 and FR-014.
- Entry/exit and selected controls: Open More on the editor; dismiss without change when idle. A pending action serializes changes and prevents dismissal. Success updates the editor or returns to origin after Archive; failures preserve the draft and saved content.
- Primary content and deterministic values: Move to / Hong Kong Itinerary / My Notes / Move.
- State controls: Move to picker; Back; My Notes current location; Move disabled.
- Persistent controls: Move to heading, Back and destination list; Move or Retry in footer.
- Exact copy and interactions: Move to / Hong Kong Itinerary / My Notes / Move. Favorite toggles; Move opens destination picker; Rename accepts changed nonblank title; Archive returns to origin after success. Failure retains state and offers existing recovery.
- Accessibility/responsive behavior: localized labels, stable test IDs, announce progress, disabled state and errors; enabled controls at least 48 × 48; dynamic type wraps or scrolls; sheet stays open with the keyboard.
- Visual anchors and icon identities: More sheet retains original eight icons and order in Home/Folders style, 52-point row spacing; Archive uses error tint; enabled and disabled states differ in opacity and semantics.
- Design-system exception: None.
- Pen export check: Candidate strict font export rendered and inspected.

### UI-26 — editor-move-pending

- Requirements: note-editor FR-018 AC-034; existing Home actions and folders-tab FR-011, FR-012 and FR-014.
- Entry/exit and selected controls: Open More on the editor; dismiss without change when idle. A pending action serializes changes and prevents dismissal. Success updates the editor or returns to origin after Archive; failures preserve the draft and saved content.
- Primary content and deterministic values: Move to / Meeting notes / Moving….
- State controls: Move to picker; selected destination; progress; controls disabled.
- Persistent controls: Move to heading, Back and destination list; Move or Retry in footer.
- Exact copy and interactions: Move to / Meeting notes / Moving…. Favorite toggles; Move opens destination picker; Rename accepts changed nonblank title; Archive returns to origin after success. Failure retains state and offers existing recovery.
- Accessibility/responsive behavior: localized labels, stable test IDs, announce progress, disabled state and errors; enabled controls at least 48 × 48; dynamic type wraps or scrolls; sheet stays open with the keyboard.
- Visual anchors and icon identities: More sheet retains original eight icons and order in Home/Folders style, 52-point row spacing; Archive uses error tint; enabled and disabled states differ in opacity and semantics.
- Design-system exception: None.
- Pen export check: Candidate strict font export rendered and inspected.

### UI-27 — editor-move-error

- Requirements: note-editor FR-018 AC-035; existing Home actions and folders-tab FR-011, FR-012 and FR-014.
- Entry/exit and selected controls: Open More on the editor; dismiss without change when idle. A pending action serializes changes and prevents dismissal. Success updates the editor or returns to origin after Archive; failures preserve the draft and saved content.
- Primary content and deterministic values: Move to / Hong Kong Itinerary / Couldn’t move it. Check your connection and try again. / Retry.
- State controls: Move to picker; selected destination; error; Retry.
- Persistent controls: Move to heading, Back and destination list; Move or Retry in footer.
- Exact copy and interactions: Move to / Hong Kong Itinerary / Couldn’t move it. Check your connection and try again. / Retry. Favorite toggles; Move opens destination picker; Rename accepts changed nonblank title; Archive returns to origin after success. Failure retains state and offers existing recovery.
- Accessibility/responsive behavior: localized labels, stable test IDs, announce progress, disabled state and errors; enabled controls at least 48 × 48; dynamic type wraps or scrolls; sheet stays open with the keyboard.
- Visual anchors and icon identities: More sheet retains original eight icons and order in Home/Folders style, 52-point row spacing; Archive uses error tint; enabled and disabled states differ in opacity and semantics.
- Design-system exception: None.
- Pen export check: Candidate strict font export rendered and inspected.

### UI-28 — editor-draft-write-error

- Requirements: note-editor FR-015 AC-037–039.
- Entry/exit and selected controls: Failed local persistence on attempted departure keeps the editor open. Retry persists current text and may leave on success; failure keeps the dialog. Discard leaves without unsaved changes, keeping the saved version unchanged. Back cannot leave while local persistence remains failed.
- Primary content and deterministic values: Meeting notes / Discuss roadmap for the next release. Confirm priorities and share the updated timeline. / Draft not saved locally / Your unsaved changes are still here.
- State controls: centered failure dialog with Retry and Discard; unsaved note visible behind scrim.
- Persistent controls: editor content stays visible but inactive behind the scrim; toolbar actions remain disabled.
- Exact copy and interactions: “Draft not saved locally”, “Your unsaved changes are still here.”, “Retry” and “Discard”. Discard intentionally abandons unsaved changes; Retry uses the latest text.
- Accessibility/responsive behavior: modal receives focus and announces the error; `editor_draft_retry` and `editor_draft_discard` have localized labels and 48 × 48 targets; wrap or scroll for larger text and respect safe areas.
- Visual anchors and icon identities: Action Failure Dialog surface, 12-point corners, centered scrim, title, message and two compact centered actions; Retry uses primary with a bold on-primary label and Discard uses error-colored text on neutral fill.
- Dialog action geometry: 8-point button corners, 24-point outer and bottom inset; paired actions have equal widths and a 16-point gap.
- Design-system exception: None.
- Pen export check: Candidate rendered and inspected; strict font export and layout extraction recorded.


### UI-29 — editor-pending-sync

- Requirements: note-editor FR-015 AC-022–023; SC-006.
- Entry/exit and selected controls: Enter after an existing supported note edit has been durably stored in the account-isolated local draft. Back returns to the origin while retaining that draft; More opens the original sheet with every mutation disabled in US-1.
- Primary content and deterministic values: Saved on this device · Pending sync / Meeting notes / Discuss roadmap for the next release. Confirm priorities and share the updated timeline.
- State controls: editable title and body; noninteractive `editor_sync_status`; disabled toolbar; More; Back.
- Persistent controls: Back and More remain visible; formatting/history toolbar is disabled when the keyboard is closed and hidden while it is open.
- Exact copy and interactions: after local persistence acknowledgement, announce “Saved on this device · Pending sync”. While writing, announce “Saving draft locally…”. Never show the pending-sync state before secure persistence succeeds and do not issue a remote write in US-1.
- Accessibility/responsive behavior: `editor_sync_status` is a polite live region with a stable identifier; use localized supporting text, `textSecondary`, and the 12-point `supportingText` role. Preserve field focus and expose the status above the keyboard; content scrolls and wraps at larger text sizes.
- Visual anchors and icon identities: supporting status appears above the title with 12-point spacing; title uses 24-point bold; body begins 12 points after the title. The status uses `#686380`; note body remains 14-point Inter. Existing disabled bottom toolbar and top-bar controls stay unchanged.
- Design-system exception: None.
- Pen export check: Candidate frame rendered, inspected and extracted; user approved the revised pending-sync frames on 2026-12-14.

### UI-30 — editor-new-pending-sync

- Requirements: note-editor FR-013 AC-015–016; FR-015; SC-006.
- Entry/exit and selected controls: Enter from Home after the first nonblank edit has been durably stored locally. No remote note exists in US-1. Back returns to Home and retains the account-isolated local draft.
- Primary content and deterministic values: Saved on this device · Pending sync / Untitled note / Discuss roadmap for the next release.
- State controls: editable title and body; noninteractive `editor_sync_status`; disabled toolbar; More; Back.
- Persistent controls: Back and More remain visible; formatting/history toolbar is disabled when the keyboard is closed and hidden while it is open. All More mutations remain disabled in US-1.
- Exact copy and interactions: announce “Saving draft locally…” until persistence succeeds, then “Saved on this device · Pending sync”. Blank departure creates neither a remote note nor a durable nonblank draft. US-1 makes no remote create call.
- Accessibility/responsive behavior: `editor_sync_status` is a polite live region with a stable identifier; use localized supporting text, `textSecondary`, and the 12-point `supportingText` role. Preserve field focus and expose the status above the keyboard; content scrolls and wraps at larger text sizes.
- Visual anchors and icon identities: supporting status appears above the title with 12-point spacing; title uses 24-point bold; body begins 12 points after the title. The status uses `#686380`; note body remains 14-point Inter. Existing disabled bottom toolbar and top-bar controls stay unchanged.
- Design-system exception: None.
- Pen export check: Candidate frame rendered, inspected and extracted; user approved the revised pending-sync frames on 2026-12-14.


## Approved Reference Reuse

- Rename 0:10152 (fixture Nested) and Rename failure 0:9339 (fixture Personal / Personal Trips) reuse the prior approved Home/Folders references unchanged, per user direction. Both use Sheet cancel button and Android Sheet heading; iOS uses ItemSheetContent heading. Sheet heading source: `UX/NotesApp.fig` node 0:10129 / approved Rename node 0:10203; existing cancel layer 0:10209 and respective platform registered components.
- Move ready 0:10213, loading 0:10258, failed 0:10269 and empty 0:10315 reuse the approved full-screen references unchanged; their fixture is Hong Kong Itinerary, not Meeting notes. Approved 2026-12-09 in `.scratch/2026-12-09-sheet-actions/UI_contract.md`.
- The approved Move reference text boxes overlap by 2 pt at title/subtitle and by 2 pt at Personal/Current, although rendered glyphs are visually separated. Implementation must use nonoverlapping text bounds, adequate line spacing and responsive long labels; verify at runtime on both platforms.

## Planning Handoff

Every plan stage above requires a state-tagged review capture and layout check. Runtime IME boundaries must cover both fields on both platforms.
