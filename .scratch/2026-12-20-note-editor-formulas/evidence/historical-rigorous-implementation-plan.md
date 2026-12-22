# Implementation Plan — Inline formulas

**Feature ID**: `note-editor-formulas`
**Workspace**: `.scratch/2026-12-20-note-editor-formulas/`
**Workflow**: harness-planning
**Lane**: sliced
**Date**: 2026-12-21
**Status**: Approved — user, 2026-12-21

## Product Requirements

| Artifact | Capability file | Requirement IDs | Approved SHA-256 | Approved by / date |
|---|---|---|---|---|
| `intent.md` | — | SC-001, SC-002, SC-003 | `d1d08e49a367457fa3b2290e197670275bfafaa99980d5b8a2687d8b8e73f20e` | user, 2026-12-21 |
| `specs/note-editor.md` | `docs/product/requirements/note-editor.md` | ADDED FR-028; MODIFIED FR-005, FR-017, FR-019 | `af21a9ec66fdacedcd45981069fd4be1e3e01775f2bb961857a617a8a8ae09d6` | user, 2026-12-21 |

## Summary

Extend the native rich-text editor with atomic inline formula elements whose source and original payload remain durable across save, sync, history and encrypted draft recovery. Use a shared validated language policy and native rendering candidates, subject to the go/no-go checks below; unsupported preserved elements use the approved editable fallback.

## Technical Context

- **Platforms in scope**: Android and iOS
- **Language/Version**: Kotlin, Java 17; Swift, Xcode 16+
- **Primary dependencies**: Compose, Room, Hilt; SwiftUI, SwiftData; candidate AndroidMath and iosMath revisions in `evidence/renderer-assessment.md`, contingent on checks below.
- **Storage**: version-1 note content and existing encrypted account-isolated drafts; extend payload losslessly, no schema migration assumed.
- **Network/API**: existing note content transport; no endpoint changes.
- **Testing**: maintained unit, integration and device UI regression on both; ephemeral feasibility exploration separately recorded.
- **Target platform**: Android minSdk 29 target 34; iOS 18+.
- **Constraints**: offline, accessible, bounded untrusted input, lossless preservation, no new WebView or network.
- **Unknowns**: candidate parity, resource limits, licenses and native feasibility are explicit go/no-go checks in Phase 0, not established results.

## Rule Applicability

| Rule ID | Rule document | Decision | Feature-specific trigger or reason | Planned work and evidence |
|---|---|---|---|---|
| ARCH | `android-architecture.md` / `ios-architecture.md` | Required | domain and presentation boundaries | Review ownership and model tests |
| IMPL | `implementation-rules.md` | Required | real editing and preservation | Exercise behavior and failure paths |
| TEST | `testing-strategy.md` | Required | feature regression | Unit, integration and runtime checks |
| SUI | `compose-rules.md` / `swiftui-rules.md` | Required | editor and keyboard UI | Conformance and accessibility |
| L10N | `localization-rules.md` | Required | new messages and labels | Resources and locale checks |
| NAV | `navigation-rules.md` | Not applicable — no route or back-stack change | existing sheet and editor | Preserve existing navigation |
| API | `api-contract-rules.md` | Not applicable — no endpoint or DTO contract change | existing content field | Cross-platform round trip |
| OBS | `observability.md` | Required | save and failure recovery | Existing structured logging; no note content |
| ANL | `analytics-rules.md` | Not applicable — analytics: none | no approved events | No events added |
| SEC | `android-security.md` / `ios-security.md` | Required | untrusted formulas, SDK, encrypted drafts | Limits, license review, privacy and security tests |

## Phase 0 — Research

| Unknown | Decision | Rationale | Alternatives considered |
|---|---|---|---|
| Renderer and grammar parity | Start with pinned candidates in `evidence/renderer-assessment.md`, Android error-reporting parser; maintain a shared versioned grammar and semantic corpus. Require both required examples, reject whole control words `\ll` and `\gg`, prove semantic equivalence for each admitted construct including `\diamond` and `\therefore`. | Parsing alone is insufficient; broadest practical common support is approved. | Other native renderer or corrected mapping if candidates fail; never silently exclude additional syntax. |
| Feasibility | Before integration establish real-device inline attachment, horizontal scrolling, focus, accessibility, offline behavior on both platforms. | Parser probes are not mobile runtime evidence. | Another native approach; if no viable broad support, stop and return to user for scope decision. |
| Resource limits | Measure source size, nesting, time and memory on actual supported devices; set documented limits with usability evidence and exercise adversarial inputs. | Bounds are not established by existing probes. | Unbounded rendering rejected. |
| Licensing | Inventory pinned libraries, transitive native code and fonts and notices; resolve incompatible terms before integration. | Project MIT alone is insufficient. | Alternative dependencies if inventory fails. |

All checks above are planned, not passes. Existing unsupported formulas retain original payload and approved unavailable fallback on any validation or rendering failure; new invalid input remains in the sheet. A failed approach blocks release and returns to planning; a limitation that would narrow approved broad support requires a user scope decision.

## Phase 1 — Design

### Project Structure

