# Code Review

Eighth independent review (narrow), 2026-12-23. It covers only the repair of the seventh review's blocking finding (`evidence/diagnostics/review-20261223-seventh-revision-required.md`), that review's follow-ups 1 and 2, and what the repair can break.
By the user's decision, anything outside this repair is a follow-up, not a blocker.
Prefixes: `A/` = `android/app/src/main/java/com/example/notesapp/`, `AU/` = `android/app/src/test/java/com/example/notesapp/`.

## Review Scope and Evidence Provenance

| Item | Value |
|---|---|
| Change / slice | note-editor-formulas, Standard mode, SEC Required; this round Android only |
| Current commit; baselines | HEAD plus uncommitted repairs. Common `e426e6a`, Android `1911ce9` (base `cae197a`), iOS `bceb91a` |
| Working tree (`git diff \| shasum`) | Android `31bf23d9`, the same before and after the checks. iOS `a2295871`, unchanged since the third review |
| Files reviewed | `EditorScreen.kt` (`BodyField`, `openFormula`, overlays), `EditorFormulaActions.kt`, `EditorViewModel.kt`, `StyledText.applyEdit`, `deriveTextChange`, `EditorLineFontTest.kt` |
| Independently executed checks | See Build & Test Results |
| Temporary tests | In my scratch folder, compiled in through a Gradle init script. No app file was changed. The test build was remade without them and reinstalled on the API 29 emulator |

## Status of the Seventh Review's Findings

| Finding | Status | Evidence |
|---|---|---|
| 1. Tapping a formula while a word is unfinished could open and save another one | **Fixed** | Repeated the reported case on API 34 with the emulator's own keyboard: `a^2`, `b^3`, `c^4`, one letter typed over `a^2`, `c^4` tapped. The sheet opened with `c^4`, and Save changed only `c^4`. The two-formula case is also right, on API 34 and API 29 |
| Follow-up 1. Save could overwrite a different formula | **Fixed for an unfinished word**; a very short window remains (follow-up 1) | Three letters typed before two formulas whose places are three apart: only the tapped one changed |
| Follow-up 2. Save did nothing | **Fixed for an unfinished word** | A word before the formula, both emulators: the sheet closed and the formula changed |

## What the Repair Can Break

| Case | Result |
|---|---|
| Tap handler and overlay both firing for one touch | Harmless: both name the same formula, and the second report changes nothing |
| Unavailable formula (tap handler only) | Right formula in the unit-level run, also after typing over an earlier one |
| Read-only note | Nothing is reported, and the model refuses to open the sheet |
| Note busy when the formula is tapped | The word is not lost: it is reported when the field stops being editable |
| Latest-version view | Editable there: the word is reported, then the right formula opens |
| Conflict and draft views | The field is not editable or not shown, so nothing is reported |
| Input method ends its word after the sheet opens, or in the same frame as the tap | The word is neither lost nor doubled |
| Typing on after Cancel | The next letters follow the word; nothing is repeated |
| Undo and Redo after Save | First Undo restores the formula, second removes the word; Redo brings both back |
| Undo and Redo after Cancel | Undo removes the word |
| Paste after the sheet closes | Pasted text goes in at the cursor and has its own Undo step |
| Underline chosen for typing | The word handed over keeps it |
| Existing word marked by the input method without a text change | Nothing is reported; the right formula opens |

## Rule Applicability Reconciliation

| Rule ID | Approved decision / rationale | Trigger observed | Evidence checked | Result |
|---|---|---|---|---|
| ARCH | Required | View code reports text through the existing callback; no rule moved into the view | Source rules exit 0 | PASS |
| IMPL | Required | Opening a formula | My device and unit-level runs | PASS |
| TEST | Required | New behavior | New unit test | PASS |
| SUI | Required | No visual change | Visual evidence gate exit 0 | PASS |
| L10N | Required | No new text | Localization check exit 0 | PASS |
| NAV | Not applicable — no new route | None | No route in the diff | N/A |
| API | Not applicable — no contract change | None | No contract file in the diff | N/A |
| OBS | Required | Private content | No logging added | PASS |
| ANL | Not applicable — no event | None | No analytics call | N/A |
| SEC | Required | The word reaches the draft through the usual edit path, with its session and access checks. No new input, storage or permission | Diff and `bodyEdited` / `edit` | PASS |

## Requirement-to-Production Traceability

Rows touched by this scope. The other rows keep their earlier result.

| Source ID | Required behavior | Production entry point | Completion / cleanup path | Test evidence | Result |
|---|---|---|---|---|---|
| AC-005 | Tapping a formula opens **its** source | `BodyField` `openFormula` → `EditorFormulaActions.open` | `confirm` / `cancel` | New unit test; my device runs | PASS |
| AC-049 | Typed text is not lost | `openFormula` → `EditorViewModel.bodyEdited` | The field drops its unfinished range | New unit test; my device runs | PASS |

## State Completion and Reachability Audit

| Changed state, callback, job, or listener | Set / entry point | Production completion or cleanup call site | Test-only substitute? | Result |
|---|---|---|---|---|
| `openFormula` | Tap handler and overlay | `callbacks.body`, then `callbacks.formulaOpen` | No | PASS |
| Unfinished range of the field | Cleared by `openFormula` | The input method is told and restarts | No | PASS |

## Build & Test Results

All rows ran on 2026-12-23 on the working tree above and were executed independently.

