# Implementation Plan — Sample tab experience

**Feature ID**: `sample-tabs`
**Workspace**: `.scratch/2026-11-30-sample-tabs/`
**Workflow**: harness-planning
**Lane**: single
**Date**: 2026-11-30
**Status**: Approved — user, 2026-11-30

## Product Requirements

| Artifact | Capability file | Requirement IDs | Approved SHA-256 | Approved by / date |
|---|---|---|---|---|
| `intent.md` | — | SC-001, SC-002, SC-003 | `72a44540ece61a21112eb984b42134f888c5dcf6d899ba02467bb946fea3bb47` | user, 2026-11-30 |
| `design.md` | — | — | `fc963c3702fa0766bb7f7ab5f488f0805147c3284f1c640062057d0eef0e8cff` | user, 2026-11-30 |
| `specs/sample-tabs.md` | `docs/product/requirements/sample-tabs.md` | ADDED FR-001, FR-002 | `d79c4569f59f4ceb5e0ac7b27f45472856749c25eacc468fe0da44a4fea22492` | user, 2026-11-30 |

## Summary

Implement an static sample experience matching the existing tab frames as the launch root on both platforms. Only tab selection is interactive; do not provide no-op actions or claim that real note and account functions exist. The onboarding change will later replace this entry point.

## Technical Context

- **Platforms in scope**: Android and iOS.
- **Language/Version**: Kotlin / Java 17; Swift / Xcode 16+.
- **Primary dependencies**: existing Compose and SwiftUI; no new runtime library.
- **Storage**: No persistence change.
- **Network/API**: None.
- **Testing**: unit state tests, production-entry UI journeys, structural checks and review captures.
- **Target platform**: minSdk 24 / targetSdk 34; iOS 18+; emulator and simulator matching contract viewport for conformance.
- **Constraints**: accessibility, localized strings, semantic colors and safe areas; no active secondary actions.
- **Unknowns**: None; runtime availability is a verification prerequisite and failure is not a pass.

## Rule Applicability

| Rule ID | Rule document | Decision | Feature-specific trigger or reason | Planned work and evidence |
|---|---|---|---|---|
| ARCH | `android-architecture.md` / `ios-architecture.md` | Required | Screen state and navigation ownership | Separate state, UI and entry wiring; architecture gate and review. |
| IMPL | `implementation-rules.md` | Required | Sample UI behavior | Implement actual tab selection; static illustrative text only; no no-op actions; source review. |
| TEST | `testing-strategy.md` | Required | New feature | Unit and production-entry UI tests, coverage and gates. |
| SUI | `compose-rules.md` / `swiftui-rules.md` | Required | New screens and controls | Semantic tokens, accessible identifiers, layout and conformance checks. |
| L10N | `localization-rules.md` | Required | User-facing copy | Platform string resources; localization gate. |
| NAV | `navigation-rules.md` | Required | Three primary tabs | Production launch and return journey, registry, instrumented test. |
| API | `api-contract-rules.md` | Not applicable — no API | No endpoint or contract changes | None. |
| OBS | `observability.md` | Not applicable — no async or error boundary | Static local presentation only | None. |
| ANL | `analytics-rules.md` | Not applicable — analytics: none | No events requested | None. |
| SEC | `android-security.md` / `ios-security.md` | Not applicable — no security boundary | No auth, network, URI, storage or permission changes | None. |

## Phase 0 — Research

The existing source uses 390x844 for all three comparison frames. Appropriately sized runtimes must be available for matching conformance review, otherwise record blocked. The existing design differs from the current design-system colors and patterns; user explicitly approved this exception for these three sample tabs on 2026-11-30.

## Phase 1 — Design

### Project Structure

| Layer | Files affected | Change type |
|---|---|---|
| UI | `android/app/src/main/java/com/example/notesapp/ui/sample/screen/SampleHomeScreen.kt`, `SampleFoldersScreen.kt`, `SampleSettingsScreen.kt`, `SampleTabsScreen.kt`; `ios/NotesTakingAppiOS/Views/Sample/HomeScreen.swift`, `FoldersScreen.swift`, `SettingsScreen.swift`, `SampleTabsScreen.swift` | new screens and tabs |
| Presentation | `android/app/src/main/java/com/example/notesapp/ui/sample/viewmodel/SampleTabsViewModel.kt`; `ios/NotesTakingAppiOS/ViewModels/SampleTabsViewModel.swift` | selection state |
| Theme and strings | `android/app/src/main/java/com/example/notesapp/ui/theme/AppColors.kt`, `Theme.kt`, `android/app/src/main/res/values/strings.xml`; `ios/NotesTakingAppiOS/DesignSystem/ThemeColors.swift`, `ios/NotesTakingAppiOS/Localizable.xcstrings` | design-system token and localized copy resources |
| Navigation | `android/app/src/main/java/com/example/notesapp/MainActivity.kt`; `ios/NotesTakingAppiOS/ContentView.swift` | temporary launch root |
| Domain / Data | None | no change |
| Tests | `android/app/src/test/java/com/example/notesapp/ui/sample/SampleTabsViewModelTest.kt`, `android/app/src/androidTest/java/com/example/notesapp/SampleTabsJourneyTest.kt`, capture and structure tests; `ios/NotesTakingAppiOSTests/SampleTabsViewModelTests.swift`, `ios/NotesTakingAppiOSUITests/SampleTabsJourneyTests.swift`, capture and structure tests | new; establish targets if absent |
| Journey registry | `docs/product/journey-registry.yaml` | register both production journeys |

### Data Model & Persistence

Selection is in-memory UI state with three destinations, initially Home. No persistence change.

### API Contract Changes

- **Classification**: none.
- **Force update required**: no.
- **OpenAPI status**: unchanged.
- **Shared JSON scenarios**: N/A — no API.

### UiState Design

Selection is an enum for Home, Folders and Settings with Home initially selected. Each event selects its destination; static sample labels come from localized resources. No loading, error or editable input is in scope.

### UI State Stages

| Stage ID | Reused registered components | Implementation |
|---|---|---|
| UI-01 | None — no registered component applies | Existing Home frame, with its create menu closed; selected Home tab. |
| UI-02 | None — no registered component applies | Existing Folders frame, including collections and tree; selected Folders tab. |
| UI-03 | None — no registered component applies | Existing Settings frame, including promotion and grouped rows; selected Settings tab. |

## Test Strategy

See [test-plan.md](test-plan.md).

## Delivery

Single-lane approval covers the specification, visual design and both plans. The existing source remains unchanged; review the exact existing frames.

## Risks & Migration Notes

1. Planned onboarding also changes the launch root; coordinate integration when it is approved and replace this temporary route.
2. Sample content may be mistaken for real data; keep secondary items non-interactive and treat the experience as temporary.
3. Runtime availability has not been established; unavailable simulator, emulator or matching viewport blocks runtime evidence.

## Explicit Assumptions

1. No existing production behavior is replaced: both entry points currently show a Notes placeholder.
