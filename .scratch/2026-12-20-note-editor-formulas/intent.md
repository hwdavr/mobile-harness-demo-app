# note-editor-formulas — Inline formulas

**Mode**: standard
**Mode override**: standard — approved by user, 2026-12-21
**Mode Reason**: User explicitly selected Standard mode on 2026-12-21 after the router identified SEC triggers for untrusted formula rendering and sensitive encrypted draft payloads. The SEC controls and independent review requirement remain part of this Standard change.
**Author**: User
**Status**: Archived — 2026-12-23
**Prior scope approval**: Approved — user, 2026-12-20 (including exclusion of `\ll` and `\gg`); implementation plan approved by user, 2026-12-21.
**Platforms**: android, ios
**Design source**: `UX/NotesApp.fig` — approved states in `UI_contract.md`
**Input**: "Use /harness-router skill to pickup next note editor feature"
**UI scope**: Yes — note editor, formula editor

## Intent

Enable people using Android and iOS to insert, render and revise inline mathematical formulas in notes, while preserving their source through normal editing, save and recovery.

## Mode Reason

The user selected Standard mode on 2026-12-21. The renderer and encrypted draft boundaries keep SEC applicable, so security controls and independent review remain required.

## Scope

- In: Inline formula insertion, editing, rendering, validation, atomic selection and deletion, undo, persistence and cross-platform recovery.
- Non-goals: Internal links; block/display formulas; full document LaTeX; changes to the note API.

## Problem
Users cannot insert and revise inline mathematical expressions in notes.

## Proposed Outcome
Users insert and edit rendered inline formulas using LaTeX-style source, retaining them across platforms and recovery.

**Success criteria**
- **SC-001**: Users can insert, reopen and revise valid formulas including `x^2` and `\frac{a}{b}` on both platforms.
- **SC-002**: Invalid or unsupported input is explained and never changes the note without a valid confirmation.
- **SC-003**: Formula source and rendered meaning survive saving, reopening, drafts and cross-platform sync.

## Affected Users and Systems
- **Users**: People composing and reading notes on Android and iOS.
- **Systems**: Note editor, note content, local drafts and sync.

| Capability | Delta file | Change |
|---|---|---|
| `note-editor` | `specs/note-editor.md` | MODIFIED FR-005, FR-017, FR-019; ADDED FR-028 |

## User Scenarios

### US-1 — Compose inline formulas (Priority: P1)
As a note author I insert and revise a formula inline and recover it reliably so mathematical content remains usable in my notes.

**Why this priority**: The insertion, editing and preservation behaviors together deliver a usable formula.
**Independent Test**: Insert and edit a formula, save and reopen on both platforms, exercise invalid input, history and draft recovery.
**Requirements**: note-editor.md#FR-005, note-editor.md#FR-017, note-editor.md#FR-019, note-editor.md#FR-028

## Key Entities
- **Formula**: An inline note element containing mathematical source and its rendered representation.
- **Draft**: An account-isolated recoverable version of note content including formula source.

## User Flow and Navigation
- **Entry**: Choose formula from the existing Format row; tap a rendered formula to edit its source.
- **Back/cancel**: Cancel leaves the original selection or formula unchanged.
- **Success**: Confirm valid source to insert at the cursor, replace the selection, or update the formula.
- **Error recovery**: Invalid, empty or unsupported source shows an error and stays open until corrected or canceled.

## Constraints
- Android and iOS support the broadest practical common inline LaTeX mathematics consistently. Examples `x^2` and `\frac{a}{b}` are required. The commands `\ll` and `\gg` are excluded on both platforms by user decision.
- Existing unsupported or ambiguous content remains protected against destructive editing.
- An editable note with an unsupported formula remains editable around that formula when its original data can be preserved unchanged. Other content that cannot be safely preserved remains protected.
- Predecessor note-editor-formatting remains To be reviewed; its verified behavior is a dependency, not an approval or completed review.

**Out of scope**
- Internal links and block or display formulas.

**Assumptions**
| # | Assumption | Risk if wrong |
|---|---|---|
| A1 | Existing note access, save, conflict, and draft protections apply to formulas. | Inconsistent recovery or access behavior. |

