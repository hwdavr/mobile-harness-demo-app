# UI Contract — Sheet actions and Move to

**Project design system**: `docs/product/design_system.md`
**Related spec**: `intent.md`, `specs/folders-tab.md` (FR-010 to FR-015, FR-004) and `specs/home-tab.md` (FR-009, FR-012 to FR-014)
**Reference status**: Approved — user, 2026-12-09

## Research Decisions

- Existing runtime screens inspected: `ios/NotesTakingAppiOS/Views/Tabs/FoldersSheets.swift`, `HomeNoteOptionsSheet.swift`; android `ui/folders/screen/FoldersSheets.kt`, `HomeScreen.kt`. Approved precedents: `folders-tree-sheets` UI-5 to UI-10 and `archive-home-note-option` states.
- Product decisions (user, 2026-12-09): all five actions on both tabs; Move to opens a full-screen picker; Rename and Description use a field in the same sheet.
- Editable input inventory: rename and description fields in the sheet (`sheet_rename_field`, `sheet_description_field`).
- Design-system exceptions: None.
- Reused registered components: none; both platform Component Registries are empty.

## Screen States

| Screen | State ID | Design source | Design node ID | Design node role | Design image | Viewport | Required regions | State controls | Reused components | Runtime fixture | Plan stage |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Folders | folders-folder-actions-enabled | `UX/NotesApp.fig` | 0:8547 | screen-frame | `design/mockup_folders-folder-actions-enabled.png` | 390x844 | primary-content; state-controls; persistent-controls; scrim; sheet | folder heading; Add to favorites, Move to, Description, Rename, Archive all enabled | None — platform registries empty | folders-folder-actions-enabled-fixture | UI-1 |
| Folders | folders-note-actions-enabled | `UX/NotesApp.fig` | 0:8751 | screen-frame | `design/mockup_folders-note-actions-enabled.png` | 390x844 | primary-content; state-controls; persistent-controls; scrim; sheet | note heading; Add to favorites, Move to, Rename, Archive enabled | None — platform registries empty | folders-note-actions-enabled-fixture | UI-2 |
| Folders | folders-actions-pending | `UX/NotesApp.fig` | 0:8950 | screen-frame | `design/mockup_folders-actions-pending.png` | 390x844 | primary-content; state-controls; persistent-controls; scrim; sheet | Archive row with turning progress arc and disabled; other rows disabled; sheet not dismissible | None — platform registries empty | folders-actions-pending-fixture | UI-3 |
| Folders | folders-rename-sheet | `UX/NotesApp.fig` | 0:9153 | screen-frame | `design/mockup_folders-rename-sheet.png` | 390x844 | primary-content; state-controls; persistent-controls; scrim; sheet | name field filled with current name; Cancel; Save disabled until changed and nonblank | None — platform registries empty | folders-rename-sheet-fixture | UI-4 |
| Folders | folders-rename-failed | `UX/NotesApp.fig` | 0:9339 | screen-frame | `design/mockup_folders-rename-failed.png` | 390x844 | primary-content; state-controls; persistent-controls; scrim; sheet | name field with entered name; inline error; Cancel; Retry | None — platform registries empty | folders-rename-failed-fixture | UI-5 |
| Folders | folders-description-sheet | `UX/NotesApp.fig` | 0:9526 | screen-frame | `design/mockup_folders-description-sheet.png` | 390x844 | primary-content; state-controls; persistent-controls; scrim; sheet | multi-line field filled with current description; Cancel; Save | None — platform registries empty | folders-description-sheet-fixture | UI-6 |
| Folders | folders-description-failed | `UX/NotesApp.fig` | 0:9712 | screen-frame | `design/mockup_folders-description-failed.png` | 390x844 | primary-content; state-controls; persistent-controls; scrim; sheet | field with entered text; inline error; Cancel; Retry | None — platform registries empty | folders-description-failed-fixture | UI-7 |
| Move to | folders-move-picker | `UX/NotesApp.fig` | 0:10213 | screen-frame | `design/mockup_folders-move-picker.png` | 390x844 | primary-content; state-controls; persistent-controls | title Move to; Back; tree of My Notes and folders; current location marked and disabled; Move enabled after a selection | None — platform registries empty | folders-move-picker-fixture | UI-8 |
| Move to | folders-move-picker-loading | `UX/NotesApp.fig` | 0:10258 | screen-frame | `design/mockup_folders-move-picker-loading.png` | 390x844 | primary-content; state-controls; persistent-controls | Back; progress; Move disabled | None — platform registries empty | folders-move-picker-loading-fixture | UI-9 |
| Move to | folders-move-picker-failed | `UX/NotesApp.fig` | 0:10269 | screen-frame | `design/mockup_folders-move-picker-failed.png` | 390x844 | primary-content; state-controls; persistent-controls | Back; selection kept; inline error; Retry | None — platform registries empty | folders-move-picker-failed-fixture | UI-10 |
| Move to | folders-move-picker-empty | `UX/NotesApp.fig` | 0:10315 | screen-frame | `design/mockup_folders-move-picker-empty.png` | 390x844 | primary-content; state-controls; persistent-controls | Back; only My Notes row; Move disabled when it is the current location | None — platform registries empty | folders-move-picker-empty-fixture | UI-11 |
| Folders | folders-action-error-dialog | `UX/NotesApp.fig` | 0:9899 | screen-frame | `design/mockup_folders-action-error-dialog.png` | 390x844 | primary-content; state-controls; persistent-controls; scrim; sheet | error dialog with one dismiss button | None — platform registries empty | folders-action-error-dialog-fixture | UI-12 |
| Home | home-note-options-enabled | `UX/NotesApp.fig` | 0:10078 | screen-frame | `design/mockup_home-note-options-enabled.png` | 390x844 | primary-content; state-controls; persistent-controls; scrim; sheet | note heading; Add to Favorites, Move to, Rename, Archive enabled | None — platform registries empty | home-note-options-enabled-fixture | UI-13 |
| Home | home-rename-sheet | `UX/NotesApp.fig` | 0:10152 | screen-frame | `design/mockup_home-rename-sheet.png` | 390x844 | primary-content; state-controls; persistent-controls; scrim; sheet | name field filled with current title; Cancel; Save | None — platform registries empty | home-rename-sheet-fixture | UI-14 |
| Home | home-note-options-pending | `UX/NotesApp.fig` | 0:10328 | screen-frame | `design/mockup_home-note-options-pending.png` | 390x844 | primary-content; state-controls; persistent-controls; scrim; sheet | Archive row with turning progress arc; Add to Favorites, Move to and Rename dimmed and inactive; sheet not dismissible | None — platform registries empty | home-note-options-pending-fixture | UI-15 |

