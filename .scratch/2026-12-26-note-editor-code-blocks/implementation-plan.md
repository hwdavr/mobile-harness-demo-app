# Implementation Plan — Code blocks in notes, and dark mode

**Feature ID**: `note-editor-code-blocks`
**Workspace**: `.scratch/2026-12-26-note-editor-code-blocks/`
**Workflow**: harness-planning
**Lane**: sliced
**Date**: 2026-12-26
**Status**: Approved — user, 2026-12-26

## Product Requirements

| Artifact | Capability file | Requirement IDs | Approved SHA-256 | Approved by / date |
|---|---|---|---|---|
| `intent.md` | — | SC-001 to SC-009 | `8bddd077ad1034e19e8b2743525e462260cd641d58b21f0e1c765d14b9e9930c` | user, 2026-12-26 |
| `specs/code-blocks.md` | `docs/product/requirements/code-blocks.md` | ADDED FR-006 to FR-011; MODIFIED FR-001 to FR-005 | `e4ed69cee7a4ceed6ac090431fdca6dd292ba74afaec2a7ce2695fcf9fa28714` | user, 2026-12-26 |
| `specs/note-editor.md` | `docs/product/requirements/note-editor.md` | MODIFIED FR-017, FR-019, FR-035 | `727f2f420d4674081e9afc9c249654238564f52eb62236cf338bbf3f94013b08` | user, 2026-12-26 |
| `specs/document-blocks.md` | `docs/product/requirements/document-blocks.md` | MODIFIED FR-001 | `12a174b91366c3655910d043cc4d2ea7052524c936148713a729383fc8294cb2` | user, 2026-12-26 |
| `specs/app-navigation-and-settings.md` | `docs/product/requirements/app-navigation-and-settings.md` | ADDED FR-005 | `65a3bd55fa438920b879d9985e76065b7ff923e8ce91a722b5dc443ba9aba548` | user, 2026-12-26 |
| `specs/settings-tab.md` | `docs/product/requirements/settings-tab.md` | ADDED FR-007 | `3aa2f3aa6a6e04523658284b485912841c8c65aada607995ceccb91cdbf6730f` | user, 2026-12-26 |

## Summary

Code blocks become part of the one body document as ranges of whole lines; a note that holds one is drawn as native
text fields and sideways-scrolling code cards, each with the platform's own selection, and every other note keeps
today's single field. highlight.js colors code on the device in both apps, and both apps gain a dark theme with a Light, Dark or
System choice kept on the device. Research and sources: [research.md](research.md).

## Technical Context

- **Platforms in scope**: Android and iOS.
- **Language/Version**: Android: Kotlin 2.0.0, Java 17, AGP 8.5.2, Compose BOM 2024.06.00. iOS: Swift 5 language mode,
  Xcode 16 or later.
- **Primary dependencies**: existing Compose, Hilt, coroutines, Moshi; SwiftUI, UIKit/TextKit 2, iosMath, Auth0. New:
  highlight.js 11.13.0 common build, BSD-3-Clause, stored in each app with its licence (both);
  `androidx.javascriptengine:javascriptengine` 1.1.1 and `androidx.concurrent:concurrent-futures-ktx` (Android);
  system `JavaScriptCore` (iOS).
- **Storage**: note content (one new block type), the encrypted local draft record (one optional field), and one theme
  preference per app. No database, no migration.
- **Network/API**: None. `sharedContracts/openapi.yaml` is unchanged; content is an opaque string.
- **Testing**: unit, integration with shared JSON scenarios, instrumented UI (Compose instrumentation, XCUITest), review
  captures and structural checks.
- **Target platform**: Android minSdk 29 / targetSdk 34 / compileSdk 34, system WebView with the JavaScript sandbox for
  highlighting; iOS 18.0.
- **Constraints**: highlighting on the device only, no note text logged or kept elsewhere; typing never waits for
  highlighting; light theme unchanged apart from this change.
- **Unknowns**: None open for design. Two facts that need a build are the first checks of US-2 (research.md).

## Rule Applicability

| Rule ID | Rule document | Decision | Feature-specific trigger or reason | Planned work and evidence |
|---|---|---|---|---|
| ARCH | `android-architecture.md` / `ios-architecture.md` | Required | New domain model, engines, stores and view code | Code and theme rules in the domain, engines and preference stores in data, views only render; layering checks and review |
| IMPL | `implementation-rules.md` | Required | Every branch, fallback and callback is new behavior | Real behavior for each branch, including failed highlighting and unreadable preference; no placeholders; review |
| TEST | `testing-strategy.md` | Required | New behavior on both platforms | Unit, integration, instrumented UI tests per slice, and each app's coverage gate |
| SUI | `compose-rules.md` / `swiftui-rules.md` | Required | New card, segmented body, sheets, theme on every screen, sheet spacing | Stateless views, stable test identifiers, keyboard and accessibility behavior, design tokens only; rule checks and UI tests |
| L10N | `localization-rules.md` | Required | New labels, language names, theme names, accessibility text | All new strings in string resources and the string catalog; localization checks |
| NAV | `navigation-rules.md` | Not applicable — no route, destination, deep link, tab or back-stack change; the new sheets and the Theme row are screen-local | None | None |
| API | `api-contract-rules.md` | Not applicable — no endpoint, DTO, schema, error contract or OpenAPI change; note content stays an opaque string | None | None |
| OBS | `observability.md` | Required | New engine boundary with failure and timeout; persistence of code and theme | Content-free log for an unavailable or failed highlighter and an unreadable preference; log review |
| ANL | `analytics-rules.md` | Not applicable — analytics: none | None | None |
| SEC | `android-security.md` / `ios-security.md` | Required | Third-party code processes note text; script engine; clipboard; new stored content parsed; manifest and Info.plist changes | Script is fixed and bundled, text passed only as data, size and time bounds, strict content parsing, plain-text clipboard, licence notices, no network; SEC tests, `check-full-source-rules.sh` and review |

