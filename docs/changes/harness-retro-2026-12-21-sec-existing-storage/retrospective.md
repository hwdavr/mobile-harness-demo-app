# Retrospective — SEC applicability for existing sensitive storage (2026-12-21)

## Incident
- Trigger: while confirming that `note-editor-formatting` is Rigorous because it changes the encrypted local draft payload, the user asked whether a later change that only uses the already-implemented sensitive storage must also stay Rigorous.
- Evidence: `harness-router` makes a change Rigorous when rule `SEC` "would be `Required`" and lists "sensitive storage"; `android/.agents/rules/android-security.md` and `ios/.agents/rules/ios-security.md` say to record `SEC: Required` when a change "handles" local sensitive data or "touches one of the boundaries", and `SEC: Not applicable` when none apply. Nothing says whether using an existing, unchanged storage interface touches the boundary.

## Classification and root cause
`WORKFLOW_GAP`. The applicability criterion is ambiguous for a change that only uses existing sensitive storage, so two agents could classify the same change differently (Rigorous versus Standard or Fast).

## Invariant
Changing what existing sensitive storage holds (data shape, fields, size limits) is not by itself a security change. SEC is Required when a change alters the protection or access (encryption, keys, authentication data, storage location, who can read) or reads back untrusted input that needs new validation; otherwise it records `SEC: Not applicable — existing <storage> used with unchanged protection and access`.

## Harness change
- `android/.agents/rules/android-security.md` and `ios/.agents/rules/ios-security.md`: one paragraph after the existing "When none apply" line stating the invariant. The first wording (any change of what is stored is a boundary change) was replaced on 2026-12-21 at the user's direction: a stored-data change alone is not a security change. The router is unchanged because it defers to rule `SEC` for applicability.
- No validator: "unchanged interface" is a judgement. The planner proposes the Not-applicable reason and the evaluator reconciles the Rule Applicability row.

## Verification
- Text-only rule change. Rule registry and rule applicability contract tests were rerun (see below).

## Routed outside harness scope
- `note-editor-formatting` stays SEC Required and Rigorous: it parses marks from backend and other-client note content with fail-closed validation (untrusted input, not the draft store), and it is a major architecture change. Its draft-payload and size-cap changes alone would not have required SEC under the final wording.

## Remaining risk
The clarification relies on reviewer judgement; a change that quietly alters stored data could still be recorded Not applicable. The evaluator's Rule Applicability reconciliation is the control.
