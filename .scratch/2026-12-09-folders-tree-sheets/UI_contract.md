# UI Contract — Folders tree and sheets

**Project design system**: `docs/product/design_system.md`
**Related spec**: `intent.md`, `specs/folders-tab.md` (FR-008, FR-009, FR-010, FR-001, FR-004) and `specs/sample-tabs.md` (FR-002)
**Reference status**: Approved — user, 2026-12-09

## Research Decisions

- Existing runtime screens inspected: `android/app/src/main/java/com/example/notesapp/ui/tabs/screen/FoldersScreen.kt`; `ios/NotesTakingAppiOS/Views/Tabs/FoldersScreen.swift`. Both show a sample tree; their row buttons do nothing. The Home sheet precedent is `ios/NotesTakingAppiOS/Views/Tabs/HomeNoteOptionsSheet.swift` and `HomeScreen.kt`.
- Product questions resolved before design (user, 2026-12-09): real read-only tree; Add sheet and actions sheets; every action in the actions sheets disabled; name field in the same sheet with blank-name Create disabled; a created item reloads the tree and expands its parent; a failure keeps the sheet open with an inline error and Retry; sheets follow the Home note options sheet.
- Editable input inventory: one — the Add sheet name field (`folders_add_name_field`); see IME State Coverage.
- Design-system exceptions: None. A note row has no add button (a note cannot contain items), which differs from the sample frame 0:6024.
- Reused registered components: none. Both platform Component Registries are empty.

## Screen States

| Screen | State ID | Design source | Design node ID | Design node role | Design image | Viewport | Required regions | State controls | Reused components | Runtime fixture | Plan stage |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Folders | folders-tree-ready | `UX/NotesApp.fig` | 0:6694 | screen-frame | `design/mockup_folders-tree-ready.png` | 390x844 | primary-content; state-controls; persistent-controls | tiles enabled; folder rows with chevron, more and add; note rows with more only; Shared stays sample | None — platform registries empty | folders-tree-ready-fixture | UI-1 |
| Folders | folders-tree-loading | `UX/NotesApp.fig` | 0:6867 | screen-frame | `design/mockup_folders-tree-loading.png` | 390x844 | primary-content; state-controls; persistent-controls | tiles disabled with progress; My Notes heading with disabled add; no tree rows | None — platform registries empty | folders-tree-loading-fixture | UI-2 |
| Folders | folders-tree-failed | `UX/NotesApp.fig` | 0:7046 | screen-frame | `design/mockup_folders-tree-failed.png` | 390x844 | primary-content; state-controls; persistent-controls | error with Retry; tiles disabled; My Notes heading with disabled add; no tree rows | None — platform registries empty | folders-tree-failed-fixture | UI-3 |
| Folders | folders-tree-empty | `UX/NotesApp.fig` | 0:7221 | screen-frame | `design/mockup_folders-tree-empty.png` | 390x844 | primary-content; state-controls; persistent-controls | tiles enabled; My Notes add enabled; empty message | None — platform registries empty | folders-tree-empty-fixture | UI-4 |
| Folders | folders-add-sheet | `UX/NotesApp.fig` | 0:7395 | screen-frame | `design/mockup_folders-add-sheet.png` | 390x844 | primary-content; state-controls; persistent-controls; scrim; sheet | target folder heading; New folder enabled; New note enabled; native dismissal | None — platform registries empty | folders-add-sheet-fixture | UI-5 |
| Folders | folders-add-name-folder | `UX/NotesApp.fig` | 0:7585 | screen-frame | `design/mockup_folders-add-name-folder.png` | 390x844 | primary-content; state-controls; persistent-controls; scrim; sheet | name field; Cancel; Create | None — platform registries empty | folders-add-name-folder-fixture | UI-6 |
| Folders | folders-add-name-note | `UX/NotesApp.fig` | 0:7771 | screen-frame | `design/mockup_folders-add-name-note.png` | 390x844 | primary-content; state-controls; persistent-controls; scrim; sheet | name field; Cancel; Create | None — platform registries empty | folders-add-name-note-fixture | UI-7 |
| Folders | folders-add-name-failed | `UX/NotesApp.fig` | 0:7957 | screen-frame | `design/mockup_folders-add-name-failed.png` | 390x844 | primary-content; state-controls; persistent-controls; scrim; sheet | name field with entered name; inline error; Cancel; Retry | None — platform registries empty | folders-add-name-failed-fixture | UI-8 |
| Folders | folders-folder-actions | `UX/NotesApp.fig` | 0:8144 | screen-frame | `design/mockup_folders-folder-actions.png` | 390x844 | primary-content; state-controls; persistent-controls; scrim; sheet | folder heading; Add to favorites, Move to, Description, Rename, Archive all disabled | None — platform registries empty | folders-folder-actions-fixture | UI-9 |
| Folders | folders-note-actions | `UX/NotesApp.fig` | 0:8348 | screen-frame | `design/mockup_folders-note-actions.png` | 390x844 | primary-content; state-controls; persistent-controls; scrim; sheet | note heading; Add to favorites, Move to, Rename, Archive all disabled | None — platform registries empty | folders-note-actions-fixture | UI-10 |