## Phase 0 — Research

| Unknown | Decision | Rationale | Alternatives considered |
|---|---|---|---|
| Highlighting library | highlight.js 11.13.0 common build in both apps | All languages, BSD-3-Clause, no dependencies, offline, small, maintained | Kotlin and Swift highlighters (missing languages, archived, or newer Kotlin needed) |
| Script engine | Android JavaScript sandbox; iOS JavaScriptCore | Isolated process and no shipped native engine on Android; system framework on iOS | Bundled QuickJS; hidden WebView |
| Body with code | Flat document with code ranges; one native field per text run and per code block, each with its own native selection | Keeps input methods and every delivered editor feature; the specification keeps a selection inside one of these parts | One painted field; own editor engine |
| Stored code block | `type` `code` with a `language` entry and one run of text with line breaks | Same envelope as other blocks; strict parsing keeps unknown content read-only | One block per code line |
| Theme in effect | The app resolves choice and device setting itself | Works on every supported version with System as a value | Android per-app night mode; AppCompat night mode |
| Theme storage | A separate local preference per app, read before the first frame | Same pattern as the device identifier; survives sign-out | DataStore (asynchronous first read) |

## Phase 1 — Design

### Project Structure

| Layer | Files affected | Change type |
|---|---|---|
| UI | android/app/src/main/java/com/example/notesapp/MainActivity.kt, app/src/main/java/com/example/notesapp/ui/editor/screen/EditorScreen.kt, app/src/main/java/com/example/notesapp/ui/editor/screen/EditorSegments.kt, app/src/main/java/com/example/notesapp/ui/editor/screen/EditorCodeCard.kt, app/src/main/java/com/example/notesapp/ui/editor/screen/EditorRecovery.kt, app/src/main/java/com/example/notesapp/ui/editor/screen/EditorBackspaceInput.kt, app/src/main/java/com/example/notesapp/ui/editor/screen/EditorCodeSheets.kt, app/src/main/java/com/example/notesapp/ui/editor/screen, app/src/main/java/com/example/notesapp/ui/theme, app/src/main/java/com/example/notesapp/ui/components, app/src/main/java/com/example/notesapp/ui/tabs/screen, app/src/main/java/com/example/notesapp/ui/tabs/screen/SettingsScreen.kt, app/src/main/java/com/example/notesapp/ui/tabs/screen/ThemeSheet.kt, app/src/main/java/com/example/notesapp/ui/folders/screen, app/src/main/java/com/example/notesapp/ui/items/screen, app/src/main/java/com/example/notesapp/ui/auth/screen; ios/NotesTakingAppiOS/NotesTakingAppiOSApp.swift, NotesTakingAppiOS/ContentView.swift, NotesTakingAppiOS/Views/Editor, NotesTakingAppiOS/Views/Editor/EditorSegments.swift, NotesTakingAppiOS/Views/Editor/CodeCard.swift, NotesTakingAppiOS/Views/Editor/FormattedTextView.swift, NotesTakingAppiOS/Views/Editor/EditorConflictViews.swift, NotesTakingAppiOS/Views/Editor/CodeSheets.swift, NotesTakingAppiOS/Views/Tabs, NotesTakingAppiOS/Views/Tabs/ThemeSheet.swift, NotesTakingAppiOS/Views/Auth, NotesTakingAppiOS/Views/Main/MainTabView.swift, NotesTakingAppiOS/DesignSystem | new (segments, card, sheets, theme sheet) / modify |
| Presentation | `android`: `ui/editor/viewmodel/EditorViewModel.kt`, new `EditorCodeActions.kt` and `EditorHighlighting.kt`, `EditorChecklistActions.kt`, `EditorFormulaActions.kt`, `EditorLinkActions.kt`, new `ui/theme/ThemeViewModel.kt`. `ios`: `ViewModels/EditorViewModel.swift` and its `+Formatting`, `+Checklist`, `+Links`, `+Actions`, `+Sync` extensions, new `EditorViewModel+Code.swift`, new `ThemeViewModel.swift` | new / modify |
| Domain | `android` `domain/notes/editor`: new `richtext/CodeBlocks.kt`, `richtext/StyledText.kt`, `TextChange.kt`, `Blocks.kt`, `HiddenLines.kt`, `Links.kt`, `EditHistory.kt`, `NoteParagraph.kt`, `DraftStore.kt`, new `highlight/CodeHighlighter.kt`, new `domain/theme` (choice and repository). `ios` `Domain/Notes`: new `Richtext/StyledText+Code.swift`, `StyledText.swift` and its `+Edit`, `+Diff`, `+Blocks`, `+HiddenLines`, `+Links` extensions, `EditHistory.swift`, `EditorNote.swift`, `EditorDraft.swift`, new `CodeHighlighting.swift`, new `Domain/Theme/ThemeChoice.swift` | new / modify |
| Data | `android`: `data/notes/mapper/NoteContentJsonCodec.kt`, `data/notes/local/editor/DraftRecordJson.kt`, new `DraftCodeJson.kt`, new `data/highlight/SandboxCodeHighlighter.kt`, new `data/theme/SharedPreferencesThemeRepository.kt`, new `di/EditorModule.kt`, new assets `highlight/highlight.min.js` and `highlight/highlight-tokens.js`, `assets/third_party/highlightjs/LICENSE.txt`, `app/build.gradle.kts`, `AndroidManifest.xml`, `res/values/themes.xml`, `res/values/strings.xml`. `ios`: `Data/Notes/Local/EditorDraftStore.swift`, new `Data/Highlight/JavaScriptCodeHighlighter.swift`, new `Data/Theme/ThemeStore.swift`, new `Resources/Highlighting` scripts, `ThirdPartyNotices/highlightjs/LICENSE`, `AppServices.swift`, `Info.plist`, `Assets.xcassets` (launch color), `Localizable.xcstrings`, `project.pbxproj` | new / modify |
| Navigation | None | — |
| Test infrastructure | `sharedContracts/test-scenarios/note-editor-content-classification.json` (code cases), new `note-editor-code-blocks.json` and `note-editor-code-highlighting.json`; each app's review fixtures and previews (including `NotesTakingAppiOS/ReviewPreviews`) | new / modify |
| Tests | Unit, integration and instrumented tests of both apps, including the existing blocks-panel tests that expect Code to be disabled | new / modify |

