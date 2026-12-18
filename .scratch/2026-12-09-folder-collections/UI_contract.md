# UI Contract — Folders collections

**Project design system**: `docs/product/design_system.md`
**Related spec**: `intent.md`, `specs/folders-tab.md` (FR-006, FR-007) and `specs/sample-tabs.md` (FR-002)
**Reference status**: Approved — user, 2026-12-09

## Research Decisions

- Existing runtime screens inspected: `android/app/src/main/java/com/example/notesapp/ui/tabs/screen/FoldersScreen.kt`; `ios/NotesTakingAppiOS/Views/Tabs/FoldersScreen.swift`. Both are static sample content.
- Product questions resolved before design (user, 2026-12-09): a note shows title and body preview, a folder shows its name only, and the two must look different; Collections tiles only; tiles open lists; All Notes counts active notes, Favorites and Archive count notes and folders; shared items are included; list rows are read-only.
- Editable input inventory: none. The search field stays non-editable sample content.
- Note icons (user, 2026-12-09): `primary` instead of green, in the collection lists and in the Folders tab tree and Shared section.
- Design-system exceptions: None. Frames reuse the colors and visual patterns of the approved Folders frame (`UX/NotesApp.fig` 0:4178, exception approved 2026-11-30).
- Reused registered components: none. Both platform Component Registries are empty.

## Screen States

| Screen | State ID | Design source | Design node ID | Design node role | Design image | Viewport | Required regions | State controls | Reused components | Runtime fixture | Plan stage |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Folders | folders-collections-ready | `UX/NotesApp.fig` | 0:6024 | screen-frame | `design/mockup_folders-collections-ready.png` | 390x844 | primary-content; state-controls; persistent-controls | three tiles with counts, each enabled | None — platform registries empty | folders-collections-ready-fixture | UI-1 |
| Folders | folders-collections-loading | `UX/NotesApp.fig` | 0:6197 | screen-frame | `design/mockup_folders-collections-loading.png` | 390x844 | primary-content; state-controls; persistent-controls | three tiles disabled with progress and no count | None — platform registries empty | folders-collections-loading-fixture | UI-2 |
| Folders | folders-collections-failed | `UX/NotesApp.fig` | 0:6376 | screen-frame | `design/mockup_folders-collections-failed.png` | 390x844 | primary-content; state-controls; persistent-controls | error message with Retry; tiles disabled without counts | None — platform registries empty | folders-collections-failed-fixture | UI-3 |
| Collection list | collection-all-notes | `UX/NotesApp.fig` | 0:6551 | screen-frame | `design/mockup_collection-all-notes.png` | 390x844 | primary-content; state-controls; persistent-controls | back button; title All Notes; read-only note cards with preview | None — platform registries empty | collection-all-notes-fixture | UI-4 |
| Collection list | collection-favorites | `UX/NotesApp.fig` | 0:6598 | screen-frame | `design/mockup_collection-favorites.png` | 390x844 | primary-content; state-controls; persistent-controls | back button; title Favorites; read-only folder rows and note cards | None — platform registries empty | collection-favorites-fixture | UI-5 |
| Collection list | collection-archive | `UX/NotesApp.fig` | 0:6637 | screen-frame | `design/mockup_collection-archive.png` | 390x844 | primary-content; state-controls; persistent-controls | back button; title Archive; read-only folder rows and note cards | None — platform registries empty | collection-archive-fixture | UI-6 |
| Collection list | collection-favorites-empty | `UX/NotesApp.fig` | 0:6670 | screen-frame | `design/mockup_collection-favorites-empty.png` | 390x844 | primary-content; state-controls; persistent-controls | back button; title Favorites; empty message | None — platform registries empty | collection-favorites-empty-fixture | UI-7 |

## System Chrome

- Status bar height: 57 dp (the status bar instance of the approved Folders frame).
- Dim scrim states: None.

## State Details

### UI-1 — folders-collections-ready