## System Chrome

- Status bar height: 57 dp (the status bar instance of the approved Folders frame).
- Dim scrim states: folders-add-sheet, folders-add-name-folder, folders-add-name-note, folders-add-name-failed, folders-folder-actions, folders-note-actions.

## IME State Coverage

| Screen | Input tag | Window viewport | Keyboard closed state | Keyboard open state | Dismissed state | Layout policy | Keyboard behavior | Required visible tags |
|---|---|---|---|---|---|---|---|---|
| Folders | folders_add_name_field | 390x844 | folders-add-name-folder | instrumented-only | folders-add-name-folder | resize | sheet-stays-open | folders_add_name_field; folders_add_create; folders_add_cancel |

## State Details

### UI-1 — folders-tree-ready

- Requirements: folders-tab AC-022, AC-023.
- Entry/exit and selected controls: Selecting a folder expands or collapses it; selecting a note does nothing; `…` opens UI-9 or UI-10; a folder `+` or the My Notes `+` opens UI-5.
- Primary content and deterministic values: The account's folders and notes; Personal expanded showing Travel Plans, Hong Kong Itinerary, Health & Fitness; Work and Ideas collapsed.
- State controls: tiles enabled; folder rows with chevron, more and add; note rows with more only; Shared stays sample.
- Persistent controls: Home, Folders, Settings tabs with Folders selected.
- Exact copy and interactions: as in primary content; see entry/exit.
- Accessibility/responsive behavior: every control has a 48 dp target and a label; disabled options announce disabled; names stay on one line with ellipsis; the tree scrolls; native sheet dismissal is kept.
- Visual anchors and icon identities: tree rows 37 dp as in the approved Folders frame (node 0:6024), note rows without the add button; chevron, folder, file-text, more-horizontal and plus icons from the approved Folders frame.
- Design-system exception: None.
- Pen export check: candidate render viewed; icon identities and glyphs checked. Layout extraction pending promotion.

### UI-2 — folders-tree-loading

- Requirements: folders-tab AC-025.
- Entry/exit and selected controls: Shown each time the Folders tab starts loading; the tree appears when the load succeeds.
- Primary content and deterministic values: Tiles keep icon and title with progress; the tree area is empty.
- State controls: tiles disabled with progress; My Notes heading with disabled add; no tree rows.
- Persistent controls: Home, Folders, Settings tabs with Folders selected.
- Exact copy and interactions: as in primary content; see entry/exit.
- Accessibility/responsive behavior: every control has a 48 dp target and a label; disabled options announce disabled; names stay on one line with ellipsis; the tree scrolls; native sheet dismissal is kept.
- Visual anchors and icon identities: tree rows 37 dp as in the approved Folders frame (node 0:6024), note rows without the add button; chevron, folder, file-text, more-horizontal and plus icons from the approved Folders frame.
- Design-system exception: None.
- Pen export check: candidate render viewed; icon identities and glyphs checked. Layout extraction pending promotion.

### UI-3 — folders-tree-failed

- Requirements: folders-tab AC-025.
- Entry/exit and selected controls: Shown when the load fails; Retry reloads.
- Primary content and deterministic values: Message "Couldn't load your collections." with Retry; the tree area is empty.
- State controls: error with Retry; tiles disabled; My Notes heading with disabled add; no tree rows.
- Persistent controls: Home, Folders, Settings tabs with Folders selected.
- Exact copy and interactions: as in primary content; see entry/exit.
- Accessibility/responsive behavior: every control has a 48 dp target and a label; disabled options announce disabled; names stay on one line with ellipsis; the tree scrolls; native sheet dismissal is kept.
- Visual anchors and icon identities: tree rows 37 dp as in the approved Folders frame (node 0:6024), note rows without the add button; chevron, folder, file-text, more-horizontal and plus icons from the approved Folders frame.
- Design-system exception: None.
- Pen export check: candidate render viewed; icon identities and glyphs checked. Layout extraction pending promotion.

### UI-4 — folders-tree-empty