### Data Model & Persistence

**Document.** The body stays one text with one offset space. It gains an ordered list of code ranges: identity, start,
end and language. A range covers whole lines, ranges do not overlap, and code holds no marks, formulas, links or line
type. A new block stores language `plaintext`; a stored block without one stays without one until the user picks.

**Editing rules** (domain, identical on both platforms, from the shared scenarios):

- A part is one run of text lines between blocks, or one code block. The cursor and selection are always inside one
  part, and an edit changes only that part; a code block stays when emptied.
- The line breaks between parts belong to no field, so deletion, Cut, typing and paste cannot remove a block or join
  text to code. A note without code is one part: the whole body, as today.
- Backspace and forward Delete at block edges, Code insertion (after the line; a blank line replaced; a closed toggle
  opened first), a Body line started by tapping empty space, block deletion and language change are domain operations.
- History records code ranges with the text, so each is one Undo step; drafts and sync need no new flow.

**Stored content.** `{"id", "type": "code", "language": "<name>", "children": [{"text": "<lines joined by \n>",
"marks": []}], "checked": false}`. Language names: `plaintext`, `kotlin`, `swift`, `java`, `javascript`, `python`,
`json`, `shell`, `typescript`, `html`, `css`, `sql`, `c`, `cpp`, `go`, `rust`. An unknown string is kept and shown as
Plain Text. A code block with any other key, a non-string language, a mark, a link, a formula or `checked` true is
read-only, unchanged. Notes without code are written byte for byte as today.

**Draft.** The encrypted record gains an optional list of code ranges. A record without it opens as before. Protection,
keys, location and size limit are unchanged.

**Theme preference.** Android: preference file `app_theme`; iOS: a `UserDefaults` key. Values `system`, `light`,
`dark`; missing or unreadable means System. Sign-out does not clear it. It follows the app's existing backup behavior.

**Highlighting.** The bundled script returns ranges `{start, end, kind}` in UTF-16 units, `kind` being keyword, string
or comment; everything else is plain. Keywords include literals, HTML tag names and CSS selectors, so markup languages
show color. Ranges are only applied as color; text is never rebuilt from the result. Results are kept in memory only.
A block over 20,000 characters, a failed or slow run (2 seconds on Android) or an unavailable engine shows plain code.
Android passes the code as named data to an isolated sandbox with a heap limit; iOS passes it as a call argument to a
`JSContext` on its own queue (size bound only; it has no public time limit).

### API Contract Changes

- **Classification**: none
- **Force update required**: no. An older app version keeps showing a note with code as "Editing unavailable".
- **OpenAPI status**: unchanged.
- **Shared JSON scenarios**: add code cases to `note-editor-content-classification.json` (the existing "advanced block
  code" case becomes editable); new `note-editor-code-blocks.json` (read, write, editing rules) and
  `note-editor-code-highlighting.json` (one sample per language with its expected kinds).

### UiState Design

```kotlin
// Android (iOS: the same fields on EditorState and a ThemeState struct)
data class EditorUiState(
    // existing fields; `body` now carries the code ranges; `selection` stays in document offsets, inside one part
    val highlights: Map<String, CodeHighlight> = emptyMap(), // by block identity, with the code it was made from
    val codeSheet: CodeSheetUi? = null,                      // Options(block) or Language(block)
    val copiedBlock: String? = null,
)

data class ThemeUiState(val choice: ThemeChoice = ThemeChoice.SYSTEM, val choosing: Boolean = false)
```

States covered: loading, editing, read-only, conflict draft, plain and highlighted code, empty block, sheets open,
copied. No new error or permission state: highlighting failure is plain code.

**Screen design.** In a note with code, each run of text lines is one field using today's marks, formulas, links and
line decorations on its lines; each block is a card with a line-number column and a field that does not wrap inside a
horizontal scroller. Selection, its handles and the edit menu are the platform's own in each field: the app draws none
and keeps no selection across fields, so Select All and Copy cover the focused field. Line numbers and card headers are
not selectable. The app adds each field's start to its offsets, moves focus between fields (tap, tap on empty space,
Backspace on a blank line after a block) with the keyboard kept open, and keeps the cursor visible above the keyboard.
Read-only notes use the same fields, not editable. In a note with code the conflict draft view gives each text run and
each code block its own selection area; today Android has one around the whole draft. The card stays editor-local; no
registry change.

**Theme.** Android: the color constants read a palette held as observable state, so call sites stay; caches are keyed
by the palette; Material gets the matching scheme; system bar style and window background are set before the first
frame and on change; the manifest handles `uiMode` so a device change keeps the activity; the Android theme overlay
follows, so platform menus do where allowed. iOS: the color constants become dynamic colors, and the app window's
`overrideUserInterfaceStyle` carries the choice; UIKit text, formulas and layer colors refresh on the change; the
launch screen gets a color with a dark value. The system launch screen follows the device (A39).

**Sheet spacing (SC-009).** The add-name, rename and description sheets drop the 34 home-indicator band while the
keyboard is open, leaving 12 under the buttons, as the formula sheet does.

### UI State Stages

