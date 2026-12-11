# Implementation Plan — Search bar on the Home and Folders tabs

**Feature ID**: `home-folders-search`
**Workspace**: `.scratch/2026-12-10-home-folders-search/`
**Workflow**: harness-planning
**Lane**: sliced
**Date**: 2026-12-10
**Status**: Approved — user, 2026-12-10

## Product Requirements

| Artifact | Capability file | Requirement IDs | Approved SHA-256 | Approved by / date |
|---|---|---|---|---|
| `intent.md` | — | SC-001, SC-002 | `910b783d899c8da1dd905cc98c00df2f749f55fef13e1638602b5c31e2eee261` | user, 2026-12-10 |
| `specs/home-tab.md` | `docs/product/requirements/home-tab.md` | MODIFIED FR-003; ADDED FR-015 | `70fb0006ac74ef3a243cf96254d872fa58da3c3bffeabeacdf90c32fe732befb` | user, 2026-12-10 |
| `specs/folders-tab.md` | `docs/product/requirements/folders-tab.md` | ADDED FR-016 | `83b0838fbe6cfb108ad58188c5b7a238e0b75c2f618fe72aa424c08ed360f1e7` | user, 2026-12-10 |

## Summary

Make the shared `AppSearch` field editable on both apps and filter, on the device, the items each tab already loads
from `GET /v1/items`; the server `q` parameter is not used (user decision, 2026-12-10) and typing sends no request.
One pure domain matching rule serves both tabs: Home narrows the selected filter's notes, and Folders builds a tree of
the matches with their parent folders, for the account's own items and for shared items.

## Technical Context

- **Platforms in scope**: Android and iOS.
- **Language/Version**: Android: Kotlin 2.0.0, Java 17. iOS: Swift 5 language mode, Xcode 26.6.
- **Primary dependencies**: Existing only. Android: Compose (BOM 2024.06.00), Hilt, Retrofit, Moshi. iOS: SwiftUI, Observation, URLSession. No new library.
- **Storage**: No persistence change. The query lives in memory only.
- **Network/API**: No change. Home keeps `GET /v1/items`; Folders keeps `GET /v1/items?includeDeleted=true`.
- **Testing**: JVM / Swift Testing unit and integration, UI structure and on-device UI tests, IME production-boundary tests, review captures for the 11 `UI_contract.md` states.
- **Target platform**: Android minSdk 24 / targetSdk 34; iOS 18.0+. Review viewport 390 x 844. No permission or device service.
- **Constraints**: Android and iOS match identically; filtering stays responsive on each keystroke over the loaded list; no search text is stored, logged or sent; accessibility labels and stable identifiers as in `UI_contract.md`.
- **Unknowns**: None.

## Rule Applicability

| Rule ID | Rule document | Decision | Feature-specific trigger or reason | Planned work and evidence |
|---|---|---|---|---|
| ARCH | `android-architecture.md` / `ios-architecture.md` | Required | New business rule (matching and match-tree selection) and new screen state | Pure domain functions; query and result state owned by the existing ViewModels; views only render and report edits. Architecture checker and review. |
| IMPL | `implementation-rules.md` | Required | The static search label becomes a working control with clear, search key and result actions | Every callback wired to real behavior on both apps; no sample result data. Source checks and review. |
| TEST | `testing-strategy.md` | Required | New behavior on two tabs and both platforms | Unit, shared-scenario integration, UI and IME tests; coverage gate. |
| SUI | `compose-rules.md` / `swiftui-rules.md` | Required | Text input, new result states, keyboard layout, test identifiers | Shared search field, result and message states, keyboard behavior; Compose/SwiftUI checkers, structure tests, conformance review. |
| L10N | `localization-rules.md` | Required | New copy: clear-button label and two empty messages; placeholder becomes a field label | String resources on both platforms with the same meaning; localization checker. |
| NAV | `navigation-rules.md` | Not applicable — search is state of the two existing tab screens; no route, destination, deep link, tab or back-stack change | | |
| API | `api-contract-rules.md` | Not applicable — no endpoint, DTO, schema, error contract or OpenAPI change; search reads fields both apps already decode, and `q` is not used | | |
| OBS | `observability.md` | Not applicable — filtering is synchronous in memory; no new async, network, persistence or error boundary, and no log is added | | |
| ANL | `analytics-rules.md` | Not applicable — analytics: none | | |
| SEC | `android-security.md` / `ios-security.md` | Required | The query is user text over private note content and, with its results, must not outlive the session (AC-040, AC-055) | Query held in memory only: not in saved instance state, preferences or files; never logged or sent; cleared on session end or change; matched as plain text (no pattern evaluation). Session tests, source checks and review. |

