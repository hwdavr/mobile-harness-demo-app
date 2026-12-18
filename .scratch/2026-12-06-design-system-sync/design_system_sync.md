# Design system sync — draft for decision (2026-12-06)

Sources compared: `docs/product/design_system.md` (last edited 2026-11-29), `UX/NotesApp.fig` (OpenPencil,
`openpencil analyze colors` / `variables`), Android `ui/theme/AppColors.kt`, iOS `DesignSystem/AppColors.swift` and
`ThemeColors.swift`. Nothing in the live document is changed yet.

## Finding 1 — the apps disagree with each other

iOS has two token sets: `ThemeColors` (matches the document) and `AppColors` (matches the approved frames). Android has
one (`AppColors`, mostly the frames). Same role, different values:

| Role | Document | Android `AppColors` | iOS `AppColors` | iOS `ThemeColors` | `.fig` (uses) |
|---|---|---|---|---|---|
| background | `#F8F7FF` | `#F0F5FF` | `#F0F4FF` | `#F8F7FF` | `--background` `#F4F7FF` (21); `#F8F7FF` (7) |
| primary | `#6A5AE0` | `#6A5AE0` | `#6C79FF` | `#6A5AE0` | `#6A5AE0` (57); `--primary` `#6E7BFF` (224) |
| text | `#191627` | `#191627` | `#1C2545` | `#191627` | `#191627` (408); `#1F2A44` (668) |
| secondary text | `#686380` | `#686380` | `#68799F` | `#686380` | `#686380` (755); `#7281A7` (483) |
| mint fill | `#C6F1E7` | `#DDF5EC` | `#DDF5EC` | — | `#DDF5EC` (19) |
| yellow fill | `#FFD66B` | `#FFF1CC` | `#FFF0C9` | — | `#FFF1CC` (31) |
| purple fill | — | `#E7E4FF` | `#E6E3FF` | — | `#E7E4FF` (25) |
| gray fill | — | `#E6EAF2` | `#E6EAF2` | — | `#E6EAF2` (34) |
| selected outline | — | `#14906A` | `#14906A` | — | `#14906A` (44) |
| error | `#B23A3A` | `#B23A3A` | — | `#B23A3A` | `#B23A3A` (24); `#D32F2F` (27) |

## Finding 2 — contrast problems in the frame-derived values

| Pair | Ratio | AA (4.5:1 text) |
|---|---:|---|
| white on `#6E7BFF` (frame `primary`; Connect button, Pro pill) | 3.54 | fails; large text/icons only |
| `#6E7BFF` text on `#F4F7FF` | 3.30 | fails |
| iOS `secondary` `#68799F` on `#F0F4FF` | 3.96 | fails |
| `#14906A` on mint `#DDF5EC` | 3.51 | passes only as a 3:1 border/icon, not as text |
| white on `#6A5AE0` (document `primary`) | 5.06 | passes |
| `#686380` on `#F4F7FF` | 5.32 | passes |

## Finding 3 — other stale statements

1. "Token sources do not exist yet" — they do (files above). The `Theme.kt`, `Type.kt` and `Metrics.swift` named in the
   Code Sources table do not exist.
2. Both component registries say none registered; `.fig` has `tileAllNotes`, `tileFavorites`, `tileIdeas`,
   `tilePersonal`, `fab`, `folderGrid`, `Status Bar`, and "Notion candidate / SectionTitle|SearchHeader (registered)".
   Which of these exist in code is not checked here.
3. Keyboard reference table and the Viewport use iPhone 16 (393 x 852 pt); the harness test device is iPhone 16e
   (390 x 844 pt), the frame size.
4. `.fig` variables: 10 (Light/Dark), 151 of 159 colors hardcoded. The document lists ~45 tokens.
5. New tokens missing from the document: selected-card outline (`#14906A`), accent blue, onboarding canvas/text,
   tile, avatar, icon stroke colors, illustration colors, row separator `#C6C6C8`.

## Decisions needed

| # | Question | Recommendation |
|---|---|---|
| D1 | Which source wins for conflicting values: the approved frames (`.fig`/Android) or the document? | Frames win where the user approved the screens (conformance review compares to frames); the document then records them. |
| D2 | `primary`: `#6A5AE0` (accessible, 5.06:1) or `#6E7BFF` (frames, 3.54:1 with white text)? | Keep `#6A5AE0` as `primary` for filled buttons with text; record `#6E7BFF` as `accentBlue`-style decorative token, never behind normal text. |
| D3 | `background`: `#F8F7FF`, `#F4F7FF` or `#F0F5FF`? | `#F4F7FF` (the `.fig` variable, the Onboarding canvas, used 21x); align Android and iOS to it. |
| D4 | iOS: collapse `ThemeColors` and `AppColors` into one set? | Yes, one set named by semantic token, as the document requires; separate code change. |
| D5 | iOS `secondary` `#68799F` fails contrast | Use `#686380` (Android and document). |
| D6 | Register existing components in the registries? | Only those that exist in code; needs a code check first. |
| D7 | Change keyboard reference device to iPhone 16e / regenerate assets? | Update the Viewport statement now; regenerate assets later. |

Applying D1–D7 edits `docs/product/design_system.md` (product document) and, for D3–D5, app token files (separate
approved change). The document edit alone does not change app behavior.