- Requirements: folders-tab AC-024.
- Entry/exit and selected controls: Shown when the account has no active folders or notes; the My Notes `+` opens UI-5 for the top level.
- Primary content and deterministic values: Message "No folders or notes yet" under the My Notes heading.
- State controls: tiles enabled; My Notes add enabled; empty message.
- Persistent controls: Home, Folders, Settings tabs with Folders selected.
- Exact copy and interactions: as in primary content; see entry/exit.
- Accessibility/responsive behavior: every control has a 48 dp target and a label; disabled options announce disabled; names stay on one line with ellipsis; the tree scrolls; native sheet dismissal is kept.
- Visual anchors and icon identities: tree rows 37 dp as in the approved Folders frame (node 0:6024), note rows without the add button; chevron, folder, file-text, more-horizontal and plus icons from the approved Folders frame.
- Design-system exception: None.
- Pen export check: candidate render viewed; icon identities and glyphs checked. Layout extraction pending promotion.

### UI-5 — folders-add-sheet

- Requirements: folders-tab AC-026.
- Entry/exit and selected controls: Opened by an add button; New folder opens UI-6, New note opens UI-7; the scrim, back or swipe dismisses it with no change.
- Primary content and deterministic values: Sheet titled with the target folder (Personal) and subtitle "Add to folder", then New folder and New note.
- State controls: target folder heading; New folder enabled; New note enabled; native dismissal.
- Persistent controls: Home, Folders, Settings tabs with Folders selected beneath a dim scrim.
- Exact copy and interactions: as in primary content; see entry/exit.
- Accessibility/responsive behavior: every control has a 48 dp target and a label; disabled options announce disabled; names stay on one line with ellipsis; the tree scrolls; native sheet dismissal is kept.
- Visual anchors and icon identities: tree rows 37 dp as in the approved Folders frame (node 0:6024), note rows without the add button; edge-attached iOS-style sheet on `background` with 28 dp top radius, 36 x 5 grabber, centred title and subtitle without an icon chip or divider, 52 dp option rows with no card or border, 52 dp-inset 50 dp buttons with 14 dp radius, no home indicator drawn (the system draws it; the bottom 34 dp is reserved); folder, file-text, star, folder-input, pencil and archive icons (Archive row as in the Home note options sheet).
- Design-system exception: None.
- Pen export check: candidate render viewed; icon identities and glyphs checked. Layout extraction pending promotion.

### UI-6 — folders-add-name-folder

- Requirements: folders-tab AC-027.
- Entry/exit and selected controls: Opened from UI-5; Cancel dismisses; Create with a nonblank name creates the folder, closes the sheet, reloads and expands the parent.
- Primary content and deterministic values: Sheet titled "New folder", subtitle "In Personal", field containing "Projects", Cancel and Create.
- State controls: name field; Cancel; Create.
- Persistent controls: Home, Folders, Settings tabs with Folders selected beneath a dim scrim.
- Exact copy and interactions: as in primary content; see entry/exit.
- Accessibility/responsive behavior: every control has a 48 dp target and a label; disabled options announce disabled; names stay on one line with ellipsis; the tree scrolls; the sheet follows the iOS-style sheet of the Folders frames and stays open while typing.
- Visual anchors and icon identities: tree rows 37 dp as in the approved Folders frame (node 0:6024), note rows without the add button; edge-attached iOS-style sheet on `background` with 28 dp top radius, 36 x 5 grabber, centred title and subtitle without an icon chip or divider, 52 dp option rows with no card or border, 52 dp-inset 50 dp buttons with 14 dp radius, no home indicator drawn (the system draws it; the bottom 34 dp is reserved); folder, file-text, star, folder-input, pencil and archive icons (Archive row as in the Home note options sheet).
- Design-system exception: None.
- Pen export check: candidate render viewed; icon identities and glyphs checked. Layout extraction pending promotion.

### UI-7 — folders-add-name-note

- Requirements: folders-tab AC-027.
- Entry/exit and selected controls: Opened from UI-5; same as UI-6 for an empty note.
- Primary content and deterministic values: Sheet titled "New note", subtitle "In Personal", field containing "Packing list", Cancel and Create.
- State controls: name field; Cancel; Create.
- Persistent controls: Home, Folders, Settings tabs with Folders selected beneath a dim scrim.
- Exact copy and interactions: as in primary content; see entry/exit.
- Accessibility/responsive behavior: every control has a 48 dp target and a label; disabled options announce disabled; names stay on one line with ellipsis; the tree scrolls; the sheet follows the iOS-style sheet of the Folders frames and stays open while typing.
- Visual anchors and icon identities: tree rows 37 dp as in the approved Folders frame (node 0:6024), note rows without the add button; edge-attached iOS-style sheet on `background` with 28 dp top radius, 36 x 5 grabber, centred title and subtitle without an icon chip or divider, 52 dp option rows with no card or border, 52 dp-inset 50 dp buttons with 14 dp radius, no home indicator drawn (the system draws it; the bottom 34 dp is reserved); folder, file-text, star, folder-input, pencil and archive icons (Archive row as in the Home note options sheet).
- Design-system exception: None.
- Pen export check: candidate render viewed; icon identities and glyphs checked. Layout extraction pending promotion.

