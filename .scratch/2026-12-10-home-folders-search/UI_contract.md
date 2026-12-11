# UI Contract — Search on the Home and Folders tabs

**Project design system**: `docs/product/design_system.md`
**Related spec**: `intent.md`, `specs/home-tab.md` (FR-003, FR-015) and `specs/folders-tab.md` (FR-016)
**Reference status**: Approved — user, 2026-12-10

## Research Decisions

- Existing runtime screens inspected: `android/app/src/main/java/com/example/notesapp/ui/tabs/screen/{AppComponents,HomeScreen,FoldersScreen}.kt`; `ios/NotesTakingAppiOS/Views/Tabs/AppComponents.swift`. Both `AppSearch` views are a static label. Approved frames: `UX/NotesApp.fig` 0:5686 (Home with note options), 0:6694 (Folders tree), 0:6598 (collection list rows, no longer used for results).
- Product questions resolved before design: `intent.md` (Folders results shown as a tree that keeps the tree actions, AC-048 and AC-049, all words in any order, accents ignored, existing order) and assumption A4 (the three tiles stay above Folders results).
- Editable input inventory: `home_search_field` and `folders_search_field`; see IME State Coverage. The Add, Rename and Description sheet fields (`folders_add_name_field`, `sheet_rename_field`, `sheet_description_field`) are now reachable from search results (AC-049); the sheets and their IME behavior are unchanged and stay as approved in `2026-12-09-folders-tree-sheets` and `2026-12-09-sheet-actions`, so no new frame or IME row is added here. Opening a sheet dismisses the search keyboard.
- Design-system exceptions: None. Frames reuse the colors and patterns of the approved Home and Folders frames.
- Design source: the approved frames are in `UX/NotesApp.fig`.
- IME open state: no frame draws a keyboard (`instrumented-only`). `home-search-typing` shows the focused field, caret and live results without it.
- The idle states reuse the approved frames 0:5686 and 0:6694 unchanged. Home frames are 390x844; their PNGs export at 394x850 because of shadow bounds, within the gate tolerance.
- Variant frames: none. A generated `home-search-results` variant was refused because the clone lost folder-card instance overrides, so it is designed in full.
- Reused registered components: none. Both platform Component Registries are empty. `AppSearch` is an app-local view, not a registry entry.

## Screen States

