# Notes App Design System (Android & iOS)

**Status**: Active project-wide UI contract for both apps
**Derived from**: the NotesTakingApp (Android) and NotesTakingAppiOS design systems, including the accessibility token update approved by hwdavr on 2026-11-15
**Applies to**: Requirements, UX design, mockups, Compose and SwiftUI implementation, UI tests, visual verification, and review

---

## Purpose And Authority

This document is the shared visual source of truth for the Android app (`android/`)
and the iOS app (`ios/`). One product, one visual language: both apps use the same
semantic tokens, typography roles, spacing scale, and component contracts, rendered with each
platform's native mechanisms.

Precedence for UI decisions:

1. Explicit user direction for the active task.
2. User-provided design or screenshot for the active task.
3. This project-wide design system.
4. Feature-local `design.md` decisions that extend, but do not silently contradict, this file.
5. Platform defaults (Material 3 on Android, Human Interface Guidelines on iOS).

If a feature needs a new token or intentionally changes an existing pattern, document the exception in
its `design.md`, obtain user approval, and update this file and each affected app's token source in the
same delivered change. Never silently invent colors, typography, shapes, or component behavior in a
generated mockup.

## Code Sources

| Concern | Android (`android/`) | iOS (`ios/`) |
|---------|----------------------------------------|----------------------------|
| Semantic colors | `app/src/main/java/com/example/notesapp/ui/theme/AppColors.kt` | `NotesTakingAppiOS/DesignSystem/AppColors.swift`, `ThemeColors.swift` |
| Theme wiring | `app/src/main/java/com/example/notesapp/ui/theme/Theme.kt` | SwiftUI environment / theme provider |
| Typography | `app/src/main/java/com/example/notesapp/ui/theme/Type.kt` | `NotesTakingAppiOS/DesignSystem/Typography.swift` |
| Spacing and shapes | Compose modifiers and this document | `NotesTakingAppiOS/DesignSystem/Metrics.swift` |

The apps were reset to minimal entry points on 2026-11-29, so these token sources do not exist yet; the
first UI foundation slice on each platform creates them from the tables below. Once they exist, code is
the runtime source of truth and this document is the design and workflow contract. If they diverge, stop
UI work, reconcile them explicitly, and update both rather than choosing one silently.

## Product Visual Modes

- **Light theme is the primary visual identity** and the baseline for all design contracts and mockups.
- Clean light background (`background` `#F4F7FF`) for home, notes list, folders, Settings, and note editor.
- White surfaces (`surface` `#FFFFFF`) for cards, dialogs, floating panels, and bottom sheets.
- One blue (`primary` `#6E7BFF`) is the brand accent for buttons, the selected tab, links, and highlights.
- High-contrast dark text (`textPrimary` `#191627`) with subtle borders (`border` `#E7E3F6`) and fills (`neutralFill` `#E6EAF2`).
- Dark theme (`#121212` background, `#1E1E1E` surface, `#9B8CFF` primary) follows the system setting on both platforms.
  Only tokens with a Dark value below are designed for it; the others have no dark design yet.

## Color Tokens

The design file `UX/NotesApp.fig` uses exactly these 17 distinct colors (`surface` and `onPrimary` share white), and the
apps' color constants carry the same values. Android reads them through `AppColors`, iOS through `AppColors` and
`ThemeColors`. A color that is not in these tables needs user approval and a row here first.

### Primary & Surface Tokens

