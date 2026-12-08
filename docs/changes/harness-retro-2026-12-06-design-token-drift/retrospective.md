# Harness retrospective — design colors drift from the design system

Status: **findings and proposal only**. No harness file has been changed; instruction-file edits wait for approval.

## Incident

- Trigger: the user's review on 2026-12-06 asked whether `docs/product/design_system.md` was updated from the
  OpenPencil design; it was not, and the design file and both apps use colors the document does not define.
- Affected stages: `ux-design` / `ui-design-tool` (design frames), `design-to-ui` and `*-ui-layer` (implementation),
  `ui-verification` and Code Quality Fix (gates).

## Evidence

| Where | Finding |
|---|---|
| `docs/product/design_system.md` | Last edited 2026-11-29. Still says token sources "do not exist yet" and both component registries are empty. |
| `UX/NotesApp.fig` | 159 distinct colors, 151 hardcoded; only 10 variables (`--background`, `--primary` `#6E7BFF`, …) and none are the document's tokens. `--primary` is used 224 times, the document's `primary` `#6A5AE0` 57 times. |
| Android `ui/theme/AppColors.kt` | 30 tokens; only 4 share a name with the document (`Background`, `Primary`, `Secondary`, `Error`). Comments say "sampled from the approved frames". No `LocalAppColors` (0 uses), though `compose-rules.md` requires `LocalAppColors.current.<token>`; no dark values. |
| iOS `DesignSystem/` | Two token sets: `ThemeColors` (document values, 27 uses) and `AppColors` (frame values, 35 uses). Same role, different value (primary `#6A5AE0` vs `#6C79FF`; secondary text `#686380` vs `#68799F`). |
| Contrast | White on `#6E7BFF` is 3.54:1 and iOS `#68799F` on its background 3.96:1; both below the document's 4.5:1 rule. |
| Gates | `kotlin_ast_checker.py` "Hardcoded colors" and `SwiftUIRuleChecker` "Hardcoded Color literal" only reject a literal outside `AppColors.kt` / the token file. Any value placed in the token file passes. Nothing compares token values or names to the document or to the design file. `check-ui-contract.py` reads the design system only for the component registry. |
| Skills | `ui-design-tool` and its adapters, and `ux-design`, never require frame colors to come from design-system tokens or variables. `design-to-ui` maps sizes to tokens and sends misses to an approved exception, but has no such rule for colors. The document's precedence puts "user-provided design" above the design system, so frame values become code tokens. |

## Classification and root cause

Primary: `WORKFLOW_GAP`. Secondary: `TEST_EVIDENCE_GAP`, `SPEC_GAP`.

1. No stage makes the design-system tokens the input to frames, so the design file grew its own palette.
2. Implementation samples colors from approved frames and stores them in the token file; the gate checks where a hex
   lives, not whether it is a design-system value.
3. The document's own rule ("update this file in the same delivered change") has no check, so it went stale and each
   source drifted alone.

## Invariant to add

Every color in the design file and in the app token files is a design-system token with the same name and value, or an
approved exception recorded in the change; a mismatch fails a gate before review.

## Proposed fix, in order

1. **One source of truth** (user decisions D1–D7 in `.scratch/2026-12-06-design-system-sync/design_system_sync.md`):
   a machine-readable `docs/product/design_tokens.json` (name, light, dark, role, contrast pairs). The markdown table
   becomes generated or checked against it.
2. **Gate** (new `harness/scripts/check-design-tokens.py` plus contract test, not an instruction file): fails when
   Android `AppColors.kt` or iOS token files differ from the JSON in name or value; when the `.fig` has fills that are
   neither a bound variable nor a token value (allow-list for illustrations and photos); when a declared text/background
   pair is under 4.5:1. Wire into Code Quality Fix and `ui-verification`.
3. **Design file**: load the tokens into the `.fig` as variables (`openpencil` `import_design_tokens`), bind existing
   fills (`lint --fix` binds matching colors), remove the unused default variables.