- Requirements: folders-tab AC-013, AC-016, AC-018.
- Entry/exit and selected controls: Selecting a tile opens its list (UI-4, UI-5, UI-6).
- Primary content and deterministic values: Tiles read "All Notes / 12 notes", "Favorites / 3 items", "Archive / 2 items"; sample search, tree and Shared stay below.
- State controls: All three tiles are enabled buttons.
- Persistent controls: Home, Folders, Settings tabs with Folders selected.
- Exact copy and interactions: Tiles read "All Notes / 12 notes", "Favorites / 3 items", "Archive / 2 items"; sample search, tree and Shared stay below. List rows have no action.
- Accessibility/responsive behavior: tiles and back expose button semantics and 48 dp targets; disabled tiles announce disabled; names stay on one line and note previews on two lines, with ellipsis; content scrolls.
- Visual anchors and icon identities: collection tile layout, collection list items (UI-4 to UI-6): note card on `surface` with `border` outline, 18 dp radius, 84 dp with a two-line `textSecondary` preview (48 dp without body); folder row on `accentPurple`, 18 dp radius, 48 dp, name only; 8 dp between items; folder and file-text icons from the approved Folders frame; chevron-left for back.
- Design-system exception: None.
- Pen export check: candidate export viewed; structural diff shows only the added frames. Promoted to `UX/NotesApp.fig` and layouts extracted after approval.

### UI-2 — folders-collections-loading

- Requirements: folders-tab AC-014.
- Entry/exit and selected controls: Shown each time the Folders tab starts loading.
- Primary content and deterministic values: Tiles keep icon and title; a small progress indicator replaces the count.
- State controls: Tiles are disabled.
- Persistent controls: Home, Folders, Settings tabs with Folders selected.
- Exact copy and interactions: Tiles keep icon and title; a small progress indicator replaces the count. List rows have no action.
- Accessibility/responsive behavior: tiles and back expose button semantics and 48 dp targets; disabled tiles announce disabled; names stay on one line and note previews on two lines, with ellipsis; content scrolls.
- Visual anchors and icon identities: collection tile layout, collection list items (UI-4 to UI-6): note card on `surface` with `border` outline, 18 dp radius, 84 dp with a two-line `textSecondary` preview (48 dp without body); folder row on `accentPurple`, 18 dp radius, 48 dp, name only; 8 dp between items; folder and file-text icons from the approved Folders frame; chevron-left for back.
- Design-system exception: None.
- Pen export check: candidate export viewed; structural diff shows only the added frames. Promoted to `UX/NotesApp.fig` and layouts extracted after approval.

### UI-3 — folders-collections-failed

- Requirements: folders-tab AC-015.
- Entry/exit and selected controls: Shown when the load fails; Retry returns to UI-2.
- Primary content and deterministic values: Below the tiles: "Couldn't load your collections." and "Retry". Tiles show "—" instead of a count.
- State controls: Tiles are disabled; Retry is enabled.
- Persistent controls: Home, Folders, Settings tabs with Folders selected.
- Exact copy and interactions: Below the tiles: "Couldn't load your collections." and "Retry". Tiles show "—" instead of a count. List rows have no action.
- Accessibility/responsive behavior: tiles and back expose button semantics and 48 dp targets; disabled tiles announce disabled; names stay on one line and note previews on two lines, with ellipsis; content scrolls.
- Visual anchors and icon identities: collection tile layout, collection list items (UI-4 to UI-6): note card on `surface` with `border` outline, 18 dp radius, 84 dp with a two-line `textSecondary` preview (48 dp without body); folder row on `accentPurple`, 18 dp radius, 48 dp, name only; 8 dp between items; folder and file-text icons from the approved Folders frame; chevron-left for back.
- Design-system exception: None.
- Pen export check: candidate export viewed; structural diff shows only the added frames. Promoted to `UX/NotesApp.fig` and layouts extracted after approval.

### UI-4 — collection-all-notes

- Requirements: folders-tab AC-018, AC-020, AC-021.
- Entry/exit and selected controls: Opened from the All Notes tile; back returns to UI-1.
- Primary content and deterministic values: Title "All Notes"; rows "Hong Kong Itinerary", "Packing List", "Meeting Notes", "Untitled note".
- State controls: Back is the only action.
- Persistent controls: Home, Folders, Settings tabs with Folders selected.
- Exact copy and interactions: Title "All Notes"; rows "Hong Kong Itinerary", "Packing List", "Meeting Notes", "Untitled note". List rows have no action.
- Accessibility/responsive behavior: tiles and back expose button semantics and 48 dp targets; disabled tiles announce disabled; names stay on one line and note previews on two lines, with ellipsis; content scrolls.
- Visual anchors and icon identities: collection tile layout, collection list items (UI-4 to UI-6): note card on `surface` with `border` outline, 18 dp radius, 84 dp with a two-line `textSecondary` preview (48 dp without body); folder row on `accentPurple`, 18 dp radius, 48 dp, name only; 8 dp between items; folder and file-text icons from the approved Folders frame; chevron-left for back.
- Design-system exception: None.
- Pen export check: candidate export viewed; structural diff shows only the added frames. Promoted to `UX/NotesApp.fig` and layouts extracted after approval.

