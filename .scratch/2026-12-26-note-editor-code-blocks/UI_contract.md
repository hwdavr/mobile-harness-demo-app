# UI Contract — note-editor-code-blocks

**Project design system**: `UX/design-system/README.md`
**Related spec**: `intent.md`, `specs/code-blocks.md`, `specs/note-editor.md`, `specs/document-blocks.md`, `specs/settings-tab.md` and `specs/app-navigation-and-settings.md` in this workspace
**Reference status**: Approved — user, 2026-12-26

## Research Decisions

- Existing screens inspected: the blocks editor frames (ready, keyboard, read-only, panel), the conflict draft, format row and item-sheet frames in `UX/NotesApp.fig`.
- Product decisions: none added; behavior is that of `specs/`.
- Editable input inventory: `editor_body` (existing), `code_block_input` (new).
- Design-system exceptions: None.
- Design feedback (user, 2026-12-26): "For copy and delete buttons, turn it into a bottom sheet options". One `code_more` control on the card replaces the two buttons. Defaults to confirm: choosing closes the sheet, Copied shows on the card, Delete has no confirmation, read-only and draft offer Copy only, Copy is disabled on an empty block.
- Reused registered components: Sheet cancel button (language sheet). The code options sheet follows the Item Option Sheets style (28 top radius, 52 rows, no Cancel) and has no registry component. The code card is editor-local and is not proposed for the registry.
- Highlight colors are existing tokens: keywords `iconGlobe`, strings `iconPlane`, comments `textSecondary`, everything else `textPrimary`. Dark values of `iconGlobe` and `iconPlane` were added to `visual-rules.md` (user, 2026-12-26: "Add the dark mode"); each library may color differently (A9). Dark mode now covers every screen (see Dark Theme Coverage).
- Keyboard after a sheet (user, 2026-12-26: "Leave the keyboard closed"): the language and options sheets leave it closed (AC-055, AC-056).
- Theme row (A44): under General, between App Languages and Restore Purchase, with the current choice on the right. It opens a bottom sheet in the code-language sheet style (heading, three rows, check on the current one, Cancel). Picking a row applies it and closes the sheet (AC-016, A45).
- Selection (user, 2026-12-26: "Make it simpler, don't select the text across code and text"): a selection stays inside one code block or one run of text lines and uses each platform's native selection, handles and menu. It has no state or frame of its own: a selection in code looks like editor-code-keyboard (same toolbar, only Undo and Redo) with the platform tint. The former states of UI-06 and UI-61 and their frames were removed; those stage IDs are not reused.
- Dark frames are copies of the light frames recoloured by token (`visual-rules.md`, Dark Theme); nothing is moved, added or removed. The keyboard and other system UI are native.
- The design draws code in Roboto Mono; each app uses its platform monospaced face.
- The approved candidate was promoted to `UX/NotesApp.fig` (2026-12-26).
- Approval (user, 2026-12-26): the new Dark values; content-only states share a dark frame by token mapping; keyboard-open checks are listed for the colour-only screens with inputs (UI-70 to UI-85); the debug API routing dialog uses the error dialog style; the Theme row sits between App Languages and Restore Purchase with a bottom sheet and Cancel.
- UI-70 to UI-85 add the keyboard checks. UI-70 to UI-80 reuse frames of `UX/NotesApp.fig` approved in earlier changes. UI-81 to UI-85 had no approved keyboard frame: each is its closed frame plus the stored keyboard and a caret (sheet moved above the keyboard, tab bar dismissed). Feedback (user, 2026-12-26): "The gaps between buttons and keyboard is too big in the bottom sheet"; the three sheet frames now end 12 below their buttons (`visual-rules.md`, Bottom Buttons).
- Approval scope: the approvals recorded here were given before the selection change above; the revision that removes the two selection states awaits approval.
- Approval (user, 2026-12-26): the five keyboard-open frames of UI-81 to UI-85, with the 12 gap, and the app-side gap fix in the implementation plan (`intent.md` SC-009).

## Screen States

