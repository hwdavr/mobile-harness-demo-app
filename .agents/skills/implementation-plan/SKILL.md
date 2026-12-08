---
name: implementation-plan
description: Plan an approved change (Spec Kit /plan + /tasks + /analyze) - implementation-plan.md + tasks.md for a feature, + test-plan.md for a bug fix or API update; stop for approval.
---

# Skill — Implementation Plan (Plan + Tasks + Analyze)

## Purpose

Produce a reviewable plan before any code is written, in the dated workspace
`.scratch/<YYYY-MM-DD>-<feature-id>/`:

| Artifact | Single-change plan (bug fix, API contract update) | Sliced lane (every rigorous-mode feature) |
|---|---|---|
| `implementation-plan.md` — HOW the code changes; canonical Rule Applicability | ✓ | ✓ plus `## Slices`, `## Verification Strategy`, platform contract |
| `test-plan.md` — every test concern | ✓ (flat acceptance table) | — (tests are written per slice in `summary.md`) |
| `tasks.md` — outcome tasks per slice, not approved | — | ✓ |

A feature is always sliced (one slice per `intent.md` user story, one or more). The single-change
plan is only for `bug-fixing` Fix Plans and `api-contract-update`.

Approval covers decisions that stay true while the code is written: what each slice proves and at
which test layer. Test files, methods, and commands are not known yet; each slice writes them in its
`summary.md` section during its Test stage, and they change without re-approval.

## Load

- `harness/templates/implementation-plan-template.md` and `harness/templates/tasks-template.md`
  (sliced lane), or `harness/templates/test-plan-template.md` (single-change plan).