## System Chrome

- Status bar height: 57 dp (as the approved Folders frame).
- Dim scrim states: every Folders and Home state except the Move to states.

## IME State Coverage

| Screen | Input tag | Window viewport | Keyboard closed state | Keyboard open state | Dismissed state | Layout policy | Keyboard behavior | Required visible tags |
|---|---|---|---|---|---|---|---|---|
| Folders | sheet_rename_field | 390x844 | folders-rename-sheet | instrumented-only | folders-rename-sheet | resize | sheet-stays-open | sheet_rename_field; sheet_save; sheet_cancel |
| Folders | sheet_description_field | 390x844 | folders-description-sheet | instrumented-only | folders-description-sheet | resize | sheet-stays-open | sheet_description_field; sheet_save; sheet_cancel |

## State Details

### UI-1 — folders-folder-actions-enabled

- Requirements: AC-031, AC-034.
- Entry/exit and selected controls: More button of a folder row; dismissal returns to the host screen unchanged unless a request is in flight.
- Primary content and deterministic values: Folder Personal; one favorite-state variant reads Remove from favorites.
- State controls: folder heading; Add to favorites, Move to, Description, Rename, Archive all enabled.
- Persistent controls: Home, Folders, Settings tabs behind the scrim.
- Exact copy and interactions: strings are localized; see entry/exit.
- Accessibility/responsive behavior: every control has a 48 dp target and a label; disabled controls announce disabled; names stay on one line with ellipsis.
- Visual anchors and icon identities: sheet rows 56 dp, 16 top radius, `error` tint for Archive, as the approved Folders sheets and Home options sheet.
- Design-system exception: None.

### UI-2 — folders-note-actions-enabled

- Requirements: AC-032, AC-034.
- Entry/exit and selected controls: More button of a note row; dismissal returns to the host screen unchanged unless a request is in flight.
- Primary content and deterministic values: Note Travel Plans.
- State controls: note heading; Add to favorites, Move to, Rename, Archive enabled.
- Persistent controls: Home, Folders, Settings tabs behind the scrim.
- Exact copy and interactions: strings are localized; see entry/exit.
- Accessibility/responsive behavior: every control has a 48 dp target and a label; disabled controls announce disabled; names stay on one line with ellipsis.
- Visual anchors and icon identities: sheet rows 56 dp, 16 top radius, `error` tint for Archive, as the approved Folders sheets and Home options sheet.
- Design-system exception: None.

### UI-3 — folders-actions-pending

- Requirements: AC-034, AC-045.
- Entry/exit and selected controls: Any action request in flight; dismissal returns to the host screen unchanged unless a request is in flight.
- Primary content and deterministic values: Folder Personal while a request is in flight.
- State controls: Archive row with turning progress arc and disabled; other rows disabled; sheet not dismissible.
- Persistent controls: Home, Folders, Settings tabs behind the scrim.
- Exact copy and interactions: strings are localized; see entry/exit.
- Accessibility/responsive behavior: every control has a 48 dp target and a label; disabled controls announce disabled; names stay on one line with ellipsis.
- Visual anchors and icon identities: sheet rows 56 dp, 16 top radius, `error` tint for Archive, as the approved Folders sheets and Home options sheet.
- Design-system exception: None.