| Screen | State ID | Design source | Design node ID | Design node role | Design image | Viewport | Required regions | State controls | Reused components | Runtime fixture | Plan stage |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Editor | editor-code-ready | UX/NotesApp.fig | 0:16452 | screen-frame | design/mockup_editor-code-ready.png | 390x844 | primary-content; state-controls; persistent-controls | `editor_body`; editable `code_block_input`; `code_language`, `code_more` on two cards; bottom toolbar enabled | None — no registered common component applies | code-ready | UI-01 |
| Editor | editor-code-empty | UX/NotesApp.fig | 0:16803 | screen-frame | design/mockup_editor-code-empty.png | 390x844 | primary-content; state-controls; persistent-controls; keyboard-open; system-ime | focused empty `code_block_input`; `code_language`, `code_more`; toolbar with only `editor_tool_undo` enabled | None — no registered common component applies | code-added | UI-02 |
| Editor | editor-code-keyboard | UX/NotesApp.fig | 0:16727 | screen-frame | design/mockup_editor-code-keyboard.png | 390x844 | primary-content; state-controls; persistent-controls; keyboard-open; system-ime | focused `code_block_input`; `code_language`, `code_more`; toolbar with only `editor_tool_undo` enabled | None — no registered common component applies | code-typing | UI-03 |
| Editor | editor-code-text-keyboard | UX/NotesApp.fig | 0:16636 | screen-frame | design/mockup_editor-code-text-keyboard.png | 390x844 | primary-content; state-controls; persistent-controls; keyboard-open; system-ime | focused `editor_body` on a Body line between two cards; bottom toolbar enabled | None — no registered common component applies | code-between | UI-04 |
| Editor | editor-code-format-row | UX/NotesApp.fig | 0:16879 | screen-frame | design/mockup_editor-code-format-row.png | 390x844 | primary-content; state-controls; persistent-controls; keyboard-open; system-ime | focused `code_block_input`; format row with every control disabled except `editor_format_collapse` | None — no registered common component applies | code-format-row | UI-05 |
| Editor | editor-code-language | UX/NotesApp.fig | 0:16949 | screen-frame | design/mockup_editor-code-language.png | 390x844 | primary-content; state-controls; persistent-controls; scrim; sheet | `code_language_sheet` with sixteen `code_language_option` rows, Kotlin chosen; `code_language_cancel` | Sheet cancel button | code-language | UI-07 |
| Editor | editor-code-copied | UX/NotesApp.fig | 0:17318 | screen-frame | design/mockup_editor-code-copied.png | 390x844 | primary-content; state-controls; persistent-controls | the first card shows `code_copied` beside `code_more`; other controls as ready | None — no registered common component applies | code-copied | UI-08 |
| Editor | editor-code-readonly | UX/NotesApp.fig | 0:16545 | screen-frame | design/mockup_editor-code-readonly.png | 390x844 | primary-content; state-controls; persistent-controls | two cards with `code_more` only; all nine tools disabled | None — no registered common component applies | code-readonly | UI-09 |
| Conflict recovery | editor-conflict-draft-code | UX/NotesApp.fig | 0:17102 | screen-frame | design/mockup_editor-conflict-draft-code.png | 390x844 | primary-content; state-controls; persistent-controls | `code_more` on the draft card; draft `Copy` and `View latest` buttons | None — no registered common component applies | code-conflict-draft | UI-10 |
| Editor | editor-blocks-panel-code | UX/NotesApp.fig | 0:17191 | screen-frame | design/mockup_editor-blocks-panel-code.png | 390x844 | primary-content; state-controls; persistent-controls | open `editor_tool_add`; `editor_block_code` enabled; `editor_block_quote`; five disabled advanced tiles | None — no registered common component applies | code-panel | UI-11 |
| Editor | editor-code-options | UX/NotesApp.fig | 0:17415 | screen-frame | design/mockup_editor-code-options.png | 390x844 | primary-content; state-controls; persistent-controls; scrim; sheet | `code_options_sheet` with `code_option_copy` and `code_option_delete` | None — no registered common component applies | code-options | UI-12 |
| Editor | editor-code-options-readonly | UX/NotesApp.fig | 0:17524 | screen-frame | design/mockup_editor-code-options-readonly.png | 390x844 | primary-content; state-controls; persistent-controls; scrim; sheet | `code_options_sheet` with `code_option_copy` only | None — no registered common component applies | code-options-readonly | UI-13 |
| Editor | editor-code-options-empty | UX/NotesApp.fig | 0:17625 | screen-frame | design/mockup_editor-code-options-empty.png | 390x844 | primary-content; state-controls; persistent-controls; scrim; sheet | `code_options_sheet` with `code_option_copy` disabled and `code_option_delete` | None — no registered common component applies | code-options-empty | UI-14 |
| Editor | editor-code-ready-dark | UX/NotesApp.fig | 0:17715 | screen-frame | design/mockup_editor-code-ready-dark.png | 390x844 | primary-content; state-controls; persistent-controls | as ready, in the dark theme | None — no registered common component applies | code-ready-dark | UI-15 |
| Settings | settings-theme-row | UX/NotesApp.fig | 0:17808 | screen-frame | design/mockup_settings-theme-row.png | 390x844 | primary-content; state-controls; persistent-controls | `settings_theme` row under General showing `settings_theme_value` "System"; bottom navigation | None — no registered common component applies | settings-theme-row | UI-16 |
| Settings | settings-theme-choices | UX/NotesApp.fig | 0:17907 | screen-frame | design/mockup_settings-theme-choices.png | 390x844 | primary-content; state-controls; persistent-controls; scrim; sheet | `theme_sheet` with three `theme_option` rows, System marked; `theme_cancel` | Sheet cancel button | settings-theme-choices | UI-17 |
| Session restoring | restoring-dark | UX/NotesApp.fig | 0:18027 | screen-frame | design/mockup_restoring-dark.png | 390x844 | primary-content; state-controls; persistent-controls | progress indicator and "Loading session..." | None — no registered common component applies | restoring-dark | UI-18 |
| Onboarding | onboarding-ready-dark | UX/NotesApp.fig | 0:18041 | screen-frame | design/mockup_onboarding-ready-dark.png | 390x844 | primary-content; state-controls; persistent-controls | Create account and Log in actions, illustration | None — no registered common component applies | onboarding-ready-dark | UI-19 |
| Onboarding | onboarding-pending-dark | UX/NotesApp.fig | 0:18072 | screen-frame | design/mockup_onboarding-pending-dark.png | 390x844 | primary-content; state-controls; persistent-controls | "Opening sign-in..." progress; both actions disabled | None — no registered common component applies | onboarding-pending-dark | UI-20 |
| Onboarding | onboarding-error-dark | UX/NotesApp.fig | 0:18106 | screen-frame | design/mockup_onboarding-error-dark.png | 390x844 | primary-content; state-controls; persistent-controls | sign-in error message; Create account and Log in | None — no registered common component applies | onboarding-error-dark | UI-21 |
| Home | home-ready-dark | UX/NotesApp.fig | 0:18139 | screen-frame | design/mockup_home-ready-dark.png | 390x844 | primary-content; state-controls; persistent-controls | `home_search` bar, folder cards, note cards, add button, tab bar | None — no registered common component applies | home-ready-dark | UI-22 |
| Home | home-search-dark | UX/NotesApp.fig | 0:18192 | screen-frame | design/mockup_home-search-dark.png | 390x844 | primary-content; state-controls; persistent-controls | `home_search` with a query and clear button; matching cards with item menus | None — no registered common component applies | home-search-dark | UI-23 |
| Home | home-loading-dark | UX/NotesApp.fig | 0:18250 | screen-frame | design/mockup_home-loading-dark.png | 390x844 | primary-content; state-controls; persistent-controls | folder placeholders and loading indicator; tab bar | Shared shimmer | home-loading-dark | UI-24 |
| Home | home-empty-dark | UX/NotesApp.fig | 0:18297 | screen-frame | design/mockup_home-empty-dark.png | 390x844 | primary-content; state-controls; persistent-controls | "No folders yet." message, note cards, add button | None — no registered common component applies | home-empty-dark | UI-25 |
| Home | home-error-dark | UX/NotesApp.fig | 0:18352 | screen-frame | design/mockup_home-error-dark.png | 390x844 | primary-content; state-controls; persistent-controls | load error message and Retry button | None — no registered common component applies | home-error-dark | UI-26 |
| Folders | folders-ready-dark | UX/NotesApp.fig | 0:18390 | screen-frame | design/mockup_folders-ready-dark.png | 390x844 | primary-content; state-controls; persistent-controls | collection tiles, My Notes tree, Shared section, tab bar | None — no registered common component applies | folders-ready-dark | UI-27 |
| Folders | folders-loading-dark | UX/NotesApp.fig | 0:18563 | screen-frame | design/mockup_folders-loading-dark.png | 390x844 | primary-content; state-controls; persistent-controls | loading tiles and Shared section; add buttons disabled | None — no registered common component applies | folders-loading-dark | UI-28 |
| Folders | folders-empty-dark | UX/NotesApp.fig | 0:18742 | screen-frame | design/mockup_folders-empty-dark.png | 390x844 | primary-content; state-controls; persistent-controls | empty tree message and Shared section | None — no registered common component applies | folders-empty-dark | UI-29 |
| Folders | folders-error-dark | UX/NotesApp.fig | 0:18916 | screen-frame | design/mockup_folders-error-dark.png | 390x844 | primary-content; state-controls; persistent-controls | load error message and Retry | None — no registered common component applies | folders-error-dark | UI-30 |
| Folders | folders-search-dark | UX/NotesApp.fig | 0:19091 | screen-frame | design/mockup_folders-search-dark.png | 390x844 | primary-content; state-controls; persistent-controls | query with clear button; matching tree | None — no registered common component applies | folders-search-dark | UI-31 |
| Collection list | collection-list-dark | UX/NotesApp.fig | 0:19274 | screen-frame | design/mockup_collection-list-dark.png | 390x844 | primary-content; state-controls; persistent-controls | Back and the note cards of All Notes | None — no registered common component applies | collection-list-dark | UI-32 |
| Settings | settings-theme-row-dark | UX/NotesApp.fig | 0:19321 | screen-frame | design/mockup_settings-theme-row-dark.png | 390x844 | primary-content; state-controls; persistent-controls | upgrade card, account and Sign out, connected apps, General rows with the Theme row | None — no registered common component applies | settings-theme-row-dark | UI-33 |
| Settings | settings-theme-choices-dark | UX/NotesApp.fig | 0:19420 | screen-frame | design/mockup_settings-theme-choices-dark.png | 390x844 | primary-content; state-controls; persistent-controls; scrim; sheet | `theme_sheet` with three rows, System marked, and `theme_cancel` | Sheet cancel button | settings-theme-choices-dark | UI-34 |
| Item options | item-options-dark | UX/NotesApp.fig | 0:19638 | screen-frame | design/mockup_item-options-dark.png | 390x844 | primary-content; state-controls; persistent-controls; scrim; sheet | favorite, move, rename and archive rows | None — no registered common component applies | item-options-dark | UI-36 |
| Add sheet | add-sheet-dark | UX/NotesApp.fig | 0:19712 | screen-frame | design/mockup_add-sheet-dark.png | 390x844 | primary-content; state-controls; persistent-controls; scrim; sheet | New folder and New note rows | None — no registered common component applies | add-sheet-dark | UI-37 |
| Add name | add-name-dark | UX/NotesApp.fig | 0:19902 | screen-frame | design/mockup_add-name-dark.png | 390x844 | primary-content; state-controls; persistent-controls; scrim; sheet | `folders_add_name_field` with a value; Cancel and Create | Sheet cancel button | add-name-dark | UI-38 |
| Rename | rename-dialog-dark | UX/NotesApp.fig | 0:20088 | screen-frame | design/mockup_rename-dialog-dark.png | 390x844 | primary-content; state-controls; persistent-controls; scrim; sheet | `sheet_rename_field` with a value; Cancel and disabled Save | Sheet cancel button | rename-dialog-dark | UI-39 |
| Description | description-dialog-dark | UX/NotesApp.fig | 0:20274 | screen-frame | design/mockup_description-dialog-dark.png | 390x844 | primary-content; state-controls; persistent-controls; scrim; sheet | `sheet_description_field` with a value; Cancel and disabled Save | Sheet cancel button | description-dialog-dark | UI-40 |
| Item error | item-error-dialog-dark | UX/NotesApp.fig | 0:20460 | screen-frame | design/mockup_item-error-dialog-dark.png | 390x844 | primary-content; state-controls; persistent-controls; scrim; dialog | error dialog with OK | None — no registered common component applies | item-error-dialog-dark | UI-41 |
| Move | move-dark | UX/NotesApp.fig | 0:20639 | screen-frame | design/mockup_move-dark.png | 390x844 | primary-content; state-controls; persistent-controls | destination tree, current and selected rows, Move button | None — no registered common component applies | move-dark | UI-42 |
| Editor | editor-loading-dark | UX/NotesApp.fig | 0:20684 | screen-frame | design/mockup_editor-loading-dark.png | 390x844 | primary-content; state-controls; persistent-controls | skeleton lines, Back and More | Shared shimmer | editor-loading-dark | UI-43 |
| Editor | editor-load-error-dark | UX/NotesApp.fig | 0:20704 | screen-frame | design/mockup_editor-load-error-dark.png | 390x844 | primary-content; state-controls; persistent-controls | load error message and Retry | None — no registered common component applies | editor-load-error-dark | UI-44 |
| Editor | editor-blocks-dark | UX/NotesApp.fig | 0:20773 | screen-frame | design/mockup_editor-blocks-dark.png | 390x844 | primary-content; state-controls; persistent-controls | headings, lists and quote blocks; toolbar | None — no registered common component applies | editor-blocks-dark | UI-45 |
| Editor | editor-readonly-dark | UX/NotesApp.fig | 0:20856 | screen-frame | design/mockup_editor-readonly-dark.png | 390x844 | primary-content; state-controls; persistent-controls | Read-only chip; toolbar disabled | None — no registered common component applies | editor-readonly-dark | UI-46 |
| Editor | editor-unsupported-dark | UX/NotesApp.fig | 0:20911 | screen-frame | design/mockup_editor-unsupported-dark.png | 390x844 | primary-content; state-controls; persistent-controls | Editing unavailable top-bar status and disabled toolbar | None — no registered common component applies | editor-unsupported-dark | UI-47 |
| Editor | editor-draft-banner-dark | UX/NotesApp.fig | 0:20964 | screen-frame | design/mockup_editor-draft-banner-dark.png | 390x844 | primary-content; state-controls; persistent-controls | draft banner with error icon and Retry | None — no registered common component applies | editor-draft-banner-dark | UI-48 |
| Editor | editor-save-error-dark | UX/NotesApp.fig | 0:21023 | screen-frame | design/mockup_editor-save-error-dark.png | 390x844 | primary-content; state-controls; persistent-controls; scrim; dialog | save error dialog with Retry | None — no registered common component applies | editor-save-error-dark | UI-49 |
| Editor | editor-conflict-dark | UX/NotesApp.fig | 0:21096 | screen-frame | design/mockup_editor-conflict-dark.png | 390x844 | primary-content; state-controls; persistent-controls; scrim; dialog | conflict dialog with View draft and View latest | None — no registered common component applies | editor-conflict-dark | UI-50 |
| Conflict recovery | editor-conflict-draft-dark | UX/NotesApp.fig | 0:21172 | screen-frame | design/mockup_editor-conflict-draft-dark.png | 390x844 | primary-content; state-controls; persistent-controls | "Your draft", Copy and View latest | None — no registered common component applies | editor-conflict-draft-dark | UI-51 |
| Conflict recovery | editor-conflict-latest-dark | UX/NotesApp.fig | 0:21246 | screen-frame | design/mockup_editor-conflict-latest-dark.png | 390x844 | primary-content; state-controls; persistent-controls | "Latest saved version" and View draft | None — no registered common component applies | editor-conflict-latest-dark | UI-52 |
| Conflict recovery | editor-conflict-error-dark | UX/NotesApp.fig | 0:21317 | screen-frame | design/mockup_editor-conflict-error-dark.png | 390x844 | primary-content; state-controls; persistent-controls; scrim; dialog | latest-version error dialog with View draft and Retry | None — no registered common component applies | editor-conflict-error-dark | UI-53 |
| Editor | editor-format-row-dark | UX/NotesApp.fig | 0:21392 | screen-frame | design/mockup_editor-format-row-dark.png | 390x844 | primary-content; state-controls; persistent-controls | format row with Bold on and unavailable controls | None — no registered common component applies | editor-format-row-dark | UI-54 |
| Editor | editor-more-sheet-dark | UX/NotesApp.fig | 0:21443 | screen-frame | design/mockup_editor-more-sheet-dark.png | 390x844 | primary-content; state-controls; persistent-controls; scrim; sheet | More sheet with enabled, disabled and Archive rows | None — no registered common component applies | editor-more-sheet-dark | UI-55 |
| Editor | formula-sheet-dark | UX/NotesApp.fig | 0:21556 | screen-frame | design/mockup_formula-sheet-dark.png | 390x844 | primary-content; state-controls; persistent-controls; scrim; sheet | formula source and preview; Cancel and Update | Sheet cancel button | formula-sheet-dark | UI-56 |
| Editor | editor-link-bar-dark | UX/NotesApp.fig | 0:21625 | screen-frame | design/mockup_editor-link-bar-dark.png | 390x844 | primary-content; state-controls; persistent-controls | linked text, Remove link and Open note, toolbar; keyboard area left plain | None — no registered common component applies | editor-link-bar-dark | UI-57 |
| Editor | editor-checklist-dark | UX/NotesApp.fig | 0:21695 | screen-frame | design/mockup_editor-checklist-dark.png | 390x844 | primary-content; state-controls; persistent-controls | ticked and unticked items; toolbar | None — no registered common component applies | editor-checklist-dark | UI-58 |
| Editor | editor-formula-dark | UX/NotesApp.fig | 0:21761 | screen-frame | design/mockup_editor-formula-dark.png | 390x844 | primary-content; state-controls; persistent-controls | rendered formula in text; toolbar | None — no registered common component applies | editor-formula-dark | UI-59 |
| Editor | editor-blocks-more-dark | UX/NotesApp.fig | 0:21815 | screen-frame | design/mockup_editor-blocks-more-dark.png | 390x844 | primary-content; state-controls; persistent-controls | to-do, toggle, callout and quote blocks; toolbar | None — no registered common component applies | editor-blocks-more-dark | UI-60 |
| Editor | editor-code-language-dark | UX/NotesApp.fig | 0:21901 | screen-frame | design/mockup_editor-code-language-dark.png | 390x844 | primary-content; state-controls; persistent-controls; scrim; sheet | `code_language_sheet` rows with Kotlin chosen; `code_language_cancel` | Sheet cancel button | editor-code-language-dark | UI-62 |
| Editor | editor-code-options-dark | UX/NotesApp.fig | 0:22054 | screen-frame | design/mockup_editor-code-options-dark.png | 390x844 | primary-content; state-controls; persistent-controls; scrim; sheet | `code_options_sheet` with Copy and Delete | None — no registered common component applies | editor-code-options-dark | UI-63 |
| Editor | editor-blocks-panel-code-dark | UX/NotesApp.fig | 0:22163 | screen-frame | design/mockup_editor-blocks-panel-code-dark.png | 390x844 | primary-content; state-controls; persistent-controls | open blocks panel with Code enabled and disabled advanced tiles | None — no registered common component applies | editor-blocks-panel-code-dark | UI-64 |
| Conflict recovery | editor-conflict-draft-code-dark | UX/NotesApp.fig | 0:22290 | screen-frame | design/mockup_editor-conflict-draft-code-dark.png | 390x844 | primary-content; state-controls; persistent-controls | draft with a code card, Copy and View latest | None — no registered common component applies | editor-conflict-draft-code-dark | UI-65 |
| Link picker | link-picker-results-dark | UX/NotesApp.fig | 0:22379 | screen-frame | design/mockup_link-picker-results-dark.png | 390x844 | primary-content; state-controls; persistent-controls | `link_picker_search` bar and note rows | None — no registered common component applies | link-picker-results-dark | UI-66 |
| Link picker | link-picker-loading-dark | UX/NotesApp.fig | 0:22423 | screen-frame | design/mockup_link-picker-loading-dark.png | 390x844 | primary-content; state-controls; persistent-controls | loading indicator under the header | None — no registered common component applies | link-picker-loading-dark | UI-67 |
| Link picker | link-picker-empty-dark | UX/NotesApp.fig | 0:22440 | screen-frame | design/mockup_link-picker-empty-dark.png | 390x844 | primary-content; state-controls; persistent-controls | "No notes to link to yet" message | None — no registered common component applies | link-picker-empty-dark | UI-68 |
| Link picker | link-picker-failed-dark | UX/NotesApp.fig | 0:22455 | screen-frame | design/mockup_link-picker-failed-dark.png | 390x844 | primary-content; state-controls; persistent-controls | load error message and Retry button | None — no registered common component applies | link-picker-failed-dark | UI-69 |
| Home | home-search-results | UX/NotesApp.fig | 0:11141 | screen-frame | design/mockup_home-search-results.png | 390x844 | primary-content; state-controls; persistent-controls | `home_search_field` with a query and `home_search_clear`; matching cards; bottom tab bar | None — no registered common component applies | home-search-results | UI-70 |
| Folders | folders-search-results | UX/NotesApp.fig | 0:11199 | screen-frame | design/mockup_folders-search-results.png | 390x844 | primary-content; state-controls; persistent-controls | `folders_search_field` with a query and `folders_search_clear`; matching tree; bottom tab bar | None — no registered common component applies | folders-search-results | UI-71 |
| Add name | folders-add-name-note | UX/NotesApp.fig | 0:7771 | screen-frame | design/mockup_folders-add-name-note.png | 390x844 | primary-content; state-controls; persistent-controls; scrim; sheet | bottom sheet with `folders_add_name_field`; `folders_add_cancel`, `folders_add_create` | Sheet cancel button | folders-add-name-note | UI-72 |
| Rename | item-rename-sheet | UX/NotesApp.fig | 0:9153 | screen-frame | design/mockup_item-rename-sheet.png | 390x844 | primary-content; state-controls; persistent-controls; scrim; sheet | bottom sheet with `sheet_rename_field`; `sheet_cancel`, `sheet_save` disabled | Sheet cancel button | item-rename-sheet | UI-73 |
| Description | item-description-sheet | UX/NotesApp.fig | 0:9526 | screen-frame | design/mockup_item-description-sheet.png | 390x844 | primary-content; state-controls; persistent-controls; scrim; sheet | bottom sheet with `sheet_description_field`; `sheet_cancel`, `sheet_save` disabled | Sheet cancel button | item-description-sheet | UI-74 |
| Editor | editor-ready | UX/NotesApp.fig | 0:11616 | screen-frame | design/mockup_editor-ready.png | 390x844 | primary-content; state-controls; persistent-controls | `editor_title` and `editor_body`; bottom toolbar | None — no registered common component applies | editor-ready | UI-75 |
| Editor | editor-title-kb | UX/NotesApp.fig | 0:14348 | screen-frame | design/mockup_editor-title-kb.png | 390x844 | primary-content; state-controls; persistent-controls; keyboard-open; system-ime | focused `editor_title`; toolbar dismissed | None — no registered common component applies | editor-title-kb | UI-76 |
| Editor | formula-edit-existing | UX/NotesApp.fig | 0:14865 | screen-frame | design/mockup_formula-edit-existing.png | 390x844 | primary-content; state-controls; persistent-controls; scrim; sheet | bottom sheet with `formula_source`; `formula_cancel`, `formula_confirm` | Sheet cancel button | formula-edit-existing | UI-77 |
| Editor | formula-insert-keyboard | UX/NotesApp.fig | 0:14934 | screen-frame | design/mockup_formula-insert-keyboard.png | 390x844 | primary-content; state-controls; persistent-controls; scrim; sheet; keyboard-open; system-ime | bottom sheet with focused `formula_source`; `formula_cancel`, `formula_confirm` | Sheet cancel button | formula-insert-keyboard | UI-78 |
| Link picker | link-picker-results | UX/NotesApp.fig | 0:15347 | screen-frame | design/mockup_link-picker-results.png | 390x844 | primary-content; state-controls; persistent-controls | `link_picker_search`; `link_picker_note` rows | None — no registered common component applies | link-picker-results | UI-79 |
| Link picker | link-picker-search-keyboard | UX/NotesApp.fig | 0:15391 | screen-frame | design/mockup_link-picker-search-keyboard.png | 390x844 | primary-content; state-controls; persistent-controls; keyboard-open; system-ime | focused `link_picker_search` with a query; `link_picker_note` rows | None — no registered common component applies | link-picker-search-keyboard | UI-80 |
| Home | home-search-keyboard | UX/NotesApp.fig | 0:22472 | screen-frame | design/mockup_home-search-keyboard.png | 390x844 | primary-content; state-controls; persistent-controls; keyboard-open; system-ime | focused `home_search_field` with a query and `home_search_clear`; tab bar dismissed | None — no registered common component applies | home-search-keyboard | UI-81 |
| Folders | folders-search-keyboard | UX/NotesApp.fig | 0:22515 | screen-frame | design/mockup_folders-search-keyboard.png | 390x844 | primary-content; state-controls; persistent-controls; keyboard-open; system-ime | focused `folders_search_field` with a query and `folders_search_clear`; tab bar dismissed | None — no registered common component applies | folders-search-keyboard | UI-82 |
| Add name | folders-add-name-keyboard | UX/NotesApp.fig | 0:22682 | screen-frame | design/mockup_folders-add-name-keyboard.png | 390x844 | primary-content; state-controls; persistent-controls; scrim; sheet; keyboard-open; system-ime | bottom sheet with focused `folders_add_name_field`; `folders_add_cancel`, `folders_add_create` | Sheet cancel button | folders-add-name-keyboard | UI-83 |
| Rename | item-rename-keyboard | UX/NotesApp.fig | 0:22870 | screen-frame | design/mockup_item-rename-keyboard.png | 390x844 | primary-content; state-controls; persistent-controls; scrim; sheet; keyboard-open; system-ime | bottom sheet with focused `sheet_rename_field`; `sheet_cancel`, `sheet_save` disabled | Sheet cancel button | item-rename-keyboard | UI-84 |
| Description | item-description-keyboard | UX/NotesApp.fig | 0:23058 | screen-frame | design/mockup_item-description-keyboard.png | 390x844 | primary-content; state-controls; persistent-controls; scrim; sheet; keyboard-open; system-ime | bottom sheet with focused `sheet_description_field`; `sheet_cancel`, `sheet_save` disabled | Sheet cancel button | item-description-keyboard | UI-85 |