| Screen | State ID | Design source | Design node ID | Design node role | Design image | Viewport | Required regions | State controls | Reused components | Runtime fixture | Plan stage |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Home | home-search-idle | `UX/NotesApp.fig` | 0:5686 | screen-frame | `design/mockup_home-search-idle.png` | 390x844 | primary-content; state-controls; persistent-controls | search field empty with placeholder, no clear button; folder cards and note option buttons enabled | None — platform registries empty | home-search-idle-fixture | UI-1 |
| Home | home-search-typing | `UX/NotesApp.fig` | 0:10401 | screen-frame | `design/mockup_home-search-typing.png` | 390x844 | primary-content; state-controls; persistent-controls | focused field with caret and query "pla"; clear button enabled; folder cards and note option buttons enabled | None — platform registries empty | home-search-typing-fixture | UI-2 |
| Home | home-search-results | `UX/NotesApp.fig` | 0:11141 | screen-frame | `design/mockup_home-search-results.png` | 390x844 | primary-content; state-controls; persistent-controls | unfocused field with query "plan"; clear button enabled; folder cards and note option buttons enabled | None — platform registries empty | home-search-results-fixture | UI-3 |
| Home | home-search-no-matches | `UX/NotesApp.fig` | 0:10460 | screen-frame | `design/mockup_home-search-no-matches.png` | 390x844 | primary-content; state-controls; persistent-controls | field with query; clear button enabled; search empty message; folder cards enabled | None — platform registries empty | home-search-no-matches-fixture | UI-4 |
| Home | home-search-loading | `UX/NotesApp.fig` | 0:10512 | screen-frame | `design/mockup_home-search-loading.png` | 390x844 | primary-content; state-controls; persistent-controls | field enabled with query and clear button; shared Home loading indicator; no cards | None — platform registries empty | home-search-loading-fixture | UI-5 |
| Home | home-search-failed | `UX/NotesApp.fig` | 0:10562 | screen-frame | `design/mockup_home-search-failed.png` | 390x844 | primary-content; state-controls; persistent-controls | field enabled with query and clear button; one shared error with one Retry | None — platform registries empty | home-search-failed-fixture | UI-6 |
| Folders | folders-search-idle | `UX/NotesApp.fig` | 0:6694 | screen-frame | `design/mockup_folders-search-idle.png` | 390x844 | primary-content; state-controls; persistent-controls | search field empty with placeholder, no clear button; tiles, tree and Shared as delivered | None — platform registries empty | folders-search-idle-fixture | UI-7 |
| Folders | folders-search-results | `UX/NotesApp.fig` | 0:11199 | screen-frame | `design/mockup_folders-search-results.png` | 390x844 | primary-content; state-controls; persistent-controls | field with query "plan"; clear button enabled; tiles enabled; tree rows with more and (folders) add buttons enabled; My Notes add button enabled | None — platform registries empty | folders-search-results-fixture | UI-8 |
| Folders | folders-search-no-matches | `UX/NotesApp.fig` | 0:10603 | screen-frame | `design/mockup_folders-search-no-matches.png` | 390x844 | primary-content; state-controls; persistent-controls | field with query; clear button enabled; tiles enabled; search empty message | None — platform registries empty | folders-search-no-matches-fixture | UI-9 |
| Folders | folders-search-loading | `UX/NotesApp.fig` | 0:10780 | screen-frame | `design/mockup_folders-search-loading.png` | 390x844 | primary-content; state-controls; persistent-controls | field enabled with query and clear button; tiles disabled with progress; progress in the results area | None — platform registries empty | folders-search-loading-fixture | UI-10 |
| Folders | folders-search-failed | `UX/NotesApp.fig` | 0:10963 | screen-frame | `design/mockup_folders-search-failed.png` | 390x844 | primary-content; state-controls; persistent-controls | field enabled with query and clear button; tiles disabled without counts; one error with one Retry | None — platform registries empty | folders-search-failed-fixture | UI-11 |

## System Chrome

- Status bar height: 62 dp on Home frames, 57 dp on Folders frames (the status bar of each approved base frame).
- Dim scrim states: None.

## IME State Coverage

| Screen | Input tag | Window viewport | Keyboard closed state | Keyboard open state | Dismissed state | Layout policy | Keyboard behavior | Required visible tags |
|---|---|---|---|---|---|---|---|---|
| Home | home_search_field | 390x844 | home-search-results | instrumented-only | home-search-results | resize | screen-toolbar-dismissed | home_search_field; home_search_clear; notes_title_list |
| Folders | folders_search_field | 390x844 | folders-search-results | instrumented-only | folders-search-results | resize | screen-toolbar-dismissed | folders_search_field; folders_search_clear; folders_search_results |

## State Details

### UI-1 — home-search-idle

- Requirements: home-tab AC-037, AC-038, AC-040.
- Entry/exit and selected controls: Shown when the field is empty or has only spaces, including after clear and after a session change (query discarded). Selecting the field focuses it and opens the keyboard (UI-2).
- Primary content and deterministic values: The full list of the selected filter, as delivered. The approved frame shows the Plans folder selected with one note.
- State controls: search field empty with placeholder, no clear button; folder cards and note option buttons enabled.
- Persistent controls: Home, Folders, Settings tabs with Home selected; floating add button.
- Exact copy and interactions: Placeholder "Search your notes...". No submit action.
- Accessibility/responsive behavior: field identifier `home_search_field`, labelled by the placeholder; clear button identifier `home_search_clear`, label "Clear search", 48 x 48 touch target extending past the 16 dp icon; the field grows with text scale; a long query scrolls inside the field on one line; content scrolls; RTL mirrors icon and clear button.
- Visual anchors and icon identities: search field as in the approved frame: `neutralFill`, 8 dp radius, 16 dp search icon in `searchIcon`; query in `textPrimary` 14, placeholder in `textSecondary`; trailing 16 dp x icon in `textSecondary` inside the field; note cards and folder cards of the approved Home frames.
- Design-system exception: None.
- Pen export check: render viewed; icon identities and glyphs checked, no missing glyphs seen. Online font providers were unreachable during export.