## Product Decisions
| Decision | Chosen | Alternatives considered | Reason |
|---|---|---|---|
| Input | Inline LaTeX-style input, broadest practical common syntax | Narrow subset or full LaTeX | User requested widest consistent practical support. |
| Entry and edit | Format row; tap rendered formula | Separate screen or plain text markup | User accepted recommendation. |
| Placement | Cursor insertion or replace selected text | Append only | User accepted recommendation. |
| Invalid and cancel | Show error; remain open; cancel leaves content unchanged | Insert invalid content or discard automatically | User accepted recommendation. |
| Selection and history | Formula is one inline unit; each confirmation is one undoable edit | Character-level formula selection or history | User accepted recommendation. |
| Preservation | Save, reopen, drafts, cross-platform sync; read-only display; protect unknown syntax | Drop or flatten source | User accepted recommendation. |

## Open Questions
None. Renderer selection and compatibility verification are implementation tasks within the agreed scope.

## Clarifications
### Session 2026-12-20
- Q: Which feature? → A: Formulas (user selected 2).
- Q: Input, entry, placement, editing and invalid input? → A: User accepted the recommendations: inline LaTeX-style input; Format row; insert at cursor or replace selection; tap to edit; error remains open until valid or canceled.
- Q: Syntax breadth? → A: Broadest practical common inline LaTeX math supported consistently on both platforms; choose renderer and exact syntax during planning, with clear unsupported errors and preserved source.
- Q: Empty input and cancellation? → A: Empty is invalid and Cancel preserves the original selection or formula.
- Q: Selection and history? → A: Each formula is an inline unit for selection and deletion; each confirmed insertion or change is one undoable edit.
- Q: Persistence, recovery and access? → A: Preserve source and rendering across save, reopen, drafts and sync on both platforms; read-only notes show formulas without editing; protect unsupported expressions from destructive changes.
- Q: May a note containing a formula that cannot display be edited? → A: Yes. The user requested editing around it while the unsupported formula is preserved unchanged (2026-12-20).
- Q: How should a formula wider than the note be presented? → A: Scroll it horizontally within the available width, with its full source accessible and editable (user, 2026-12-20).
- Q: How should the reversed `\ll` and `\gg` mappings be handled? → A: Exclude both and start implementation (user, 2026-12-20).
- Interpretation: The accepted atomic selection and deletion behavior applies to an unavailable formula when the user explicitly deletes it. Surrounding edits preserve it and the deletion can be undone.

## Review Checklist
- [x] No open product questions remain in this stage.
- [x] Capability table matches delta files.
- [x] Story lists all requirements.
- [x] UI scope is explicit.
- [x] Success criteria and constraints are explicit.

## Impact

- **Anchors**: Note editor, Format row, formula entry and rendered inline element; note content, draft recovery, sync, undo and accessibility.
- **Code**: Android and iOS each have an editor and format row, presentation state, rich-text domain model, content codec, draft storage and sync. Home and Folders also consume note content for previews.
- **Reuse**: Extend the existing editor, Format row, note saving, draft recovery and history mechanisms. AndroidMath and iosMath are pinned as native renderers; validation runs off the UI thread with shared syntax, resource-limit and semantic parity evidence recorded under Result.
- **Related requirements (must not regress)**: `note-editor.md#AC-001`, `note-export.md#AC-005`, AC-001, AC-002, AC-003, AC-004, AC-009, AC-010, AC-011, AC-012, AC-013, AC-014, AC-018, AC-019, AC-020, AC-021, AC-022, AC-023, AC-024, AC-025, AC-026, AC-027, AC-028, AC-037, AC-038, AC-039, AC-040, AC-041, AC-042, AC-043, AC-044, AC-045, AC-046, AC-047, AC-048, AC-049, AC-050, AC-051, AC-052, AC-053, AC-054, AC-055, AC-056, AC-057, AC-058, AC-059, AC-060, AC-061, AC-062 and AC-080, AC-081, AC-082, AC-083; `note-export.md` AC-005; Home and Folders note-preview behavior.
- **Contracts**: Existing note-content transport in `sharedContracts/openapi.yaml`; no API change identified. Existing editor draft, save, formatting and history journeys in `docs/product/journey-registry.yaml`; `docs/product/design_system.md` and localized strings apply. No new analytics event identified.
- **Existing tests**: Shared content classification currently marks formula children unsupported; editor formatting, save, drafts, history and runtime journeys have coverage. Formula rendering, interaction and round trips need coverage.
- **Platform differences**: Android and iOS each own their own native editing bridge and rich-text model; both currently support text and marks rather than editable formula children.
- **Knowledge**: `docs/changes/harness-retro-2026-12-02-home-font-export/retrospective.md` distinguishes target-scoped strict export from unrelated document-wide font substitutions.

