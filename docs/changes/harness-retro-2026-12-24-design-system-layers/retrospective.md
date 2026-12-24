# Harness Retrospective: Four-Layer Design System

**Date**: 2026-12-24
**Approval**: user, 2026-12-24 ("Approve the 22 files and start the move"), for the 22 instruction files listed below
**Branch**: `feature/design-system-layers` (this repo, `android/`, `ios/`)

## Incident

The user asked for design knowledge in four layers (visual rules; components and page templates; static assets;
business knowledge) under `UX/`. It was one 294-line file, `docs/product/design_system.md`, that mixed all four, with
its keyboard captures in `docs/product/reference_components/`.

Moving it exposed a false pass: `kotlin_ast_checker.py` returned an empty Component Registry when the file was missing,
and its default path went one folder too high (`parents[4]`). Run from the real app, it always read an empty registry,
so its "Registered design-system components" rule never ran.

## Classification

`HARNESS_ENVIRONMENT`: a checker hid a missing input. The restructure itself is a user-requested documentation move.

## Invariant

A check that reads the design system fails when the Component Registry is missing; it never continues with an empty one.

## Change

| Old | New |
|---|---|
| `docs/product/design_system.md` | `UX/design-system/README.md` (precedence, workflow, checklist), `visual-rules.md`, `components.md`, `business-knowledge.md` |
| `docs/product/reference_components/` | `UX/design-system/assets/reference_components/`, described in `assets/README.md` |

- Rules keep their wording. Sentences that mixed appearance and behavior were split between layers 2 and 4. No rule was
  added; `components.md` gained a Page Templates section holding the existing State Messages layout.
- `docs/product/requirements/` stays where it is and remains the source of truth for behavior; layer 4 links to it.
- **Instruction files (path updates only)**: common skills `android-to-ios-ui-migration`, `design-to-ui`,
  `feature-orient`, `impact-analysis`, `ui-design-tool`, `ui-verification`, `ux-design` and its `quick-reference.md`;
  workflows `harness-evaluation`, `harness-planning`, `quick-change`, `sliced-lane-generator`; prompts
  `evaluator-negotiate`, `planner-negotiate`; Android `compose-rules.md`, `android-implementation`,
  `android-ui-layer`, `ui-verification`; iOS `swiftui-rules.md`, `ios-implementation`, `ios-ui-layer`,
  `ui-verification`.
- **Follow-up wording (approved by the user, 2026-12-24)**: `ux-design`, `harness-planning`, `quick-change` and the
  three `ui-verification` skills name the layer files directly. A path to the README alone placed the Component Registry
  in the wrong file and left business knowledge to an indirect pointer.
- **Checks**: `check-stage-artifacts.sh` requires `README.md` and `components.md`, and accepts a `UI_contract.md` that
  cites either `UX/design-system/` or the former path, so approved `.scratch/` records stay unchanged.
  `check-visual-evidence-contract.sh` and `kotlin_ast_checker.py` now fail when the registry is missing. The Kotlin
  checker's path to the common harness is corrected (`parents[3]`).
- **Regression tests**: `ux-design-stage-contract-test.py` (both platforms) covers the former path, a missing citation
  and a missing registry; `ast-checkers-contract-test.sh` covers a missing registry and the real app's lookup.

## Verification

- All 122 harness contract tests and source checks were run on the branch. Failures were rerun outside the sandbox, or
  with a Python that has Pillow, and compared with `main`; what remains is listed under Routed Items.
- `check-ui-contract.py` passes on both platforms for the approved `note-editor-links` contract (9 states), which cites
  the former path, against the new registry.
- Android: `NoteLinkReviewCaptureTest`, `NoteEditorReviewCaptureTest` and `NoteEditorStructureTest` pass (89 tests).
  A recorded capture of `link-picker-search-keyboard` shows the keyboard image loading from its new path.
- iOS: no build was run; the only app source change is a comment in `ThemeColors.swift`.
- A word-level comparison with the old document found only reworded path references missing.

## Routed Items (not changed)

- `UX/NotesApp.pen:27527` links to the old keyboard path. `.pen` files are edited only through pen.dev, which was not
  running. `UX/NotesApp.fig` is the current design source.
- Instruction budgets were already over their limits on `main`: iOS L1 25,221 bytes of 25,000 (now 25,218) and Android
  UI review 131,076 of 130,000 (now 131,546; the layer headers and file names add 470).
- Failing on `main` for unrelated reasons: `journey-registry-contract-test.sh` (Android),
  `visual-comparison-contract-test.sh` (both apps), `localization-rules-contract-test.sh` (iOS). The iOS
  `ui-comparison-contract-test.py` calls a script the iOS app does not have.
- Content gaps carried over unchanged: Code Sources says no token source exists yet, but the color sources do;
  `searchBackground` has no color row.

## Remaining Risk

A branch cut before this change that edits `docs/product/design_system.md` will conflict on merge; apply its edit to the
layer file that owns the rule.