| Layer | Files affected | Change type |
|---|---|---|
| UI | `android/app/src/main/java/com/example/notesapp/ui/editor/screen/EditorScreen.kt`, `EditorFormatRow.kt`; `ios/NotesTakingAppiOS/Views/Editor/EditorScreen.swift`, `EditorFormatRow.swift`, `FormattedTextView.swift` | modify; native formula view/sheet added as needed |
| Presentation | `android/app/src/main/java/com/example/notesapp/ui/editor/viewmodel/EditorViewModel.kt`; `ios/NotesTakingAppiOS/ViewModels/EditorViewModel.swift`, `EditorViewModel+Formatting.swift` | modify |
| Domain | `android/app/src/main/java/com/example/notesapp/domain/notes/editor/EditorNote.kt`; `ios/NotesTakingAppiOS/Domain/Notes/Richtext/StyledText.swift`, `StyledText+Edit.swift`, `EditHistory.swift` | modify and add formula policy |
| Data | `android/app/src/main/java/com/example/notesapp/data/notes/mapper/NoteContentJsonCodec.kt`, `data/notes/local/editor/DraftSyncJson.kt`; `ios/NotesTakingAppiOS/Data/Notes/Local/EditorDraftStore.swift`, `DefaultEditorNoteRepository.swift` | modify |
| Navigation | existing editor route | no change |
| Test infrastructure | `sharedContracts/test-scenarios/` | add shared corpus and preservation fixtures |
| Tests | Android and iOS unit, integration and device test targets | add or modify coverage during Test stage |

File inventory is provisional pending feasibility, and no implementation is authorized by this draft.

### Data Model & Persistence

Store each recognized formula as one atomic element with source and preserved original fields. Round-trip unknown formula payload unchanged through surrounding edits and drafts, explicit deletion and undo; retain existing document-level protection for unsafe unknown structures. Rendered output is disposable. Preserve paragraph identities; never rewrite on open. Assess existing draft serialization before selecting any migration; encrypted account isolation remains mandatory.

### API Contract Changes

- **Classification**: none
- **Force update required**: no
- **OpenAPI status**: existing content field in `sharedContracts/openapi.yaml`; no change.
- **Shared JSON scenarios**: add/reuse formula round-trip and lossless fallback cases under `sharedContracts/test-scenarios/`.

### UiState Design

Immutable editor state carries current selection, access and history plus sheet mode, source, validation and render availability. Cancel restores selection and original element; valid confirmation is one history action. Unsupported preserved formula displays accessible source without edit action; read-only and conflict guards disable changes.

### UI State Stages

| Stage ID | Reused registered components | Implementation |
|---|---|---|
| UI-01 | None — no registered shared component applies | Approved formula state and accessibility semantics |
| UI-02 | `Sheet cancel button` | Approved formula state and accessibility semantics |
| UI-03 | `Sheet cancel button` | Approved formula state and accessibility semantics |
| UI-04 | `Sheet cancel button` | Approved formula state and accessibility semantics |
| UI-05 | `Sheet cancel button` | Approved formula state and accessibility semantics |
| UI-06 | None — no registered shared component applies | Approved formula state and accessibility semantics |
| UI-07 | None — no registered shared component applies | Approved formula state and accessibility semantics |
| UI-09 | None — no registered shared component applies | Approved formula state and accessibility semantics |
| UI-10 | None — no registered shared component applies | Approved formula state and accessibility semantics |
| UI-11 | None — no registered shared component applies | Approved formula state and accessibility semantics |
| UI-12 | None — no registered shared component applies | Approved formula state and accessibility semantics |

## Slices

| Slice | Title | Priority | Depends on | Independent test | Affects UI | Visual verification | Journey required | Journey reason |
|---|---|---|---|---|---|---|---|---|
| US-1 | Compose inline formulas | 1 | none | Insert, edit, save, reopen, recover and read on both platforms | Yes | Yes | Yes | Save, reopening and draft recovery cross lifecycle boundaries |

## Verification Strategy

### Rule Verification

| Required Rule ID | Planned verification |
|---|---|
| ARCH | Review layer ownership and dependency boundaries; domain tests |
| IMPL | Exercise all actual actions and error paths |
| TEST | Maintained unit, integration, UI and platform boundary tests and coverage gates |
| SUI | All approved state captures, structure and conformance review, real keyboard and accessibility |
| L10N | Resource checks and device accessibility labels |
| OBS | Review recovery logging for structured, private diagnostics |
| SEC | License and dependency inventory, offline and adversarial bounds, account isolation and no sensitive logs; independent security review |

### Acceptance Coverage