## Acceptance Criteria

- `specs/note-editor.md` — ADDED FR-028 (AC-110, AC-111, AC-112, AC-113); MODIFIED FR-005 (AC-005, AC-114, AC-115, AC-116, AC-117, AC-118, AC-119), FR-017 (AC-028, AC-029, AC-030, AC-040, AC-041), FR-019 (AC-058, AC-059, AC-060, AC-061, AC-062).

## Rule Applicability

This Standard intent is canonical for the approved change and records all ten rule decisions.

| Rule ID | Decision | Trigger / planned evidence |
|---|---|---|
| ARCH | Required | Extend editor domain, presentation and data boundaries. |
| IMPL | Required | Real formula editing and recovery behavior. |
| TEST | Required | Unit, integration and device boundary verification on both platforms. |
| SUI | Required | Formula editor and inline rendering; design and conformance review. |
| L10N | Required | New controls and validation messages. |
| NAV | Not applicable — no new navigation route identified | Existing editor overlay is being designed. |
| API | Not applicable — no API contract change identified | Existing content field remains in use; verify round trips. |
| OBS | Required | Apply existing source and privacy logging rules. |
| ANL | Not applicable — no analytics event requested | Reassess if scope changes. |
| SEC | Required | Untrusted formula rendering and sensitive encrypted draft payloads cross trust boundaries on both platforms. Validate bounded input and safe fallback, preserve draft confidentiality and account isolation, prevent private content in logs, review renderer dependencies and least privilege; verify with security tests and real platform boundaries. |

## Verification

| AC / Rule | What is checked | Level |
|---|---|---|
| AC-005, AC-115, AC-116 | Insert at cursor, replace selection, edit, cancel, atomic deletion and undo/redo. | unit and device |
| AC-114, AC-117 | Empty, malformed and unsupported inputs preserve the note; the agreed common syntax including both examples is accepted on both platforms. | unit and device |
| AC-110, AC-111, AC-112, AC-113 | Formula source survives save/reopen, cross-platform exchange and drafts; read-only rendering and unknown-source protection. | integration and device |
| AC-118 | Wide formulas scroll horizontally, remain within the note width, and expose their complete source. | device and accessibility |
| AC-119 | Both platforms reject `\ll` and `\gg`, preserving existing unsupported formula data. | unit and integration |
| AC-028, AC-029, AC-030, AC-040, AC-041 | Unsupported content remains protected; toolbar, keyboard and safe version-1 round trip preserve other content. | unit, integration and device |
| AC-058, AC-059, AC-060, AC-061, AC-062 | Format row order, focus, access, link disabled and formula enabled states. | device |
| Related AC-001, AC-002, AC-003, AC-004, AC-009, AC-010, AC-011, AC-043, AC-044, AC-045, AC-046, AC-047, AC-048, AC-049, AC-050, AC-051, AC-052, AC-053, AC-054, AC-055, AC-056, AC-057, AC-080, AC-081, AC-082, AC-083 | Formatting and history still work around text and formula units; read-only and conflict guards persist. | unit and device regression |
| Related AC-012, AC-013, AC-014, AC-018, AC-019, AC-020, AC-021, AC-022, AC-023, AC-024, AC-025, AC-026, AC-027, AC-037, AC-038, AC-039, AC-040, AC-041, AC-042 | Loading, access, autosave, account isolation, conflicts and draft recovery remain intact with supported and unsupported documents. | integration and device regression |
| Related note-export AC-005 | Formula source remains available to existing export flows; verify compatibility with the export contract if export is implemented. | integration regression or explicitly record missing implementation |
| SUI / runtime | Eleven UI states, real keyboard behavior, selection, accessibility and touch boundaries on Android and iOS. | conformance and device |