| Token | Light Hex | Dark Hex | Intended role |
|-------|-----------|----------|---------------|
| `primary` | `#6E7BFF` | `#9B8CFF` | Buttons, selected tab, floating action button, links, brand accents. White `onPrimary` on it is 3.54:1: use it for bold or large labels and UI components, not body text. |
| `onPrimary` | `#FFFFFF` | `#121212` | Content over `primary`. |
| `background` | `#F4F7FF` | `#121212` | Screen backgrounds and tinted surfaces (tiles, illustration discs, highlighted rows). |
| `surface` | `#FFFFFF` | `#1E1E1E` | Cards, dialogs, bottom sheets, elevated elements. |
| `textPrimary` | `#191627` | `#E1E1E1` | Titles, body text, headline ink. 16.5:1 on `background`. |
| `textSecondary` | `#686380` | `#B0B0B0` | Subtitles, metadata, placeholders, supporting labels and icons. 5.32:1 on `background`, 5.70:1 on `surface`. |
| `border` | `#E7E3F6` | `#333333` | Outlines, card borders, dividers, input strokes. |
| `neutralFill` | `#E6EAF2` | — | Search field and neutral card fills, illustration shadows. |
| `searchIcon` | `#8E959B` | `#B0B0B0` | Search field icon tint, row separators. Decorative: 2.5:1 on `neutralFill`, so it never carries text. |
| `error` | `#B23A3A` | `#CF6679` | Destructive actions, validation errors, error states. 5.51:1 on `background`. |

### Accents & Icons

| Token | Light Hex | Dark Hex | Intended role |
|-------|-----------|----------|---------------|
| `accentPurple` | `#E7E4FF` | — | Lavender card and folder fill. |
| `accentMint` | `#DDF5EC` | — | Mint card and folder fill. |
| `accentYellow` | `#FFF1CC` | — | Yellow card and Favorites fill. |
| `selectedOutline` | `#14906A` | — | Selected folder outline and green icons (notes, success). |
| `avatar` | `#E8C39D` | — | Avatar fill and illustration accents. |
| `iconStar` | `#D99A00` | — | Star and Favorites icon. |
| `iconPlane` | `#9A3412` | — | Illustration and Sign out accents. |
| `iconGlobe` | `#2563EB` | — | Globe and briefcase icons. |

Text on `accentPurple`, `accentMint`, and `accentYellow` is `textPrimary` or `textSecondary` (at least 5.08:1).

### Color Rules

- Read colors only through the semantic tokens; never hardcode raw hex values in UI views (Android
  `Color(0x…)` in `@Composable` functions; iOS `Color(red:…)` / hex literals in SwiftUI views).
- Use `background` for screen backgrounds and `surface` for cards, sheets, and dialogs.
- Text contrast meets WCAG 2.1 AA: at least 4.5:1 for normal text and 3:1 for large text. Use
  `textPrimary` for high emphasis, `textSecondary` for medium emphasis, placeholders, and hints. `primary` text and white-on-`primary`
  labels must be bold or large (3:1). A new token or gradient that carries text must meet the same ratios on every surface it appears on.
- Disabled content uses 38% opacity on text and icons.
- A disabled primary button keeps its fill: `primary` at 50% opacity with an `onPrimary` label, never the
  platform default gray. This replaces the 38% rule for that button.
- Communicate state (selection, errors, roles) with color plus iconography, typography, or shape.

## Typography

Android uses the platform sans-serif through the Compose theme (sizes in `sp`); iOS uses San Francisco
with Dynamic Type (sizes in `pt`). The baseline numbers are shared for visual parity.

| Role | Baseline | Weight | Usage |
|---|---:|---|---|
| `screenTitle` | 24 | Bold | Editor top title and screen header title |
| `controlLabel` | 14 | Semibold | Editor controls and prominent labels |
| `supportingText` | 12–13 | Regular/Medium | Metadata, status, supporting text |
| `toolLabel` | 10 (11 line height) | Semibold; bold when selected | Compact editor tool labels |
| `body` / `headline` / `caption` | Platform roles | Regular / Semibold / Regular | Note content, section headings, compact metadata |

- Prefer platform text roles for new screens (Material typography roles; Dynamic Type `.body`, `.headline`, `.caption`).
- Support system font scaling without clipping: allow wrapping, scrolling, or component growth.
- Use a monospaced face only inside code blocks.

## Spacing, Shape, And Touch

Values are `dp` on Android and `pt` on iOS; the numbers are shared but the physical sizes differ, so
validate final geometry on the target emulator or simulator.