### UI-5 — collection-favorites

- Requirements: folders-tab AC-018, AC-020, AC-021.
- Entry/exit and selected controls: Opened from the Favorites tile; back returns to UI-1.
- Primary content and deterministic values: Title "Favorites"; rows "Travel Plans" (folder), "Hong Kong Itinerary", "Meeting Notes".
- State controls: Back is the only action.
- Persistent controls: Home, Folders, Settings tabs with Folders selected.
- Exact copy and interactions: Title "Favorites"; rows "Travel Plans" (folder), "Hong Kong Itinerary", "Meeting Notes". List rows have no action.
- Accessibility/responsive behavior: tiles and back expose button semantics and 48 dp targets; disabled tiles announce disabled; names stay on one line and note previews on two lines, with ellipsis; content scrolls.
- Visual anchors and icon identities: collection tile layout, collection list items (UI-4 to UI-6): note card on `surface` with `border` outline, 18 dp radius, 84 dp with a two-line `textSecondary` preview (48 dp without body); folder row on `accentPurple`, 18 dp radius, 48 dp, name only; 8 dp between items; folder and file-text icons from the approved Folders frame; chevron-left for back.
- Design-system exception: None.
- Pen export check: candidate export viewed; structural diff shows only the added frames. Promoted to `UX/NotesApp.fig` and layouts extracted after approval.

### UI-6 — collection-archive

- Requirements: folders-tab AC-018, AC-020, AC-021.
- Entry/exit and selected controls: Opened from the Archive tile; back returns to UI-1.
- Primary content and deterministic values: Title "Archive"; rows "Old Projects" (folder), "Draft ideas".
- State controls: Back is the only action.
- Persistent controls: Home, Folders, Settings tabs with Folders selected.
- Exact copy and interactions: Title "Archive"; rows "Old Projects" (folder), "Draft ideas". List rows have no action.
- Accessibility/responsive behavior: tiles and back expose button semantics and 48 dp targets; disabled tiles announce disabled; names stay on one line and note previews on two lines, with ellipsis; content scrolls.
- Visual anchors and icon identities: collection tile layout, collection list items (UI-4 to UI-6): note card on `surface` with `border` outline, 18 dp radius, 84 dp with a two-line `textSecondary` preview (48 dp without body); folder row on `accentPurple`, 18 dp radius, 48 dp, name only; 8 dp between items; folder and file-text icons from the approved Folders frame; chevron-left for back.
- Design-system exception: None.
- Pen export check: candidate export viewed; structural diff shows only the added frames. Promoted to `UX/NotesApp.fig` and layouts extracted after approval.

### UI-7 — collection-favorites-empty

- Requirements: folders-tab AC-019, AC-020.
- Entry/exit and selected controls: Opened from a tile whose count is zero; back returns to UI-1.
- Primary content and deterministic values: Title "Favorites"; centered message "No items yet".
- State controls: Back is the only action.
- Persistent controls: Home, Folders, Settings tabs with Folders selected.
- Exact copy and interactions: Title "Favorites"; centered message "No items yet". List rows have no action.
- Accessibility/responsive behavior: tiles and back expose button semantics and 48 dp targets; disabled tiles announce disabled; names stay on one line and note previews on two lines, with ellipsis; content scrolls.
- Visual anchors and icon identities: collection tile layout, collection list items (UI-4 to UI-6): note card on `surface` with `border` outline, 18 dp radius, 84 dp with a two-line `textSecondary` preview (48 dp without body); folder row on `accentPurple`, 18 dp radius, 48 dp, name only; 8 dp between items; folder and file-text icons from the approved Folders frame; chevron-left for back.
- Design-system exception: None.
- Pen export check: candidate export viewed; structural diff shows only the added frames. Promoted to `UX/NotesApp.fig` and layouts extracted after approval.

## Planning Handoff

Plan stages UI-1 to UI-7 are verified on both platforms.