- Only the fragments whose trigger holds; skip the rest:

  | Trigger | Fragments |
  |---|---|
  | Bug-fixing lane | `harness/templates/implementation-plan-fragments/bug.md`, `harness/templates/test-plan-fragments/bug.md` |
  | `NAV` Required (single-change plan) | `harness/templates/test-plan-fragments/nav-journey.md` |
  | IME State Coverage in `UI_contract.md` | `harness/templates/test-plan-fragments/ime.md` (sliced lane: written in the slice's `summary.md` section) |
  | Ephemeral exploration in Layer Selection | `harness/templates/test-plan-fragments/ephemeral-qa.md` (sliced lane: written in the slice's `summary.md` section) |
  | Platform-bound change | `harness/templates/implementation-plan-fragments/platform.md` |
- `harness/templates/rule-applicability-template.md` (decision vocabulary and triggers).
- `intent.md` and the `specs/` deltas in the workspace, or for a bug the plan's Root Cause and the
  test plan's Reproduction Test. For UI scope, the approved `UI_contract.md`, its Pen references,
  and the design-system Component Registry.
- rule `TEST-PRACTICES`. Load a conditional rule only when its row is `Required`, excepted,
  or newly triggered; rule `RUNTIME-EVIDENCE` only for platform, instrumented,
  journey, or UI claims; the platform security rule (`android-security.md` / `ios-security.md`) when SEC is Required or excepted.

## Execute

### 1. Implementation plan — `implementation-plan.md`

Follow the template exactly. In particular:

- **Product Requirements**: one row for `intent.md` and one for every
  `specs/<capability>.md`; leave the SHA-256 column `<64 hex characters>` until approval. A bug
  restoring existing behavior writes one `none — restores FR-###` row naming the capability file.
- **Rule Applicability** is the rules gate: decide all ten rows before Phase 0 and re-check them
  after Phase 1. A deviation is an `Exception — approved by <user/date>` row stating its boundary.
  Every `Required` row needs planned work and a planned verification (sliced lane: `### Rule
  Verification`; single-change plan: `test-plan.md`); in the sliced lane also tag a task with the
  rule ID (`ARCH`, `IMPL`, `TEST` are standing rules, exempt). Do not add analytics events or logs
  only because a row exists.
- **Phase 0** resolves every `NEEDS RESEARCH` unknown (decision, rationale, alternatives).
- **Phase 1**: Project Structure (every file created, modified, deleted — the UI row lists the
  screen files), data model and migrations, API contract changes against
  `sharedContracts/openapi.yaml`, UiState, and for UI scope **UI State Stages**: one row per
  `UI_contract.md` Plan stage ID naming the registered components it reuses. A needed component
  that is not registered is added to the design-system Component Registry with approval first.
- Classify each verification item as maintained regression or ephemeral exploration; temporary
  WireMock/device exploration belongs to `exploratory-qa` with `agent-device`, never to an
  `androidTest` class or CI dependency.

### 2. Sliced lane — Slices, Verification Strategy, platform contract

- **Vertical slices** (`## Slices`, one row per `intent.md` user story): each must pass the test
  "After this slice ships alone, a user can observe <delta> through the existing entry point
  <screen or action already in the app>." Merge any horizontal slice into the story that first makes
  it user-visible. Order by priority; put the riskiest foundation first only when it is itself vertical.
  - **Visual verification** is Yes on exactly one slice, the last one that affects UI; it owns the
    conformance review of every `UI_contract.md` state.
  - **Journey required** is Yes when any AC of the slice crosses a destination, back stack, saved
    state, recreation, or post-return persistence boundary; `NAV: Required` needs at least one Yes.
- **Verification Strategy**:
  - `### Rule Verification` maps every `Required` rule to tests, checks, or review evidence.
  - `### Acceptance Coverage` lists every ADDED/MODIFIED `FR-###`/`AC-###` and every `SC-###`
    exactly once: its user story and test layer, or `Out of scope — <reason>`. Each In scope
    `AC-###` gets one primary automated test in its slice; a fallback, error, boundary, or
    compatibility outcome gets its own AC.
  - Each affected API endpoint is verified by at least one integration test using a shared JSON
    scenario; say so in the coverage row's layer.
  - Name no test files, methods, or commands here.
- **Platform Capability & Environment Contract**: `- **Platform-bound**: No — <reason>`, or for a
  platform-bound change the [`platform.md`](../../../harness/templates/implementation-plan-fragments/platform.md)
  fragment: real boundary test IDs and files, a `Real boundary signal` that is a case-insensitive
  `grep -E` pattern of identifiers in each real-boundary test source (for example
  `MainActivity|GLOBAL_ACTION_BACK`, never a sentence), and the Platform Capability Matrix.

### 3. Sliced lane — `tasks.md`

Follow [`tasks-template.md`](../../../harness/templates/tasks-template.md): one `## US-n — <title>`
section per slice, in the Slices order; outcome tasks `- [ ] T### [RULE] <outcome> (AC-###)` with no
file paths. Shared prerequisites go in the first slice, final checks (quality gates, Product
Document Update) in the last. `tasks.md` is not approved; tasks may be re-split while the approved
scope stays the same.

### 2–3. Single-change plan — `test-plan.md`

Follow the template exactly. The plan holds planned procedures only — results go to the summary.

- **Rule Applicability Test Mapping** links `implementation-plan.md#rule-applicability` and maps
  every `Required` row to tests, checks, or review evidence.
- **Acceptance Test Cases**: one flat table (`TC-01`…), exactly one primary automated test per
  `AC-###`. Every row names the layer, the real test file and method, shared scenario
  (`sharedContracts/test-scenarios/…` or `N/A — no API`), assertions, and an exact scoped command.
- **NAV Required**: declare the real instrumented journey in `## Production Journey Boundary`.
- **UI scope**: `## UI State Verification` — one review-capture method (rendered at the state's
  Viewport, i.e. the Pen frame size and density) and one structural-check method per UI state.
  No screenshot golden, `TC-*-VIS` row, or golden verification command. Android review captures
  may use the Roborazzi record flag required by the platform `ui-verification` skill; these
  temporary captures are for conformance review, not screenshot goldens.

### 4. Analyze

```bash
bash harness/scripts/check-stage-artifacts.sh --platform <android|ios> harness-planning analyze .scratch/<YYYY-MM-DD>-<feature-id>
```

(`bug-fixing analyze` for bugs.) Fix every inconsistency at its source: a requirement gap returns to
`feature-specification`; a design gap returns to UX Design; plan and test gaps are fixed here.
The passing `analyze` gate records the stage; add its evidence in `summary.md`.

## Approval — ⛔ MANDATORY STOP

Present the package and wait for explicit approval. Do not create or edit source files before it.

- **One story**: one review covers `intent.md`, the `specs/` deltas, the visual design
  (UI scope), and `implementation-plan.md` (Slices, Verification Strategy, platform contract);
  `tasks.md` is shown but not approved.
- **Two or more stories**: the specification was approved earlier; this review covers
  `implementation-plan.md` (Slices, Verification Strategy, platform contract); `tasks.md` is shown
  but not approved.
- **Single-change plan** (bug fix, API update): its workflow names what the review covers.

Feedback routing: visual feedback → UX Design (design artifacts only); behavior, scope, data,
navigation, or state-inventory changes → `feature-specification`; plan-only feedback stays here.

On approval:

1. Set the `intent.md` **Status** to `Approved — <user>, <YYYY-MM-DD>` (one story, single-change plan) and record
   each artifact's SHA-256 in Product Requirements (`python3 harness/scripts/tests/change_fixture.py
   "$FEATURE_DIR"` prints the rows); set the plan **Status**. These Status lines and hashes are the
   approval record; write no separate approval file.
2. Move the tracker and run `bash harness/scripts/check-feature-lifecycle.sh`:
   - **Feature**: `Awaiting implementation approval`, then stop. The generator picks up the
     row, moves it to `In Progress`, and starts the first slice without receipts
     (`python3 harness/scripts/lib/slice_plan.py status "$FEATURE_DIR"`). Do not set
     `In Progress` yourself.
3. Run the post-approval gate:
   `bash harness/scripts/check-stage-artifacts.sh --platform <android|ios> <workflow> implementation-plan .scratch/<YYYY-MM-DD>-<feature-id>`.

**APPROVED →** a single-change plan continues in its own workflow. A feature ends the session: tell the user
to start the generator (`bash harness/scripts/<agent>-harness-generator.sh`, the scheduled
launcher, or "Read `.agents/workflows/sliced-lane-generator.md`").