- Spacing scale: 4, 8, 12, 16, 24, 32.
- Screen horizontal inset: 16 on phones, 24 on tablets unless a surface defines otherwise.
- Minimum interactive target: 48 × 48, including icon-only actions.
  - Approved exception (user, 2026-12-19, `note-editor-formatting`): the nine editor toolbar tools and the nine format-row controls use about 40 × 48 touch targets (full row height, half the gap each side). Back, More and every other control keep 48 × 48.
- Reduced motion: a shimmer placeholder shows its plain base fill with no highlight on both platforms. Approved exception (user, 2026-12-19): Home's Android static look changes from a fixed highlight to the plain fill; its animated look is unchanged.
- Editor tool tile: 78 × 60, 8 corner radius, 6 internal padding, 4 icon/label gap, 22 icon.
- Corner radii: cards and tiles 18; dialogs 12; bottom-sheet top corners 16 (28 for item option sheets); search fields 12 (the shared home/folders search header 8); editor tiles 8.
- Sheet rows: 56 minimum height, except item option sheets (see Item Option Sheets).
- Keep flat tool rails and overlays flat; do not turn them into cards or sheets without approval.
- Respect safe areas, status bars, navigation/home indicators, cutouts, keyboards, and gesture insets.

### Bottom Buttons

Applies to every button or button row anchored at the bottom of a bottom sheet or of a screen (user,
2026-12-23). The gap is measured from the buttons' bottom edge to what is directly below them.

| Below the buttons | iOS (pt) | Android (dp) |
|-------------------|----------|--------------|
| Open keyboard | 12 above the keyboard | 12 above the keyboard |
| Home indicator or navigation bar | End at the bottom safe area (34 on home-indicator iPhones); add nothing above it | Navigation bar height + 12 (36 with gesture navigation, 60 with three buttons) |
| No system bar | 12 above the screen edge | 12 above the screen edge |

- A button is never drawn under the home indicator or navigation bar.
- Use the real system inset, not a fixed height. An Android bottom sheet reads the navigation bar height from the
  screen behind it, because the sheet's own window may report none.
- Check the gap on a real device or emulator, with the keyboard both open and closed.
- Existing screens drawn to other spacing keep it until they are next changed.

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
- Rows are 52 minimum height with a leading icon and a `textPrimary` label, in this order: Add to favorites (or
  Remove from favorites), Move to, Description (folders only), Rename, Archive. Archive uses the `error` tint.
- While a request is in flight, its row shows a progress arc in place of the icon, the other rows are dimmed and
  inactive, and the sheet cannot be dismissed.
- Rename and Description edit in the same sheet: a field filled with the current value (multi-line for Description)
  above Cancel and Save of equal weight with centered labels. Save is disabled until the value changes. A failure
  shows an `error` message under the field and changes Save to Retry.

### Action Failure Dialog

- A failed favorite or archive request shows a centered dialog over a scrim: title, message, and one OK button.

### State Messages

- A loading, empty, no-results or error message that stands in for a screen's content is centered both ways in the
  free space below the fixed header and search field, and above any bottom action or the open keyboard. A progress
  indicator and its message are centered as one group. Bottom actions such as Retry stay at the bottom.
- Applies to new and changed screens (approved by user, 2026-12-24); other existing screens keep their approved
  layout until they are next redesigned.

### Search & Filter Controls

- Search container uses `searchBackground`; icon uses `searchIcon`; placeholder uses `textSecondary`.
- Corner radius 12 (the shared home/folders search header uses 8).

### Overlays And Sheets

- Platform bottom sheets for action pickers and folder selectors, on `surface`.
- 16 top radius for bottom sheets (28 for item option sheets); 18 for cards and tiles; 12 for dialogs.
- Confirm dialogs: two actions; the confirm action uses `error` when destructive.

## Reference Components

Standard system UI is captured from real emulators and simulators so mockups never invent it. Assets
live under `docs/product/reference_components/<device name>/`, and each feature's
`visual_evidence/visual-target.json` declares the `device`, `appearance`, and logical size that select
them. The device `manifest.json` is the source of truth for bounds, density, and variants.

