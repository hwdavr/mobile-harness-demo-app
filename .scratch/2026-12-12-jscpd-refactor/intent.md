# jscpd-refactor — Reduce reported duplication

**Mode**: rigorous
**Kind**: refactor
**Author**: user
**Status**: Archived — 2026-12-12; scope amendment approved — 2026-12-13
**Input**: "Start to fix the issue for jscpd report using harness router skill."
**UI scope**: Yes — Android onboarding, restoring, Home, Folders, Settings and item-action surfaces; iOS Home and Folders surfaces, including item-action sheets and affected review previews.

## Problem

The Android and iOS duplication reports identify repeated repository, presentation, UI and preview code. Repetition can make future maintenance inconsistent. Some matches, such as import lists, do not by themselves establish duplicated behavior.

## Proposed Outcome

Address all actionable UI and non-UI findings in both supplied reports while preserving existing product behavior, appearance, accessibility and security. Give every baseline pair a traceable disposition with a reason; do not force unrelated code together merely to remove a match.

**Success criteria**

- **SC-001**: Every pair in the supplied Android (32 pairs) and iOS (39 pairs) reports has a traceable disposition: addressed, or retained with a specific reason it is not actionable. A deferred actionable finding prevents completion of this scope.
- **SC-002**: Each addressed finding is absent as the same duplicated fragment in a fresh, equivalently configured report, or the report and review explicitly explain any remaining match. No suppression, exclusion, or threshold change is used to claim improvement.
- **SC-003**: Existing behavior and visual appearance for affected authenticated requests, note and folder operations, screens and presentation states remain unchanged, including success, failure, session change and retry outcomes.
- **SC-004**: Each platform's applicable regression, UI conformance and quality gates pass with executed evidence; missing evidence is not a pass. UI conformance covers the affected states against approved references with user review.

## Affected Users and Systems

- **Users**: People using notes and folders on Android and iOS; maintainers of both apps.
- **Systems**: authenticated note and folder requests, Home and Folders, item actions.

| Capability | Delta file | Change |
|---|---|---|
| authentication, note-management, folders-and-collections, home-tab, folders-tab, note-sharing | None | Behavior-preserving refactor; existing requirements remain authoritative. |

## User Scenarios

### US-1 — Preserve protected note operations (Priority: P1)

A signed-in person loads and changes notes and folders, including when a request needs session recovery. Reported actionable repetition in request and repository handling is reduced while the existing outcomes are preserved.

**Why this priority**: Session isolation and data changes are security-sensitive.
**Independent Test**: Exercise affected operations with successful, failed, rejected, renewed and changed sessions on each affected platform and compare report dispositions.
**Requirements**: authentication.md#FR-003, authentication.md#FR-006, authentication.md#FR-007, note-management.md#FR-004, folders-tab.md#FR-006, folders-tab.md#FR-011, intent.md#SC-001, intent.md#SC-002, intent.md#SC-003, intent.md#SC-004

### US-2 — Preserve presentation outcomes (Priority: P1)

A person continues to use Home, Folders and item actions with the same content, states, accessibility and interactions while actionable repeated presentation logic is reduced. Actionable repeated UI views and review previews are included, preserving their distinct states and appearance.

**Why this priority**: These are existing, frequently used journeys.
**Independent Test**: Verify affected rendered states and actions, including loading, failure and session changes, and compare report dispositions on both platforms; review conformance to approved references.
**Requirements**: home-tab.md#FR-007, home-tab.md#FR-008, home-tab.md#FR-009, folders-tab.md#FR-006, folders-tab.md#FR-008, folders-tab.md#FR-010, note-sharing.md#FR-005 (limited to affected read-only item-action behavior in AC-023/024), intent.md#SC-001, intent.md#SC-002, intent.md#SC-003, intent.md#SC-004

**Scope qualification**: Note Sharing AC-014/015 (Home Shared filter) and AC-016 (editor access controls) are pre-existing product gaps. They remain separate follow-up requirements and are not implementation or acceptance claims for this behavior-preserving refactor.

## Key Entities

- **Session**: the active account and credentials; stale results must never affect a replacement session.
- **Note and folder**: account-scoped items displayed and modified through existing journeys.
- **Report finding**: a pair of matching source fragments in the supplied baseline reports, with an evidence-backed disposition.

## Constraints