### UI-2 — home-search-typing

- Requirements: home-tab AC-005, AC-036, AC-038, AC-041, AC-042, AC-043.
- Entry/exit and selected controls: Focusing the field opens the keyboard; every edit filters the list of the selected filter at once. The keyboard search key and scrolling the results dismiss the keyboard and keep the query (UI-3). Clear empties the field, keeps focus and restores the full list.
- Primary content and deterministic values: All Notes selected; heading "Notes"; two matching cards "Project synthesis" and "Travel plans" in the list order.
- State controls: focused field with caret and query "pla"; clear button enabled; folder cards and note option buttons enabled.
- Persistent controls: Home, Folders, Settings tabs with Home selected; floating add button. While the keyboard is open the tab bar and floating add button are hidden behind it and the results scroll above it.
- Exact copy and interactions: Query "pla" (part of a word matches). Clear button label "Clear search".
- Accessibility/responsive behavior: field identifier `home_search_field`, labelled by the placeholder; clear button identifier `home_search_clear`, label "Clear search", 48 x 48 touch target extending past the 16 dp icon; the field grows with text scale; a long query scrolls inside the field on one line; content scrolls; RTL mirrors icon and clear button.
- Visual anchors and icon identities: search field as in the approved frame: `neutralFill`, 8 dp radius, 16 dp search icon in `searchIcon`; query in `textPrimary` 14, placeholder in `textSecondary`; trailing 16 dp x icon in `textSecondary` inside the field; caret in `primary` while focused; note cards and folder cards of the approved Home frames.
- Design-system exception: None.
- Pen export check: render viewed; icon identities and glyphs checked, no missing glyphs seen. Online font providers were unreachable during export.

### UI-3 — home-search-results

- Requirements: home-tab AC-005, AC-036, AC-038, AC-041, AC-042, AC-043.
- Entry/exit and selected controls: Query kept after the keyboard is dismissed and when another folder card is selected. Selecting the field focuses it again. Clear returns to UI-1.
- Primary content and deterministic values: All Notes selected; heading "Notes"; two matching cards "Project synthesis" and "Travel plans" in the list order.
- State controls: unfocused field with query "plan"; clear button enabled; folder cards and note option buttons enabled.
- Persistent controls: Home, Folders, Settings tabs with Home selected; floating add button.
- Exact copy and interactions: Query "plan". Clear button label "Clear search".
- Accessibility/responsive behavior: field identifier `home_search_field`, labelled by the placeholder; clear button identifier `home_search_clear`, label "Clear search", 48 x 48 touch target extending past the 16 dp icon; the field grows with text scale; a long query scrolls inside the field on one line; content scrolls; RTL mirrors icon and clear button.
- Visual anchors and icon identities: search field as in the approved frame: `neutralFill`, 8 dp radius, 16 dp search icon in `searchIcon`; query in `textPrimary` 14, placeholder in `textSecondary`; trailing 16 dp x icon in `textSecondary` inside the field; note cards and folder cards of the approved Home frames.
- Design-system exception: None.
- Pen export check: render viewed; icon identities and glyphs checked, no missing glyphs seen. Online font providers were unreachable during export.

### UI-4 — home-search-no-matches

- Requirements: home-tab AC-006, AC-038.
- Entry/exit and selected controls: Shown when no note of the selected filter matches. Editing or clearing the query, or selecting another folder card, updates the result.
- Primary content and deterministic values: All Notes selected; heading "Notes"; no cards; message below the heading. Query "zebra".
- State controls: field with query; clear button enabled; search empty message; folder cards enabled.
- Persistent controls: Home, Folders, Settings tabs with Home selected; floating add button.
- Exact copy and interactions: "No notes match your search."
- Accessibility/responsive behavior: field identifier `home_search_field`, labelled by the placeholder; clear button identifier `home_search_clear`, label "Clear search", 48 x 48 touch target extending past the 16 dp icon; the field grows with text scale; a long query scrolls inside the field on one line; content scrolls; RTL mirrors icon and clear button.
- Visual anchors and icon identities: search field as in the approved frame: `neutralFill`, 8 dp radius, 16 dp search icon in `searchIcon`; query in `textPrimary` 14, placeholder in `textSecondary`; trailing 16 dp x icon in `textSecondary` inside the field; note cards and folder cards of the approved Home frames.
- Design-system exception: None.
- Pen export check: render viewed; icon identities and glyphs checked, no missing glyphs seen. Online font providers were unreachable during export.