| Stage ID | Reused registered components | Implementation |
|---|---|---|
| UI-01 | None — no registered common component applies | US-1: segmented body with two code cards (US-2 adds colors) |
| UI-02 | None — no registered common component applies | US-1: empty block with line 1, cursor in code, toolbar limited to Undo |
| UI-03 | None — no registered common component applies | US-1: typing or selected code, toolbar limited to Undo and Redo |
| UI-04 | None — no registered common component applies | US-1: Body line between two cards |
| UI-05 | None — no registered common component applies | US-1: format row disabled except collapse |
| UI-07 | Sheet cancel button | US-2: language sheet with sixteen rows (Android also the sheet heading) |
| UI-08 | None — no registered common component applies | US-1: Copied feedback on the card |
| UI-09 | None — no registered common component applies | US-1: read-only cards |
| UI-10 | None — no registered common component applies | US-1: code card in the conflict draft view |
| UI-11 | None — no registered common component applies | US-1: Code tile enabled |
| UI-12 | None — no registered common component applies | US-1: options sheet with Copy and Delete |
| UI-13 | None — no registered common component applies | US-1: options sheet with Copy only |
| UI-14 | None — no registered common component applies | US-1: options sheet with Copy disabled |
| UI-15 | None — no registered common component applies | US-3: code card in dark tokens |
| UI-16 | None — no registered common component applies | US-4: Theme row under General |
| UI-17 | Sheet cancel button | US-4: theme sheet (Android also the sheet heading) |
| UI-18 | None — no registered common component applies | US-3: restoring-dark, dark tokens only |
| UI-19 | None — no registered common component applies | US-3: onboarding-ready-dark, dark tokens only |
| UI-20 | None — no registered common component applies | US-3: onboarding-pending-dark, dark tokens only |
| UI-21 | None — no registered common component applies | US-3: onboarding-error-dark, dark tokens only |
| UI-22 | None — no registered common component applies | US-3: home-ready-dark, dark tokens only |
| UI-23 | None — no registered common component applies | US-3: home-search-dark, dark tokens only |
| UI-24 | Shared shimmer | US-3: home-loading-dark, dark tokens only |
| UI-25 | None — no registered common component applies | US-3: home-empty-dark, dark tokens only |
| UI-26 | None — no registered common component applies | US-3: home-error-dark, dark tokens only |
| UI-27 | None — no registered common component applies | US-3: folders-ready-dark, dark tokens only |
| UI-28 | None — no registered common component applies | US-3: folders-loading-dark, dark tokens only |
| UI-29 | None — no registered common component applies | US-3: folders-empty-dark, dark tokens only |
| UI-30 | None — no registered common component applies | US-3: folders-error-dark, dark tokens only |
| UI-31 | None — no registered common component applies | US-3: folders-search-dark, dark tokens only |
| UI-32 | None — no registered common component applies | US-3: collection-list-dark, dark tokens only |
| UI-33 | None — no registered common component applies | US-4: Theme row in dark |
| UI-34 | Sheet cancel button | US-4: theme sheet in dark |
| UI-36 | None — no registered common component applies | US-3: item-options-dark, dark tokens only |
| UI-37 | None — no registered common component applies | US-3: add-sheet-dark, dark tokens only |
| UI-38 | Sheet cancel button | US-3: add-name-dark, dark tokens only |
| UI-39 | Sheet cancel button | US-3: rename-dialog-dark, dark tokens only |
| UI-40 | Sheet cancel button | US-3: description-dialog-dark, dark tokens only |
| UI-41 | None — no registered common component applies | US-3: item-error-dialog-dark, dark tokens only |
| UI-42 | None — no registered common component applies | US-3: move-dark, dark tokens only |
| UI-43 | Shared shimmer | US-3: editor-loading-dark, dark tokens only |
| UI-44 | None — no registered common component applies | US-3: editor-load-error-dark, dark tokens only |
| UI-45 | None — no registered common component applies | US-3: editor-blocks-dark, dark tokens only |
| UI-46 | None — no registered common component applies | US-3: editor-readonly-dark, dark tokens only |
| UI-47 | None — no registered common component applies | US-3: editor-unsupported-dark, dark tokens only |
| UI-48 | None — no registered common component applies | US-3: editor-draft-banner-dark, dark tokens only |
| UI-49 | None — no registered common component applies | US-3: editor-save-error-dark, dark tokens only |
| UI-50 | None — no registered common component applies | US-3: editor-conflict-dark, dark tokens only |
| UI-51 | None — no registered common component applies | US-3: editor-conflict-draft-dark, dark tokens only |
| UI-52 | None — no registered common component applies | US-3: editor-conflict-latest-dark, dark tokens only |
| UI-53 | None — no registered common component applies | US-3: editor-conflict-error-dark, dark tokens only |
| UI-54 | None — no registered common component applies | US-3: editor-format-row-dark, dark tokens only |
| UI-55 | None — no registered common component applies | US-3: editor-more-sheet-dark, dark tokens only |
| UI-56 | Sheet cancel button | US-3: formula-sheet-dark, dark tokens only |
| UI-57 | None — no registered common component applies | US-3: editor-link-bar-dark, dark tokens only |
| UI-58 | None — no registered common component applies | US-3: editor-checklist-dark, dark tokens only |
| UI-59 | None — no registered common component applies | US-3: editor-formula-dark, dark tokens only |
| UI-60 | None — no registered common component applies | US-3: editor-blocks-more-dark, dark tokens only |
| UI-62 | Sheet cancel button | US-3: editor-code-language-dark, dark tokens only |
| UI-63 | None — no registered common component applies | US-3: editor-code-options-dark, dark tokens only |
| UI-64 | None — no registered common component applies | US-3: editor-blocks-panel-code-dark, dark tokens only |
| UI-65 | None — no registered common component applies | US-3: editor-conflict-draft-code-dark, dark tokens only |
| UI-66 | None — no registered common component applies | US-3: link-picker-results-dark, dark tokens only |
| UI-67 | None — no registered common component applies | US-3: link-picker-loading-dark, dark tokens only |
| UI-68 | None — no registered common component applies | US-3: link-picker-empty-dark, dark tokens only |
| UI-69 | None — no registered common component applies | US-3: link-picker-failed-dark, dark tokens only |
| UI-70 | None — no registered common component applies | US-3: home-search-results, same layout, checked in both themes |
| UI-71 | None — no registered common component applies | US-3: folders-search-results, same layout, checked in both themes |
| UI-72 | Sheet cancel button | US-3: folders-add-name-note, same layout, checked in both themes |
| UI-73 | Sheet cancel button | US-3: item-rename-sheet, same layout, checked in both themes |
| UI-74 | Sheet cancel button | US-3: item-description-sheet, same layout, checked in both themes |
| UI-75 | None — no registered common component applies | US-3: editor-ready, same layout, checked in both themes |
| UI-76 | None — no registered common component applies | US-3: editor-title-kb, same layout, checked in both themes |
| UI-77 | Sheet cancel button | US-3: formula-edit-existing, same layout, checked in both themes |
| UI-78 | Sheet cancel button | US-3: formula-insert-keyboard, same layout, checked in both themes |
| UI-79 | None — no registered common component applies | US-3: link-picker-results, same layout, checked in both themes |
| UI-80 | None — no registered common component applies | US-3: link-picker-search-keyboard, same layout, checked in both themes |
| UI-81 | None — no registered common component applies | US-3: home-search-keyboard, same layout, checked in both themes |
| UI-82 | None — no registered common component applies | US-3: folders-search-keyboard, same layout, checked in both themes |
| UI-83 | Sheet cancel button | US-3: folders-add-name-keyboard, 12 under the buttons with the keyboard open |
| UI-84 | Sheet cancel button | US-3: item-rename-keyboard, 12 under the buttons with the keyboard open |
| UI-85 | Sheet cancel button | US-3: item-description-keyboard, 12 under the buttons with the keyboard open |

