# align-app-colors — Make both apps' color constants match the design tokens

**Mode**: fast
**Kind**: appearance
**Platforms**: android, ios
**Status**: Requested by user — 2026-12-06
**Input**: "Align apps"
**Design source**: `docs/product/design_tokens.json` (18 tokens, committed in `9953efe`) and the recolored `UX/NotesApp.fig`
**Shared change**: Approved — user, 2026-12-06 (every consumer of the theme color files changes; the user asked to align the apps)

## Intent

The apps' color constants drifted from the approved design (28 mismatches found by `check-design-tokens.py`). Change
the constant values to the token values so the app matches the design file. Constant names stay; only values
change, plus a `surface` constant in iOS `ThemeColors`. Merging iOS `ThemeColors` into `AppColors` stays a later change.

## Entry Check

- [x] Layers: appearance edits only existing theme color files; no state, interaction, callback, or navigation change
- [x] No new screen or route, deep link, migration, DTO/API, permission, dependency, or analytics event
- [x] UI: values come from the registered tokens; design file is the source
- [x] The kind's scenario rule holds (`None — appearance`)
- [x] Bug fixes: not applicable — tick
- [x] Production source files: Android 1 (`AppColors.kt`); iOS 2 (`AppColors.swift`, `ThemeColors.swift`)

## Acceptance Criteria

None — appearance

## Differences

Source of every row: `docs/product/design_tokens.json`. Full list: `python3 harness/scripts/check-design-tokens.py`.

| State | Element | Reference value | Current code value | File |
|---|---|---|---|---|
| All | primary / brand blue (buttons, tabs, links) | `#6E7BFF` | Android `Primary` `#6A5AE0`; iOS `primary` `#6C79FF`, `ThemeColors.primary` `#6A5AE0` | `AppColors.kt`, `AppColors.swift`, `ThemeColors.swift` |
| All | background and tinted surfaces | `#F4F7FF` | `#F0F5FF`, `#F0F4FF`, `#F8F7FF`, Tile `#F3F4F6`, SignOutTile `#F0ECFF`, IllustrationDisc `#EAF1FF` | same |
| All | text, secondary text | `#191627`, `#686380` | iOS `#1C2545`, `#68799F`; Android OnboardingText `#1F2A44`, IconNotebook `#4F5B76` | same |
| All | accent cards | `#E7E4FF`, `#DDF5EC`, `#FFF1CC` | iOS `#E6E3FF`, `#DDF5EB`, `#FFF0C9` | `AppColors.swift` |
| All | neutral fills, icons | `#E6EAF2`, `#14906A`, `#8E959B`, `#E8C39D`, `#2563EB` | Search `#EEEFF1`, IllustrationShadow `#DCE6FF`, IconCart `#16A34A`, Separator `#C6C6C8`, IllustrationTip `#F2D3A6`, IconBriefcase `#1E40AF` | `AppColors.kt`, `AppColors.swift` |
| All | white surface | `#FFFFFF` | iOS `ThemeColors` has no `surface` | `ThemeColors.swift` |

## Verification

| AC / Rule | Android | iOS | Level |
|---|---|---|---|
| Existing structure | `AppTabsStructureTest`, `OnboardingStructureTest` | `AppTabsStructureTests`, `OnboardingStructureTests` | UI |
| Token match | `python3 harness/scripts/check-design-tokens.py` exits 0 | same | gate |

## Result

2026-12-06, no source changed after these runs:

- `python3 harness/scripts/check-design-tokens.py` exit 0 (18 tokens match both apps and the design file).
- Android: `check-full-source-rules.sh` exit 0; `./gradlew testDebugUnitTest ktlintCheck detekt assembleDebug` exit 0.
- iOS: `swiftlint` 0 violations; `check-full-source-rules.sh` exit 0; `check-test-simulator.py` PASS (iPhone 16e, 390 x 844);
  `xcodebuild ... test` exit 0, 86 tests, 0 failures.

Open, not done: `ui-verification` per-state review captures and the user's approval per state, and install on
devices. This record is not complete until they are done.