### UI-4 — folders-rename-sheet

- Requirements: AC-036, AC-037.
- Entry/exit and selected controls: Rename row; dismissal returns to the host screen unchanged unless a request is in flight.
- Primary content and deterministic values: Field value Personal.
- State controls: name field filled with current name; Cancel; Save disabled until changed and nonblank.
- Persistent controls: Home, Folders, Settings tabs behind the scrim.
- Exact copy and interactions: strings are localized; see entry/exit.
- Accessibility/responsive behavior: every control has a 48 dp target and a label; disabled controls announce disabled; names stay on one line with ellipsis.
- Visual anchors and icon identities: sheet rows 56 dp, 16 top radius, `error` tint for Archive, as the approved Folders sheets and Home options sheet.
- Design-system exception: None.

### UI-5 — folders-rename-failed

- Requirements: AC-038.
- Entry/exit and selected controls: Rename request failed; dismissal returns to the host screen unchanged unless a request is in flight.
- Primary content and deterministic values: Entered name Personal Trips; error text.
- State controls: name field with entered name; inline error; Cancel; Retry.
- Persistent controls: Home, Folders, Settings tabs behind the scrim.
- Exact copy and interactions: strings are localized; see entry/exit.
- Accessibility/responsive behavior: every control has a 48 dp target and a label; disabled controls announce disabled; names stay on one line with ellipsis.
- Visual anchors and icon identities: sheet rows 56 dp, 16 top radius, `error` tint for Archive, as the approved Folders sheets and Home options sheet.
- Design-system exception: None.

### UI-6 — folders-description-sheet

- Requirements: AC-039.
- Entry/exit and selected controls: Description row on a folder; dismissal returns to the host screen unchanged unless a request is in flight.
- Primary content and deterministic values: Description Family and personal notes.
- State controls: multi-line field filled with current description; Cancel; Save.
- Persistent controls: Home, Folders, Settings tabs behind the scrim.
- Exact copy and interactions: strings are localized; see entry/exit.
- Accessibility/responsive behavior: every control has a 48 dp target and a label; disabled controls announce disabled; names stay on one line with ellipsis.
- Visual anchors and icon identities: sheet rows 56 dp, 16 top radius, `error` tint for Archive, as the approved Folders sheets and Home options sheet.
- Design-system exception: None.

### UI-7 — folders-description-failed

- Requirements: AC-040.
- Entry/exit and selected controls: Description request failed; dismissal returns to the host screen unchanged unless a request is in flight.
- Primary content and deterministic values: Entered text; error text.
- State controls: field with entered text; inline error; Cancel; Retry.
- Persistent controls: Home, Folders, Settings tabs behind the scrim.
- Exact copy and interactions: strings are localized; see entry/exit.
- Accessibility/responsive behavior: every control has a 48 dp target and a label; disabled controls announce disabled; names stay on one line with ellipsis.
- Visual anchors and icon identities: sheet rows 56 dp, 16 top radius, `error` tint for Archive, as the approved Folders sheets and Home options sheet.
- Design-system exception: None.

### UI-8 — folders-move-picker

- Requirements: AC-041, AC-042.
- Entry/exit and selected controls: Move to row; dismissal returns to the host screen unchanged unless a request is in flight.
- Primary content and deterministic values: My Notes, Personal (current), Work (selected), Ideas; Personal subtree excluded.
- State controls: title Move to; Back; tree of My Notes and folders; current location marked and disabled; Move enabled after a selection.
- Persistent controls: Back button.
- Exact copy and interactions: strings are localized; see entry/exit.
- Accessibility/responsive behavior: every control has a 48 dp target and a label; disabled controls announce disabled; names stay on one line with ellipsis.
- Visual anchors and icon identities: sheet rows 56 dp, 16 top radius, `error` tint for Archive, as the approved Folders sheets and Home options sheet.
- Design-system exception: None.

### UI-9 — folders-move-picker-loading

- Requirements: AC-044.
- Entry/exit and selected controls: Picker opened before folders are available; dismissal returns to the host screen unchanged unless a request is in flight.
- Primary content and deterministic values: No rows.
- State controls: Back; progress; Move disabled.
- Persistent controls: Back button.
- Exact copy and interactions: strings are localized; see entry/exit.
- Accessibility/responsive behavior: every control has a 48 dp target and a label; disabled controls announce disabled; names stay on one line with ellipsis.
- Visual anchors and icon identities: sheet rows 56 dp, 16 top radius, `error` tint for Archive, as the approved Folders sheets and Home options sheet.
- Design-system exception: None.

