# Fix Plan — iOS composed text is not recorded in editor history

**Status**: Withdrawn 2026-12-22 — the root cause below is wrong (see Correction). No app or test change is kept.
**Type**: bugfix
**Platform**: iOS
**Workspace**: `.scratch/2026-12-22-fix-editor-composed-text-history/`
**Related feature**: `note-editor-formulas` (the failing journey is in its affected registry, 13/14). The defect also reproduces at the pre-formula baseline `57ce448`, so it is not caused by the formula work.

## Summary

On iOS, text typed through the hardware keyboard is held as an input-method composition (marked text). The editor
shows the text but does not report it to its model while it is composed. The visible edit therefore has no undo step,
is not written to the draft, and the Undo tool stays disabled. The affected journey
`EditorFormatJourneyTests.testHistoryToolsAndHardwareShortcutsAndReopen` fails at the undo check.

## Root Cause & Reproduction

- **Violated requirement**: `note-editor.md#AC-049` (input method text is not lost and carries the marks active at the
  cursor), with `note-editor.md#AC-009` (an edit can be undone) and `note-editor.md#AC-053` (an undone or redone edit is
  saved like any edit).
- **Observed vs expected**: after typing `x` over a selected bold word, the body shows `x` but the Undo tool is disabled.
  Expected: Undo is enabled and restores the original body.
- **Root cause**: `NotesTakingAppiOS/Views/Editor/FormattedTextView.swift`, `Coordinator.textViewDidChange`, returns
  before `parent.onEdit(...)` when `view.isComposing` is true. `EditorViewModel.bodyChanged` → `applyBody` →
  `history.record` and `edit` (draft write) therefore never see the composed text. The gate is documented as deliberate
  ("uncommitted input-method text is not [reported]"), but it leaves the displayed text and the model out of step.

### Evidence for the root cause (instrumented runs, outside the sandbox)

| Check | Result |
|---|---|
| Text view content after typing | `x` shown (`XCTAssertEqual` passes) |
| Undo enabled 2 s after typing | Still disabled |
| Delegate state on the typed change | `composing=true marked=true` |
| Delegate calls after Escape, a tap in the body, focus on the title, or delete-then-type | No new call that commits the composition; composition stays open |

A commit notification was not confirmed. Option A below does not depend on one.

### Reproduction Test

- **Test**: `EditorFormatJourneyTests.testHistoryToolsAndHardwareShortcutsAndReopen` (existing, tagged
  `note-editor#AC-009 note-editor#AC-010 state:UI-24 state:UI-25 state:UI-26`). It needs an added `repro:` tag comment
  when implementation starts.
- **Layer**: on-device UI test (iOS simulator, iPhone 16e, iOS 26.5). Input-method behavior cannot be reproduced below
  the UI layer.
- **Run result**: FAILED — `EditorFormatJourneyTests.swift:18: XCTAssertTrue failed` (`XCTAssertTrue(undo.isEnabled)`).
  Evidence: `.scratch/2026-12-20-note-editor-formulas/evidence/test-results/ios/history-red-20261222b.xcresult` and
  `history-red-20261222b.log` (exit 65, 8.8 s).
- The test file is unchanged from the committed version; all diagnostic edits were reverted.

## Screen States

| Screen | State ID | Requirement | Acceptance Criteria |
|---|---|---|---|
| Note editor (body with toolbar) | UI-24, UI-25, UI-26 | FR-009 (undo/redo) | AC-009, AC-010, AC-053 |
| Note editor (body, input method) | — | FR-003 (input method and paste) | AC-049 |

## Fix Plan

### Options considered

- **A — report composed text to the model (recommended).** Remove the `view.isComposing` gate from the reporting step in
  `textViewDidChange`, so every change, composed or committed, reaches `parent.onEdit`. Keep the existing guard in
  `updateUIView` (`guard !view.isComposing`), so rendering never overwrites composed text. The model then holds what the
  user sees, which is what AC-049 requires. It also removes the dependency on a commit notification.
- **B — report only on commit.** Rejected for now: no commit notification has been identified, so the fix would rest on
  an unverified assumption.
- **C — change the test only.** Rejected: no way to commit the composition was found, and the test would then hide that the
  model is out of step with the displayed text.

Option A reverses the documented input-method rule in `FormattedTextView`. The comment in the same file is updated as part of
the change.

### Planned changes

1. `NotesTakingAppiOS/Views/Editor/FormattedTextView.swift`: `Coordinator.textViewDidChange` reports every change to
   `parent.onEdit`. Update the doc comment on the delegate method and the type to match. `updateUIView` and
   `render` keep their composition guards. `textViewDidChangeSelection` keeps its composition guard; `bodyChanged` carries
   the selection with each change.
2. Unit regression (iOS unit-test target, `NoteEditorFormattingViewModelTests` or the nearest editor test file): a run of
   composed-style changes reported one character at a time records history that one Undo restores to the text before
   the composition, and keeps the marks active at the cursor (AC-049).
3. On-device UI regression (only if approved): composed text is open, the editor is left and reopened, and the text is
   kept (AC-049 "no text is lost"). Layer: iOS UI tests.

### Rule Applicability

| Rule | Decision | Planned evidence |
|---|---|---|
| ARCH | Required — the view keeps reporting through the existing `onEdit` path; no new dependency or layer | Review of the diff against `ios-architecture.md`; existing architecture tests |
| IMPL | Required — real behaviour change, no skip markers | Reproduction test GREEN; unit regression; review |
| TEST | Required | Reproduction UI test; unit regression; related existing suites (see Verification) |
| SUI | Required — input and keyboard behaviour change | Runtime evidence from the simulator run; registry rerun |
| L10N | Not applicable — no user-visible text added | — |
| NAV | Not applicable — no route, tab or back-stack change | — |
| API | Not applicable — no endpoint, DTO or schema change; the draft and sync payloads are unchanged | — |
| OBS | Not applicable — no logging added; persistence error paths unchanged | Review confirms no new logs |
| ANL | Not applicable — analytics: none | — |
| SEC | Not applicable — writes go through the existing encrypted draft store; no new storage, network or logging surface | Review confirms the draft store is unchanged |