### UI-5 — home-search-loading

- Requirements: home-tab AC-039.
- Entry/exit and selected controls: Shown while Home loads and a query is present; the filtered list appears when the load succeeds.
- Primary content and deterministic values: The delivered Home loading state (folder skeletons and shared indicator) with query "plan" in the field.
- State controls: field enabled with query and clear button; shared Home loading indicator; no cards.
- Persistent controls: Home, Folders, Settings tabs with Home selected; floating add button.
- Exact copy and interactions: "Loading your previews…".
- Accessibility/responsive behavior: field identifier `home_search_field`, labelled by the placeholder; clear button identifier `home_search_clear`, label "Clear search", 48 x 48 touch target extending past the 16 dp icon; the field grows with text scale; a long query scrolls inside the field on one line; content scrolls; RTL mirrors icon and clear button.
- Visual anchors and icon identities: search field as in the approved frame: `neutralFill`, 8 dp radius, 16 dp search icon in `searchIcon`; query in `textPrimary` 14, placeholder in `textSecondary`; trailing 16 dp x icon in `textSecondary` inside the field; note cards and folder cards of the approved Home frames.
- Design-system exception: None.
- Pen export check: render viewed; icon identities and glyphs checked, no missing glyphs seen. Online font providers were unreachable during export.

### UI-6 — home-search-failed

- Requirements: home-tab AC-039.
- Entry/exit and selected controls: Shown when the shared load fails and a query is present; Retry reloads and keeps the query.
- Primary content and deterministic values: The delivered Home failure state with query "plan" in the field. No second Retry and no search message.
- State controls: field enabled with query and clear button; one shared error with one Retry.
- Persistent controls: Home, Folders, Settings tabs with Home selected; floating add button.
- Exact copy and interactions: "Couldn’t load your previews." and "Retry".
- Accessibility/responsive behavior: field identifier `home_search_field`, labelled by the placeholder; clear button identifier `home_search_clear`, label "Clear search", 48 x 48 touch target extending past the 16 dp icon; the field grows with text scale; a long query scrolls inside the field on one line; content scrolls; RTL mirrors icon and clear button.
- Visual anchors and icon identities: search field as in the approved frame: `neutralFill`, 8 dp radius, 16 dp search icon in `searchIcon`; query in `textPrimary` 14, placeholder in `textSecondary`; trailing 16 dp x icon in `textSecondary` inside the field; note cards and folder cards of the approved Home frames.
- Design-system exception: None.
- Pen export check: render viewed; icon identities and glyphs checked, no missing glyphs seen. Online font providers were unreachable during export.

### UI-7 — folders-search-idle

- Requirements: folders-tab AC-003, AC-006, AC-055.
- Entry/exit and selected controls: Shown when the field is empty or has only spaces, including after clear and after a session change. Selecting the field focuses it; results appear when the query is not blank. The tree keeps its expanded folders.
- Primary content and deterministic values: The delivered tree-ready screen (approved frame).
- State controls: search field empty with placeholder, no clear button; tiles, tree and Shared as delivered.
- Persistent controls: Home, Folders, Settings tabs with Folders selected.
- Exact copy and interactions: Placeholder "Search your notes...".
- Accessibility/responsive behavior: field identifier `folders_search_field`, labelled by the placeholder; clear button identifier `folders_search_clear`, label "Clear search", 48 x 48 touch target extending past the 16 dp icon; the field grows with text scale; a long query scrolls inside the field on one line; content scrolls; RTL mirrors icon and clear button.
- Visual anchors and icon identities: search field as in the approved frame: `neutralFill`, 8 dp radius, 16 dp search icon in `searchIcon`; query in `textPrimary` 14, placeholder in `textSecondary`; trailing 16 dp x icon in `textSecondary` inside the field; result rows as in the collection lists (frame 0:6598): folder row `accentPurple` 48 dp name only; note card `surface` with `border` outline, 18 dp radius, two-line `textSecondary` preview (48 dp without body); 8 dp between rows.
- Design-system exception: None.
- Pen export check: render viewed; icon identities and glyphs checked, no missing glyphs seen. Online font providers were unreachable during export.