- Runtime evidence: strict candidate exports and user conformance review, plus real Android and iOS input, keyboard, accessibility and attachment boundaries.
- Triggered gates: source, builds, unit, coverage, lint, L10N, affected journey registry, product docs and design contract on both platforms.
- Independent review: required because the Standard mode override covers a SEC trigger; assess rendering and draft storage trust boundaries on both platforms.

## Decisions

Product decisions and alternatives are recorded above. The implementation pins native AndroidMath and iosMath, includes their bundled notices, and applies identical source bounds, nesting limits, literal rejection, and user-approved whole-word exclusions. The expanded shared parser corpus and tested Android mappings for `\diamond` and `\therefore` are recorded under Result. Parser-corpus evidence is finite, so full-source and device checks remain part of completion; do not infer mathematical parity from parser acceptance alone.

## Result

Review: independent: review.md — APPROVED WITH RISKS (2026-12-23, eighth review, limited to opening a formula mid-word; earlier blocking findings repaired and re-reviewed). Risk: no fully clean API 29 device run.

- 2026-12-21: The user selected Standard mode. The approved `intent.md` and `specs/note-editor.md` are the Standard contract; the earlier rigorous implementation plan is retained at `evidence/historical-rigorous-implementation-plan.md` as planning history only. It is not canonical for this workflow.

- 2026-12-21: Found that AndroidMath silently discards non-ASCII and certain special literal characters, while iosMath rejects or interprets them differently. Both validators now reject those literals before parsing while preserving escaped control-symbol handling; seven cross-platform rejection examples and three accepted escaped-symbol examples were added to the shared corpus. The Android corpus failed before the fix and passed afterward with ktlint; the iOS simulator StyledTextModelTests passed all 20 tests, including the expanded corpus. This prevents silent meaning changes but is not a complete renderer parity proof; inline mathematical rendering and the remaining workflow gates are still open.

- 2026-12-21: Pinned native Android and iOS renderer dependencies and bundled notices; both apps build. Native validators run parsing off the UI thread, reject empty, excluded and over-limit input, and Android corrects the observed diamond and therefore mappings. The shared 34-expression parser corpus passed on both platforms. These validators are not yet connected to formula entry or rendering; full syntax parity, device/resource evidence and independent review remain incomplete.

- 2026-12-21: Added initial unavailable-formula presentation: Android expands each atomic placeholder into localized fallback/source text with bidirectional selection mapping; iOS uses a TextKit 2 view attachment with the complete source exposed to accessibility and horizontal scrolling. Android transformation tests passed (6 tests) with ktlint; the iOS FormattedRenderingTests suite passed (12 tests), including an actual simulator text attachment and scroll check. Android and iOS full source-rule bundles exited 0. This is an interim fallback for all formulas: native mathematical rendering, formula insertion/edit controls, production-journey tests and approved visual conformance remain incomplete.

- 2026-12-21: Both document codecs now decode recognized formula children as atomic units while retaining each original JSON object, including unknown fields and large numeric values. The shared classification scenario was updated for the approved editable-formula behavior. Tests exercise editing surrounding text and autosaving the original unsupported formula on both platforms; Android codec/sync/draft suites passed 51 tests with ktlint, and iOS model/document/sync/draft suites passed 56 tests on the simulator. The visual formula renderer, source fallback, editor controls and device conformance are not implemented; this is not feature acceptance.

- 2026-12-21: Native exploratory probes drew required examples on Android and ran candidate iOS label and bitmap tests. Android's candidate retains a previous parser error unless cleared; iOS accepts nested square roots through depth 74 and rejects depth 75. Added a shared 64-level explicit-group preflight on both models with escaped-brace and boundary fixtures; focused Android model tests and ktlint and iOS simulator model tests passed. This preflight is not yet connected to formula entry or rendering, and does not establish a full grammar, complete resource protection, app UI behavior or feature acceptance.