## Slices

| Slice | Title | Priority | Depends on | Independent test | Affects UI | Visual verification | Journey required | Journey reason |
|---|---|---|---|---|---|---|---|---|
| US-1 | Write, keep and copy code | 1 | none | With every block shown as Plain Text, add, type, paste, select, copy, delete, undo, save and reopen code blocks on each app, with a read-only note and a conflict draft | Yes | No | Yes | Code survives save and reopen, leaving with a draft, restart and conflict recovery |
| US-2 | Highlight code by language | 2 | US-1 | On an existing block choose each language, save and reopen on the other app; open unknown and missing languages; make highlighting unavailable | Yes | No | Yes | A chosen language is still shown after save and reopen |
| US-3 | Use the app in dark theme | 3 | US-1, US-2 | Set the device to dark and visit every screen, switch the setting while open, start the app in dark, and check the three name sheets with the keyboard open | Yes | No | Yes | A device theme change keeps the screen, unsaved text and input; a cold start is dark |
| US-4 | Choose the theme in Settings | 4 | US-3 | Choose each option with the device light and dark, change the device, restart, sign out and in | Yes | Yes | Yes | The choice persists across restart and sign-out |

US-1 begins with a check on both platforms of the segmented body: typing with a composing input method in code,
sideways scroll, focus moving between fields with the keyboard open, and Backspace at the start of a field. If it
cannot meet AC-006, AC-012 or AC-015, work stops and the user is asked before any scope change.

## Verification Strategy

### Rule Verification

| Required Rule ID | Planned verification |
|---|---|
| ARCH | Domain rules tested without UI or platform types; each app's architecture checks and review |
| IMPL | Each branch and fallback has a test or review evidence; review finds no placeholder |
| TEST | Unit and integration layers with shared scenarios, instrumented UI per slice, both coverage gates |
| SUI | Instrumented UI tests by stable identifier, accessibility and keyboard checks, each app's view rule checks, conformance review |
| L10N | Each app's localization checks; screen reader names asserted |
| OBS | Tests of the fallback paths and review that logs carry no note text |
| SEC | Strict-parsing and fallback tests, engine bounds, clipboard content, licence notices present, full source rule checks, review |

### Acceptance Coverage