## Phase 0 — Research

| Unknown | Decision | Rationale | Alternatives considered |
|---|---|---|---|
| Identical case and accent matching on both platforms | Fold query and text the same way: canonical decomposition (NFD), remove combining marks U+0300–U+036F, locale-independent lowercase; then literal substring search per word (iOS with a literal comparison, not grapheme-aware `contains`) | Meets AC-042 and AC-057 and gives the same answers on Kotlin and Swift | iOS `folding(options:)` (differs from Kotlin for some letters, for example `ß`); removing every nonspacing mark (also changes Japanese and Indic text) |
| Source of the full note body | Home: the already mapped `NoteTitle.body`. Folders: add the same readable-text mapping to the tree item | Both mappers already produce the untruncated preview text, which is assumption A5 | A new request or `q` (rejected by user decision); searching raw content (markup would match) |
| Cost of filtering while typing | Fold each item's text once per loaded list, on the first non-blank query, and reuse it until the next load; match synchronously | Per keystroke is only substring checks over the loaded list | Debounce (delays AC-036 for no need); background task per keystroke (stale-result handling) |
| Where the query lives | A property beside the existing screen state in each ViewModel, independent of loading, loaded and failed | The field must stay editable in every state (AC-039, AC-054) and survive reloads (AC-059) | Inside each state case (repeated and lost on reload); view-local state (survives a session change on Android) |
| Keyboard layout ("tab bar and add button hidden behind the keyboard") | The tab shell and Home omit the tab bar and floating add button while the software keyboard is shown; content is inset by the keyboard height | Same visible result as the approved layout on both platforms without moving the sheets | Drawing the keyboard over a fixed layout (results could not scroll above it) |

## Phase 1 — Design

### Matching rule (both tabs)

- Words are the query split on whitespace after folding. No words means no search (AC-037).
- A note matches when every word is in its title or its body; a folder when every word is in its name. Words may be
  split between a note's title and body, never across the two as one word. Untitled labels are not searchable text.
- Order is the order of the input list: no ranking.

### Folders match tree

- Searched set: active owned items (My Notes) and active shared items (`isShared`), each in the tree's sibling order.
- Included rows: matches plus their ancestors within the same set; a visited guard stops cyclic parents. A shared item
  whose parent is not in the shared set is a root of the Shared section.
- All included folders start expanded. Collapsing is kept in a set separate from the tree's expanded set and is reset
  when the query changes; the tree's set is untouched, so clearing restores it.
- A folder with no included child has no chevron. Rows reuse the existing tree row.
- The My Notes heading and its add button stay when only shared items match. The Shared heading is hidden without a
  shared match and has no add button. With no match at all, only the empty message follows the tiles.
- Row and heading buttons get the 48 x 48 touch targets of `UI_contract.md` UI-8 without changing their drawn size.
  The row is shared, so the normal tree gets the same targets.
- Add, more and the My Notes add button open the existing sheets for rows of both sections. A shared item is editable
  only with `full_access`: otherwise its actions are disabled, as on Home. Every shared folder's add button is disabled,
  whatever its access, until the Shared section is delivered.
- Rename, move, favorite and archive reload as today and keep the query (AC-059). A successful create clears the query
  and expands the target folder and all its ancestors, so the new row is visible in the tree (AC-060).

### Query lifetime

| Event | Home | Folders |
|---|---|---|
| Filter change, retry, reload after a change | kept | kept |
| Leaving the tab and returning | kept, like the selected filter | cleared, like the expanded folders |
| Session ends or changes | cleared | cleared |

### Project Structure