- 2026-12-21: Android draft, pending request, paragraph and conflict-history records retain formula metadata; save preparation preserves validated original formula JSON verbatim and rejects invalid payloads without deleting the draft. iOS encrypted draft and kept conflict records retain formula metadata, and note serialization preserves validated original formula JSON verbatim. Focused Android codec, sync, draft and model suites passed 63 tests with ktlint; iOS draft and model suites passed 26 Swift Testing tests on the simulator. iOS SwiftLint completed; existing unrelated warnings remain. These checks do not establish formula loading, rendering, editor interactions, cross-platform runtime behavior, or feature acceptance; tasks remain unchecked.

- 2026-12-21: Added preliminary atomic formula metadata to the Android and iOS styled-text models. Nearby text edits shift the metadata; selected deletion removes it; edit history restores the original source/payload and records changes to a formula even when the placeholder text stays the same. Android paragraph reconciliation also carries formula offsets across lines. Focused Android styled-text/history tests and ktlint passed; the iOS StyledTextModelTests simulator run passed 13 Swift Testing tests. These model-only checks do not establish persistence, rendering, UI, cross-platform interoperability, or acceptance. Formula loading and insertion are not wired, and tasks remain unchecked.

- 2026-12-21: Final implementation is wired on both platforms. Formula entry, validation, insertion/edit, native inline rendering, unsupported-source fallback, atomic edit history, serialization, sync and draft preservation are exercised in the Android and iOS formula suites. The final Android API 34 production-editor run passed 23/23 instrumented tests; the iOS formula UI suite passed 19/19 and the unit suite passed 281 tests. Android's full unit suite passed 581 tests and its coverage gate passed at 85.71%; both platform source-rule bundles and app lint checks passed. See `evidence/current-workflow.md` and `evidence/platform-capability-matrix.md` for the exact evidence.

- 2026-12-21: The 11-state UI capture and structural packets are ready on both platforms. The corrected iOS unavailable-formula capture shows the status label and original `a \\ll b` source without overlap. Appearance approval remains the user's decision for each of the 11 states on Android and iOS; no approval record has been created.

- 2026-12-21: The Android jscpd new-clone check now finds two `@Composable` declaration/import-context matches after sharing the draft-content view. No exception has been approved. The exact iOS affected journey registry run selected 14 tests and passed 13; its one existing undo-history test failure is also reproduced on the pre-formula baseline. The separate 502/516 full UI-suite summary is not registry evidence. These gates, the final independent SEC review, Product Document Update/archive, commit hashes and user conformance approval are still open.

- 2026-12-22: Fresh final evidence: Android full unit/build/lint/source/localization/assertion-quality gates passed (581 unit tests; coverage 85.83%); Android API 34 formula boundary passed 23/23 and affected journey registry passed 14/14. iOS full unit passed 281/281 with 94.51% non-UI coverage; localization, source rules, SwiftLint, assertion-quality, formula UI, save/reopen, draft recovery, and static/animated Reduce Motion boundaries passed. Exact results and evidence paths are in `evidence/current-workflow.md`.

- 2026-12-22: The fresh iOS affected journey registry selected 14 and passed 13. The sole failure remains `EditorFormatJourneyTests.testHistoryToolsAndHardwareShortcutsAndReopen`, at undo/history behavior, and reproduces on baseline `57ce448c7bb411c05399a5cad20a50a6720bdc09`. Focused diagnostic attempts did not establish a safe in-scope repair; temporary edits were reverted. The failure remains an open gate, not a pass.