- Preserve existing API contracts, privacy, session isolation, user-visible states, accessibility and behavior. No product behavior or visual change is intended.
- Use the supplied reports as the baseline, not a percentage alone; retain report configuration for comparison.
- Treat import-only matches as non-actionable when their only commonality is necessary imports; distinguish repeated fixtures that serve distinct review states from removable repetition. Explain each decision.
- The security and concurrency exposure in request/session handling makes the route rigorous. UI source changes require design reference reuse and conformance verification for affected states.

**Out of scope**

- New product behavior, new design states, visual changes, contract changes, unrelated cleanup, and changes to report thresholds or exclusions.
- Note Sharing FR-005 AC-014/015 Home Shared filtering and AC-016 editor access behavior. These remain separate follow-up gaps; this change neither implements them nor claims them as verified.

**Assumptions**

| # | Assumption | Risk if wrong |
|---|---|---|
| A1 | The supplied reports represent the intended baseline, rather than a later run. | New findings would need separate scope reconciliation. |

## Product Decisions

| Decision | Chosen | Alternatives considered | Reason |
|---|---|---|---|
| Scope | All actionable UI and non-UI findings on both platforms | Non-UI findings only | User expanded the revised scope to include UI findings. |
| Product behavior | Preserve it | Change journeys or visuals | Refactoring is the requested outcome. |
| Note Sharing FR-005 scope | Verify only the affected read-only action behavior in AC-023/024; leave AC-014/015 and AC-016 as separate follow-up gaps | Implement the Home Shared filter and editor behavior in this change | The user approved preserving the refactor scope and leaving the pre-existing gaps for follow-up (2026-12-13). |

## Baseline Scope Inventory

Pair numbers refer to the ordered `duplicates` arrays in the supplied reports, not new findings. This is scope classification, not a claim that each pair is actionable. Disposition of every in-scope pair remains required.

- Android non-UI candidates: 1–2 (repositories), 25–28 (presentation/ViewModels). UI candidates: 3–24, 29–32 (views, including import-only matches).
- iOS non-UI candidates: 1–3 (repositories and service), 4 (domain), 36–38 (presentation/ViewModels). UI candidates: 5–35 (review previews), 39 (views).
- Import-only or incidental matches may be retained with a specific reason when verified; actionable UI and non-UI matches must be addressed. Preserve distinct review fixtures where they serve different states.

## Open Questions

None.

## Clarifications

### Session 2026-12-12

- Q: Does “start to fix” mean address all actionable reported clones in both platforms as a behavior-preserving program, or begin with duplicated repository/network handling and leave other findings for later? → A: “Plan all actionable findings on both platforms. Proceed with specification, grouping distinct regression outcomes and classifying import-only or non-actionable matches without suppressions.”

- Q: What is the scope of the first implementation plan? → A: Non-UI refactors on both platforms; retain UI findings for follow-up. The prior broader specification approval does not approve this revised specification.

- Q: Should the revised scope include UI findings? → A: Include UI and non-UI changes on both platforms, preserving behavior and visuals, with exactly two user stories. The prior specification approvals do not approve this revision.

### Session 2026-12-13

- Q: How should the pre-existing Note Sharing FR-005 mismatch be handled in this behavior-preserving refactor? → A: Amend the contract to leave AC-014/015 (Home Shared filter) and AC-016 (editor access behavior) as separate follow-up gaps; do not expand this refactor to implement them.

## Review Checklist

- [x] No open questions remain here or in specs.
- [x] The capability table matches the absence of behavior deltas.
- [x] Every story lists its requirements.
- [x] UI scope is Yes because UI refactoring can affect rendered appearance and states, even though no change is intended.
- [x] Success criteria are measurable.
- [x] Scope and assumptions are explicit.

## Preliminary Rule Applicability

The implementation plan owns the canonical decisions and evidence. Reconcile again against actual selected changes.

| Rule ID | Preliminary decision | Rationale |
|---|---|---|
| ARCH | Required | Both app layers may be refactored. |
| IMPL | Required | Production refactor. |
| TEST | Required | Regression evidence on both platforms. |
| SUI | Required | UI views and review previews are in scope; rendered behavior and appearance must be preserved. |
| L10N | Not applicable — no copy, dynamic format, plural, or accessibility label changes. | Preserve existing outputs. |
| NAV | Not applicable — no route, destination or back-stack change intended. | Reassess if diff triggers. |
| API | Required | Request handling may touch error and transport contracts; preserve them. |
| OBS | Required | Network, asynchronous and error boundaries are in scope. |
| ANL | Not applicable — analytics: none. | No events proposed. |
| SEC | Required | Authenticated requests, session renewal and network handling. |