| Source requirement | Capability file | Requirement summary | User story | Test layer | Handling |
|---|---|---|---|---|---|
| FR-001 | `code-blocks.md` | Edit code in a dedicated block | US-1 | Instrumented UI | In scope |
| AC-001 | `code-blocks.md` | Code tile adds a block that is retained | US-1 | Instrumented UI | In scope |
| AC-037 | `code-blocks.md` | Block goes after a line with text | US-1 | Unit | In scope |
| AC-038 | `code-blocks.md` | Blank line is replaced | US-1 | Unit | In scope |
| AC-039 | `code-blocks.md` | With a selection, after the last touched line | US-1 | Unit | In scope |
| AC-040 | `code-blocks.md` | Closed toggle opens first | US-1 | Unit | In scope |
| FR-006 | `code-blocks.md` | Typed code kept as typed | US-1 | Instrumented UI | In scope |
| AC-006 | `code-blocks.md` | No automatic changes; input method kept | US-1 | Instrumented UI | In scope |
| AC-007 | `code-blocks.md` | Enter adds a code line | US-1 | Instrumented UI | In scope |
| AC-008 | `code-blocks.md` | Paste into code stays in the block | US-1 | Instrumented UI | In scope |
| AC-009 | `code-blocks.md` | Only Undo and Redo with cursor in code | US-1 | Instrumented UI | In scope |
| AC-010 | `code-blocks.md` | Only Undo and Redo on selected code | US-1 | Instrumented UI | In scope |
| FR-007 | `code-blocks.md` | Numbered lines that do not wrap | US-1 | Instrumented UI | In scope |
| AC-011 | `code-blocks.md` | Line numbers from 1; empty shows 1 | US-1 | Instrumented UI | In scope |
| AC-012 | `code-blocks.md` | Long line scrolls inside the card | US-1 | Instrumented UI | In scope |
| AC-013 | `code-blocks.md` | Large text and narrow screen | US-1 | Instrumented UI | In scope |
| AC-014 | `code-blocks.md` | Screen reader names block and controls | US-1 | Instrumented UI | In scope |
| FR-008 | `code-blocks.md` | One ordered note to move in; a selection stays in one part | US-1 | Instrumented UI | In scope |
| AC-015 | `code-blocks.md` | Tap places the cursor | US-1 | Instrumented UI | In scope |
| AC-016 | `code-blocks.md` | Tap empty space starts a Body line | US-1 | Instrumented UI | In scope |
| AC-017 | `code-blocks.md` | Selection and Select All stay in one block or text run | US-1 | Instrumented UI | In scope |
| AC-036 | `code-blocks.md` | Editing selected code keeps the block | US-1 | Unit | In scope |
| AC-019 | `code-blocks.md` | Backspace at block start does nothing | US-1 | Instrumented UI | In scope |
| AC-020 | `code-blocks.md` | Backspace removes a blank line after a block | US-1 | Instrumented UI | In scope |
| AC-021 | `code-blocks.md` | Backspace on a text line after a block does nothing | US-1 | Instrumented UI | In scope |
| AC-022 | `code-blocks.md` | Forward Delete never removes a block | US-1 | Unit | In scope |
| FR-009 | `code-blocks.md` | Code kept in history, notes and drafts | US-1 | Integration | In scope |
| AC-023 | `code-blocks.md` | Undo and Redo of code changes | US-1 | Unit | In scope |
| AC-024 | `code-blocks.md` | Code changes save like text | US-1 | Integration | In scope |
| AC-025 | `code-blocks.md` | Same code and language on both platforms | US-1 | Integration | In scope |
| AC-026 | `code-blocks.md` | Drafts and conflict recovery keep code | US-1 | Integration | In scope |
| AC-027 | `code-blocks.md` | Read-only note shows, selects and copies | US-1 | Instrumented UI | In scope |
| AC-028 | `code-blocks.md` | Stored code opens editable without rewrite | US-1 | Integration | In scope |
| AC-029 | `code-blocks.md` | Lossy code block stays read-only | US-1 | Integration | In scope |
| AC-030 | `code-blocks.md` | Notes without code stored as before | US-1 | Integration | In scope |
| AC-031 | `code-blocks.md` | Search and previews use code text only | US-1 | Integration | In scope |
| FR-010 | `code-blocks.md` | Code copies and pastes as plain text | US-1 | Instrumented UI | In scope |
| AC-032 | `code-blocks.md` | Paste into note text is plain, no block | US-1 | Instrumented UI | In scope |
| AC-034 | `code-blocks.md` | Paste outside the body | US-1 | Instrumented UI | In scope |
| AC-035 | `code-blocks.md` | Copy draft includes code | US-1 | Unit | In scope |
| FR-011 | `code-blocks.md` | Code options sheet | US-1 | Instrumented UI | In scope |
| AC-052 | `code-blocks.md` | Open the options | US-1 | Instrumented UI | In scope |
| AC-053 | `code-blocks.md` | Read-only sheet offers Copy only | US-1 | Instrumented UI | In scope |
| AC-054 | `code-blocks.md` | Dismiss changes nothing | US-1 | Instrumented UI | In scope |
| AC-055 | `code-blocks.md` | Keyboard stays closed after the sheet | US-1 | Instrumented UI | In scope |
| FR-004 | `code-blocks.md` | Copy a snippet | US-1 | Instrumented UI | In scope |
| AC-004 | `code-blocks.md` | Copy with feedback, also read-only | US-1 | Instrumented UI | In scope |
| AC-047 | `code-blocks.md` | Clipboard holds exactly the code | US-1 | Instrumented UI | In scope |
| AC-048 | `code-blocks.md` | Copied announced once | US-1 | Instrumented UI | In scope |
| AC-049 | `code-blocks.md` | Empty block cannot copy | US-1 | Instrumented UI | In scope |
| FR-005 | `code-blocks.md` | Delete an editable block | US-1 | Instrumented UI | In scope |
| AC-005 | `code-blocks.md` | Delete removes it after save | US-1 | Instrumented UI | In scope |
| AC-050 | `code-blocks.md` | One Undo restores code and language | US-1 | Unit | In scope |
| AC-051 | `code-blocks.md` | No other action removes a block | US-1 | Unit | In scope |
| FR-002 | `code-blocks.md` | Select syntax highlighting | US-2 | Instrumented UI | In scope |
| AC-002 | `code-blocks.md` | Chosen language is shown and colored | US-2 | Instrumented UI | In scope |
| AC-041 | `code-blocks.md` | Sixteen languages offered | US-2 | Instrumented UI | In scope |
| AC-042 | `code-blocks.md` | Plain Text has no color | US-2 | Unit | In scope |
| AC-043 | `code-blocks.md` | Colors follow typing without delaying it | US-2 | Instrumented UI | In scope |
| AC-044 | `code-blocks.md` | Failed highlighting leaves readable code | US-2 | Unit | In scope |
| AC-045 | `code-blocks.md` | New block is Plain Text | US-2 | Unit | In scope |
| AC-056 | `code-blocks.md` | Keyboard stays closed after the language sheet | US-2 | Instrumented UI | In scope |
| FR-003 | `code-blocks.md` | Recover an unknown stored language | US-2 | Integration | In scope |
| AC-003 | `code-blocks.md` | Unknown language shows Plain Text, value kept | US-2 | Integration | In scope |
| AC-046 | `code-blocks.md` | Missing language shows Plain Text | US-2 | Integration | In scope |
| AC-057 | `code-blocks.md` | Code card readable in dark | US-3 | Instrumented UI | In scope |
| FR-001 | `document-blocks.md` | Basic block catalog with Code | US-1 | Instrumented UI | In scope |
| AC-001 | `document-blocks.md` | Code enabled, other advanced blocks disabled | US-1 | Instrumented UI | In scope |
| FR-017 | `note-editor.md` | Protect unsupported content and limit tools | US-1 | Integration | In scope |
| AC-028 | `note-editor.md` | Unsupported document stays read-only | US-1 | Integration | In scope |
| AC-029 | `note-editor.md` | Toolbar actions, also with code | US-1 | Instrumented UI | In scope |
| AC-030 | `note-editor.md` | Toolbar stays with the keyboard | US-1 | Instrumented UI | In scope |
| AC-040 | `note-editor.md` | Supported content including code is editable | US-1 | Integration | In scope |
| AC-041 | `note-editor.md` | Saved as version 1 keeping identity | US-1 | Integration | In scope |
| FR-019 | `note-editor.md` | Open the text-format row | US-1 | Instrumented UI | In scope |
| AC-058 | `note-editor.md` | Open the row | US-1 | Instrumented UI | In scope |
| AC-059 | `note-editor.md` | Link and formula in the row | US-1 | Instrumented UI | In scope |
| AC-060 | `note-editor.md` | Controls keep focus | US-1 | Instrumented UI | In scope |
| AC-061 | `note-editor.md` | Collapse | US-1 | Instrumented UI | In scope |
| AC-062 | `note-editor.md` | Row follows access | US-1 | Instrumented UI | In scope |
| FR-035 | `note-editor.md` | Choose a line's block type | US-1 | Instrumented UI | In scope |
| AC-160 | `note-editor.md` | Open the blocks panel | US-1 | Instrumented UI | In scope |
| AC-161 | `note-editor.md` | Apply a type | US-1 | Instrumented UI | In scope |
| AC-162 | `note-editor.md` | Close the panel | US-1 | Instrumented UI | In scope |
| AC-187 | `note-editor.md` | Other advanced blocks unavailable | US-1 | Instrumented UI | In scope |
| AC-163 | `note-editor.md` | Add unavailable in code | US-1 | Instrumented UI | In scope |
| FR-005 | `app-navigation-and-settings.md` | Show the app in light or dark theme | US-3 | Instrumented UI | In scope |
| AC-008 | `app-navigation-and-settings.md` | Every surface dark when dark is in effect | US-3 | Instrumented UI | In scope |
| AC-009 | `app-navigation-and-settings.md` | Light theme unchanged apart from this change | US-3 | Instrumented UI | In scope |
| AC-010 | `app-navigation-and-settings.md` | Device change keeps screen and input | US-3 | Instrumented UI | In scope |
| AC-011 | `app-navigation-and-settings.md` | Readable contrast in both themes | US-3 | Unit | In scope |
| AC-012 | `app-navigation-and-settings.md` | Note content readable in dark, stored note unchanged | US-3 | Instrumented UI | In scope |
| AC-013 | `app-navigation-and-settings.md` | System bar content readable | US-3 | Instrumented UI | In scope |
| AC-014 | `app-navigation-and-settings.md` | No light screen on a dark start | US-3 | Instrumented UI | In scope |
| FR-007 | `settings-tab.md` | Choose the app theme | US-4 | Instrumented UI | In scope |
| AC-014 | `settings-tab.md` | Theme row under General | US-4 | Instrumented UI | In scope |
| AC-015 | `settings-tab.md` | Choices with the current one identified | US-4 | Instrumented UI | In scope |
| AC-016 | `settings-tab.md` | Choice applies at once | US-4 | Instrumented UI | In scope |
| AC-017 | `settings-tab.md` | Dismiss changes nothing | US-4 | Instrumented UI | In scope |
| AC-018 | `settings-tab.md` | System when none or unreadable | US-4 | Unit | In scope |
| AC-019 | `settings-tab.md` | Light or Dark overrides the device | US-4 | Instrumented UI | In scope |
| AC-020 | `settings-tab.md` | Kept after restart | US-4 | Instrumented UI | In scope |
| AC-021 | `settings-tab.md` | Kept after sign-out | US-4 | Instrumented UI | In scope |
| SC-001 | `intent.md` | Code opens on the other platform unchanged | US-1 | Integration | In scope |
| SC-002 | `intent.md` | Copied code pastes exactly, no block | US-1 | Instrumented UI | In scope |
| SC-004 | `intent.md` | Notes without code stored as before | US-1 | Integration | In scope |
| SC-005 | `intent.md` | No edit removes a block or changes code from outside | US-1 | Unit | In scope |
| SC-003 | `intent.md` | Fifteen languages color a sample on both platforms | US-2 | Integration | In scope |
| SC-006 | `intent.md` | Every listed screen dark with contrast | US-3 | Instrumented UI | In scope |
| SC-007 | `intent.md` | Light screens look as before | US-3 | Instrumented UI | In scope |
| SC-009 | `intent.md` | 12 between sheet buttons and keyboard | US-3 | Instrumented UI | In scope |
| SC-008 | `intent.md` | Theme kept after restart and sign-out | US-4 | Instrumented UI | In scope |