| Layer | Files affected | Change type |
|---|---|---|
| UI | `android/app/src/main/java/com/example/notesapp/ui/tabs/screen/AppComponents.kt`, `android/app/src/main/java/com/example/notesapp/ui/tabs/screen/HomeScreen.kt`, `android/app/src/main/java/com/example/notesapp/ui/tabs/screen/FoldersScreen.kt`, `android/app/src/main/java/com/example/notesapp/ui/tabs/screen/MainTabsScreen.kt`, `android/app/src/main/java/com/example/notesapp/ui/folders/screen/FoldersTree.kt`, `android/app/src/main/java/com/example/notesapp/ui/folders/screen/FoldersSearchResults.kt` (new), `android/app/src/main/java/com/example/notesapp/MainActivity.kt` | modify, one new |
| UI | `ios/NotesTakingAppiOS/Views/Tabs/AppComponents.swift`, `ios/NotesTakingAppiOS/Views/Tabs/HomeScreen.swift`, `ios/NotesTakingAppiOS/Views/Tabs/FoldersScreen.swift`, `ios/NotesTakingAppiOS/Views/Tabs/MainTabsScreen.swift`, `ios/NotesTakingAppiOS/Views/Tabs/FoldersTree.swift`, `ios/NotesTakingAppiOS/Views/Tabs/FoldersSearchResults.swift` (new) | modify, one new |
| Presentation | `android/app/src/main/java/com/example/notesapp/ui/notes/viewmodel/HomeViewModel.kt`, `android/app/src/main/java/com/example/notesapp/ui/folders/viewmodel/FoldersViewModel.kt`; `ios/NotesTakingAppiOS/ViewModels/HomeViewModel.swift`, `ios/NotesTakingAppiOS/ViewModels/FoldersViewModel.swift` | modify |
| Domain | `android/app/src/main/java/com/example/notesapp/domain/notes/search/SearchQuery.kt`, `android/app/src/main/java/com/example/notesapp/domain/notes/search/TreeSearch.kt`; `ios/NotesTakingAppiOS/Domain/Notes/SearchQuery.swift`, `ios/NotesTakingAppiOS/Domain/Notes/TreeSearch.swift` | new |
| Domain | `android/app/src/main/java/com/example/notesapp/domain/notes/model/Collections.kt`; `ios/NotesTakingAppiOS/Domain/Notes/NoteCollections.swift` | modify (note text and shared items) |
| Data | `android/app/src/main/java/com/example/notesapp/data/notes/mapper/CollectionsMapper.kt`; `ios/NotesTakingAppiOS/Data/Notes/DefaultCollectionsRepository.swift` | modify (map note text and shared items) |
| Navigation | none | — |
| Resources and project | `android/app/src/main/res/values/strings.xml`; `ios/NotesTakingAppiOS/Localizable.xcstrings`, `ios/NotesTakingAppiOS.xcodeproj/project.pbxproj` | modify |
| Review previews | `ios/NotesTakingAppiOS/ReviewPreviews/SearchReviewPreviews.swift` | new |
| Test infrastructure | `sharedContracts/test-scenarios/search-items.json` (new, linked into the Android instrumented assets); existing loopback fixture support on both apps | new, modify |
| Tests | New tests per layer, chosen in the Test stage. Existing tab-structure and onboarding tests that expect a static search label are updated for the field | new, modify |
| Product records | `docs/product/journey-registry.yaml`; living requirements through `archive-change.py` | modify |

### Data Model & Persistence

- No persistence change and no migration.
- Tree item: gains the note's readable body text (empty for a folder) and an editable flag (`full_access` for shared
  items; owned items stay editable as delivered).
- Collections: gains the list of active shared items, built with the same mapping and ordering as the owned tree.
- Identifiers stay unique, so an item appears once even if the server repeats it (AC-052).

### API Contract Changes

- **Classification**: none
- **Force update required**: no
- **OpenAPI status**: `GET /v1/items` already defines `content`, `isShared` and `accessRole`; no change. `q` is not used.
- **Shared JSON scenarios**: add `sharedContracts/test-scenarios/search-items.json` (nested and collapsed folders, accented
  and multi-word text, a body match beyond the preview, rich-content bodies, owned and shared, archived, untitled).

### UiState Design