### UI-8 — folders-add-name-failed

- Requirements: folders-tab AC-029.
- Entry/exit and selected controls: Shown when creation fails; the sheet stays open with the entered name; Retry sends the request again; Cancel dismisses.
- Primary content and deterministic values: Sheet titled "New folder", field "Projects", error "Couldn’t create it. Check your connection and try again.", Cancel and Retry.
- State controls: name field with entered name; inline error; Cancel; Retry.
- Persistent controls: Home, Folders, Settings tabs with Folders selected beneath a dim scrim.
- Exact copy and interactions: as in primary content; see entry/exit.
- Accessibility/responsive behavior: every control has a 48 dp target and a label; disabled options announce disabled; names stay on one line with ellipsis; the tree scrolls; the sheet follows the iOS-style sheet of the Folders frames and stays open while typing.
- Visual anchors and icon identities: tree rows 37 dp as in the approved Folders frame (node 0:6024), note rows without the add button; edge-attached iOS-style sheet on `background` with 28 dp top radius, 36 x 5 grabber, centred title and subtitle without an icon chip or divider, 52 dp option rows with no card or border, 52 dp-inset 50 dp buttons with 14 dp radius, no home indicator drawn (the system draws it; the bottom 34 dp is reserved); folder, file-text, star, folder-input, pencil and archive icons (Archive row as in the Home note options sheet).
- Design-system exception: None.
- Pen export check: candidate render viewed; icon identities and glyphs checked. Layout extraction pending promotion.

### UI-9 — folders-folder-actions

- Requirements: folders-tab AC-031, AC-033.
- Entry/exit and selected controls: Opened by a folder row's `…`; every option is disabled; scrim, back or swipe dismisses it.
- Primary content and deterministic values: Sheet titled "Personal", subtitle "Folder options", five disabled rows (Archive in `error` tint).
- State controls: folder heading; Add to favorites, Move to, Description, Rename, Archive all disabled.
- Persistent controls: Home, Folders, Settings tabs with Folders selected beneath a dim scrim.
- Exact copy and interactions: as in primary content; no action in the sheet changes data.
- Accessibility/responsive behavior: every control has a 48 dp target and a label; disabled options announce disabled; names stay on one line with ellipsis; the tree scrolls; native sheet dismissal is kept.
- Visual anchors and icon identities: tree rows 37 dp as in the approved Folders frame (node 0:6024), note rows without the add button; edge-attached iOS-style sheet on `background` with 28 dp top radius, 36 x 5 grabber, centred title and subtitle without an icon chip or divider, 52 dp option rows with no card or border, 52 dp-inset 50 dp buttons with 14 dp radius, no home indicator drawn (the system draws it; the bottom 34 dp is reserved); folder, file-text, star, folder-input, pencil and archive icons (Archive row as in the Home note options sheet).
- Design-system exception: None.
- Pen export check: candidate render viewed; icon identities and glyphs checked. Layout extraction pending promotion.

### UI-10 — folders-note-actions

- Requirements: folders-tab AC-032, AC-033.
- Entry/exit and selected controls: Opened by a note row's `…`; every option is disabled; scrim, back or swipe dismisses it.
- Primary content and deterministic values: Sheet titled "Hong Kong Itinerary", subtitle "Note options", four disabled rows (Archive in `error` tint).
- State controls: note heading; Add to favorites, Move to, Rename, Archive all disabled.
- Persistent controls: Home, Folders, Settings tabs with Folders selected beneath a dim scrim.
- Exact copy and interactions: as in primary content; no action in the sheet changes data.
- Accessibility/responsive behavior: every control has a 48 dp target and a label; disabled options announce disabled; names stay on one line with ellipsis; the tree scrolls; native sheet dismissal is kept.
- Visual anchors and icon identities: tree rows 37 dp as in the approved Folders frame (node 0:6024), note rows without the add button; edge-attached iOS-style sheet on `background` with 28 dp top radius, 36 x 5 grabber, centred title and subtitle without an icon chip or divider, 52 dp option rows with no card or border, 52 dp-inset 50 dp buttons with 14 dp radius, no home indicator drawn (the system draws it; the bottom 34 dp is reserved); folder, file-text, star, folder-input, pencil and archive icons (Archive row as in the Home note options sheet).
- Design-system exception: None.
- Pen export check: candidate render viewed; icon identities and glyphs checked. Layout extraction pending promotion.

## Planning Handoff

Plan stage IDs UI-1 to UI-10 are verified in `intent.md` `### UI State Verification`, one review-capture method and one structural-check method per state.
