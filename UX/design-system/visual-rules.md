# Layer 1: Visual Rules

Part of the [Notes App Design System](README.md), which sets precedence and how exceptions are approved.

## Product Visual Modes

- **Light theme is the primary visual identity** and the baseline for all design contracts and mockups.
- Clean light background (`background` `#F4F7FF`) for home, notes list, folders, Settings, and note editor.
- White surfaces (`surface` `#FFFFFF`) for cards, dialogs, floating panels, and bottom sheets.
- One blue (`primary` `#6E7BFF`) is the brand accent for buttons, the selected tab, links, and highlights.
- High-contrast dark text (`textPrimary` `#191627`) with subtle borders (`border` `#E7E3F6`) and fills (`neutralFill` `#E6EAF2`).
- Dark theme (`#121212` background, `#1E1E1E` surface, `#9B8CFF` primary): each app follows the Light, Dark or System
  (default, follows the device) choice in Settings. Every screen supports both; see Dark Theme below.

## Color Tokens

The design file `UX/NotesApp.fig` uses exactly 17 of these colors (`surface` and `onPrimary` share white); `sheetGrabber`
and `sheetButton` were added from the apps (user, 2026-12-24). The apps' color constants carry the same values. Android reads them through `AppColors`, iOS through `AppColors` and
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
| `neutralFill` | `#E6EAF2` | `#2A2A2A` | Search field and neutral card fills, illustration shadows. |
| `sheetGrabber` | `#C7CCD9` | `#55555A` | Grab handle at the top of a bottom sheet. Decorative: 1.50:1 on `background`, so it never carries text or meaning alone. |
| `sheetButton` | `#E6E8F5` | `#2E2E2E` | Fill of a bottom sheet's Cancel button, with a `textPrimary` label (14.5:1). |
| `searchIcon` | `#8E959B` | `#B0B0B0` | Search field icon tint, row separators. Decorative: 2.5:1 on `neutralFill`, so it never carries text. |
| `error` | `#B23A3A` | `#CF6679` | Destructive actions, validation errors, error states. 5.51:1 on `background`. |

### Accents & Icons

| Token | Light Hex | Dark Hex | Intended role |
|-------|-----------|----------|---------------|
| `accentPurple` | `#E7E4FF` | `#2D2946` | Lavender card and folder fill. |
| `accentMint` | `#DDF5EC` | `#1D3A2F` | Mint card and folder fill. |
| `accentYellow` | `#FFF1CC` | `#3D3420` | Yellow card and Favorites fill. |
| `selectedOutline` | `#14906A` | `#4CC79B` | Selected folder outline and green icons (notes, success). |
| `avatar` | `#E8C39D` | `#7A5A3D` | Avatar fill and illustration accents. |
| `iconStar` | `#D99A00` | `#F2C14E` | Star and Favorites icon. |
| `iconPlane` | `#9A3412` | `#F2A97E` | Illustration and Sign out accents; strings in highlighted code. |
| `iconGlobe` | `#2563EB` | `#8AB4F8` | Globe and briefcase icons; keywords in highlighted code. |

Text on `accentPurple`, `accentMint`, and `accentYellow` is `textPrimary` or `textSecondary` (at least 5.08:1).

### Code Highlighting Colors

Code blocks (user, 2026-12-26), on the card's `background`: keywords `iconGlobe`, strings `iconPlane`, comments
`textSecondary`, other code `textPrimary`. Dark roles are at least 5.8:1, also on a `primary` 24% selection. Highlighting
libraries may color differently.

### Dark Theme

Approved by the user, 2026-12-26 (`note-editor-code-blocks`).

- Text on `accentPurple`, `accentMint` and `accentYellow` stays `textPrimary` or `textSecondary` (at least 5.6:1).
  `textPrimary` is 11.0:1 on `neutralFill`, 10.4:1 on `sheetButton`, 4.8:1 on `avatar`; `selectedOutline`,
  `iconStar` and `primary` icons are at least 4.4:1 on every dark fill.
- Content over `primary` or `error` is `onPrimary`.
- Background gradients are flat `background`; shimmer runs `neutralFill` to `border`.
- Scrims are black at the light opacity.
- Illustrations and images keep their artwork.
- Untokened light colors: `#E5E8F5` maps to `sheetButton`, `#EDF0FF` to `neutralFill`, `#6B708A` to `textSecondary`.
- The platform draws the keyboard, menus and alerts in the current theme.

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

## Accessibility And Testability

- Every interactive element has a localized accessibility label and a stable test identifier
  (Android `testTag`; iOS `accessibilityIdentifier`).
- Selected, disabled, loading, error, read-only, and value states are exposed semantically and visually.
- Body text contrast at least 4.5:1; large text and icons at least 3:1.
- Support screen readers (TalkBack / VoiceOver), keyboard focus, RTL, font scaling, narrow phones,
  landscape, and tablets.
- Never rely on gesture-only behavior when an accessible button or action is practical.
- UI tests locate elements by test identifier, never by coordinates or visible text alone.