- 2026-12-22: The Android jscpd new-clone report remains at two import/`@Composable` context matches. Exact report hash and fingerprints are recorded in `evidence/jscpd-exception-request.md`; exception approval is pending. User conformance approval is also pending for 11 Android and 11 iOS states; no `ui_verification.json` is present. Independent SEC review, final commits, Product Document Update/archive and tracker closeout remain open.
- 2026-12-22: iOS affected journey registry rerun: 14/14 PASS on iPhone 16e after removing the simulator's `zh_Hans-Pinyin` keyboard. This supersedes the earlier 13/14: the history test failed because its typed letter stayed an unfinished Pinyin composition. No app or test code changed. Evidence: `evidence/test-results/ios/Formula-Affected-Journey-20261222-english-keyboard-summary.json` and `.log`.
- 2026-12-22: Correction: removing `zh_Hans-Pinyin` is not a valid fix, because `testPinyinMarkedTextCommitsWithoutLossAndKeepsMarks` (AC-049) requires it and fails without it. The likely cause is that test leaving Pinyin active for later tests. Open: restore the keyboard and make the test switch back.
- 2026-12-22: User feedback: the formula sheet now leaves 12 dp/pt (was 42) between Cancel/Insert and the open keyboard on both platforms; this supersedes the UI-03/UI-04 frame spacing. Closed-keyboard spacing is unchanged. Real-keyboard gap checks failed before and pass after. Design frames and review captures are not refreshed. `testSavedEditPersistsAcrossBackAndReopen` fails with two PATCHes, also without this change.
- 2026-12-22: Exception — approved by user, 2026-12-22: the iOS real-keyboard Pinyin UI test (note-editor#AC-049, SC-010) is replaced by the unit test `markedTextFromAnInputMethodCommitsWithoutLossAndKeepsTheChosenMark`, which drives marked text on the real `PlainTextView` and its delegate. No Pinyin keyboard is needed on the simulator; picking a candidate on the actual keyboard is no longer covered. 282 unit and 10 formatting UI tests passed. This closes the open keyboard item above.
- 2026-12-23: `testSavedEditPersistsAcrossBackAndReopen` fixed (test only, user-approved): it no longer requires exactly one PATCH; it checks the last save's title and body, the base version of each save, and that no edit was sent twice. 5/5 iterations PASS on iPhone 16e.

Implementation baseline: common `cc1bf1bb2b38b4a25e095fecd6438468904e343a`, Android `cae197aca3775c675db69e199423794750fbf4ff`, iOS `57ce448c7bb411c05399a5cad20a50a6720bdc09`. Pre-existing local changes in all three repositories must be preserved. Prior implementation work exists; approved scope, security checks and independent review remain required.

- 2026-12-23: Seven independent reviews returned REVISION REQUIRED; their blocking findings are repaired and all 11 UI states are approved on both (`ui_verification.json`). The jscpd and iOS journey items above are resolved. A focused re-review of the last Android repair (opening a formula mid-word) is pending. Current evidence: `evidence/current-workflow.md`.

- 2026-12-23: At the user's request, the Android editor now spaces its lines as iOS does (4 dp; 7 dp on the recovery views). This also affects notes without formulas.

- 2026-12-23 (closing): the user approved closing and committing. Commits: Android `a1705fb`, iOS `69f752a`.
  - Android: ktlint, detekt, lint, assemble, unit tests (596), coverage 85.88%, source rules and jscpd PASS; tagged device classes 79/79 and affected journeys 14/14 on API 34. API 29 has no fully clean run: 65/66 twice, a different test failing each time, neither opening a formula.
  - iOS: unit tests 287/287, coverage 94.52%, source rules, SwiftLint and jscpd PASS; affected journeys 14/14 and the classes holding tagged tests plus the formula UI classes 95/95.
  - All 11 UI states approved on both apps. Every tagged test has a passing result under `evidence/test-results/`.
  - Three existing Android unit tests gained the missing `note-editor#AC-113` tag (comments only).
  - Known limitations accepted at closing are listed in `evidence/current-workflow.md`; on Android a formula inserted while the keyboard's word is unfinished lands before that word (AC-005).
Self-check: pass

Evidence rerun, 2026-12-24: the original raw results were deleted by accident. `evidence/test-results/` now holds a
rerun on Android `f7e8c68` and iOS `e30797b` plus uncommitted harness changes, not the original runs:
Android 652/652 unit tests and 35/35 tagged device tests (API 34);
iOS 318/318 unit tests and 44/44 tagged device tests (newly created iPhone 16e simulators).

Checklist tests, 2026-12-25: `note-editor-checklists` added tests that carry this feature's tags. Their results are in
`checklist-rerun/` under each platform: Android 676/676 unit tests and 3/3 tagged device tests (API 34); iOS 338/338
unit tests and 3/3 tagged device tests (newly created iPhone 16e simulator). The app code is Android `a87e82c` and
iOS `415a7d6`; only harness files changed after those commits.