4. **Instruction files** (need your approval, not edited yet):
   `.agents/skills/ui-design-tool/SKILL.md` and `references/openpencil.md` (frames bind to token variables; new color =
   approved exception), `.agents/skills/ux-design/SKILL.md` (contract states name tokens), `.agents/skills/design-to-ui/SKILL.md`
   (colors follow the same "token or approved exception" rule as sizes; never add a token by sampling a frame),
   `.agents/skills/ui-verification/SKILL.md` and the Android and iOS copies (run the token gate), and
   `android/.agents/rules/compose-rules.md` / `ios/.agents/rules/swiftui-rules.md` (one token set; Android
   `LocalAppColors` or the actual mechanism used).
5. **App code** (separate approved changes, one per app): one token set per app matching the JSON, dark values, migrate
   usages. iOS first merges `ThemeColors` and `AppColors`.

## Not decided here

Which value wins for the 10 conflicting tokens (D1–D7). The gate cannot be written until those are decided.

## Verification

Read-only: `openpencil info|variables|analyze colors UX/NotesApp.fig`, greps of both token files and checker sources,
contrast computed from the hex values. No gate or contract test was run because none changed.

## Remaining risk

Until steps 1–3 land, new UI work will keep sampling frame colors, and the existing mismatches stay green in every gate.

## Addendum — the other tokens (typography, spacing, shape)

Measured read-only with `openpencil analyze typography|spacing` and `eval` over `UX/NotesApp.fig`, and greps of both apps.

| Token family | Document | `.fig` | Android | iOS |
|---|---|---|---|---|
| Font family | platform sans (Roboto / San Francisco) | Inter (Roboto for 10 nodes) | platform default | platform default |
| Type scale | roles `screenTitle` 24, `controlLabel` 14, `supportingText` 12–13, `toolLabel` 10; prefer platform roles | 53 distinct styles; 14 (384), 16 (332), 12, 15, 13, 18; fractional sizes (13.85, 11.08) | 0 uses of `MaterialTheme.typography`; fixed `sp`: 14, 16, 28, 15, 32, 18, 13, 12 | 36 fixed `.system(size:)` vs 13 Dynamic Type styles |
| Spacing scale 4/8/12/16/24/32 | scale | gaps 8 (322), 12, 16 fit; 3 (139), 2 (74), 10 (60), 6, 14, 18 and fractions do not; padding 5 (180), 14 (167), 10 off-scale | 16, 12, 8 dominate; 5, 10, 6, 28, 20, 17, 36 also used | same pattern (5, 10, 6, 36, 37, 22) |
| Corner radius | cards/dialogs 12, sheets 16, search 12 (8 on the shared header), tiles 8 | 18 (151), 28 (138), 8, 10, 12, 16, 20, 34, 14, 999 | 18, 20, 9, 30, 14, 10 | 18 (cards), 10, 9, 8, 14, 12 |
| Min target 48, row 56, tile 78×60 | stated | not measured | 56, 96, 36 present | 48 and 56 present |
| Token source files | `Type.kt`, `Theme.kt`, `Typography.swift`, `Metrics.swift` | — | none exist | none exist (`DesignChrome.swift` only) |

Conclusion: only color has a token file at all. Type, spacing and shape are written as raw numbers in views, and the
document's card radius (12) and scale are not what the approved frames or the apps use (cards are 18). No gate reads any
of these values, so the same classification applies: `WORKFLOW_GAP` / `TEST_EVIDENCE_GAP`, with the document as `SPEC_GAP`.
The `check-design-tokens.py` gate in the proposal should cover these families once their values are decided: a scale
(spacing, radii, type sizes) and a `Typography`/`Metrics` file per app.

## Addendum — 2026-12-06 (final approach)

The token JSON and `check-design-tokens.py` were removed at the user's direction. `docs/product/design_system.md` is the
single source of colors and tokens (rewritten from the recolored `UX/NotesApp.fig`: 17 colors); the design skills read it.
Instead of a gate, `design_adapters/openpencil_layout.py` now writes each node's `style` (fills, strokes, radius, opacity,
shadows) and text color into the `.layout.json`, so implementations take colors from the extracted layout and map them to
the design system. Approved skill edits: `ui-design-tool` (SKILL.md, `references/openpencil.md`) and `design-to-ui`.
The app color constants were aligned separately (`.scratch/2026-12-06-align-app-colors/`, not yet committed).
