# home-note-options — Home note options

**Mode**: standard
**Status**: Archived — 2026-12-07
**Platforms**: android, ios
**Input**: "Use /harness-router, implement the bottom sheet at home for the note options"; "Exclude the api integration first, just do UI part"
**Design source**: `UX/NotesApp.fig` nodes `0:5691`, `0:5739`; approved `UI_contract.md`

## Intent
Allow users to open and dismiss a Home note options sheet. Show the four requested options disabled while their behavior is deferred.

## Mode Reason
Standard: a new visible sheet state needs a design reference. Network mutations are excluded. The earlier rigorous proposal was unapproved and is superseded.

## Scope
- In: note card options entry, modal sheet, selected note title, disabled Add to Favorites, Move to, Rename, Archive, and dismissal on Android and iOS.
- Non-goals: all action behavior, API integration, persistence, archive or delete confirmation and follow-up screens.

## Impact
- **Anchors**: Home note cards, modal sheet, disabled controls, localized labels.
- **Code**: Android `android/app/src/main/java/com/example/notesapp/ui/tabs/screen/HomeScreen.kt`; iOS `ios/NotesTakingAppiOS/Views/Tabs/HomeScreen.swift`. Home note models and session-owned state feed both.
- **Related requirements (must not regress)**: `home-tab.md#AC-011`, AC-012–AC-028; `note-management.md#AC-008`–AC-014; `note-sharing.md#AC-023`. No action mutates data; read-only notes remain protected.
- **Contracts**: `docs/product/design_system.md` Note Action Sheet, empty platform registries; `sharedContracts/openapi.yaml` unchanged; no new route or analytics. New strings need localization.
- **Existing tests**: Android `HomeViewModelTest`, `HomePreviewBoundaryTest`, `AuthenticatedHomeJourneyTest`, `HomeFolderFilterJourneyTest`; iOS `HomeViewModelTests`, `AuthenticatedHomeJourneyTests`. Gap: options presentation and disabled semantics.
- **Platform differences**: Compose and SwiftUI use distinct native modal presentations.
- **Knowledge**: none found — `docs/knowledge/` is absent.

## Acceptance Criteria
- `specs/home-tab.md` — ADDED FR-009 (AC-029).

## Rule Applicability
| Rule ID | Decision | Trigger / reason and planned evidence |
|---|---|---|
| ARCH | Required | UI state and platform boundaries. |
| IMPL | Required | Real opening and dismissal; disabled controls. |
| TEST | Required | UI interaction and regression evidence. |
| SUI | Required | New sheet state; conformance review. |
| L10N | Required | New labels and accessibility strings. |
| NAV | Not applicable — modal overlay, no route. | No navigation graph change. |
| API | Not applicable — no API integration. | No API changes. |
| OBS | Not applicable — no new operations. | No telemetry changes. |
| ANL | Not applicable — no events requested. | No analytics changes. |
| SEC | Not applicable — no network, storage or access boundary change. | No mutation operations. |

## Decisions
User approved the UI-only scope and exact selected-folder design on 2026-12-07 and instructed us to ignore design lint findings for now. The design lint gate remains failed; this is not an assertion that its findings are false positives.
All four actions remain disabled and make no changes; API-backed behavior is deferred. Archive is the requested label.

## Verification
| AC / Rule | Android | iOS | Level |
|---|---|---|---|
| AC-029 | `HomePreviewBoundaryTest.noteOptionsAreDisabledAndDismissWithoutChangingTheCard` | `AuthenticatedHomeJourneyTests.testHomeNoteOptionsAreDisabledAndDismissWithoutMutation` | device UI |
| Related Home criteria | Existing Home tests | Existing Home tests | regression |

- Runtime evidence: sheet conformance review and on-device interaction on both platforms.
- Triggered gates: full-source, build, unit, lint, localization and UI verification.
- Independent review: no — no trigger.

## Open Questions
None.

## Result
- Android: final `assembleDebug testDebugUnitTest ktlintCheck detekt lintDebug` and `check-full-source-rules.sh` exit 0; 165 unit tests in a fresh run. Kover project coverage 83.90%. Emulator `emulator-5554`: final interaction, selected title, disabled actions, bounds and dismissal test exit 0 (1 test). Named review captures and structural checks passed.
- iOS: final `xcodebuild test -enableCodeCoverage YES` exit 0 (57 Swift tests and 88 UI tests); project-owned coverage 88.21%. Initial coverage check excluding absent Auth0 failed; rerun without that exclusion passed. Final selected-title and structural XCUITests exit 0 (2 tests) on iPhone 16e `FCD67129-0FD4-411B-A8D5-81D9C8889A31`; SwiftLint and full-source rules exit 0. Named Swiftshot captures passed.
- Baseline RED was performed retrospectively on isolated pre-change revisions and failed because the control was absent, then final GREEN passed on both devices. It did not precede implementation. Logs: `evidence/logs/`. Both current apps were installed by the final device tests.
- User approved both visual states, existing card height, iOS native sheet inset, and the custom iOS indicator exception. User directed design lint findings to be ignored; their design lint check remains failed. Conformance validators pass for both platforms.
- Review: self-review — 0 blocking findings; API behavior remains deferred and all four rows are disabled. See `code_review.md` and `test_review.md`.
- Self-check: pass.