## Platform Capability & Environment Contract

- **Platform-bound**: Yes — software keyboard and input methods, selection and clipboard in several native fields, the JavaScript engine (Android system WebView sandbox, iOS JavaScriptCore), the device dark-theme setting and system bars.
- **Real boundary tests**: TC-US-1-PLATFORM, TC-US-2-PLATFORM, TC-US-3-PLATFORM, TC-US-4-PLATFORM
- **Real boundary signal**: MainActivity|XCUIApplication|CodeHighlighter|UiAutomation

TC-US-1-PLATFORM covers composing input in code, a selection (Select All included) staying in its field, the system
clipboard and screen-reader names.
TC-US-2-PLATFORM runs the real engine. TC-US-3-PLATFORM changes the real device theme. TC-US-4-PLATFORM holds a chosen
theme against the device setting, system bars included. Each runs on the target runtime; the plan has no
version-gated path, so it has no minimum-runtime row.

### Platform Capability Matrix

- Platform: Android; boundary: soft keyboard `InputConnection`, `ClipboardManager`, JavaScript sandbox service, system night mode and system bars
- Minimum API: 29; Target API: 34
- Single resource owner: the highlighter implementation (sandbox), the editor body (input and clipboard), the activity (system bars)

#### Runtime Matrix

| Runtime/API | Capability under test | Required behavior | Version-specific reason | Test ID | Status |
|---|---|---|---|---|---|
| API 34 | Input method, per-field selection, clipboard, accessibility | Code kept as typed; selection stays in its field; plain text copied | — | TC-US-1-PLATFORM | Planned |
| API 34 | Real JavaScript sandbox | Sample code returns colored ranges; text unchanged | — | TC-US-2-PLATFORM | Planned |
| API 34 | Device dark setting and cold start | Screen turns dark without restart, input kept; no light screen drawn by the app | — | TC-US-3-PLATFORM | Planned |
| API 34 | Chosen theme against the device setting | Choice holds; system bar content readable | — | TC-US-4-PLATFORM | Planned |

