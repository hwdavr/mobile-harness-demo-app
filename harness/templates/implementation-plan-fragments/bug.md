# Implementation-plan fragment — Bug-fixing lane

A bug fix writes only `implementation-plan.md` and `summary.md`. Add these sections to
`implementation-plan.md`: Root Cause & Reproduction directly after `## Summary`, written before the
fix plan; `## Verification` in place of `## Verification Strategy`. Headings are gate-checked; keep
them verbatim. Test files and commands beyond the reproduction test are written in `summary.md`
during Testing (`## Tests`, `## UI State Verification`, `## Production Journey Boundary`,
`## Test Evidence`) and are not approved.

## Root Cause & Reproduction

- **Violated requirement**: `<capability>.md#FR-###` / `AC-###`
- **Observed vs expected**: <observed behavior> vs <behavior the requirement promises>
- **Root cause**: <file, function, and the faulty assumption>

### Reproduction Test

Written in the bug-reproduction stage, before any fix. Test paths are Android examples; iOS uses
`NotesTakingAppiOSTests/` / `NotesTakingAppiOSUITests/` and the gate validates Swift paths.

- Single-platform fix: one field set without a suffix.
- Multi-platform fix: one field set per affected platform, each field name suffixed `(android)` or
  `(ios)`; the gate reads the active platform's set.
- File: `app/src/test/java/<package>/<Class>Test.kt`
- Class: `<test class>`
- Test name: `<method>`
- Layer: `<unit / integration / structural UI / on-device UI>`
- Production activity: `<Activity>` *(IME/keyboard bugs only)*
- Run result: FAILED — <assertion excerpt proving the bug>

### Exploratory QA Handoff *(only when the bug came from an exploratory QA finding)*

- Report: `.qa-artifacts/<run-id>/report.json`
- Finding: `<finding-id>`

## Screen States *(UI bug only; the screen/state pairs the fix touches)*

| Screen | State ID | Requirement | Acceptance Criteria |
|---|---|---|---|
| <screen> | <screen-state> | FR-### | AC-### |

## Verification

What the fix must prove; approval covers these decisions, not test names.

- **Reproduction test**: turns GREEN with the fix (skip marker removed).
- **Related existing tests**: <classes covering the changed code, rerun with suite-scoped selectors>
- **New regression tests**: <outcome and layer for each fix branch the reproduction does not cover, or "None">
- **UI states**: <`UI_contract.md` state IDs the fix touches; each gets a review capture and
  structural check in `summary.md` `## UI State Verification`> *(UI bug only)*
- **Required rules**: each `Required` Rule Applicability row's planned evidence is in its
  "Planned work and evidence" cell.
