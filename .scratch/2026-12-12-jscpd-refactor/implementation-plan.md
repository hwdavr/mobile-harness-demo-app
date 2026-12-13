# Implementation Plan — Reduce reported duplication

**Feature ID**: `jscpd-refactor`
**Workspace**: `.scratch/2026-12-12-jscpd-refactor/`
**Workflow**: harness-planning
**Lane**: sliced
**Date**: 2026-12-12
**Status**: Approved — user, 2026-12-12; scope amendment approved — user, 2026-12-13

## Product Requirements

| Artifact | Capability file | Requirement IDs | Approved SHA-256 | Approved by / date |
|---|---|---|---|---|
| `intent.md` | — | SC-001; SC-002; SC-003; SC-004 | N/A — rigorous refactor | user, 2026-12-12; scope amendment, user 2026-12-13 |

Existing capabilities: `docs/product/requirements/authentication.md`, `docs/product/requirements/note-management.md`, `docs/product/requirements/folders-tab.md`, `docs/product/requirements/home-tab.md`, `docs/product/requirements/note-sharing.md`, `docs/product/requirements/folders-and-collections.md`.

### Approved scope amendment — 2026-12-13

The user approved keeping Note Sharing FR-005 AC-014/015 (Home Shared filtering) and AC-016 (editor access controls) as separate follow-up gaps. This refactor preserves current behavior and makes no implementation or verification claim for those outcomes. Note Sharing FR-005 is referenced here only for the affected read-only item-action behavior in AC-023/024. The existing capability requirements remain unchanged for follow-up work.

## Summary

Reduce actionable duplicated request, presentation, UI, and preview code on Android and iOS. Preserve existing outcomes, screen appearance, accessibility, and session isolation. Classify every baseline report pair and rerun reports with the same configuration.

## Technical Context

- **Platforms in scope**: Android and iOS
- **Language/Version**: Kotlin with Java 17; Swift with Xcode 16+
- **Primary dependencies**: Compose, Hilt, SwiftUI, URLSession; no new dependency
- **Storage**: No persistence change
- **Network/API**: Existing note and folder APIs; no endpoint change
- **Testing**: Existing unit, integration, device journey, structure, and review captures, with new regression coverage only for critical gaps
- **Target platform**: Android minSdk 24 / targetSdk 34; iOS 18+
- **Constraints**: Session isolation, error mapping, accessibility, and visuals preserved
- **Unknowns**: None

## Rule Applicability

| Rule ID | Rule document | Decision | Feature-specific trigger or reason | Planned work and evidence |
|---|---|---|---|---|
| ARCH | `android-architecture.md` / `ios-architecture.md` | Required | Data and UI layers | Layer review and source gates |
| IMPL | `implementation-rules.md` | Required | Production refactor | Review real branches and callbacks |
| TEST | `testing-strategy.md` | Required | Both platforms | Regression and quality evidence |
| SUI | `compose-rules.md` / `swiftui-rules.md` | Required | Views and previews | Critical state conformance review |
| L10N | `localization-rules.md` | Not applicable — no copy or accessibility label changes | Preserve existing resources | Review diff |
| NAV | `navigation-rules.md` | Not applicable — no route or back-stack changes | Existing entry points | Review diff |
| API | `api-contract-rules.md` | Required | Request and error handling | Contract and integration evidence |
| OBS | `observability.md` | Required | Async recovery and error boundaries | Review logging and failure outcomes |
| ANL | `analytics-rules.md` | Not applicable — analytics: none | No events | Review diff |
| SEC | `android-security.md` / `ios-security.md` | Required | Credentials and session recovery | Session isolation and security review |

## Phase 0 — Research

No unknowns. Retain distinct preview fixtures and avoid merging unrelated operations solely to change duplication metrics.

## Phase 1 — Design

### Project Structure

