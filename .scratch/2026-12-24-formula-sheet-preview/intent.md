# formula-sheet-preview — Formula sheet with live preview

**Mode**: standard
**Status**: Archived — 2026-12-24
**Platforms**: android, ios
**Input**: "Use /harness-router to improve the formulas bottom sheet UI, to follow this one" (with a screenshot of an "Insert formula" sheet)
**Design source**: `UI_contract.md` states (frames in `UX/NotesApp.fig`)

## Intent

The formula sheet shows only source and errors, so people cannot see what they are writing until they insert it.
The sheet follows the user's screenshot: a clear title, an outlined labelled field, its error, and a live preview, on Android and iOS.

## Mode Reason

New visible states (live preview) that no approved frame covers, on both apps. Not Rigorous: no auth, storage, network, IPC, SDK, migration or contract change, and the preview uses the existing formula validator and renderer unchanged.

## Scope

- In: sheet title (Insert formula / Edit formula), outlined "LaTeX formula" field, error message, Preview section, Cancel and Insert / Update; verification that `pmatrix` and `bmatrix` formulas work.
- Non-goals: the screenshot's purple color and pill buttons (app style is kept); new formula commands or validation rules; block formulas; note format or API changes.

## Impact

- **Anchors**: formula sheet (insert and edit), formula rendering, formula strings.
- **Code**: android: the editor's formula sheet; the unused formula strings already present / ios: the formula sheet overlay and its height and keyboard spacing. Both sheets are used only by the editor.
- **Reuse**: each app's existing formula service (validate and render), inline formula drawing, sheet container, Sheet cancel button and primary button. Android has unused strings for most of the new copy. No registered component covers an outlined field or preview.
- **Related requirements (must not regress)**: note-editor.md#AC-005, AC-114, AC-115, AC-116, AC-117, AC-118, AC-119, AC-113, AC-030
- **Contracts**: strings and design frames only; openapi, journey registry and analytics: none — no route, call or event changes.
- **Existing tests**: validation, insert, edit, cancel and history are covered on both apps; the sheet has layout checks and review captures for the old design. Gaps: preview, matrix environments.
- **Platform differences**: Android renders formula images, iOS a math view; Android edit confirms with "Save".
- **Knowledge**: none found. Android's parser accepts the screenshot's exact `pmatrix` source (JVM probe, 2026-12-24); rendering on both apps and iOS parsing are not yet verified.

## Acceptance Criteria

- `specs/note-editor.md` — MODIFIED FR-005 (AC-005, AC-114, AC-115, AC-116, AC-117, AC-118, AC-119, AC-120, AC-121, AC-122, AC-123)

## Rule Applicability

| Rule ID | Decision | Trigger / reason and planned evidence |
|---|---|---|
| ARCH | Required | Editor UI and presentation state for the preview |
| IMPL | Required | Real preview branches: empty, checking, valid, invalid, unavailable |
| TEST | Required | Unit, UI and device tests on both apps |
| SUI | Required | Redesigned sheet; design approval and ui-verification per state |
| L10N | Required | New titles, label, preview and error copy |
| NAV | Not applicable — same overlay, no route | |
| API | Not applicable — no contract change | |
| OBS | Not applicable — no logging added; source is never logged | |
| ANL | Not applicable — no event requested | |
| SEC | Not applicable — same on-device input, validator, renderer and limits as today; no boundary changes | |

## Decisions

- Platforms: both (user, 2026-12-24).
- Style: screenshot layout with the app's colors and sheet buttons (user, 2026-12-24).
- Preview: as in the screenshot (user, 2026-12-24).
- Matrices: must work (user, 2026-12-24).
- Assumptions to correct at approval: the label reads "LaTeX formula" (the screenshot says "LaTex"); Insert stays faded and disabled while invalid, as today; editing uses "Update"; while a check is running the previous preview stays; the buttons stay fixed below the scrolling content.

## Verification

| AC / Rule | What is checked | Level |
|---|---|---|
| AC-120 | Preview renders and follows the source; wide and tall formulas stay reachable with buttons visible | UI and device |
| AC-121 | Empty, invalid and unrenderable source each show their preview text | unit and UI |
| AC-122 | Matrix sources are accepted and drawn in preview and note | unit and device |
| AC-123 | Titles and action labels for insert and edit | UI |
| AC-005, AC-114, AC-115, AC-116, AC-117, AC-118, AC-119 | Existing insert, edit, validation, cancel, history, wide-formula and excluded-command behavior stays green | regression |
| Related AC-113, AC-030 | Unsupported data preserved; keyboard reachability | regression |

- Runtime evidence: ui-verification for the sheet states; real keyboard on both apps.
- Triggered gates: coverage if a use case is added, L10N checker, build, unit, lint.
- Independent review: no — no trigger.

## Open Questions

None.

## Result

Base commits: common `be71365`, android `3cd47f4`, ios `69f752a`.

| Gate (2026-12-24) | Android | iOS |
|---|---|---|
| Source rules bundle (incl. L10N) | exit 0 | exit 0 |
| Build, unit tests, lint | `assembleDebug testDebugUnitTest ktlintCheck detekt lintDebug` exit 0 | `xcodebuild test` exit 0, 292 unit tests; SwiftLint 0 serious |
| Coverage | 85.88% | 94.88% |
| New clones (jscpd) | none | none |
| Affected journeys | 14/14 pass | 14/14 pass |
| Formula UI / device tests | 31/31 on API 29 emulator | 14/14 formula UI tests on iPhone 16e simulator |

- Red first: 6 of the 7 first Android sheet tests failed against the old sheet. The iOS tests and the tests added at review were not run against the old code.
- Found during implementation: self-review found wide and tall preview scrolling and the matrix in the note untested; tests added. The tall test showed iOS scrolled content drawing above the sheet; fixed by clipping it below the drag handle, then the iOS tests and journeys were rerun.
- Intermittent: earlier Android journey and device runs failed with "Failed to inject touch input"; the undo/redo journey failed 2 of 4 runs on the unchanged base and 1 of 4 with this change.
- UI conformance: approved by user, 2026-12-24 (`ui_verification.json`).
- Review: self-review — platform code-review and test-review skills over the final diff and tests; no open blocking finding. Non-blocking: SwiftLint `statement_position` warning on a line that predates this change.
- Self-check: pass
- Added after close (2026-12-24, user request): Android device test `aTallMatrixPreviewScrollsInsideTheSheetAboveTheKeyboard` (14-row matrix, AC-120); screenshot `evidence/android/ui/formula-tall-preview.png`.
- Found after close (2026-12-24, user): with a very tall formula the Android sheet reached into the status bar, and the iOS buttons lost their 12 pt space above the keyboard (it was leftover height, not padding). Both fixed; each tall-formula test failed without its fix and passes with it. Reruns: Android gates exit 0, 32/32 device tests, coverage 85.88%; iOS 292 unit and 26 formula UI tests; no new clones; journeys 14/14 on both (Android's undo/redo journey failed once, then passed). Review: self-review of this fix.

Evidence rerun, 2026-12-24: the original raw results were deleted by accident. `evidence/test-results/` now holds a
rerun on Android `f7e8c68` and iOS `e30797b` plus uncommitted harness changes, not the original runs:
Android 652/652 unit tests and 35/35 tagged device tests (API 34);
iOS 318/318 unit tests and 44/44 tagged device tests (newly created iPhone 16e simulators).