### Software Keyboard Reference Components

| Platform | Device | Appearance | Logical bounds | Asset |
|---|---|---|---|---|
| Android | `Medium_Phone(AVD) - 13` | Light | `x: 0, y: 580.95, w: 411.43, h: 333.33` dp | [`keyboard_light.png`](reference_components/Medium_Phone%28AVD%29%20-%2013/keyboard_light.png) |
| Android | `Medium_Phone(AVD) - 13` | Dark | `x: 0, y: 580.95, w: 411.43, h: 333.33` dp | [`keyboard_dark.png`](reference_components/Medium_Phone%28AVD%29%20-%2013/keyboard_dark.png) |
| iOS | `iPhone 16` | Light | `x: 0, y: 544, w: 393, h: 308` pt | [`keyboard_light.png`](reference_components/iPhone%2016/keyboard_light.png) |
| iOS | `iPhone 16` | Dark | `x: 0, y: 544, w: 393, h: 308` pt | [`keyboard_dark.png`](reference_components/iPhone%2016/keyboard_dark.png) |

Keyboard invariants:

1. **Real capture**: assets are authentic crops from the booted target device with the real keyboard
   visible (Android `UiAutomation.takeScreenshot()`; iOS XCUITest / `simctl` capture).
2. **Device-aligned docking**: keyboard-visible mockups dock the matching asset at the manifest bounds;
   app content above it must not overlap the keyboard.
3. **No hallucinated keyboards**: mockups composite or reference the real asset, never synthetic keys.
4. **Dynamic-region handling**: keyboard-visible states in `visual-target.json` declare
   `{ "kind": "keyboard", "handling": "fixture" }` with a rationale naming the fixed locale and focused field.

Regenerate the Android assets with the Android app's `harness/scripts/generate-keyboard-reference-components.sh`.

## Accessibility And Testability

- Every interactive element has a localized accessibility label and a stable test identifier
  (Android `testTag`; iOS `accessibilityIdentifier`).
- Selected, disabled, loading, error, read-only, and value states are exposed semantically and visually.
- Body text contrast at least 4.5:1; large text and icons at least 3:1.
- Support screen readers (TalkBack / VoiceOver), keyboard focus, RTL, font scaling, narrow phones,
  landscape, and tablets.
- Never rely on gesture-only behavior when an accessible button or action is practical.
- UI tests locate elements by test identifier, never by coordinates or visible text alone.

## Workflow Requirements

For every UI-affecting task:

1. Read this file before requirements/design work.
2. Inspect the relevant existing screens, components, and tokens on each affected platform.
3. Cite this file in the feature `design.md` and identify any approved exception.
4. Include the exact applicable tokens and component rules in every generated mockup prompt.
5. Before implementation, map the approved mockups back to semantic tokens and registered components.
6. During verification, run the `ui-verification` conformance review on each affected platform.
7. If code changes a reusable token or component contract, update this file in the same change.

## Mockup Prompt Baseline

Every AI-generated UI mockup prompt must include:

> Follow `docs/product/design_system.md` as the visual source of truth. Reuse its exact semantic colors, typography, spacing, shapes, opacity, and component patterns. Do not invent a new accent palette, glassmorphism, gradients, or component family. Any feature-specific exception must be stated explicitly in the approved `design.md`.

## Design-System Verification Checklist

- [ ] Feature `design.md` links to `docs/product/design_system.md`.
- [ ] Mockups use exact design-system tokens with no unexplained colors.
- [ ] Each app uses the semantic tokens and its registered components instead of raw values or rebuilt equivalents.
- [ ] Light and Dark values exist for every reusable color token.
- [ ] Toolbars, overlays, sheets, typography, and spacing match the component contracts.
- [ ] Accessibility labels and test identifiers are specified and implemented on every affected platform.
- [ ] Keyboard-visible mockups use the real reference keyboard for the visual target device.
- [ ] Visual verification reports any approved exceptions and any unintended deviations.