| Check | Exit code | Result | Failure detail / scope |
|---|---:|---|---|
| Android assemble, unit, ktlint, detekt, lint, Kover (`--rerun-tasks`) | 0 | PASS | 596 tests, 0 failed |
| Coverage | 0 | PASS | 85.88% |
| Android full source rules; localization; assertion quality | 0 | PASS | |
| Android jscpd new clones (base `cae197a`) | 0 | PASS | |
| Quick-change (Android, run again after writing this report); lifecycle; visual evidence `--evaluate` (Android) | 0 | PASS | |
| Device, API 34: format row, formatting, sync and editor journey classes | 0 | PASS | 66/66 |
| Device, API 29: the same four classes, first run | 1 | **FAIL** | 65/66. `existingFoldersCollectionNoteOpensAndReturnsToItsOrigin`: the Folders tab was not found. It uses no formula and passed 5 of 5 alone |
| Device, API 29: the same four classes, second run, clean build | 1 | **FAIL** | 65/66. `undoRedoShortcutsAndToolbarRoundTripThenReopenWithFreshHistory`, already known as intermittent. It uses no formula, so it does not reach the repaired code. It passed in the first run |

## Rule Detail Findings

- [x] IMPL and TEST: no open finding.
- [x] Suppressions: none added.
- [x] No unrelated change in this repair.

**Artifact pruning** (dry run, nothing deleted): 5 items, 437.9 KB, all in other workspaces.

## Release Risk

**Level**: low for this repair. It adds one report of text the field already shows.
Backward compatible: yes. Feature flag: no. Force update: no. Backend dependency: no.

## Required Findings

None.

## Optional Findings

1. **A letter typed right after the tap can still make Save change another formula.** `A/ui/editor/viewmodel/EditorFormulaActions.kt` `confirm`. The sheet remembers a place in the text, and the letter moves the formulas.
   With `x^2` and `y^2` side by side, I tapped `y^2` and pressed a letter key at once: `x^2` was overwritten. With text between them, Save did nothing. One Undo brings the formula back.
   It happened at 0 ms, and not when the letter came 145 ms or more after the tap, because the sheet then covers the keyboard. Times between were not measured. It also happens with no unfinished word, so it is not this repair's fault.
   A lasting fix is to move the remembered place along with edits to the note.
2. `AU/EditorLineFontTest.kt` checks the overlay, with a word typed before the formulas. It does not check the tap handler (`EditorScreen.kt:368`, unavailable formulas), a word typed over a formula, or Save. My runs cover these today, but nothing guards them later.
3. Already tracked, not rechecked: a formula inserted mid-word lands before the word; Undo mid-word drops the word; the "Bold text" setting is ignored; U+E000 is invisible; iOS is unchecked for the typing problems.
4. `evidence/current-workflow.md` does not list `existingFoldersCollectionNoteOpensAndReturnsToItsOrigin` as intermittent on API 29.
5. Two pictures, `formula-ime-debug.png` and `formula-ime-layout-live.png`, are in `/sdcard/` on emulator-5554. I did not create them and left them there.

## Not Checked

- iOS, by scope.
- A physical device, other keyboards such as Chinese or Japanese ones, and API levels between 29 and 34.
- Conflict and draft views on a device: read in the code. Read-only, busy and latest-version views ran at unit level only.
- On API 29 the unfinished word was made through the input connection, not with a real keyboard.
- That the new test failed before the repair, because I may not edit the app. By reading, it must: the old code never reported the word.
- The full device suite.

## Verdict

**APPROVED WITH RISKS** — for this repair only; no blocking finding. The risk: API 29 gave no fully clean run. Each run had one failure, in a different test that opens no formula. The remaining closeout steps in `summary.md` are not covered.

# Test Review

## Review Scope and Evidence Provenance

| Item | Value |
|---|---|
| Change / slice; current commit | Same working tree as the Code Review |
| Baselines reviewed | `specs/note-editor.md`, `intent.md` Verification, `docs/product/requirements/note-editor.md` |
| Commands and results | Build & Test Results above; all executed independently |

## Rule Applicability Test Reconciliation

| Rule ID | Approved decision / rationale | Trigger or planned evidence checked | Test / static-check evidence | Result |
|---|---|---|---|---|
| ARCH | Required | Layer checks | Source rules | PASS |
| IMPL | Required | Behavior driven through production code | `EditorLineFontTest` | PASS |
| TEST | Required | A test for the repair | `EditorLineFontTest`, third test | PASS |
| SUI | Required | No visual change | Visual evidence gate | PASS |
| L10N | Required | No new text | Localization check | PASS |
| NAV | Not applicable — no new route | None | None needed | N/A |
| API | Not applicable — no contract change | None | None needed | N/A |
| OBS | Required | Private content | Diff audit | PASS |
| ANL | Not applicable — no event | None | None needed | N/A |
| SEC | Required | Edit path and access checks unchanged | Existing tests pass | PASS |

## Requirement-to-Test Traceability

| Source ID | Required behavior | Test | Quality | Result |
|---|---|---|---|---|
| AC-005 (derived) | A tap opens the tapped formula while a word is unfinished (T1 of the seventh review) | `AU/EditorLineFontTest.openingAFormulaMidWordHandsTheWordOverFirst` | Drives the production screen; checks the reported text, the place of the second formula and the order of the two calls. Narrower than T1 asked: see optional finding 2 | PASS |
| AC-049 (derived) | The unfinished word is not lost | Same test | Checks the exact text reported | PASS |

## Test Quality Findings

- [x] The test has a clear name, a real trigger and an exact assertion, with no timing dependence.
- [x] No fully qualified names or wildcard imports.

## Coverage and Regression

| Item | Evidence | Result |
|---|---|---|
| Overall coverage | Android 85.88% | PASS |
| Red before the repair, green after | Red is recorded by the implementer and follows from the code; green ran here | PASS (red not rerun) |
| Regressions | None found | PASS |

## Verdict

**APPROVED** — for this repair only.
