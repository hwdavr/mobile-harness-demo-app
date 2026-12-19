# Harness retrospective — note-editor toolbar hidden while the keyboard is shown

Date: 2026-12-19 · Status: harness fix applied; no app files changed.

## Incident
- Trigger: the user's human review of the delivered `note-editor` change (archived 2026-12-19) found the bottom toolbar is hidden whenever the software keyboard is visible, which the user says is incorrect.
- Observed: the behavior is exactly what the approved requirement says. `docs/product/requirements/note-editor.md` AC-030: "the bottom toolbar is dismissed and returns when the keyboard is hidden."
- Affected stages: Specify (requirement), UX Design (UI_contract keyboard rows), Test Plan (AC-030 tests), Evaluation (test and code review).

## Evidence of how it passed every gate
- No recorded user decision. The `intent.md` clarification log (Q/A lines 110-132) has no question or answer about toolbar behavior while the keyboard is open. The only toolbar answer is "Editable note with toolbar UI; actions deferred and disabled." AC-030 was written by the planner as a default.
- Design had no frame for it. `UI_contract.md` lists keyboard-open states as "instrumented-only" with behavior `screen-toolbar-dismissed`, so no approved design frame showed the toolbar and keyboard together, and conformance review could not catch it.
- The tests assert the spec, not the intent. Android `editorKeyboardHidesToolbarAndRestoresItAfterDismissal` ("Passed by checking toolbar bounds below the visible keyboard") and iOS TC-US-1-38 verify the dismissal as required. The iOS/Android AC-030 coverage was also reduced to a ViewModel-level or instrumented-only check.
- Reviews reconciled against the spec. The evaluator scored against AC-030 as written, so a wrong requirement was a pass.
- An available reference was not consulted. The earlier Android app (`../NotesTakingApp/.../NoteEditorScreen.kt:465`) applies `imePadding()` to the editor, which keeps the toolbar above the keyboard.
- The living requirement came from a reconstructed claim set: summary.md notes the existing FR-001-FR-010 "were reconstructed from prior Android source and their current runtime status is unverified."

## Classification
Primary: `SPEC_GAP`. The expected behavior was absent from the user's decisions and was filled with an unconfirmed default (toolbar dismissed) that conflicts with the product's earlier behavior and with the user's expectation.
Secondary contributors (not the root cause): `TEST_EVIDENCE_GAP` (keyboard-open design state is instrumented-only, so UI approval never saw it).

## Invariant (initial, before refinement)
"A planner-chosen default for a user-visible behavior that has no recorded user answer and no approved design frame must be listed as an assumption and approved at the specification stop."

## Harness change applied (user approved the four files on 2026-12-19)
Root cause refined with the user: the harness let a screen with an editable input skip its keyboard-open design (`instrumented-only`, a general allowance approved 2026-11-13) because the keyboard reference assets did not match the frame viewport, so the toolbar-with-keyboard state was never designed, reviewed or approved.
Invariant: every editable input has a designed keyboard-open state; the real IME is checked by the production-boundary test in addition to the design, never instead of it.
- `harness/scripts/check-ui-contract.py`: `instrumented-only` is rejected in every IME state column ("<state> state needs a design"); the open state must also differ from closed and dismissed.
- `harness/templates/UI_contract-template.md`: removes the allowance; states that the keyboard asset is scaled to the frame width, `system-ime` marks it as a reference image, and expected positions in the open state are relative to the real IME top edge.
- `.agents/skills/ux-design/SKILL.md`: one sentence linking to the template rule.
- `harness/scripts/tests/platform/{android,ios}/ime-state-boundary-contract-test.py`: the test that expected `instrumented-only` open/dismissed to pass now expects rejection; a dismissed-state rejection case was added.
Not done: the earlier proposal to require assumption markers on planner-chosen defaults (intent template and `specify` gate) is a separate, unapplied change.

## Verification
- `bash harness/scripts/tests/platform/{android,ios}/ime-state-boundary-contract-test.sh`: 38 tests each, OK.
- `ui-contract-contract-test.sh` (android, ios), `shared-ui-contract-test.py`, `ui-cross-platform-contract-test.py`, `design-variants-contract-test.py`, `test-tags-contract-test.py`: exit 0.
- `python3 -m py_compile harness/scripts/check-ui-contract.py`; `git diff --check`: clean.
- Not run: the validator against the shipped note-editor contract (its candidate design source `UX/NotesApp.note-editor-candidate.fig` no longer exists). No app source changed, so no app gates were relevant.

## Follow-up (2026-12-19, user approved the edit)
The designer produced per-platform keyboard-open frames (14 frames) because `ux-design/SKILL.md` named a native keyboard as a reason for platform-specific states, although no gate requires it. `.agents/skills/ux-design/SKILL.md` now says a native keyboard alone is not a platform difference and a keyboard-open state is one shared frame with one scaled keyboard asset, verified per platform relative to the real IME top edge. IME contract tests (android, ios) still pass; a shared frame has not yet been run end to end through UI verification.

## Routed items (outside harness scope)
- APPLICATION_DEFECT / requirement correction: change AC-030 and the Android and iOS layouts so the toolbar stays above the keyboard. The pending `note-editor-formatting` specification already modifies AC-030 to "toolbar stays above the keyboard while the body is focused" (Q3), but the shipped behavior in main stays wrong until that change is delivered.

## Remaining risk
Other acceptance criteria written as planner defaults may have the same shape. A scan of delivered `note-editor` and `folders-tab` ACs for criteria with no clarification-log answer has not been run.