## System Chrome

- Status bar height: 62 dp, as in the stored editor screens.
- Dim scrim states: editor-code-language, editor-code-options, editor-code-options-readonly, editor-code-options-empty, settings-theme-choices, settings-theme-choices-dark, item-options-dark, add-sheet-dark, add-name-dark, rename-dialog-dark, description-dialog-dark, item-error-dialog-dark, editor-save-error-dark, editor-conflict-dark, editor-conflict-error-dark, editor-more-sheet-dark, formula-sheet-dark, editor-code-language-dark, editor-code-options-dark, folders-add-name-note, item-rename-sheet, item-description-sheet, formula-edit-existing, formula-insert-keyboard, folders-add-name-keyboard, item-rename-keyboard, item-description-keyboard

## IME State Coverage

| Screen | Input tag | Window viewport | Keyboard closed state | Keyboard open state | Dismissed state | Layout policy | Keyboard behavior | Required visible tags |
|---|---|---|---|---|---|---|---|---|
| Editor | editor_body | 390x844 | editor-code-ready | editor-code-text-keyboard | editor-code-ready | resize | screen-toolbar-stays-visible | editor_body; editor_tool_add |
| Editor | code_block_input | 390x844 | editor-code-ready | editor-code-keyboard | editor-code-ready | resize | screen-toolbar-stays-visible | code_block_input; editor_tool_undo |
| Home | home_search_field | 390x844 | home-search-results | home-search-keyboard | home-search-results | overlay | screen-toolbar-dismissed | home_search_field; home_search_clear |
| Folders | folders_search_field | 390x844 | folders-search-results | folders-search-keyboard | folders-search-results | overlay | screen-toolbar-dismissed | folders_search_field; folders_search_clear |
| Add name | folders_add_name_field | 390x844 | folders-add-name-note | folders-add-name-keyboard | folders-add-name-note | resize | sheet-stays-open | folders_add_name_field; folders_add_cancel; folders_add_create |
| Rename | sheet_rename_field | 390x844 | item-rename-sheet | item-rename-keyboard | item-rename-sheet | resize | sheet-stays-open | sheet_rename_field; sheet_cancel; sheet_save |
| Description | sheet_description_field | 390x844 | item-description-sheet | item-description-keyboard | item-description-sheet | resize | sheet-stays-open | sheet_description_field; sheet_cancel; sheet_save |
| Editor | editor_title | 390x844 | editor-ready | editor-title-kb | editor-ready | resize | screen-toolbar-dismissed | editor_title; editor_back |
| Editor | formula_source | 390x844 | formula-edit-existing | formula-insert-keyboard | formula-edit-existing | resize | sheet-stays-open | formula_source; formula_cancel; formula_confirm |
| Link picker | link_picker_search | 390x844 | link-picker-results | link-picker-search-keyboard | link-picker-results | resize | screen-no-toolbar | link_picker_search; link_picker_note |