| Layer | Files affected | Change type |
|---|---|---|
| UI | `android/app/src/main/java/com/example/notesapp/ui/folders/screen/FoldersSheets.kt`, `android/app/src/main/java/com/example/notesapp/ui/items/screen/ItemActions.kt`, `android/app/src/main/java/com/example/notesapp/ui/tabs/screen/SettingsScreen.kt`, `ios/NotesTakingAppiOS/Views/Tabs/FoldersSheets.swift`, `ios/NotesTakingAppiOS/Views/Tabs/ItemActionSheets.swift`, `ios/NotesTakingAppiOS/ReviewPreviews/` | modify actionable clones |
| Presentation | Android and iOS Home and Folders ViewModels | modify actionable clones |
| Domain | iOS session and note title models | inspect match, retain when semantics differ |
| Data | Android repositories; iOS collections, item actions, note title repositories and NotesService | modify actionable clones |
| Navigation | None | no change |
| Test infrastructure | Existing review fixtures | reuse and consolidate only equivalent setup |
| Tests | Existing regression suites | reuse; add critical gap coverage as needed |

### Data Model & Persistence

No persistence change.

### API Contract Changes

- **Classification**: none
- **Force update required**: no
- **OpenAPI status**: unchanged in `sharedContracts/openapi.yaml`
- **Shared JSON scenarios**: reuse applicable protected request and note/folder scenarios, add missing scenario only for a coverage gap.

### UiState Design

Keep existing state representations, transitions, and values for loading, content, empty, error, retry and authentication.

### UI State Stages

| Stage ID | Reused registered components | Implementation |
|---|---|---|
| UI-007 | None — platform registries empty | Preserve folder-border-populated appearance and controls |
| UI-017 | None — platform registries empty | Preserve folders-tree-ready appearance and controls |
| UI-022 | None — platform registries empty | Preserve folders-add-name-folder appearance and controls |
| UI-024 | None — platform registries empty | Preserve folders-add-name-failed appearance and controls |
| UI-027 | None — platform registries empty | Preserve folders-folder-actions-enabled appearance and controls |
| UI-031 | None — platform registries empty | Preserve folders-rename-failed appearance and controls |
| UI-040 | None — platform registries empty | Preserve home-rename-sheet appearance and controls |
| UI-048 | None — platform registries empty | Preserve folders-search-idle appearance and controls |
| UI-058 | None — platform registries empty | Preserve signed-in-account appearance and controls |

## Slices

| Slice | Title | Priority | Depends on | Independent test | Affects UI | Visual verification | Journey required | Journey reason |
|---|---|---|---|---|---|---|---|---|
| US-1 | Preserve protected note operations | 1 | none | Exercise success, failure, renewal and session replacement for note and folder requests | No | No | No | Existing operations retain entry points |
| US-2 | Preserve presentation outcomes | 1 | US-1 | Exercise Home and Folders state, actions, accessibility and critical visual samples | Yes | Yes | No | Routes and back stack unchanged |

## Verification Strategy

### Rule Verification

| Required Rule ID | Planned verification |
|---|---|
| ARCH | Platform source checks and independent architectural review |
| IMPL | Diff review and behavior regression |
| TEST | Existing unit, integration, UI, device and quality gates |
| SUI | Approved critical-state conformance review and structural checks on both platforms |
| API | Shared JSON integration scenarios for each affected endpoint and contract review |
| OBS | Failure and recovery outcomes and logging review |
| SEC | Credential rejection, renewal, session replacement and stale result tests; security review |

### Acceptance Coverage

| Source requirement | Capability file | Requirement summary | User story | Test layer | Handling |
|---|---|---|---|---|---|
| SC-001 | `intent.md` | Disposition every baseline pair | US-2 | report comparison and review | In scope |
| SC-002 | `intent.md` | Explain remaining duplicate fragments | US-2 | report comparison and review | In scope |
| SC-003 | `intent.md` | Preserve behavior and appearance | US-1 | integration, unit, UI | In scope |
| SC-004 | `intent.md` | Execute regression, conformance and quality gates | US-2 | unit, integration, device, UI review | In scope |
| Note Sharing FR-005 AC-014/015/016 | `docs/product/requirements/note-sharing.md` | Home Shared filter and editor access behavior | — | Follow-up | Out of scope by user-approved scope amendment; remain separate gaps, not implementation or acceptance claims here |

## Platform Capability & Environment Contract

- **Platform-bound**: No — existing screen and network refactors do not introduce a new platform capability; device UI and keyboard regression remain required where applicable.

## Risks & Migration Notes

1. Session renewal or stale results can affect a replacement account. Cover failure, renewal, concurrency and session replacement.
2. Shared UI or preview setup can alter a state. Retain fixtures and named previews and review the selected states.
3. Migration/compatibility: None.

## Explicit Assumptions

1. The supplied reports are the baseline; new findings are reconciled separately.