### UI-10 — folders-move-picker-failed

- Requirements: AC-043.
- Entry/exit and selected controls: Move request failed; dismissal returns to the host screen unchanged unless a request is in flight.
- Primary content and deterministic values: Work selected; error text.
- State controls: Back; selection kept; inline error; Retry.
- Persistent controls: Back button.
- Exact copy and interactions: strings are localized; see entry/exit.
- Accessibility/responsive behavior: every control has a 48 dp target and a label; disabled controls announce disabled; names stay on one line with ellipsis.
- Visual anchors and icon identities: sheet rows 56 dp, 16 top radius, `error` tint for Archive, as the approved Folders sheets and Home options sheet.
- Design-system exception: None.

### UI-11 — folders-move-picker-empty

- Requirements: AC-044.
- Entry/exit and selected controls: Account has no other folder; dismissal returns to the host screen unchanged unless a request is in flight.
- Primary content and deterministic values: My Notes only.
- State controls: Back; only My Notes row; Move disabled when it is the current location.
- Persistent controls: Back button.
- Exact copy and interactions: strings are localized; see entry/exit.
- Accessibility/responsive behavior: every control has a 48 dp target and a label; disabled controls announce disabled; names stay on one line with ellipsis.
- Visual anchors and icon identities: sheet rows 56 dp, 16 top radius, `error` tint for Archive, as the approved Folders sheets and Home options sheet.
- Design-system exception: None.

### UI-12 — folders-action-error-dialog

- Requirements: AC-035, AC-046.
- Entry/exit and selected controls: Favorite or Archive failure; dismissal returns to the host screen unchanged unless a request is in flight.
- Primary content and deterministic values: Message that the change could not be applied.
- State controls: error dialog with one dismiss button.
- Persistent controls: Home, Folders, Settings tabs behind the scrim.
- Exact copy and interactions: strings are localized; see entry/exit.
- Accessibility/responsive behavior: every control has a 48 dp target and a label; disabled controls announce disabled; names stay on one line with ellipsis.
- Visual anchors and icon identities: sheet rows 56 dp, 16 top radius, `error` tint for Archive, as the approved Folders sheets and Home options sheet.
- Design-system exception: None.

### UI-13 — home-note-options-enabled

- Requirements: AC-029 (home), AC-033 (home).
- Entry/exit and selected controls: More button of an editable Home note; dismissal returns to the host screen unchanged unless a request is in flight.
- Primary content and deterministic values: Note Weekly Plan, editable.
- State controls: note heading; Add to Favorites, Move to, Rename, Archive enabled.
- Persistent controls: Home, Folders, Settings tabs behind the scrim.
- Exact copy and interactions: strings are localized; see entry/exit.
- Accessibility/responsive behavior: every control has a 48 dp target and a label; disabled controls announce disabled; names stay on one line with ellipsis.
- Visual anchors and icon identities: sheet rows 56 dp, 16 top radius, `error` tint for Archive, as the approved Folders sheets and Home options sheet.
- Design-system exception: None.

### UI-14 — home-rename-sheet

- Requirements: AC-034 (home).
- Entry/exit and selected controls: Rename row on Home; dismissal returns to the host screen unchanged unless a request is in flight.
- Primary content and deterministic values: Field value Weekly Plan.
- State controls: name field filled with current title; Cancel; Save.
- Persistent controls: Home, Folders, Settings tabs behind the scrim.
- Exact copy and interactions: strings are localized; see entry/exit.
- Accessibility/responsive behavior: every control has a 48 dp target and a label; disabled controls announce disabled; names stay on one line with ellipsis.
- Visual anchors and icon identities: sheet rows 56 dp, 16 top radius, `error` tint for Archive, as the approved Folders sheets and Home options sheet.
- Design-system exception: None.

### UI-15 — home-note-options-pending

- Requirements: home-tab AC-033, AC-034, AC-035 and the sheet-lock rule (all other rows dimmed and inactive while a request is in flight; user, 2026-12-09).
- Entry/exit and selected controls: Any Home sheet action request in flight; the sheet closes on success or failure as the spec states.
- Primary content and deterministic values: Note Nested, editable; Archive pending.
- State controls: Archive row with turning progress arc; the other rows dimmed and inactive; sheet not dismissible.
- Persistent controls: Home, Folders, Settings tabs behind the scrim.
- Exact copy and interactions: strings are localized; see entry/exit.
- Accessibility/responsive behavior: every control has a 48 dp target and a label; dimmed controls announce disabled.
- Visual anchors and icon identities: Folders-tab sheet style; progress arc as in the approved Archive pending frame.
- Design-system exception: None.

## Planning Handoff

Frames, node IDs and exports are created next with `ui-design-tool`; no app code until the user approves `intent.md` and this contract.