| Source requirement | Capability file | Requirement summary | User story | Test layer | Handling |
|---|---|---|---|---|---|
| FR-028 | `note-editor.md` | Preserve inline formulas | US-1 | Android and iOS integration | In scope |
| AC-110 | `note-editor.md` | Save and cross-platform reopen | US-1 | Android and iOS integration | In scope |
| AC-111 | `note-editor.md` | Recover a draft | US-1 | Android and iOS integration | In scope |
| AC-112 | `note-editor.md` | Read-only formula | US-1 | Android and iOS UI automation | In scope |
| AC-113 | `note-editor.md` | Unsupported expression | US-1 | Android and iOS integration | In scope |
| FR-005 | `note-editor.md` | Insert and edit formulas | US-1 | Android and iOS integration | In scope |
| AC-005 | `note-editor.md` | Insert and edit formulas | US-1 | Android and iOS UI automation | In scope |
| AC-114 | `note-editor.md` | Invalid or empty source | US-1 | Android and iOS integration | In scope |
| AC-115 | `note-editor.md` | Cancel | US-1 | Android and iOS integration | In scope |
| AC-116 | `note-editor.md` | Atomic edit and history | US-1 | Android and iOS integration | In scope |
| AC-117 | `note-editor.md` | Common syntax | US-1 | Android and iOS integration | In scope |
| AC-118 | `note-editor.md` | Wide formula | US-1 | Android and iOS UI automation | In scope |
| AC-119 | `note-editor.md` | Excluded commands | US-1 | Android and iOS integration | In scope |
| FR-017 | `note-editor.md` | Protect unsupported content and limit the toolbar actions | US-1 | Android and iOS integration | In scope |
| AC-028 | `note-editor.md` | Unsupported document | US-1 | Android and iOS integration | In scope |
| AC-029 | `note-editor.md` | Toolbar actions | US-1 | Android and iOS integration | In scope |
| AC-030 | `note-editor.md` | Keyboard | US-1 | Android and iOS UI automation | In scope |
| AC-040 | `note-editor.md` | Edit supported content | US-1 | Android and iOS integration | In scope |
| AC-041 | `note-editor.md` | Save supported content | US-1 | Android and iOS integration | In scope |
| FR-019 | `note-editor.md` | Open the text-format row | US-1 | Android and iOS integration | In scope |
| AC-058 | `note-editor.md` | Open the row | US-1 | Android and iOS UI automation | In scope |
| AC-059 | `note-editor.md` | Link stays disabled | US-1 | Android and iOS UI automation | In scope |
| AC-060 | `note-editor.md` | Controls keep focus | US-1 | Android and iOS UI automation | In scope |
| AC-061 | `note-editor.md` | Collapse | US-1 | Android and iOS UI automation | In scope |
| AC-062 | `note-editor.md` | Row follows access | US-1 | Android and iOS UI automation | In scope |
| SC-001 | `intent.md` | Compose and revise | US-1 | Android and iOS integration | In scope |
| SC-002 | `intent.md` | Reject invalid input | US-1 | Android and iOS integration | In scope |
| SC-003 | `intent.md` | Preserve source | US-1 | Android and iOS integration | In scope |

Each in-scope AC has one primary maintained automated test per platform in the indicated layer; regressions in the intent impact list remain covered, including format, save, access, conflict, account switching, export compatibility and previews. Device exploration is ephemeral and cannot replace maintained tests. No screenshot golden is used.

## Platform Capability & Environment Contract

- **Platform-bound**: Yes — native text input, rendering, keyboard, accessibility and lifecycle on both platforms.
- **Real boundary tests**: TC-US-1-PLATFORM
- **Real boundary signal**: `MainActivity|XCUIApplication`

### Platform Capability Matrix

- Platform: Android; boundary: native editor, IME and rendering runtime
- Minimum API: 29; Target API: 34
- Single resource owner: editor screen and native text input bridge

#### Runtime Matrix

| Runtime/API | Capability under test | Required behavior | Version-specific reason | Test ID | Status |
|---|---|---|---|---|---|
| API 34 | native input and render | real keyboard, formula placement and recovery | — | TC-US-1-PLATFORM | Planned |

#### Unsupported Environment Policy

- Policy: `fail_loudly`. Missing device or service blocks the slice, never passes by skipping.
- Explicit fallback for an API that is genuinely unsupported: none assumed; preserved unsupported formula fallback is tested separately.

- Platform: iOS; boundary: native editor, keyboard and rendering runtime
- Minimum API: iOS 18; Target API: iOS 18 SDK or configured target
- Single resource owner: editor screen and native text input bridge

#### Runtime Matrix

| Runtime/API | Capability under test | Required behavior | Version-specific reason | Test ID | Status |
|---|---|---|---|---|---|
| iOS 18 | native input and render | real keyboard, formula placement and recovery | — | TC-US-1-PLATFORM | Planned |

#### Unsupported Environment Policy

- Policy: `fail_loudly`. Missing device or service blocks the slice, never passes by skipping.
- Explicit fallback for an API that is genuinely unsupported: none assumed; preserved unsupported formula fallback is tested separately.

## Risks & Migration Notes

1. Parser acceptance may hide semantic differences; parity corpus and independent comparison gate each admitted construct.
2. Original content and encrypted drafts may be corrupted by conversion; round-trip, account isolation and failure recovery checks gate release.
3. Candidate licenses or native layout may fail; stop and find an equivalent approach or return for a scope decision.

## Explicit Assumptions

1. Existing note content transport can carry the formula representation without API changes; verify compatibility before integration.
2. Predecessor formatting review remains pending and its behavior must be verified before relying on it.