```kotlin
// Android (iOS: the same properties on the @Observable view models)
// HomeViewModel: uiState: StateFlow<HomeUiState> (unchanged cases; Loaded.notes are filtered)
val searchQuery: StateFlow<String>

data class FoldersUiState(
    val collections: CollectionsUiState = CollectionsUiState.Loading,
    val open: CollectionKind? = null,
    val treeRows: List<TreeRowUi> = emptyList(),
    val sheet: FoldersSheetUi? = null,
    val searchQuery: String = "",
    val search: FoldersSearchUi? = null // non-null only when loaded and the query is not blank
)

data class FoldersSearchUi(val ownedRows: List<TreeRowUi>, val sharedRows: List<TreeRowUi>)
// TreeRowUi gains: expandable (chevron shown) and canAdd (add button enabled)
```

States covered: Idle · Typing · Results · No matches · Loading · Failed with Retry. Permission and auth: a session change
discards the query. When a search matches nothing, Home shows the search message instead of the empty-folder message.

Layout notes: the search field takes a minimum height instead of a fixed one, so it grows with text scale; the Home
loading and failed areas scroll so Retry stays reachable above the keyboard; dragging the content dismisses the keyboard
(user drag only, so focusing the field does not dismiss it); the search key dismisses it; opening a sheet dismisses it.

### UI State Stages

| Stage ID | Reused registered components | Implementation |
|---|---|---|
| UI-1 | None — platform registries empty | Empty field with placeholder, no clear button; Home list as delivered |
| UI-2 | None — platform registries empty | Focused field, clear button, live results; tab bar and add button hidden while the keyboard shows |
| UI-3 | None — platform registries empty | Unfocused field keeps the query; filtered note grid |
| UI-4 | None — platform registries empty | Search empty message under the notes heading |
| UI-5 | None — platform registries empty | Field with query over the shared Home loading state |
| UI-6 | None — platform registries empty | Field with query over the shared failure with one Retry |
| UI-7 | None — platform registries empty | Empty field; tiles, tree and Shared as delivered |
| UI-8 | None — platform registries empty | Match tree under My Notes and Shared, reusing the tree row |
| UI-9 | None — platform registries empty | Tiles, then the search empty message |
| UI-10 | None — platform registries empty | Tiles loading; one progress indicator in the results area |
| UI-11 | None — platform registries empty | Tiles without counts; the existing error and Retry once, no tree or Shared |

## Slices

| Slice | Title | Priority | Depends on | Independent test | Affects UI | Visual verification | Journey required | Journey reason |
|---|---|---|---|---|---|---|---|---|
| US-1 | Search notes on Home | 1 | none | On the Home tab, typing narrows the selected filter's notes by title or full body and clearing restores the list; the empty, loading and failed states keep the query | Yes | No | No | Every criterion stays on the Home screen; session discard is proven at the view model and session layer |
| US-2 | Search folders and notes on Folders | 2 | US-1 | On the Folders tab, a query shows the match tree including collapsed and shared items, row actions work, and clearing restores the tree | Yes | Yes | Yes | AC-059: a move opens the full-screen Move to screen and returns to the results, which must keep the query |

US-1 delivers the shared field and matching rule through the Home screen; the Folders field stays as delivered until US-2.

## Verification Strategy

### Rule Verification

| Required Rule ID | Planned verification |
|---|---|
| ARCH | Architecture checker; review that matching and tree selection are in the domain and state in the view models |
| IMPL | Source checks; review that clear, search key, drag dismiss and every result action have real behavior |
| TEST | Unit and shared-scenario integration tests, UI structure and on-device tests, IME tests for both inputs, coverage gate on both apps |
| SUI | Compose and SwiftUI checkers; identifier, label and touch-target structure tests; keyboard-open and dismiss tests; review captures and user approval of the 11 states in US-2 |
| L10N | Localization checker on both apps; review of keys and wording against `UI_contract.md` |
| SEC | Unit tests that a session change clears query and results; full-source rules; review that the query is not saved, logged or sent |

### Acceptance Coverage