- Colour-only screens reuse the light keyboard-open states below: a theme that changes only token values needs no dark frame.
- Toolbar stays visible (editor_body): the editor keeps its toolbar above the keyboard (note-editor#AC-030).
- Toolbar stays visible (code_block_input): the toolbar holds Undo, which code editing needs (note-editor#AC-030).

## Dark Theme Coverage

Every distinct screen or surface in the `intent.md` Dark mode sweep has a drawn dark frame (UI-15 and UI-18 onward; UI-61 is removed). A state that differs from a drawn one only in content, copy or enabled controls has no frame of its own: it takes the same tokens as the frame named here. Approved — user, 2026-12-26.

| Drawn state | Light source | States covered by token mapping |
|---|---|---|
| editor-code-ready-dark | 0:16452 | code added (empty), typing, text between blocks, format row, Copied, read-only code |
| restoring-dark | 0:4351 | system launch screen (plain `background`) |
| onboarding-ready-dark | 0:4365 | session expired |
| onboarding-pending-dark | 0:4396 | None |
| onboarding-error-dark | 0:4430 | None |
| home-ready-dark | 0:5173 | folder filter states, note with empty body, add menu |
| home-search-dark | 0:11141 | typing, no matches, loading and failed search |
| home-loading-dark | 0:5116 | None |
| home-empty-dark | 0:5268 | empty notes |
| home-error-dark | 0:5508 | None |
| folders-ready-dark | 0:6694 | expanded and collapsed rows |
| folders-loading-dark | 0:6867 | None |
| folders-empty-dark | 0:7221 | None |
| folders-error-dark | 0:7046 | None |
| folders-search-dark | 0:11199 | idle, no matches, loading and failed search |
| collection-list-dark | 0:6551 | Favorites, Archive, empty collection |
| settings-theme-row-dark | settings-theme-row | signing out, sign-out error, profile variants, connected-app linked and failed rows |
| settings-theme-choices-dark | settings-theme-choices | Light or Dark marked |
| item-options-dark | 0:10078 | folder options, disabled and pending rows |
| add-sheet-dark | 0:7395 | None |
| add-name-dark | 0:7771 | folder variant and failure |
| rename-dialog-dark | 0:9153 | pending and failed |
| description-dialog-dark | 0:9526 | pending and failed |
| item-error-dialog-dark | 0:9899 | debug API routing dialog |
| move-dark | 0:10213 | loading, failed, empty, pending |
| editor-loading-dark | 0:14200 | static skeleton |
| editor-load-error-dark | 0:11751 | None |
| editor-blocks-dark | 0:15878 | editing, new note, status variants, keyboard states |
| editor-readonly-dark | 0:14240 | read-only checklist, blocks, formula |
| editor-unsupported-dark | 0:14295 | None |
| editor-draft-banner-dark | 0:13637 | None |
| editor-save-error-dark | 0:11820 | draft write error dialog (Discard and Retry) |
| editor-conflict-dark | 0:12257 | None |
| editor-conflict-draft-dark | 0:12037 | formatted draft |
| editor-conflict-latest-dark | 0:12111 | None |
| editor-conflict-error-dark | 0:12182 | None |
| editor-format-row-dark | 0:13800 | format toolbar, undo and redo states |
| editor-more-sheet-dark | 0:12333 | guarded, pending and error rows |
| formula-sheet-dark | 0:14865 | insert, invalid and unavailable |
| editor-link-bar-dark | 0:15543 | unavailable link bar |
| editor-checklist-dark | 0:15673 | checklist keyboard state |
| editor-formula-dark | 0:15075 | wide formula |
| editor-blocks-more-dark | 0:15961 | None |
| editor-code-language-dark | 0:16949 | None |
| editor-code-options-dark | 0:17415 | read-only sheet (Copy only), empty block (Copy disabled) |
| editor-blocks-panel-code-dark | 0:17191 | basic blocks panel |
| editor-conflict-draft-code-dark | 0:17102 | None |
| link-picker-results-dark | 0:15347 | search with the keyboard |
| link-picker-loading-dark | 0:15440 | None |
| link-picker-empty-dark | 0:15457 | no matches |
| link-picker-failed-dark | 0:15472 | None |

- System keyboard, selection handles, menus and alerts are drawn by the platform in the theme in effect; keyboard-open states have no dark frame.
- The debug API routing dialog has no frame and no screen code today (only strings); it takes the dialog tokens of item-error-dialog-dark.
- The system launch screen follows the device (A39) and uses `background`.

## State Details

### UI-01 — editor-code-ready

- Requirements: AC-024, AC-052, AC-002, AC-011, AC-012, AC-013, AC-014, AC-015, AC-016, AC-025, AC-028, AC-042, AC-044, AC-046, AC-003, AC-032, AC-034
- Entry/exit and selected controls: Editable note, nothing focused. A tap in code or text places the cursor; a selection is native and stays inside one code block or one run of text lines; language opens editor-code-language; `code_more` opens editor-code-options.
- Primary content and deterministic values: Title "Build notes", three Body lines, a Kotlin card with four lines (lines 1 and 2 wider than the card), a Plain Text card with two lines. Fixture `code-ready`
- State controls: `editor_body`; editable `code_block_input`; `code_language`, `code_more` on two cards; bottom toolbar enabled
- Persistent controls: top bar, and the bottom toolbar or format row
- Exact copy and interactions: Header: language name and one more-options control. Plain Text, an unknown or missing language and failed highlighting all look like the second card.
- Accessibility/responsive behavior: a card is announced as code with its language and its whole text is readable; `code_language` and `code_more` ("Code options") are named 48 x 48 targets; sheet rows are 52 high and named Copy and Delete; code never wraps and scrolls sideways; with large text the header controls wrap below the language name rather than clip
- Visual anchors and icon identities: card 358 wide on `background` with a 1 `border` outline and radius 18; 48 header, 1 divider; line numbers right aligned in `textSecondary`; monospaced 13 with 20 line height; chevron-down and horizontal-ellipsis icons; copy and trash (`error`) icons in the sheet
- Design-system exception: None
- Pen export check: render viewed, no missing glyphs

### UI-02 — editor-code-empty

- Requirements: AC-006, AC-037, AC-038, AC-039, AC-040, AC-045, AC-049
- Entry/exit and selected controls: Reached by choosing Code: the panel closes, the block is added with the cursor in it and the keyboard shown.
- Primary content and deterministic values: Body line, an empty Plain Text card showing line number 1, Body line. Fixture `code-added`
- State controls: focused empty `code_block_input`; `code_language`, `code_more`; toolbar with only `editor_tool_undo` enabled
- Persistent controls: top bar, and the bottom toolbar or format row
- Exact copy and interactions: No placeholder text. The sheet of this card is editor-code-options-empty.
- Accessibility/responsive behavior: a card is announced as code with its language and its whole text is readable; `code_language` and `code_more` ("Code options") are named 48 x 48 targets; sheet rows are 52 high and named Copy and Delete; code never wraps and scrolls sideways; with large text the header controls wrap below the language name rather than clip
- Visual anchors and icon identities: card 358 wide on `background` with a 1 `border` outline and radius 18; 48 header, 1 divider; line numbers right aligned in `textSecondary`; monospaced 13 with 20 line height; chevron-down and horizontal-ellipsis icons; copy and trash (`error`) icons in the sheet
- Design-system exception: None
- Pen export check: render viewed, no missing glyphs

### UI-03 — editor-code-keyboard

- Requirements: AC-007, AC-008, AC-009, AC-023, AC-043, AC-010, AC-017, AC-036, AC-051, AC-163
- Entry/exit and selected controls: Cursor or selection in code. Enter adds a code line; editing a selection replaces only code of this block, also after Select All, and the block stays. Add, Format, Checklist, Link and Redo are disabled; Undo is enabled.
- Primary content and deterministic values: Body line, the Kotlin card with the cursor at the end of line 3, Body line. Fixture `code-typing`
- State controls: focused `code_block_input`; `code_language`, `code_more`; toolbar with only `editor_tool_undo` enabled
- Persistent controls: top bar, and the bottom toolbar or format row
- Exact copy and interactions: No suggestions bar styling is added; the field takes text as typed. Selecting (gesture, handles, keyboard or Select All) never reaches outside this block; tint, handles and menu are the platform's and are not drawn. Line numbers, language name and card controls are never selected.
- Accessibility/responsive behavior: a card is announced as code with its language and its whole text is readable; `code_language` and `code_more` ("Code options") are named 48 x 48 targets; sheet rows are 52 high and named Copy and Delete; code never wraps and scrolls sideways; with large text the header controls wrap below the language name rather than clip
- Visual anchors and icon identities: card 358 wide on `background` with a 1 `border` outline and radius 18; 48 header, 1 divider; line numbers right aligned in `textSecondary`; monospaced 13 with 20 line height; chevron-down and horizontal-ellipsis icons; copy and trash (`error`) icons in the sheet
- Design-system exception: None
- Pen export check: render viewed, no missing glyphs

### UI-04 — editor-code-text-keyboard

- Requirements: AC-015, AC-016, AC-019, AC-020, AC-021, AC-022
- Entry/exit and selected controls: Tapping the empty space between two cards starts a Body line there.
- Primary content and deterministic values: Kotlin card, a blank Body line with the cursor, Plain Text card. Fixture `code-between`
- State controls: focused `editor_body` on a Body line between two cards; bottom toolbar enabled
- Persistent controls: top bar, and the bottom toolbar or format row
- Exact copy and interactions: No hint text is shown in the empty space.
- Accessibility/responsive behavior: a card is announced as code with its language and its whole text is readable; `code_language` and `code_more` ("Code options") are named 48 x 48 targets; sheet rows are 52 high and named Copy and Delete; code never wraps and scrolls sideways; with large text the header controls wrap below the language name rather than clip
- Visual anchors and icon identities: card 358 wide on `background` with a 1 `border` outline and radius 18; 48 header, 1 divider; line numbers right aligned in `textSecondary`; monospaced 13 with 20 line height; chevron-down and horizontal-ellipsis icons; copy and trash (`error`) icons in the sheet
- Design-system exception: None
- Pen export check: render viewed, no missing glyphs

### UI-05 — editor-code-format-row

- Requirements: AC-009, AC-059
- Entry/exit and selected controls: The format row was open when the cursor entered code; collapse returns the toolbar.
- Primary content and deterministic values: As editor-code-keyboard. Fixture `code-format-row`
- State controls: focused `code_block_input`; format row with every control disabled except `editor_format_collapse`
- Persistent controls: top bar, and the bottom toolbar or format row
- Exact copy and interactions: Every format control except collapse is disabled.
- Accessibility/responsive behavior: a card is announced as code with its language and its whole text is readable; `code_language` and `code_more` ("Code options") are named 48 x 48 targets; sheet rows are 52 high and named Copy and Delete; code never wraps and scrolls sideways; with large text the header controls wrap below the language name rather than clip
- Visual anchors and icon identities: card 358 wide on `background` with a 1 `border` outline and radius 18; 48 header, 1 divider; line numbers right aligned in `textSecondary`; monospaced 13 with 20 line height; chevron-down and horizontal-ellipsis icons; copy and trash (`error`) icons in the sheet
- Design-system exception: None
- Pen export check: render viewed, no missing glyphs

### UI-07 — editor-code-language

- Requirements: AC-002, AC-041, AC-056
- Entry/exit and selected controls: Opened from the language name of an editable card. Choosing a row applies it and closes the sheet; Cancel, the scrim and Back close it with no change. After it closes, with or without a choice, the keyboard stays closed.
- Primary content and deterministic values: Over editor-code-ready: scrim, sheet with grabber, "Code language", a scrolling list of Plain Text, Kotlin, Swift, Java, JavaScript, Python, JSON, Shell, TypeScript, HTML, CSS, SQL, C, C++, Go, Rust, and Cancel. Fixture `code-language`
- State controls: `code_language_sheet` with sixteen `code_language_option` rows, Kotlin chosen; `code_language_cancel`
- Persistent controls: top bar, and the bottom toolbar or format row
- Exact copy and interactions: The chosen language is SemiBold with a `primary` check. Android also reuses the registered Sheet heading.
- Accessibility/responsive behavior: a card is announced as code with its language and its whole text is readable; `code_language` and `code_more` ("Code options") are named 48 x 48 targets; sheet rows are 52 high and named Copy and Delete; code never wraps and scrolls sideways; with large text the header controls wrap below the language name rather than clip
- Visual anchors and icon identities: card 358 wide on `background` with a 1 `border` outline and radius 18; 48 header, 1 divider; line numbers right aligned in `textSecondary`; monospaced 13 with 20 line height; chevron-down and horizontal-ellipsis icons; copy and trash (`error`) icons in the sheet
- Design-system exception: None
- Pen export check: render viewed, no missing glyphs

### UI-08 — editor-code-copied

- Requirements: AC-004, AC-047, AC-048
- Entry/exit and selected controls: After Copy in the sheet closes it, the card shows "Copied" briefly; a screen reader announces it once without moving focus.
- Primary content and deterministic values: As editor-code-ready. Fixture `code-copied`
- State controls: the first card shows `code_copied` beside `code_more`; other controls as ready
- Persistent controls: top bar, and the bottom toolbar or format row
- Exact copy and interactions: A check icon and "Copied" in `textSecondary` appear left of the more-options control.
- Accessibility/responsive behavior: a card is announced as code with its language and its whole text is readable; `code_language` and `code_more` ("Code options") are named 48 x 48 targets; sheet rows are 52 high and named Copy and Delete; code never wraps and scrolls sideways; with large text the header controls wrap below the language name rather than clip
- Visual anchors and icon identities: card 358 wide on `background` with a 1 `border` outline and radius 18; 48 header, 1 divider; line numbers right aligned in `textSecondary`; monospaced 13 with 20 line height; chevron-down and horizontal-ellipsis icons; copy and trash (`error`) icons in the sheet
- Design-system exception: None
- Pen export check: render viewed, no missing glyphs

### UI-09 — editor-code-readonly

- Requirements: AC-027, AC-029, AC-004
- Entry/exit and selected controls: Read-only note: code can be selected inside one block, scrolled sideways and copied.
- Primary content and deterministic values: The note of editor-code-ready. Fixture `code-readonly`
- State controls: two cards with `code_more` only; all nine tools disabled
- Persistent controls: top bar, and the bottom toolbar or format row
- Exact copy and interactions: The language is plain text with no chevron; `code_more` opens editor-code-options-readonly.
- Accessibility/responsive behavior: a card is announced as code with its language and its whole text is readable; `code_language` and `code_more` ("Code options") are named 48 x 48 targets; sheet rows are 52 high and named Copy and Delete; code never wraps and scrolls sideways; with large text the header controls wrap below the language name rather than clip
- Visual anchors and icon identities: card 358 wide on `background` with a 1 `border` outline and radius 18; 48 header, 1 divider; line numbers right aligned in `textSecondary`; monospaced 13 with 20 line height; chevron-down and horizontal-ellipsis icons; copy and trash (`error`) icons in the sheet
- Design-system exception: None
- Pen export check: render viewed, no missing glyphs

### UI-10 — editor-conflict-draft-code

- Requirements: AC-026, AC-035
- Entry/exit and selected controls: Conflict recovery draft view. The card cannot be edited; `code_more` opens the Copy-only sheet, and the bottom Copy takes the draft.
- Primary content and deterministic values: "Your draft", "Meeting notes", one Body line, one Kotlin card, then "Copy" and "View latest". Fixture `code-conflict-draft`
- State controls: `code_more` on the draft card; draft `Copy` and `View latest` buttons
- Persistent controls: draft top bar (Back, More)
- Exact copy and interactions: The card sits in note order, above the draft buttons.
- Accessibility/responsive behavior: a card is announced as code with its language and its whole text is readable; `code_language` and `code_more` ("Code options") are named 48 x 48 targets; sheet rows are 52 high and named Copy and Delete; code never wraps and scrolls sideways; with large text the header controls wrap below the language name rather than clip
- Visual anchors and icon identities: card 358 wide on `background` with a 1 `border` outline and radius 18; 48 header, 1 divider; line numbers right aligned in `textSecondary`; monospaced 13 with 20 line height; chevron-down and horizontal-ellipsis icons; copy and trash (`error`) icons in the sheet
- Design-system exception: None
- Pen export check: render viewed, no missing glyphs

### UI-11 — editor-blocks-panel-code

- Requirements: AC-001, AC-160, AC-187
- Entry/exit and selected controls: Scrolled blocks panel; Code closes it and adds a block.
- Primary content and deterministic values: The note of editor-blocks-ready above the panel. Fixture `code-panel`
- State controls: open `editor_tool_add`; `editor_block_code` enabled; `editor_block_quote`; five disabled advanced tiles
- Persistent controls: top bar, and the bottom toolbar or format row
- Exact copy and interactions: Code is drawn enabled; Web bookmark, Mermaid and the three charts stay disabled.
- Accessibility/responsive behavior: a card is announced as code with its language and its whole text is readable; `code_language` and `code_more` ("Code options") are named 48 x 48 targets; sheet rows are 52 high and named Copy and Delete; code never wraps and scrolls sideways; with large text the header controls wrap below the language name rather than clip
- Visual anchors and icon identities: card 358 wide on `background` with a 1 `border` outline and radius 18; 48 header, 1 divider; line numbers right aligned in `textSecondary`; monospaced 13 with 20 line height; chevron-down and horizontal-ellipsis icons; copy and trash (`error`) icons in the sheet
- Design-system exception: None
- Pen export check: render viewed, no missing glyphs

### UI-12 — editor-code-options

- Requirements: AC-052, AC-054, AC-055, AC-004, AC-005, AC-047, AC-050, AC-051
- Entry/exit and selected controls: Opened from `code_more` of an editable card. Copy closes the sheet and the card shows Copied. Delete closes the sheet and removes the block at once, with no confirmation; one Undo restores it. The scrim, swipe down and Back close it with the note, clipboard, cursor and selection unchanged. After it closes, with or without a choice, the keyboard stays closed.
- Primary content and deterministic values: Over editor-code-ready: scrim and the sheet with grabber, the block language as name, "Code options", Copy and Delete. Fixture `code-options`
- State controls: `code_options_sheet` with `code_option_copy` and `code_option_delete`
- Persistent controls: top bar, and the bottom toolbar or format row
- Exact copy and interactions: Delete uses the `error` tint, as Archive does in the note options sheet. There is no Cancel button, as in that sheet.
- Accessibility/responsive behavior: a card is announced as code with its language and its whole text is readable; `code_language` and `code_more` ("Code options") are named 48 x 48 targets; sheet rows are 52 high and named Copy and Delete; code never wraps and scrolls sideways; with large text the header controls wrap below the language name rather than clip
- Visual anchors and icon identities: card 358 wide on `background` with a 1 `border` outline and radius 18; 48 header, 1 divider; line numbers right aligned in `textSecondary`; monospaced 13 with 20 line height; chevron-down and horizontal-ellipsis icons; copy and trash (`error`) icons in the sheet
- Design-system exception: None
- Pen export check: render viewed, no missing glyphs

### UI-13 — editor-code-options-readonly

- Requirements: AC-053, AC-054, AC-055, AC-004, AC-027, AC-026
- Entry/exit and selected controls: Opened from `code_more` in a read-only note or the recovery draft view. Copy closes the sheet and the card shows Copied. The keyboard stays closed.
- Primary content and deterministic values: Over editor-code-readonly: the same sheet with Copy only. The recovery draft view opens this same sheet. Fixture `code-options-readonly`
- State controls: `code_options_sheet` with `code_option_copy` only
- Persistent controls: top bar, and the bottom toolbar or format row
- Exact copy and interactions: There is no Delete row.
- Accessibility/responsive behavior: a card is announced as code with its language and its whole text is readable; `code_language` and `code_more` ("Code options") are named 48 x 48 targets; sheet rows are 52 high and named Copy and Delete; code never wraps and scrolls sideways; with large text the header controls wrap below the language name rather than clip
- Visual anchors and icon identities: card 358 wide on `background` with a 1 `border` outline and radius 18; 48 header, 1 divider; line numbers right aligned in `textSecondary`; monospaced 13 with 20 line height; chevron-down and horizontal-ellipsis icons; copy and trash (`error`) icons in the sheet
- Design-system exception: None
- Pen export check: render viewed, no missing glyphs

### UI-14 — editor-code-options-empty

- Requirements: AC-049, AC-005, AC-055
- Entry/exit and selected controls: Opened from `code_more` of an empty block. Delete acts at once. After the sheet closes the keyboard stays closed.
- Primary content and deterministic values: A note with one empty Plain Text block; the sheet names Plain Text. Fixture `code-options-empty`
- State controls: `code_options_sheet` with `code_option_copy` disabled and `code_option_delete`
- Persistent controls: top bar, and the bottom toolbar or format row
- Exact copy and interactions: Copy is at 38%, announced as disabled and leaves the clipboard unchanged.
- Accessibility/responsive behavior: a card is announced as code with its language and its whole text is readable; `code_language` and `code_more` ("Code options") are named 48 x 48 targets; sheet rows are 52 high and named Copy and Delete; code never wraps and scrolls sideways; with large text the header controls wrap below the language name rather than clip
- Visual anchors and icon identities: card 358 wide on `background` with a 1 `border` outline and radius 18; 48 header, 1 divider; line numbers right aligned in `textSecondary`; monospaced 13 with 20 line height; chevron-down and horizontal-ellipsis icons; copy and trash (`error`) icons in the sheet
- Design-system exception: None
- Pen export check: render viewed, no missing glyphs

### UI-15 — editor-code-ready-dark

- Requirements: AC-057
- Entry/exit and selected controls: The code card drawn in dark colors. Reached when the dark theme is in effect (Dark chosen, or System on a dark device).
- Primary content and deterministic values: The note of editor-code-ready. The surrounding editor is dark too. Fixture `code-ready-dark`
- State controls: as ready, in the dark theme
- Persistent controls: top bar, and the bottom toolbar or format row
- Exact copy and interactions: Dark values from `visual-rules.md`: card `#121212` on `surface` `#1E1E1E`, `border` `#333333`, keywords `#8AB4F8`, strings `#F2A97E`, comments `#B0B0B0`, other code `#E1E1E1`.
- Accessibility/responsive behavior: a card is announced as code with its language and its whole text is readable; `code_language` and `code_more` ("Code options") are named 48 x 48 targets; sheet rows are 52 high and named Copy and Delete; code never wraps and scrolls sideways; with large text the header controls wrap below the language name rather than clip
- Visual anchors and icon identities: card 358 wide on `background` with a 1 `border` outline and radius 18; 48 header, 1 divider; line numbers right aligned in `textSecondary`; monospaced 13 with 20 line height; chevron-down and horizontal-ellipsis icons; copy and trash (`error`) icons in the sheet
- Design-system exception: None
- Pen export check: render viewed, no missing glyphs

### UI-16 — settings-theme-row

- Requirements: settings-tab.md AC-014, AC-016, AC-018
- Entry/exit and selected controls: Settings tab. Tapping the row opens settings-theme-choices.
- Primary content and deterministic values: The signed-in Settings screen with "System". Fixture `settings-theme-row`
- State controls: `settings_theme` row with `settings_theme_value`
- Persistent controls: bottom navigation
- Exact copy and interactions: "Theme" and the current choice "Light", "Dark" or "System".
- Accessibility/responsive behavior: one named target at least 48 high, announced as Theme with its value; with large text the value wraps below the title rather than clips
- Visual anchors and icon identities: 36 tile with a moon icon in `primary`, same columns as App Languages; value in `textSecondary`, chevron
- Design-system exception: None
- Pen export check: render viewed, no missing glyphs

### UI-17 — settings-theme-choices

- Requirements: settings-tab.md AC-015, AC-016, AC-017
- Entry/exit and selected controls: Opened from the Theme row. A row applies at once and closes the sheet; Cancel, the scrim and Back close it with no change. The user stays in Settings.
- Primary content and deterministic values: Heading "Theme", rows Light, Dark, System, System marked. Fixture `settings-theme-choices`
- State controls: `theme_sheet`, `theme_option` rows, `theme_cancel`
- Persistent controls: none above the scrim
- Exact copy and interactions: The current row is SemiBold with a `primary` check, and is announced as selected. Android also reuses the registered Sheet heading.
- Accessibility/responsive behavior: rows are 56 high; the list scrolls with large text
- Visual anchors and icon identities: the code-language sheet with three rows; same grabber, heading, check and Cancel button
- Design-system exception: None
- Pen export check: render viewed, no missing glyphs

### UI-18 to UI-69 — dark states

- Requirements: app-navigation-and-settings.md AC-008, AC-011, AC-012, AC-013, AC-014; settings-tab.md AC-015 (theme sheet); code-blocks.md AC-057
- Entry/exit and selected controls: As the light state named in Dark Theme Coverage, with the dark theme in effect. No behavior changes.
- Primary content and deterministic values: As the light source frame; the fixture is named after the state.
- State controls: As listed per row in Screen States.
- Persistent controls: As the light source.
- Exact copy and interactions: Unchanged from the light state.
- Accessibility/responsive behavior: As the light state; text, icons, disabled, selected and error states use the Dark token values.
- Visual anchors and icon identities: Same geometry and icons as the light source; system bar content is light.
- Design-system exception: None
- Pen export check: render viewed, no missing glyphs

### UI-70 to UI-85 — keyboard checks for unchanged inputs

- Requirements: the Dark mode sweep in `intent.md`; behavior is unchanged from the approved earlier changes.
- Entry/exit, content, copy and interactions: as in each input's existing screen. Focus opens the keyboard; dismissing it returns to the closed state. A sheet stays open while typing.
- Accessibility/responsive behavior: the focused input and the Required visible tags stay above the keyboard; lists scroll under it.
- Visual anchors: the keyboard docks at y=538; a sheet ends where the keyboard starts, with its buttons 12 above the keyboard (Bottom Buttons). In Dark the same layout takes the Dark values and the platform keyboard.
- Design-system exception: None
- Pen export check: renders viewed, no missing glyphs.

## Planning Handoff

Copy every Plan stage ID into `### UI State Stages` in `implementation-plan.md`. Tests are tagged `state:<State ID>`.

## Verification Quickstart

Gates `ui-contract` and `ux-design`, design approval, then the `ui-verification` conformance review per state.
