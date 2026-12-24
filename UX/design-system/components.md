# Layer 2: Components And Page Templates

Part of the [Notes App Design System](README.md). Reuse these before building anything new. When to use each
pattern is in [business knowledge](business-knowledge.md).

## Component Contracts

### Component Registry

Shared Android Compose components that UI work must reuse instead of rebuilding.
`kotlin_ast_checker.py compose` and `check-ui-contract.py` read this table (keep the header exactly):
a Material primitive named in **Wraps Material** may only be called inside that row's composable file;
`None` registers the component for reuse without enforcing wrapping yet. A reused component that is not
listed here fails the UI contract.

| Component | Pen component | Composable | Required testTag | Wraps Material |
|-----------|---------------|------------|------------------|----------------|
| Sheet heading | Existing sheet headings | `ui/components/SheetHeading.kt` | Caller supplies existing heading tag | None |
| Sheet cancel button | Existing sheet controls | `ui/components/SheetHeading.kt` | Caller supplies existing button tag | None |
| Shared shimmer | `editor-skeleton-shimmer` frame (0:14200), Home folder-strip placeholder | `ui/components/Shimmer.kt` | Caller supplies it (`editor_loading_skeleton` for the editor) | None |

### iOS Component Registry

Shared SwiftUI components that iOS UI work must reuse instead of rebuilding. The iOS UI-contract checker
reads this table (keep the header exactly).

| Component | Pen component | SwiftUI view | Required accessibilityIdentifier | Wraps SwiftUI |
|-----------|---------------|--------------|----------------------------------|---------------|
| Sheet cancel button | Existing sheet controls | `Views/Tabs/ItemActionSheets.swift` | Caller supplies existing button identifier | None |
| Shared shimmer | `editor-skeleton-shimmer` frame (0:14200), Home folder-strip placeholder | `DesignSystem/Shimmer.swift` | Caller supplies it (`editor_loading_skeleton` for the editor) | None |

### Components To Port

The previous apps shipped these shared components. Each is a candidate for its platform registry when a
feature rebuilds it; register it only once the component exists in the app:
`AddFab` (wraps the floating action button), `EditorTopBar`, `EditorNoteActionsSheet`, `NoteItemActionsSheet`,
`NoteCard`, `AppSearchBar`, `SearchHeader`, `SectionTitle`, `ErrorDialog`, `ConfirmDialog`, `AppModalSheet`,
`SettingsCard`, `SettingsRow`, `CollectionTile`.

### Top Action Bar / Header Bar

- Top header on `background` / `surface` with back action, title, search, and note action menu.
- Action icons and title use `textPrimary`; every action has a 48 × 48 target.

### Item Option Sheets

Used for a note or folder on the Home and Folders tabs; both tabs share one style.

- Bottom sheet on `background` with 28 top corner radius, a drag indicator, a centered item name, and a "Folder options" or "Note options" subtitle.
- Rows are 52 minimum height with a leading icon and a `textPrimary` label. Archive uses the `error` tint.
- Row order and in-flight, edit and failure behavior: [Item Options](business-knowledge.md#item-options).

### Search & Filter Controls

- Search container uses `searchBackground`; icon uses `searchIcon`; placeholder uses `textSecondary`.
- Corner radius 12 (the shared home/folders search header uses 8).

### Overlays And Sheets

- 16 top radius for bottom sheets (28 for item option sheets); 18 for cards and tiles; 12 for dialogs.

## Page Templates

Layouts shared by whole screens. A new template needs user approval and a section here first.

### State Messages

- A loading, empty, no-results or error message that stands in for a screen's content is centered both ways in the
  free space below the fixed header and search field, and above any bottom action or the open keyboard. A progress
  indicator and its message are centered as one group. Bottom actions such as Retry stay at the bottom.
- When this layout applies: [Screen States](business-knowledge.md#screen-states).