#### Unsupported Environment Policy

- Policy: `fail_loudly`. A missing emulator, device, keyboard, WebView sandbox or service gives a non-zero result and marks the slice `Blocked`; it is never turned into a pass.
- Explicit fallback for an API that is genuinely unsupported: on a device whose WebView lacks the sandbox or a needed feature, code shows uncolored and otherwise works (AC-044; user decision, 2026-12-26), tested in US-2.

- Platform: iOS; boundary: `UITextView` text input, `UIPasteboard`, `JavaScriptCore`, window interface style
- Minimum API: iOS 18.0; Target API: the installed Xcode SDK
- Single resource owner: the highlighter implementation (`JSContext`), the editor body (input and pasteboard), the app window (interface style)

#### Runtime Matrix

| Runtime/API | Capability under test | Required behavior | Version-specific reason | Test ID | Status |
|---|---|---|---|---|---|
| Latest installed iOS runtime | Input method (marked text), per-view selection, pasteboard, accessibility | Code kept as typed; selection stays in its view; plain text copied | — | TC-US-1-PLATFORM | Planned |
| Latest installed iOS runtime | Real JavaScriptCore | Sample code returns colored ranges; text unchanged | — | TC-US-2-PLATFORM | Planned |
| Latest installed iOS runtime | Device dark setting and cold start | Screen turns dark without restart, input kept; no light screen drawn by the app | — | TC-US-3-PLATFORM | Planned |
| Latest installed iOS runtime | Chosen theme against the device setting | Choice holds in sheets, alerts, keyboard and editor text | — | TC-US-4-PLATFORM | Planned |

#### Unsupported Environment Policy

- Policy: `fail_loudly`, as for Android.
- Explicit fallback for an API that is genuinely unsupported: None.

iOS input methods are tested with marked text, never the simulator's Pinyin keyboard.

## Risks & Migration Notes

1. Risk: several native fields regress what one field did: focus and keyboard when moving between parts, keeping the cursor above the keyboard, and Undo through the app's own history — Mitigation: first check of US-1 on both platforms; stop and ask if it fails.
2. Risk: the Android sandbox depends on the device WebView, its lowest supporting version is not documented, and it was not run on the project's emulators — Mitigation: first check of US-2; plain-text fallback; a bundled engine only with user approval.
3. Risk: `javascriptengine` 1.1.1 may need a newer `compileSdk` than 34 (not verified) — Mitigation: build check first; use 1.0.0 or tell the user before changing `compileSdk`.
4. Risk: dark theme misses a surface or a cached color — Mitigation: sweep list in `intent.md`, palette-keyed caches, review of all 83 states.
5. Risk: the new document model regresses delivered editor behavior — Mitigation: notes without code keep the single-field path; existing tests and shared scenarios stay green.
6. Risk: a crafted block stalls the iOS highlighter queue — Mitigation: size bound; it runs apart from typing, and code stays plain.
7. Migration/compatibility: no data migration; old drafts open unchanged; notes with code stored earlier open editable only when nothing would be lost.

## User decisions

Answered on the draft plan (user, 2026-12-26: "Accept decisions 2 and 3"). They do not approve this plan.

1. **Android without the JavaScript sandbox.** A device whose WebView lacks it shows code uncolored and otherwise
   working. No bundled native engine.
2. **Download allowed at implementation time.** `highlight.min.js` (137,589 bytes) and its `LICENSE` (1,514 bytes)
   from the npm package `@highlightjs/cdn-assets` 11.13.0, stored in both apps, and Gradle fetching
   `androidx.javascriptengine` and `concurrent-futures-ktx`. Nothing is downloaded during planning.

## Explicit Assumptions

1. Notes without a code block keep today's editor body and behavior.
2. Highlighting colors are the four roles of `visual-rules.md`; iOS and Android use the same library and script.
3. The 20,000-character highlighting bound is acceptable; a larger block is plain but fully editable.
4. The theme preference is not synced and is not cleared by sign-out.
5. In a note with code, hardware arrow keys move the cursor only inside one block or text run; a tap moves to another.