## Verification

- **Reproduction test**: turns GREEN with the fix. No skip marker exists to remove.
- **Related existing tests**: `EditorFormatJourneyTests`, `EditorFormatBoundaryTests`, `EditorSaveJourneyTests`,
  `EditorDraftJourneyTests`, `NoteEditorFormattingViewModelTests`, `StyledTextModelTests`, and the iOS affected registry
  (14 methods, currently 13 passing). All run with suite-scoped `-only-testing` selectors.
- **New regression tests**: item 2 (unit) and, if approved, item 3 (UI). Each outcome is listed in the summary when
  implementation starts.
- **UI states**: UI-24, UI-25 and UI-26 are re-run with their existing structural and journey tests. No visual change is
  intended.

## Risks and open decisions

1. **Write frequency.** Every composed change now writes the local draft (encrypted). The current path already writes on
   every committed change, so composition adds more writes. Measure during the registry run.
2. **Dictation.** Partial dictation results enter the history and the draft as they arrive. This matches AC-049 but changes
   what is saved while dictating. Confirm this is wanted.
3. **Autocorrect replacements.** Marks at the cursor must survive a replacement of composed text. Covered by item 2.
4. **Real-device evidence.** Only the simulator is available here. Under `RUNTIME-EVIDENCE`, an unavailable required runtime is
   Blocked, not PASS. Decide whether simulator evidence is accepted for this fix.
5. **Documentation.** The FormattedTextView comment and `docs/product` do not need changes beyond the comment, and no
   requirement changes. Confirm this reading.

## Not yet done

- The `summary.md` and the Harness Feature Tracker row (`Planning`) are not created yet. They are created when implementation
  starts, as the bug-fixing workflow requires.
- The stage gates `bug-reproduction` and `implementation-plan` have not been run for this workspace.
- Android is not part of this fix. Its affected registry passes 14/14; I haven't checked whether Android has the same gap.

## Approval requested

Approved 2026-12-22: Option A with planned changes 1 and 2; item 3 (UI regression) dropped; Risks 2 and 4 accepted as recommended.

## Implementation log

- Change 1 done: `FormattedTextView.swift` — `textViewDidChange` reports every edit; type and delegate comments updated. `updateUIView` and `render` keep their composition guards, as planned.
- Change 2 done: `NoteEditorFormattingViewModelTests.swift` — `composedTextReportedAsItIsEnteredIsSavedAndUndoneAsOneStep` passes (unit suite run `.scratch/2026-12-22-fix-editor-composed-text-history/evidence/test-results/ios/green-run1.log`).
- Reproduction UI test (`testHistoryToolsAndHardwareShortcutsAndReopen`): the typed-`x` undo check at line 18 now PASSES. The run fails at line 21, after Cmd+Z (see below). Not yet GREEN.

## Amendment 1 — proposed, awaiting approval

**Finding** (`diag-after-cmdz.log`, one instrumented run, reverted afterwards): after Cmd+Z during an open composition the model has undone the edit (`model=Discuss roadmap today`, `undo=false`, `redo=true`) while the field still shows `Discuss x today` with `composing=true`. `updateUIView` returns before `render` while composing, so the view never catches up.

**Why the approved plan missed it**: the plan assumed the model does not change while composing. Undo (Cmd+Z, toolbar) changes it.

**Consequence if unfixed** (not yet verified): when the composition ends, `textViewDidChange` would report the stale text back to the model and undo the undo.

**Proposed fix**:
- Coordinator keeps the text it last reported (`reportedText`).
- `updateUIView`, while composing: if the model text differs from `reportedText`, the model changed the text. End the composition (`unmarkText()`) under the same guard as `render` (so the unmark's delegate call is not reported), then `render`. Otherwise keep returning early, as now.
- `textViewDidChange` ignores calls made during that unmark and render.
- Typing is unaffected: during normal composition the model text equals `reportedText`.

**Decision needed**: undo or redo during composition ends the composition and discards the composed text, which the undo removes anyway. This is the only user-visible choice. Alternative: disable Undo and Redo while composing (no test coverage for this path yet).

Verification after the amendment: the reproduction test GREEN (undo, redo, reopen), a unit test is not possible for this path (view-level), so the UI test is the evidence. The UI regression test was dropped earlier by the user; this amendment's coverage relies on the reproduction test alone, so the user should confirm that is acceptable.

## Correction — 2026-12-22

- **Actual root cause**: the iPhone 16e simulator had a Chinese Pinyin keyboard active (`lang=zh-Hans`, marked text `x`). The typed
  letter was an unfinished Pinyin composition. Not recording it is the editor's intended behaviour, not an app defect.
- **Evidence** (`evidence/test-results/ios/`): `diag-marked-text.log` (language and marked range); `original-code-iphone17.log`
  (unchanged code and test PASS on iPhone 17, English and emoji keyboards only); iPhone 16e preferences list
  `zh_Hans-Pinyin`. `pinned-keyboard-16e.log`: launch arguments do not override the simulator keyboard.
- **Reverted**: the `FormattedTextView` change, its unit test, and all diagnostics. Option A and Amendment 1 are not to be implemented.
- **Resolved**: Pinyin removed from the iPhone 16e simulator (user-approved); the affected iOS registry passes 14/14.