| Source requirement | Capability file | Requirement summary | User story | Test layer | Handling |
|---|---|---|---|---|---|
| FR-003 | `home-tab.md` | Filter the selected list by title or full body | US-1 | Unit and shared-scenario integration | In scope |
| AC-005 | `home-tab.md` | A title or body match stays, also beyond the preview | US-1 | Shared-scenario integration | In scope |
| AC-041 | `home-tab.md` | Every word, any order, partial words | US-1 | Unit | In scope |
| AC-042 | `home-tab.md` | Case and accents ignored | US-1 | Unit | In scope |
| AC-043 | `home-tab.md` | Selected list order kept | US-1 | Unit | In scope |
| AC-006 | `home-tab.md` | Search empty state | US-1 | UI structure | In scope |
| FR-015 | `home-tab.md` | List updates as the query changes | US-1 | Unit and on-device UI | In scope |
| AC-036 | `home-tab.md` | Live filtering without submit | US-1 | On-device UI | In scope |
| AC-037 | `home-tab.md` | Empty or spaces shows the full list | US-1 | Unit | In scope |
| AC-038 | `home-tab.md` | Query kept across filter changes | US-1 | Unit | In scope |
| AC-039 | `home-tab.md` | Field available while loading or failed; one Retry | US-1 | Unit and UI structure | In scope |
| AC-040 | `home-tab.md` | Session change clears the search | US-1 | Unit | In scope |
| FR-016 | `folders-tab.md` | Match tree replaces tree and Shared | US-2 | Shared-scenario integration and on-device UI | In scope |
| AC-048 | `folders-tab.md` | Matches under their parents; shared under Shared | US-2 | Shared-scenario integration | In scope |
| AC-049 | `folders-tab.md` | Result rows keep tree actions and limits; expand and collapse | US-2 | On-device UI | In scope |
| AC-059 | `folders-tab.md` | Query kept and results updated after an action | US-2 | On-device UI journey | In scope |
| AC-060 | `folders-tab.md` | Create clears the query and shows the new item | US-2 | Unit | In scope |
| AC-050 | `folders-tab.md` | Row icon and name, no excerpt, untitled label | US-2 | UI structure | In scope |
| AC-051 | `folders-tab.md` | Collapsed folders are searched | US-2 | Unit | In scope |
| AC-052 | `folders-tab.md` | Name, title and body; once each; no descriptions | US-2 | Shared-scenario integration | In scope |
| AC-056 | `folders-tab.md` | Several words | US-2 | Unit | In scope |
| AC-057 | `folders-tab.md` | Case and accents | US-2 | Unit | In scope |
| AC-058 | `folders-tab.md` | Tree sibling order, no ranking | US-2 | Unit | In scope |
| AC-053 | `folders-tab.md` | Archived items excluded | US-2 | Shared-scenario integration | In scope |
| AC-054 | `folders-tab.md` | Progress, then error with Retry, then results | US-2 | Unit and UI structure | In scope |
| AC-055 | `folders-tab.md` | Session change discards query and results | US-2 | Unit | In scope |
| SC-001 | `intent.md` | Home shows only matches of the selected filter; clear restores | US-1 | On-device UI | In scope |
| SC-002 | `intent.md` | Folders lists each match once, actions work, clear restores | US-2 | On-device UI | In scope |

## Platform Capability & Environment Contract

- **Platform-bound**: No — no device capability, permission, model, locale-dependent service or system API is used; the standard software keyboard is covered by the IME production-boundary tests that `UI_contract.md` IME State Coverage requires for both inputs on both apps, and a missing emulator or simulator fails those tests.

## Risks & Migration Notes

1. Risk: the Android text field loses cursor position when its value comes back through a state flow — Mitigation: update the query synchronously and cover mid-text editing in the on-device test.
2. Risk: hiding the tab bar with the keyboard disturbs the existing Folders and item sheets — Mitigation: only the tab shell reacts; re-run the existing sheet journeys.
3. Risk: body text that the preview mapper does not read (for example a non-version-1 document) is not searchable — Mitigation: this is assumption A5; covered by the rich-content cases of the scenario.
4. Risk: on iOS, 48 pt targets on 37 pt rows overlap the next row's targets — Mitigation: cover taps on adjacent rows in the on-device test.
5. Risk: Home and Folders load separately, so one tab can briefly find an item the other has not loaded — Mitigation: accepted; both reload after a merged change as today.
6. Migration/compatibility: none. A revert restores the static label.

## Explicit Assumptions

1. Home searches the filters the apps deliver today (All Notes and folders). Favorites and Shared filters are not added here.
2. The Folders query is cleared when the tab is left; the Home query is kept with the selected filter.
3. Read-only shared items show disabled actions (as Home does), and every shared folder's add button is disabled.
4. A query has no length limit.
5. iOS searches the title as displayed (it is already limited to 256 characters).