### UI-8 — folders-search-results

- Requirements: folders-tab AC-048 to AC-053, AC-056 to AC-060; AC-002, AC-011, FR-009 to FR-015.
- Entry/exit and selected controls: A non-blank query turns My Notes and Shared into a tree of the matches under the tiles. Selecting a folder row expands or collapses its matching contents; selecting a note does nothing. More and add buttons and the My Notes add button open the same sheets as the tree. After a rename, move, favorite or archive the query stays and the results update; after a create the query is cleared and the notes tree shows the new item. The keyboard search key and scrolling dismiss the keyboard and keep the query. Clear restores the tree with its previous expanded folders.
- Primary content and deterministic values: My Notes: Personal (parent only, expanded) > Travel Plans (match, expanded) > "Day 1 plan" (match, depth 2); Personal > "Hong Kong Itinerary" (body match, depth 1); Work (parent only) > Projects (parent only) > "Quarterly roadmap" (body match, depth 2, normally collapsed); "Meal plans" (folder match with no matching child, no chevron); "Untitled note" (body match, root). Shared: "Release plan" (shared match). Non-matching siblings are hidden; no body excerpts, highlight, ranking or result count.
- State controls: field with query "plan"; clear button enabled; tiles enabled; tree rows with more and (folders) add buttons enabled; My Notes add button enabled.
- Persistent controls: Home, Folders, Settings tabs with Folders selected.
- Exact copy and interactions: Query "plan". Headings "My Notes" and "Shared". Untitled label "Untitled note" (a folder uses the delivered untitled-folder label). Clear button label "Clear search". The My Notes heading and its add button stay when only shared items match; the Shared heading is hidden when no shared item matches; when nothing matches at all, UI-9 applies. Shared items keep the read-only limits of AC-011 in their sheets.
- Accessibility/responsive behavior: field identifier `folders_search_field`, labelled by the placeholder; clear button identifier `folders_search_clear`, label "Clear search", 48 x 48 touch target extending past the 16 dp icon; the field grows with text scale; a long query scrolls inside the field on one line; row and heading buttons keep the tree labels, identifiers and 48 x 48 targets; content scrolls; RTL mirrors icon and clear button.
- Visual anchors and icon identities: search field as in the other search frames; tree rows, more and add buttons as in the approved Folders frame 0:6694: 37 dp, 24 dp indent per depth, folder and file-text icons in `primary`, folder names medium and note titles regular; down chevron on a folder with matching children, no chevron on a matching folder with none; note rows have more only; the Shared heading has no add button.
- Design-system exception: None.
- Pen export check: render viewed; icon identities and glyphs checked, no missing glyphs seen. Online font providers were unreachable during export.

### UI-9 — folders-search-no-matches

- Requirements: folders-tab AC-005, AC-048.
- Entry/exit and selected controls: Shown when nothing in the account matches. Editing or clearing the query updates the area under the tiles.
- Primary content and deterministic values: Tiles, then the message centred in the results area. Query "zebra".
- State controls: field with query; clear button enabled; tiles enabled; search empty message.
- Persistent controls: Home, Folders, Settings tabs with Folders selected.
- Exact copy and interactions: "No folders or notes match your search."
- Accessibility/responsive behavior: field identifier `folders_search_field`, labelled by the placeholder; clear button identifier `folders_search_clear`, label "Clear search", 48 x 48 touch target extending past the 16 dp icon; the field grows with text scale; a long query scrolls inside the field on one line; content scrolls; RTL mirrors icon and clear button.
- Visual anchors and icon identities: search field as in the approved frame: `neutralFill`, 8 dp radius, 16 dp search icon in `searchIcon`; query in `textPrimary` 14, placeholder in `textSecondary`; trailing 16 dp x icon in `textSecondary` inside the field; result rows as in the collection lists (frame 0:6598): folder row `accentPurple` 48 dp name only; note card `surface` with `border` outline, 18 dp radius, two-line `textSecondary` preview (48 dp without body); 8 dp between rows.
- Design-system exception: None.
- Pen export check: render viewed; icon identities and glyphs checked, no missing glyphs seen. Online font providers were unreachable during export.

### UI-10 — folders-search-loading

- Requirements: folders-tab AC-014, AC-054.
- Entry/exit and selected controls: Shown while items load and a query is present; results appear when the load succeeds.
- Primary content and deterministic values: Tiles in their loading state; one progress indicator centred in the results area; no tree, no Shared, no rows.
- State controls: field enabled with query and clear button; tiles disabled with progress; progress in the results area.
- Persistent controls: Home, Folders, Settings tabs with Folders selected.
- Exact copy and interactions: Query "plan". Progress is announced as "Loading".
- Accessibility/responsive behavior: field identifier `folders_search_field`, labelled by the placeholder; clear button identifier `folders_search_clear`, label "Clear search", 48 x 48 touch target extending past the 16 dp icon; the field grows with text scale; a long query scrolls inside the field on one line; content scrolls; RTL mirrors icon and clear button.
- Visual anchors and icon identities: search field as in the approved frame: `neutralFill`, 8 dp radius, 16 dp search icon in `searchIcon`; query in `textPrimary` 14, placeholder in `textSecondary`; trailing 16 dp x icon in `textSecondary` inside the field; result rows as in the collection lists (frame 0:6598): folder row `accentPurple` 48 dp name only; note card `surface` with `border` outline, 18 dp radius, two-line `textSecondary` preview (48 dp without body); 8 dp between rows.
- Design-system exception: None.
- Pen export check: render viewed; icon identities and glyphs checked, no missing glyphs seen. Online font providers were unreachable during export.

### UI-11 — folders-search-failed

- Requirements: folders-tab AC-015, AC-054.
- Entry/exit and selected controls: Shown when the load fails and a query is present. Retry loads again (UI-10) and keeps the query; results appear on success.
- Primary content and deterministic values: Tiles show "—"; the same error and Retry as the tree in the results area, once; no tree, no Shared.
- State controls: field enabled with query and clear button; tiles disabled without counts; one error with one Retry.
- Persistent controls: Home, Folders, Settings tabs with Folders selected.
- Exact copy and interactions: "Couldn't load your collections." and "Retry".
- Accessibility/responsive behavior: field identifier `folders_search_field`, labelled by the placeholder; clear button identifier `folders_search_clear`, label "Clear search", 48 x 48 touch target extending past the 16 dp icon; the field grows with text scale; a long query scrolls inside the field on one line; content scrolls; RTL mirrors icon and clear button.
- Visual anchors and icon identities: search field as in the approved frame: `neutralFill`, 8 dp radius, 16 dp search icon in `searchIcon`; query in `textPrimary` 14, placeholder in `textSecondary`; trailing 16 dp x icon in `textSecondary` inside the field; result rows as in the collection lists (frame 0:6598): folder row `accentPurple` 48 dp name only; note card `surface` with `border` outline, 18 dp radius, two-line `textSecondary` preview (48 dp without body); 8 dp between rows.
- Design-system exception: None.
- Pen export check: render viewed; icon identities and glyphs checked, no missing glyphs seen. Online font providers were unreachable during export.

## Planning Handoff

Plan stages UI-1 to UI-11 are verified on both platforms. Test identifiers not yet in either app: `home_search_field`, `home_search_clear`, `home_search_empty`, `folders_search_field`, `folders_search_clear`, `folders_search_results`, `folders_search_empty`, `folders_search_progress`. Existing identifiers are kept (Retry: `notes_retry` on Android, `home_retry` on iOS; `folders_collections_retry`).
