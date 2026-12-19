# Implementation Plan — Note editor formatting toolbar

**Feature ID**: `note-editor-formatting`
**Workspace**: `.scratch/2026-12-19-note-editor-formatting/`
**Workflow**: harness-planning
**Lane**: sliced
**Date**: 2026-12-19
**Status**: Approved — user, 2026-12-19 (plan, both design-system exceptions and registry rows, promoting the revised fixture in T006, and decisions 1–4 as revised: API 34 and API 24 reduced-motion row on Android with two AVDs to create, one latest runtime on iOS, design approval as the Home reduced-motion exception, equal-split nine-tool rail, `marks: null` read-only); amendment — user, 2026-12-19: Android minSdk raised from 24 to 29, so the API 24 row and the below-26 reduced-motion branch are dropped

## Product Requirements

| Artifact | Capability file | Requirement IDs | Approved SHA-256 | Approved by / date |
|---|---|---|---|---|
| `intent.md` | — | SC-001–SC-011 | `ea1bd602d5532b96680e3503c5e63bfc1bc131b2aa294aed6a42e30b7dfa739d` | user, 2026-12-19 |
| `specs/note-editor.md` | `docs/product/requirements/note-editor.md` | ADDED FR-019–FR-027; MODIFIED FR-001–FR-004, FR-009–FR-012, FR-015, FR-017 | `b8dea331cbc3e03d117e525ef02ee343a691b4e3b36e4fb134b49ceb684b3147` | user, 2026-12-19 |

`intent.md` and `specs/note-editor.md` were approved by the user on 2026-12-19 (re-approved after the title-bar and top-bar status amendment); their hashes are recorded here as of the plan approval on 2026-12-19. Retired within this change: AC-097.

## Summary

Three vertical slices on Android and iOS: **US-1** moves the draft status into the top bar, replaces the loading ring with a shimmering skeleton and extracts one shared shimmer per platform; **US-2** adds the text-format row and the five marks on a framework-free styled-text model, stored as marks on a version-1 document and kept additively in the encrypted local draft; **US-3** adds undo and redo on a bounded delta history. Android keeps Compose BOM 2024.06 and edits through `BasicTextField(TextFieldValue)` with a `VisualTransformation`; iOS (deployment target 18.0) bridges a `UITextView`. Both platforms run the same pure domain model, proven by shared JSON scenarios. Detail: [data-model.md](data-model.md).

## Technical Context

- **Platforms in scope**: Android and iOS.
- **Language/Version**: Android Kotlin 2.0.0, Java 17, Compose BOM 2024.06.00 (unchanged); iOS Swift 5 mode (`SWIFT_VERSION = 5.0`), Xcode 16+, iOS deployment target 18.0.
- **Primary dependencies**: Compose, Hilt, Moshi (Android); SwiftUI, UIKit `UITextView` bridge, CryptoKit (iOS). **No new library** on either platform.
- **Storage**: existing encrypted local draft stores, record gains optional keys only (see `### Data Model & Persistence`); no Room or SwiftData change; no remote change.
- **Network/API**: None. Note content stays an opaque string (see `### API Contract Changes`).
- **Testing**: JVM and Swift Testing unit and integration tests on a framework-free model and the codec; shared JSON scenarios; on-device boundary tests for layout stability, reduced motion, screen-reader events, IME, selection and hardware keys; state-tagged review captures and structural checks.
- **Target platform**: minSdk 29 / targetSdk 34; iOS 18.0; phone portrait 390x844 design viewport; largest text size and right-to-left layouts in scope for the status, skeleton and banner.
- **Constraints**: preserve unsupported content byte for byte; drafts written before this change still load; the 4 MiB (Android record) and 16 MiB (Android container) / 32 MiB (iOS container) draft caps hold with formatting; no note content in logs; local-first, no network change.
- **Unknowns**: None open. Decisions that needed research are recorded in Phase 0 and the choices that are for the user are in `## Decisions for the user`.

## Rule Applicability

All ten rows are decided for the whole change (canonical; Fast and Standard keep these in `intent.md`, rigorous keeps them here). Re-checked after Phase 1: unchanged.

| Rule ID | Rule document | Decision | Feature-specific trigger or reason | Planned work and evidence |
|---|---|---|---|---|
| ARCH | `android-architecture.md` / `ios-architecture.md` | Required | A framework-free rich-text and history model in Domain, the document codec and draft record in Data, state and status derivation in the ViewModels, and platform text-input bridges kept in the UI layer on both apps. This is the scoped domain-boundary exception for rich-text parsing (documented in `data-model.md` sections 1 to 4). US-1 adds one shared shimmer per platform in the UI layer. | Domain types import no Android or UIKit/SwiftUI type; ViewModels hold no Compose or UIKit type; the shimmer holds no business logic. Evidence: architecture checker, review of dependency direction, model unit tests that compile without a framework. |
| IMPL | `implementation-rules.md` | Required | Every control, branch, restore path and system-undo route is real; link and formula are visible and disabled by design, not stubs. | Behavioral tests for each branch; no TODO or no-op handlers; the disabled controls carry their approved disabled semantics, reviewed by the evaluator. |
| TEST | `testing-strategy.md` | Required | New feature: model, codec, drafts, history, status derivation, plus platform boundaries. | Unit, integration and on-device layers per `### Acceptance Coverage`; 90 percent line coverage on new ViewModel and use-case classes; coverage and quality gates in the last slice. |
| SUI | `compose-rules.md` / `swiftui-rules.md` | Required | Top-bar status, skeleton, banner, nine-tool rail, format row, formatted body, keyboard-open states, reduced motion, accessibility. | Contract states UI-01 to UI-26, identifiers, review captures and structural checks, registered components, accessibility semantics. See `### Approved design-system exceptions`. |
| L10N | `localization-rules.md` | Required | New copy: statuses with their full accessibility wording, banner text, format-row labels and active or inactive state wording, "Loading note…", icon descriptions. | Strings only in `strings.xml` and `Localizable.xcstrings`, descriptive keys, long-translation and largest-text checks, localization checkers on both apps. |
| NAV | `navigation-rules.md` | Not applicable — no route, destination, deep link, tab or back-stack change; the status, banner, skeleton, format row and history are in-screen state, and Back during loading keeps its behavior. Registered editor journeys re-run as regression. | — | — |
| API | `api-contract-rules.md` | Not applicable — no endpoint, DTO, schema or OpenAPI change; note content stays an opaque string. A client without this change sees a marked note read-only and writes nothing, which is compatible. | — | — |
| OBS | `observability.md` | Required | A new persistence-failure path (formatting makes a record exceed a cap; an unreadable `bodyMarks` is dropped) and the new banner and retry path. | Content-free diagnostics through the existing logger on each platform (failure category only, never text or marks); redaction tests; no logging added for the status or loading display. |
| ANL | `analytics-rules.md` | Not applicable — analytics: none | — | — |
| SEC | `android-security.md` / `ios-security.md` | Required | The encrypted local draft record format gains fields, and stored note content written by other clients is parsed as untrusted input. | Strict classification (fail closed), bounded draft-mark validation that never exposes or loses text, unchanged encryption envelope and account isolation, caps tests, content-free logs; source and security gates; no storage, IPC, manifest, Info.plist or network change. |

### Approved design-system exceptions

Both are recorded in the user-approved `UI_contract.md` (2026-12-19) and are the only deviations from `docs/product/design_system.md`:

1. **Nine-tool toolbar and format row at about 40 x 48 touch targets** (full row height, half the gap on each side, in the approved 358-wide rails) instead of 48 x 48. Back, More and every other control keep 48 x 48. Boundary: the nine toolbar tools and the nine format-row controls only. Structural checks assert each of these controls is at least 40 wide and 48 tall at the design width; narrower screens are decision 3 below.
2. **Plain-fill static look for reduced motion on both platforms.** Home's Android static look changes from a fixed highlight to the plain `accentPurple` fill; iOS already shows the plain fill. Boundary: reduced-motion rendering only; Home's animated look, sizes, shapes, colors and timing are unchanged. Spec wording note: `intent.md` A16 and AC-104 and AC-105 describe the static look as "as Home does today"; see decision 2.

### Design-system registry entries (to add to `docs/product/design_system.md` as the first US-1 task, after this plan is approved)

| Platform | Component | Pen component | File | Required test identifier | Wraps |
|---|---|---|---|---|---|
| Android | Shared shimmer | `editor-skeleton-shimmer` frame (0:14200), Home folder-strip placeholder | `ui/components/Shimmer.kt` | Caller supplies it (`editor_loading_skeleton` for the editor) | None |
| iOS | Shared shimmer | same | `DesignSystem/Shimmer.swift` | Caller supplies it (`editor_loading_skeleton` for the editor) | None |

The registry rows are not added before approval because their files do not exist yet; the same task creates the files.

## Phase 0 — Research

No `NEEDS RESEARCH` item remains. Findings and choices:

| Unknown | Decision | Rationale | Alternatives considered |
|---|---|---|---|
| iOS rich-text editing engine at deployment target 18.0 | Bridge a **`UITextView` subclass** through `UIViewRepresentable` (TextKit 2 default). The model owns text and marks; the bridge renders attributes from the model for the changed range only and never while `markedTextRange` is open; copy, cut and paste are overridden to plain text (A5); system undo and redo (`undoManager`, hardware ⌘Z and ⇧⌘Z, shake) are routed to the domain history (US-3). | SwiftUI `TextEditor` binds only `String` before iOS 26 (rich `AttributedString` and `AttributedTextSelection` need iOS 26), so it cannot show marks on 18 to 25. `UITextView` is the platform's own text input (IME, marked text, selection handles, dictation, accessibility) with the least custom behavior. The model, history and fixtures are shared, so the bridge is only an adapter. | `TextEditor` with `AttributedString` behind `#available(iOS 26)` and a plain fallback (two editing engines, no formatting on 18 to 25, fails SC-005 on supported OS); raising the deployment target (violates the supported-OS constraint); `WKWebView` contenteditable (SEC surface, IME and accessibility cost); a third-party rich-text library (new dependency and audit). |
| Android rich-text editing engine on Compose BOM 2024.06 | `BasicTextField(value: TextFieldValue, visualTransformation)` where the transformation draws the model's marks as an `AnnotatedString` with an **identity** offset mapping. Text and selection stay in the field; spans live in the domain `StyledText`. | `TextFieldState` and `OutputTransformation` need Compose 1.7 (BOM 2024.09 or later); a BOM bump touches every screen and is outside this change. The identity mapping keeps IME composition and selection handles native. | Upgrading the BOM; `AndroidView` with `EditText` and `Spannable` (second text stack in a Compose screen, loses Compose test tags and semantics); a third-party Compose rich-text editor (new dependency). |
| Where marks live and how an edit becomes a mark change | Domain `StyledText` (UTF-16 spans) plus one edit-derivation rule from `(newText, newSelection)` (`data-model.md` section 2), identical on both platforms. | One rule, shared fixtures, and no dependency on platform events that differ (`shouldChangeTextIn`, `onValueChange`, composition rewrites). | Per-platform event handling (diverges, hard to prove SC-005); storing marks inside the platform text object only (not testable off-device, lost on IME rewrites). |
| Undo and redo engine | One domain `EditHistory` of deltas (100 steps, 1 s merge, injected clock) on both platforms. Android intercepts Ctrl+Z, Ctrl+Shift+Z and Ctrl+Y on the body before the field's own handler; iOS supplies an `UndoManager` proxy (and key commands as the fallback) that calls the history. | Format steps, the 100-step bound, the 1 s merge and the reset events must be identical and testable; the platform managers do not record programmatic formatting and use their own merge rules. | Platform undo managers only (cannot undo formatting, different bounds); snapshot history (up to 100 copies of a 4 MiB body). |
| Local draft migration | **Additive optional keys**, same envelope, key, directory and AAD (`data-model.md` section 5). Old drafts read as unformatted; unformatted drafts keep today's shape. | The user's requirement is that old drafts still load; an additive record needs no rewrite pass, no version gate and no downgrade failure. | Bumping the envelope version (an older build would see `CORRUPT` and could not open the draft at all); a one-time rewrite job (a new failure window on user data). |
| Classification and codec | Strict, fail closed, five marks only (`data-model.md` section 4), revised shared scenario promoted from `fixtures/` in this workspace. `marks: null` becomes read-only on both platforms (iOS already is; Android read it as plain). | Unknown or ambiguous content must never be rewritten (SC-006). | Lenient parsing of `null`; keeping the old fixture and testing marks in per-platform code only. |
| Shimmer sharing and reduced motion | One `Shimmer` per platform keeps Home's sweep and timing as named constants (Android 1.4 s linear, iOS 1.5 s linear) and takes base color, highlight color and shape from the caller; the editor skeleton is one drawing surface so the title bar and lines share one sweep. Reduced motion is read in one place: Android `ValueAnimator.areAnimatorsEnabled()` (available on every supported API once minSdk is 29, so Home's `SDK_INT < 26` check is removed); iOS `accessibilityReduceMotion`. | AC-103 to AC-105 require one component, one sweep and timing, and static rendering when motion is reduced. | Copying the Home code into the editor (two shimmers, AC-103 fails). |
| Status and announcements | One pure status derivation per ViewModel (`data-model.md` section 7). Android uses `liveRegion` (polite for settled statuses, assertive for the banner, polite for the loading node) and no live region while saving. iOS posts queued announcements from the View layer when the ViewModel emits a one-shot event (`UIAccessibility.post(.announcement)` with the queue attribute for polite and the high-priority attribute for the banner). | The spec fixes the mechanism per platform (A13); the ViewModel stays free of UIKit. | Announcing from the ViewModel (layer violation); one live region for both statuses and banner (cannot be assertive for one and silent for another). |
| Size and persistence-failure behavior | Formatting adds about 40 bytes per span. A record past the Android 4 MiB record cap or a container past its cap fails like any local write failure (banner while editing, leave dialog on leaving) and keeps text and marks visible. Tests target the real constants. | The caps protect the store; truthful failure is already specified (AC-076). | Silently dropping marks to fit (data loss, untruthful); raising the caps (new storage decision). |
| Narrow-screen rail | Equal-width tiles; at the 390 design width they are about 40 wide. Below that width the tile width follows `available / 9` and may fall below 40. | The approved exception names about 40 x 48 at the design width; no scrolling is designed for nine tools. | Horizontal scroll (hides Undo, Redo and inline code, the reason for the exception). See decision 3. |

## Phase 1 — Design

### Project Structure

Android paths are under `android/app/src/main/java/com/example/notesapp/` (tests under `android/app/src/test` and `android/app/src/androidTest`); iOS paths are under `ios/NotesTakingAppiOS/` (tests under `NotesTakingAppiOSTests` and `NotesTakingAppiOSUITests`). The list is the planned footprint, not a frozen inventory.

| Layer | Files affected | Change type |
|---|---|---|
| UI (Android) | `ui/components/Shimmer.kt` (shared shimmer); `ui/editor/screen/EditorScreen.kt` (top-bar status slot, banner, skeleton host, body field adapter; the old `PageHeader` and `DocumentOutline` leave); `ui/editor/screen/EditorSkeleton.kt`, `EditorStatusBar.kt`, `EditorFormatRow.kt`, `StyledTextTransformation.kt`; `EditorToolbar.kt` (flat nine-tool enabled rail replaces the scrolling disabled one); `EditorRecovery.kt` (formatted read-only draft); `EditorRoute.kt` and `EditorCallbacks.kt` (new callbacks); `ui/tabs/screen/HomeScreen.kt` (`HomeLoading` uses the shared shimmer) | new / modify / delete |
| UI (iOS) | `DesignSystem/Shimmer.swift`; `Views/Editor/EditorScreen.swift` (status, banner, skeleton; old status line and outline leave); `Views/Editor/EditorSkeleton.swift`, `EditorStatusBar.swift`, `EditorFormatRow.swift`, `FormattedTextView.swift` (UIViewRepresentable and `UITextView` subclass); `EditorToolbar.swift`; `EditorConflictViews.swift` (formatted read-only draft); `Views/Tabs/HomeScreen.swift` (`folderSkeletons` uses the shared shimmer); `ReviewPreviews/EditorReviewPreviews.swift` (one named preview per non-keyboard state) | new / modify / delete |
| Presentation | Android `ui/editor/viewmodel/EditorViewModel.kt` and a split-out status and formatting state; iOS `ViewModels/EditorViewModel.swift`, `+Sync.swift`, new `+Formatting.swift` and `+History.swift` | modify / new |
| Domain | Android `domain/notes/editor/richtext/` (`Mark`, `StyledText`, `EditHistory`), `NoteParagraph.kt` (spans, reconcile keeps marks), `DraftStore.kt` (body type carries marks); iOS `Domain/Notes/Richtext/` (same three), `EditorNote.swift` (`NoteDocument` spans), `EditorDraft.swift`, `NoteSync.swift` (`DraftText`, `DraftSync`) | new / modify |
| Data | Android `data/notes/mapper/NoteContentJsonCodec.kt` (read and write marks, fail closed), `data/notes/local/editor/DraftSyncJson.kt` and `AndroidDraftStore.kt` (optional mark keys, bounded validation, caps); iOS `Data/Notes/Local/EditorDraftStore.swift` (optional `bodyMarks`, same `Codable` records) | modify |
| Resources | Android `res/values/strings.xml` and drawables (lock, circle-slash, clock, sync icons if absent); iOS `Localizable.xcstrings` (SF Symbols `lock`, `circle.slash`, `clock`, `arrow.triangle.2.circlepath`) | modify / new |
| Shared contracts | `sharedContracts/test-scenarios/note-editor-content-classification.json` (revised from `fixtures/`), `note-editor-formatting-model.json` (new) | modify / new |
| Design system docs | `docs/product/design_system.md` (registry rows above; exceptions noted) | modify |
| Test infrastructure | Android androidTest base for IME, accessibility events and animator scale; iOS XCUITest helpers for keyboard, marked text, reduce motion and hardware keys; draft-cap fixtures for both stores | new |
| Tests | Model, codec, draft record, status derivation, history, ViewModel, shimmer parity, Home loading, on-device boundary tests (see Verification Strategy) | new / modify |
| Navigation | None | — |

### Data Model & Persistence

See [data-model.md](data-model.md). In brief:

- **Domain model**: `StyledText` with UTF-16 spans and five marks; `EditHistory` of deltas; both framework-free and identical on both platforms.
- **Stored note content**: a version-1 document whose children carry marks; read strictly (fail closed), written canonically; an unmarked document is written by the unchanged encoder (byte-identical, AC-070).
- **Local draft**: no Room or SwiftData schema; the encrypted record and its nested `sync` objects gain optional mark keys, written only when marks exist. No migration job, no envelope version bump, no rewrite on open (AC-075). Invalid marks drop to plain text and never cost the text.
- **Caps**: Android 4 MiB per record, 16 MiB per container; iOS 32 MiB per container (no per-record cap) — tested at and past the real values (`### Acceptance Coverage` AC-076, and the size matrix below).
- **Downgrade**: an older build shows marked notes read-only and untouched; an unsaved formatted draft opened by an older build shows its text and loses the marks if that build writes it again.

### API Contract Changes

- **Classification**: none
- **Force update required**: no
- **OpenAPI status**: already defined in `sharedContracts/openapi.yaml`; content is an opaque string and no field, route or status changes. The server's `q` search over note content may now also see mark names inside stored JSON (the stored document already contains `marks` today); the backend is not modified and this is recorded as a risk.
- **Shared JSON scenarios**: revise `note-editor-content-classification.json`; add `note-editor-formatting-model.json`; reuse `note-editor-sync-save.json` and `note-editor-create-replay.json` for an existing endpoint exercising a formatted body as supplemental evidence (no endpoint is affected, so no new endpoint test is required).

### UiState Design

```kotlin
// Android (iOS: an equivalent immutable struct on the @Observable ViewModel)
data class EditorUiState(
    val title: String,
    val body: StyledText,            // text plus marks, replaces the plain body string
    val selection: TextSelection,    // domain type, not a Compose type
    val replaceToken: Long,          // the field resets its local value when this changes (load, undo, redo, latest version)
    val phase: Loading | LoadError | Ready | SessionEnded,
    val access: Editable | ReadOnly | Unsupported,
    val status: EditorStatus,        // None | Saving | PendingSync | ReadOnly | EditingUnavailable (derived, data-model.md section 7)
    val draftBanner: Boolean,        // "Draft not saved locally" with Retry
    val formatRowOpen: Boolean,
    val activeMarks: MarkSet,        // from activeMarks(selection, typing override)
    val canUndo: Boolean, val canRedo: Boolean,
    val formatEnabled: Boolean,      // editable and not in conflict recovery
    // existing fields: leaveError, saveError, conflict (draft shown as StyledText), more, actionTarget, ...
)
```

States covered: Loading (skeleton, shimmer or static) · Content (editable, with each status) · Read-only · Unsupported · Draft not saved (banner) · Retry · Conflict recovery (formatted read-only draft) · Format row (cursor, selection, disabled) · History available. Save-failure, leave-failure and conflict dialogs and the load error are unchanged.

### UI State Stages

One row per `UI_contract.md` stage. Each state is verified by tests tagged `state:<State ID>`; iOS captures use a `#Preview` named by the state ID, except keyboard-open states, which use a shipped-app XCUITest capture. No registered component applies except the shared shimmer, which is added to the registry as the first US-1 task (the contract's Component Registry Proposal).

| Stage ID | Reused registered components | Implementation |
|---|---|---|
| UI-01 | None — the shared shimmer is a new registry entry proposed below and registered at Stage 3 | editor-skeleton-shimmer: Skeleton title bar and seven lines with one shared sweep; Back visible, More inert |
| UI-02 | None — the shared shimmer is a new registry entry proposed below and registered at Stage 3 | editor-skeleton-static: Same skeleton, plain neutral fill under reduced motion |
| UI-03 | None — no registered common component applies | editor-status-saving: Top-bar status Saving… between Back and More |
| UI-04 | None — no registered common component applies | editor-status-pending: Top-bar status Pending sync with clock icon |
| UI-05 | None — no registered common component applies | editor-status-none: No status; Back and More alone |
| UI-06 | None — no registered common component applies | editor-status-truncated: One-line ellipsis cut of a long status |
| UI-07 | None — no registered common component applies | editor-new-status-pending: New note with placeholders and Pending sync |
| UI-08 | None — no registered common component applies | editor-status-readonly: Read-only status with lock icon, plain text |
| UI-09 | None — no registered common component applies | editor-status-unsupported: Editing unavailable status with circle-slash icon |
| UI-10 | None — no registered common component applies | editor-draft-banner: Fixed Draft not saved locally banner with Retry |
| UI-11 | None — no registered common component applies | editor-title-kb: Title focused over the keyboard, toolbar dismissed |
| UI-12 | None — no registered common component applies | editor-body-kb-dismissed: Body focused over the keyboard, toolbar dismissed (until US-2) |
| UI-13 | None — no registered common component applies | editor-draft-banner-kb: Banner with the keyboard open, Retry reachable |
| UI-14 | None — no registered common component applies | editor-toolbar-format: Nine-tool rail with Format enabled |
| UI-15 | None — no registered common component applies | editor-format-row-cursor: Format row at a collapsed cursor, no mark active |
| UI-16 | None — no registered common component applies | editor-format-row-bold-cursor: Bold active at the cursor |
| UI-17 | None — no registered common component applies | editor-format-row-selection: Underline active for a selection |
| UI-18 | None — no registered common component applies | editor-format-row-disabled: Format row disabled when the note becomes read-only |
| UI-19 | None — no registered common component applies | editor-formatted-body: Body drawn with the five marks |
| UI-20 | None — no registered common component applies | editor-conflict-draft-formatted: Formatted read-only draft in conflict recovery |
| UI-21 | None — no registered common component applies | editor-body-kb-toolbar: Toolbar stays directly above the keyboard |
| UI-22 | None — no registered common component applies | editor-format-kb-cursor: Format row above the keyboard at a cursor |
| UI-23 | None — no registered common component applies | editor-format-kb-selection: Format row above the keyboard with a bold selection |
| UI-24 | None — no registered common component applies | editor-history-undo: Undo enabled, Redo disabled |
| UI-25 | None — no registered common component applies | editor-history-undo-redo: Undo and Redo enabled |
| UI-26 | None — no registered common component applies | editor-history-kb: History tools above the keyboard |

## Slices

One row per `intent.md` user story, in delivery order. US-3 is the last slice that affects UI and owns the conformance review of every `UI_contract.md` state (UI-01 to UI-26).

| Slice | Title | Priority | Depends on | Independent test | Affects UI | Visual verification | Journey required | Journey reason |
|---|---|---|---|---|---|---|---|---|
| US-1 | Editor status and loading | 1 | none | On each platform open a note (skeleton with and without reduced motion), type and wait for the status to change while measuring that the title, body, Back and More do not move, open read-only and unsupported notes for their top-bar status, force a local draft failure for the banner, and load Home to compare its folder strip | Yes | No | Yes | Back during loading returns to the originating screen (AC-012), and a draft survives leaving and an app restart (AC-022, AC-023): back stack and post-return persistence. |
| US-2 | Format text | 2 | US-1 | On each platform format a selection and new typing with each mark, reset with Body, save, reopen, restart with an unsaved formatted draft, open a note with a link and a read-only note, open conflict recovery with a formatted draft, and open the same note on the other platform | Yes | No | Yes | A formatted note saved and reopened, and a formatted draft recovered after leaving and restart (AC-067, AC-074): saved state and post-return persistence. |
| US-3 | Undo and redo | 3 | US-2 | On each platform make text and formatting edits, undo and redo with the toolbar and the keyboard shortcuts, exceed 100 steps, reopen, trigger conflict recovery and a content replacement, and open a read-only note | Yes | Yes | Yes | An undone edit is saved and the reopened editor starts with fresh history (AC-010): saved state and recreation. |

## Verification Strategy

All rows are maintained regression coverage. Each In scope `AC-###` has one primary automated test per affected platform at the named layer in its slice; shared scenarios, off-device fakes of a platform service and ephemeral device exploration are supplemental. Tests are written in `summary.md` slice sections, named by ID, and tagged with what they cover.

### Rule Verification

| Required Rule ID | Planned verification |
|---|---|
| ARCH | Architecture checker on both apps; review of the Domain, Data and UI imports (no framework type in Domain or ViewModel); the model and history tests run without Compose or UIKit. |
| IMPL | Behavioral tests for every branch of the model, codec, draft record, status derivation, history and ViewModel; review that no handler is empty and that link and formula are disabled by approved design only. |
| TEST | Unit, integration and on-device layers per Acceptance Coverage; coverage gate (80 percent overall, 90 percent for new ViewModel and use-case classes) on both apps; shared scenarios consumed by both platforms. |
| SUI | State-tagged review capture and structural check for UI-01 to UI-26 on each platform, conformance review beside the approved frames in US-3, identifiers present and ordered, registered shared shimmer reused by Home and the editor, accessibility semantics for the status, banner, skeleton and every control. |
| L10N | Localization checkers on both apps; every new string keyed in `strings.xml` and `Localizable.xcstrings`; long-translation and largest-text checks for the status and banner; accessibility descriptions for every icon control. |
| OBS | Redaction tests for the draft persistence and mark-validation diagnostics (no text, no marks, failure category only); review that no log was added for the status or loading display. |
| SEC | Strict-classification tests from the shared scenario (read-only content stays byte-identical), draft record validation tests (invalid marks never lose text), cap tests, unchanged envelope and account-isolation tests, `check-full-source-rules.sh` on both apps, and a real on-device storage check on each platform (Android Keystore, iOS Keychain and protected file) in the draft journeys. |

### Acceptance Coverage

| Source requirement | Capability file | Requirement summary | User story | Test layer | Handling |
|---|---|---|---|---|---|
| FR-012 | `note-editor.md` | Open notes in the editor with a loading skeleton and Back | US-1 | On-device UI | In scope |
| AC-012 | `note-editor.md` | Open an existing note; Back returns to the origin | US-1 | On-device UI (registered journey regression) | In scope |
| AC-013 | `note-editor.md` | Load failure shows an error with Retry | US-1 | On-device UI | In scope |
| AC-014 | `note-editor.md` | Read-only access: no edit or save accepted, top-bar status shown | US-1 | Unit (ViewModel) | In scope |
| AC-084 | `note-editor.md` | Skeleton with shimmer: title bar above seven lines, Back visible, no ring or label | US-1 | On-device UI (structure) | In scope |
| AC-085 | `note-editor.md` | Reduced motion shows the skeleton static | US-1 | On-device UI (platform boundary) | In scope |
| AC-086 | `note-editor.md` | Loading announced once; blocks hidden from the reader; Back labelled | US-1 | On-device UI (platform boundary) | In scope |
| AC-087 | `note-editor.md` | Skeleton replaced by title and body together, or by the error with Retry | US-1 | Unit (ViewModel) | In scope |
| AC-088 | `note-editor.md` | Skeleton fits largest text, narrowest screen, right-to-left, safe areas | US-1 | On-device UI (structure) | In scope |
| AC-106 | `note-editor.md` | The title does not load first: the title bar is a plain placeholder | US-1 | Unit (ViewModel) | In scope |
| FR-015 | `note-editor.md` | Retain unsaved drafts and mark them pending sync | US-1 | Integration | In scope |
| AC-022 | `note-editor.md` | Leave with unsaved changes keeps a recoverable draft | US-1 | On-device UI (registered journey) | In scope |
| AC-023 | `note-editor.md` | Restart with unsaved changes recovers the same account's draft | US-1 | On-device UI (registered journey) | In scope |
| AC-024 | `note-editor.md` | Draft cleanup removes only the exact saved draft | US-1 | Integration (ViewModel with draft store) | In scope |
| AC-037 | `note-editor.md` | Local draft persistence fails before leaving | US-1 | On-device UI | In scope |
| AC-038 | `note-editor.md` | Retry local draft persistence | US-1 | On-device UI | In scope |
| AC-039 | `note-editor.md` | Discard after local draft persistence failure | US-1 | On-device UI | In scope |
| AC-089 | `note-editor.md` | Pending sync shown in the top bar only after the draft is stored | US-1 | Unit (ViewModel) | In scope |
| FR-025 | `note-editor.md` | Show the editor status in the top bar | US-1 | On-device UI | In scope |
| AC-090 | `note-editor.md` | Status never moves the title or body | US-1 | On-device UI (platform boundary) | In scope |
| AC-091 | `note-editor.md` | Back and More keep position, size and targets | US-1 | On-device UI (platform boundary) | In scope |
| AC-092 | `note-editor.md` | Long status stays on one line with an ellipsis | US-1 | On-device UI (structure, largest text) | In scope |
| AC-093 | `note-editor.md` | Status is truthful: Saving only during a write, Pending sync only after storage | US-1 | Unit (ViewModel) | In scope |
| AC-094 | `note-editor.md` | Settled status announced politely once, not while saving | US-1 | On-device UI (platform boundary) | In scope |
| AC-095 | `note-editor.md` | No status when there is nothing to show | US-1 | Unit (ViewModel) | In scope |
| AC-096 | `note-editor.md` | Status stays visible with the keyboard open | US-1 | On-device UI (IME boundary) | In scope |
| AC-107 | `note-editor.md` | Read-only and unsupported statuses from the first frame, plain text, not controls | US-1 | On-device UI | In scope |
| AC-108 | `note-editor.md` | One status at a time by precedence | US-1 | Unit (ViewModel) | In scope |
| AC-109 | `note-editor.md` | Information-only statuses exposed and announced once | US-1 | On-device UI (platform boundary) | In scope |
| FR-026 | `note-editor.md` | Draft-not-saved banner fixed below the top bar; other failures stay dialogs | US-1 | On-device UI | In scope |
| AC-098 | `note-editor.md` | Draft not saved locally banner with Retry, no focus loss, text kept | US-1 | On-device UI | In scope |
| AC-099 | `note-editor.md` | Save failure, draft persistence failure and conflict dialogs unchanged | US-1 | On-device UI (existing journeys as regression) | In scope |
| AC-100 | `note-editor.md` | No draft status while a banner or dialog applies | US-1 | Unit (ViewModel) | In scope |
| AC-101 | `note-editor.md` | Banner announced assertively once | US-1 | On-device UI (platform boundary) | In scope |
| AC-102 | `note-editor.md` | Banner text wraps and is never cut | US-1 | On-device UI (structure, largest text) | In scope |
| FR-027 | `note-editor.md` | Share one shimmer component | US-1 | Unit | In scope |
| AC-103 | `note-editor.md` | Editor skeleton and Home strip use the same shared shimmer sweep and timing | US-1 | Unit (shimmer spec parity and registry use) | In scope |
| AC-104 | `note-editor.md` | Home loading looks and behaves as before (animated look, sizes, accessibility) | US-1 | On-device UI (Home loading structure) | In scope |
| AC-105 | `note-editor.md` | Reduced motion makes every shimmer use static | US-1 | On-device UI (platform boundary) | In scope |
| SC-001 | `intent.md` | Title, body, Back and More never move while the draft status changes | US-1 | On-device UI (platform boundary) | In scope |
| SC-002 | `intent.md` | Status on one line with an ellipsis; polite single announcement | US-1 | On-device UI (platform boundary) | In scope |
| SC-003 | `intent.md` | Skeleton with title bar and seven lines, Back visible, static under reduced motion | US-1 | On-device UI | In scope |
| SC-004 | `intent.md` | One shared shimmer; Home unchanged | US-1 | On-device UI | In scope |
| SC-011 | `intent.md` | Read-only and unsupported shown as top-bar status, never a banner; one status at a time | US-1 | On-device UI | In scope |
| FR-001 | `note-editor.md` | Format a selection | US-2 | Unit | In scope |
| AC-001 | `note-editor.md` | A selection toggles the chosen mark; text and other formatting unchanged | US-2 | Unit (domain, shared model scenario) | In scope |
| AC-043 | `note-editor.md` | Mixed selection receives the mark; toggling again removes it | US-2 | Unit (domain, shared model scenario) | In scope |
| AC-044 | `note-editor.md` | Marks combine; toggling one keeps the others | US-2 | Unit (domain, shared model scenario) | In scope |
| AC-045 | `note-editor.md` | Selection across lines marks each line's selected text | US-2 | Unit (domain, shared model scenario) | In scope |
| FR-002 | `note-editor.md` | Set formatting for new typing | US-2 | Unit | In scope |
| AC-002 | `note-editor.md` | A toggle at a cursor marks new typing | US-2 | Unit (domain and ViewModel) | In scope |
| AC-046 | `note-editor.md` | Toggling twice returns to the original marks | US-2 | Unit (domain) | In scope |
| AC-047 | `note-editor.md` | Typing inside or after marked text continues its marks | US-2 | Unit (domain, shared model scenario) | In scope |
| AC-048 | `note-editor.md` | Moving the cursor discards the toggle | US-2 | Unit (ViewModel) | In scope |
| AC-049 | `note-editor.md` | Input method, dictation and paste lose or alter no text and take the cursor's marks | US-2 | On-device UI (IME and paste boundary) | In scope |
| FR-003 | `note-editor.md` | Reset selection to Body | US-2 | Unit | In scope |
| AC-003 | `note-editor.md` | Body removes marks in the selection only | US-2 | Unit (domain, shared model scenario) | In scope |
| AC-050 | `note-editor.md` | Body at a cursor clears typing marks and records no edit | US-2 | Unit (ViewModel) | In scope |
| FR-004 | `note-editor.md` | Continue text formatting across a newline | US-2 | Unit | In scope |
| AC-004 | `note-editor.md` | Enter starts a paragraph that continues the active marks | US-2 | Unit (domain, shared model scenario) | In scope |
| AC-051 | `note-editor.md` | Enter inside a marked span keeps the mark on both lines | US-2 | Unit (domain, shared model scenario) | In scope |
| FR-011 | `note-editor.md` | Guard read-only formatting | US-2 | Unit | In scope |
| AC-011 | `note-editor.md` | Formatting and history controls cannot modify a read-only note | US-2 | Unit (ViewModel) | In scope |
| AC-055 | `note-editor.md` | A read-only note shows its marks with Format, Undo and Redo disabled | US-2 | On-device UI | In scope |
| AC-056 | `note-editor.md` | Unsupported content stays byte-identical after any formatting control | US-2 | Integration (shared classification scenario) | In scope |
| AC-057 | `note-editor.md` | No change to the draft or latest version during recovery | US-2 | Unit (ViewModel) | In scope |
| FR-017 | `note-editor.md` | Protect unsupported content and limit the toolbar actions | US-2 | Integration | In scope |
| AC-028 | `note-editor.md` | Unsupported documents stay read-only and are reported by the top-bar status | US-2 | Integration (shared classification scenario) | In scope |
| AC-029 | `note-editor.md` | Only Format (and later Undo and Redo) acts; the other six stay disabled | US-2 | On-device UI | In scope |
| AC-030 | `note-editor.md` | Toolbar or format row stays directly above the keyboard while the body is focused | US-2 | On-device UI (IME boundary) | In scope |
| AC-040 | `note-editor.md` | Supported content opens editable with its formatting | US-2 | Integration (shared classification scenario) | In scope |
| AC-041 | `note-editor.md` | Saved content is a version-1 document and opening never rewrites it | US-2 | Integration (shared classification scenario) | In scope |
| FR-019 | `note-editor.md` | Open the text-format row | US-2 | On-device UI | In scope |
| AC-058 | `note-editor.md` | Format opens the row in order, keyboard and selection unchanged | US-2 | On-device UI | In scope |
| AC-059 | `note-editor.md` | Link and formula are visible, disabled and inert | US-2 | On-device UI | In scope |
| AC-060 | `note-editor.md` | Row controls keep focus, keyboard and selection | US-2 | On-device UI (platform boundary) | In scope |
| AC-061 | `note-editor.md` | Collapse returns the toolbar with focus and selection kept | US-2 | On-device UI | In scope |
| AC-062 | `note-editor.md` | Row controls disable when the note becomes read-only or recovery begins | US-2 | Unit (ViewModel) | In scope |
| FR-020 | `note-editor.md` | Show the active formatting | US-2 | Unit | In scope |
| AC-063 | `note-editor.md` | Cursor state shows the marks new typing would receive | US-2 | Unit (domain, shared model scenario) | In scope |
| AC-064 | `note-editor.md` | Selection state shows only marks carried by every selected character | US-2 | Unit (domain, shared model scenario) | In scope |
| AC-065 | `note-editor.md` | Active states update on selection, toggle, Body, undo and redo | US-2 | Unit (ViewModel) | In scope |
| AC-066 | `note-editor.md` | Mark controls announce their name and whether they are active | US-2 | On-device UI (accessibility) | In scope |
| FR-021 | `note-editor.md` | Store formatting as note content | US-2 | Integration | In scope |
| AC-067 | `note-editor.md` | Format, save and reopen shows the same text and marks | US-2 | On-device UI (registered journey) | In scope |
| AC-068 | `note-editor.md` | A note formatted on one platform opens editable with the same marks on the other | US-2 | Integration (shared classification scenario on both platforms) | In scope |
| AC-069 | `note-editor.md` | Saved marks canonical: ordered, merged, no empty span | US-2 | Integration (shared classification scenario) | In scope |
| AC-070 | `note-editor.md` | Unformatted notes save exactly as before this change | US-2 | Integration | In scope |
| AC-071 | `note-editor.md` | Removing the last mark saves an unformatted document | US-2 | Integration | In scope |
| FR-022 | `note-editor.md` | Treat formatting as an edit | US-2 | Unit | In scope |
| AC-072 | `note-editor.md` | A formatting-only change shows the same pending, saved and error states and is saved | US-2 | Unit (ViewModel) | In scope |
| AC-073 | `note-editor.md` | Toggling at a cursor is not an edit and creates nothing | US-2 | Unit (ViewModel) | In scope |
| AC-074 | `note-editor.md` | Formatted unsaved text survives leaving and restart through the local draft | US-2 | On-device UI (registered journey) | In scope |
| AC-075 | `note-editor.md` | A draft written before this change still opens, unformatted | US-2 | Integration (golden old-format record on both stores) | In scope |
| AC-076 | `note-editor.md` | Draft persistence failure with formatting keeps the text visible; caps behave | US-2 | Integration (store caps, ViewModel) | In scope |
| FR-023 | `note-editor.md` | Keep formatting during conflict recovery | US-2 | On-device UI | In scope |
| AC-077 | `note-editor.md` | Conflicting draft shown formatted, read-only, controls and history disabled | US-2 | On-device UI | In scope |
| AC-078 | `note-editor.md` | Copy draft copies plain text and merges nothing | US-2 | Unit (ViewModel) | In scope |
| AC-079 | `note-editor.md` | A conflict draft moved to history keeps its formatting | US-2 | Integration (draft store) | In scope |
| SC-005 | `intent.md` | Format, save, reopen and see the same formatting; same note on both platforms | US-2 | On-device UI (registered journey) with shared scenarios | In scope |
| SC-006 | `intent.md` | Anything beyond paragraphs and the five marks stays read-only and byte-identical; unformatted notes save as before | US-2 | Integration (shared classification scenario) | In scope |
| SC-008 | `intent.md` | Formatted unsaved text survives leaving and restart; old drafts still open; recovery shows both versions | US-2 | On-device UI (registered journey) with draft-store integration | In scope |
| SC-009 | `intent.md` | Formatting controls cannot change read-only, unsupported or recovery notes | US-2 | Unit (ViewModel) | In scope |
| SC-010 | `intent.md` | Formatting works with each platform's real keyboard, selection handles and input methods | US-2 | On-device UI (IME and selection boundary) | In scope |
| FR-009 | `note-editor.md` | Undo and redo edits | US-3 | Unit | In scope |
| AC-009 | `note-editor.md` | Undo and Redo reverse and restore edits by toolbar and keyboard shortcuts | US-3 | On-device UI (hardware key boundary) | In scope |
| AC-052 | `note-editor.md` | Undo and Redo enabled only when possible; a new edit discards redo | US-3 | Unit (ViewModel) | In scope |
| AC-053 | `note-editor.md` | An undo or redo is autosaved and kept in the local draft | US-3 | Integration (ViewModel with draft store) | In scope |
| AC-054 | `note-editor.md` | The title is not part of the history | US-3 | Unit (ViewModel) | In scope |
| FR-010 | `note-editor.md` | Start fresh history after reopening | US-3 | Unit | In scope |
| AC-010 | `note-editor.md` | Reopening after an undo shows the undone content with fresh history | US-3 | On-device UI (registered journey) | In scope |
| FR-024 | `note-editor.md` | Bound and reset the edit history | US-3 | Unit | In scope |
| AC-080 | `note-editor.md` | Typing under one second apart is one step; format, paste and delete start a new step | US-3 | Unit (domain, shared model scenario, injected clock) | In scope |
| AC-081 | `note-editor.md` | Only the latest 100 steps can be undone | US-3 | Unit (domain, shared model scenario) | In scope |
| AC-082 | `note-editor.md` | History resets on reopen, switch to latest version and newer content | US-3 | Unit (ViewModel) | In scope |
| AC-083 | `note-editor.md` | History disabled for read-only notes and during recovery | US-3 | Unit (ViewModel) | In scope |
| SC-007 | `intent.md` | Undo and Redo reverse and restore the latest 100 steps and are disabled when none exist or the note cannot be edited | US-3 | Unit (domain and ViewModel) | In scope |

### Size and persistence-failure testing

The caps are the real constants in the stores (Android 4 MiB record and 16 MiB container; iOS 32 MiB container with no per-record cap). Tests run in US-2 and re-run for history in US-3:

| Case | Expected | Layer |
|---|---|---|
| Formatted body whose sealed record is just under the Android record cap | Persists and reads back with identical text and marks | Android instrumented (real Keystore) |
| Same body with enough marks to pass the cap | Persist fails with the draft-persistence failure; banner while editing, leave dialog on leaving; text and marks stay visible; Undo still works (AC-076, AC-037 to AC-039) | Android instrumented and ViewModel |
| Account container at the cap with formatted records | Next persist fails like a storage failure; earlier records still load | Android instrumented, iOS integration |
| iOS formatted record larger than 4 MiB but a container under 32 MiB | Persists (no per-record cap) and reads back | iOS integration |
| iOS container past 32 MiB | Persist fails as a storage failure; existing drafts unaffected | iOS integration |
| A record whose `bodyMarks` is invalid (overlap, out of range, unknown mark, more spans than characters) | Text recovered, marks dropped, one content-free diagnostic, no `CORRUPT` | Android and iOS integration |
| Draft written before this change | Opens with its text and no formatting; first persist writes no mark keys | Android and iOS integration (golden old-format record) |
| Maximum-span pathological body (a mark on alternating characters) | Edit work stays bounded by spans after the edit (operation-count assertion, not wall time); persist fails cleanly if over the cap | JVM and Swift unit |

## Platform Capability & Environment Contract

- **Platform-bound**: Yes — software keyboard and input methods (including composing and marked text), text selection, screen-reader events (TalkBack and VoiceOver surfaces), the reduce-motion system setting, hardware-keyboard shortcuts, and device-backed key storage for the draft record.
- **Real boundary tests**: TC-US-1-PLATFORM, TC-US-2-PLATFORM, TC-US-3-PLATFORM
- **Real boundary signal**: MainActivity|XCUIApplication|app\.keyboards|WindowInsets|UiAutomation

TC-US-1-PLATFORM covers layout stability while typing, status one-line truncation at the largest text size, reduced motion, accessibility announcements, the loading announcement and the keyboard-open status states. TC-US-2-PLATFORM covers the real keyboard, composing and marked text, selection handles and paste with the format row, the formatted draft round trip through the real encrypted store, and keyboard-open toolbar geometry. TC-US-3-PLATFORM covers hardware-keyboard undo and redo shortcuts and the system undo routes. All run in the shipped app entry (`MainActivity`, `XCUIApplication`); a test double of a platform service is supplemental only.

The feature is platform-bound because of the OS-owned boundaries above, not because behavior differs by OS version. Each test therefore runs on the **target runtime only** (Android API 34; the latest installed iOS simulator runtime). A minimum-runtime row exists only where this plan names a version-dependent code path, and it names that path in `Version-specific reason`: none exists. Android minSdk is raised to 29 (user, 2026-12-19), which removes the only version-gated path found (the reduced-motion fork below API 26 in `HomeScreen.kt`); a search of the source (`Build.VERSION`, `#available`, `@available`) finds no other, and none on iOS.

### Platform Capability Matrix

- Platform: Android; boundary: soft keyboard `InputConnection` (composing text) and selection handles, `AccessibilityManager` events, system animator scale, hardware key events, Android Keystore
- Minimum API: 29; Target API: 34
- Single resource owner: the editor body field adapter (text input) and the `EditorViewModel` (state, history, draft)

#### Runtime Matrix

Target runtime for every test; no minimum-runtime row because the plan names no version-gated path.

| Runtime/API | Capability under test | Required behavior | Version-specific reason | Test ID | Status |
|---|---|---|---|---|---|
| API 34 | Layout stability, accessibility events, remove-animations | Status never moves the note; polite announcement on settle; skeleton and Home strip static when animations are removed, read through `ValueAnimator.areAnimatorsEnabled()` | — | TC-US-1-PLATFORM | Planned |
| API 34 | Soft keyboard composing, selection, paste, format row, formatted draft through Keystore | Text never lost or altered; marks follow the edit rule; toolbar above the keyboard | — | TC-US-2-PLATFORM | Planned |
| API 34 | Hardware keyboard undo and redo | Ctrl+Z, Ctrl+Shift+Z and Ctrl+Y act once through the domain history | — | TC-US-3-PLATFORM | Planned |

No API-gated path exists in this plan or in the code it extends: Compose `BasicTextField` and its `InputConnection`, selection handles, `KeyEvent` handling, `liveRegion` semantics and the Keystore draft store use no `SDK_INT` branch, so TC-US-2-PLATFORM and TC-US-3-PLATFORM have no minimum-runtime row. Compose BOM 2024.06 and minSdk 29 (raised from 24 by the user on 2026-12-19) are the supported range; APIs 29 to 33 are not exercised (accepted residual risk, Risks 9).

#### Unsupported Environment Policy

- Policy: `fail_loudly`. A missing emulator, device, runtime, keyboard or service gives a non-zero result and marks the slice `Blocked`. It is never turned into a pass by a skip, a warning, or a note about missing evidence. No runtime exception is assumed: none carries over from the earlier note-editor change and none is requested for this one. The rows above (Android API 34; iOS the latest installed runtime) are all required; an unavailable one blocks the slice.
- Explicit fallback for an API that is genuinely unsupported: None.

- Platform: iOS; boundary: `UITextView` and the `UITextInput` marked-text path, edit menu and selection handles, `UIAccessibility` announcements and reduce-motion setting, hardware key commands, Keychain and protected-file storage
- Minimum API: iOS 18.0; Target API: the Xcode 16+ SDK
- Single resource owner: the `FormattedTextView` bridge (text input) and the `EditorViewModel` (state, history, draft)

#### Runtime Matrix

One runtime per test: the latest installed iOS simulator runtime (the Xcode SDK on this machine is iOS 26.5; the installed runtime volume is build 23F77). The `UITextView` bridge was chosen so that no `#available` fork exists (Phase 0), and none exists in the source today, so the plan names no version-dependent path and adds no minimum-runtime row.

| Runtime/API | Capability under test | Required behavior | Version-specific reason | Test ID | Status |
|---|---|---|---|---|---|
| Latest installed iOS runtime | Layout stability, accessibility tree and announcement post, Reduce Motion | Status never moves the note; settled statuses expose their full wording and post one polite announcement; skeleton static under Reduce Motion | — | TC-US-1-PLATFORM | Planned |
| Latest installed iOS runtime | Software keyboard, marked-text input, selection, plain paste, format row, formatted draft through Keychain | Text never lost or altered; marks follow the edit rule; toolbar above the keyboard | — | TC-US-2-PLATFORM | Planned |
| Latest installed iOS runtime | Hardware keyboard and system undo routes | ⌘Z and ⇧⌘Z (and the system undo gesture where automatable) act once through the domain history | — | TC-US-3-PLATFORM | Planned |

iOS 18.0 (the deployment target) is not exercised; this is accepted residual risk (Risks 1).

#### Unsupported Environment Policy

- Policy: `fail_loudly`, as for Android. No runtime exception is assumed: none carries over from the earlier note-editor change and none is requested for this one. An unavailable simulator runtime or keyboard blocks the slice.
- Explicit fallback for an API that is genuinely unsupported: None.

## Decisions for the user

Answered at the approval stop on 2026-12-19: decisions 1–4 approved as recommended (decision 1 as revised). They do not change the approved specification except decision 2, which asks how to treat a wording mismatch.

1. **Runtime coverage for the real boundary tests.** Answered 2026-12-19: each real-boundary test runs on the target runtime only (Android API 34; iOS the latest installed runtime, confirmed as iOS 26.5 by the implementing session). The user raised Android minSdk from 24 to 29 on 2026-12-19 because no API 24 image could be installed; with minSdk 29 `ValueAnimator.areAnimatorsEnabled()` exists on every supported API, so the plan names no version-gated path and has no minimum-runtime row. The API 34 virtual device `Harness_API_34` exists. No runtime exception is assumed. iOS 18.0 and Android APIs 29 to 33 stay untested, accepted as one runtime per platform (Risks 1 and 9). Screen-reader proof: Android events delivered to a real accessibility service (not the TalkBack app) and iOS accessibility tree plus the announcement post (VoiceOver cannot be driven on a simulator), with a hands-on TalkBack and VoiceOver check recorded as exploratory evidence, not a pass of those rows. Marked-text input on iOS needs a Chinese or Japanese keyboard enabled on the simulator; require it and fail loudly if absent.
2. **Home's Android reduced-motion look versus spec wording.** The approved design makes both platforms show a plain fill when motion is reduced, which changes Home on Android (today a fixed highlight). `intent.md` A16, AC-104 and AC-105 say the static look is "as Home does today". Recommendation: treat the 2026-12-19 design approval as the user-approved exception recorded above (Home's animated look stays identical; only its reduced-motion rendering changes), keep the spec text untouched so the approval hashes stay valid, and test AC-104 for the animated look and AC-105 for the plain fill. The alternative is to amend A16 and AC-104 and return to specification re-approval.
3. **Nine-tool rail below the design width.** At 390 the tiles are about 40 wide, at 360 about 36 and at 320 about 32 (equal split of the rail). Recommendation: equal split, no scrolling, structural check asserts at least 40 wide only at the design width; the shortfall below it is part of the same exception. Alternatives: horizontal scroll below 360 (hides tools) or fewer tools.
4. **`marks: null` is read-only on both platforms.** Android treated it as plain before; iOS already kept it read-only. Recommendation: fail closed on both (fixture case `null marks`). If another client writes `null`, such a note becomes read-only on Android.

## Risks & Migration Notes

1. Risk: `UITextView` system undo routing, plain-paste overrides and marked-text handling behave differently across iOS versions, and the tests run on the latest installed runtime only (iOS 18.0, the deployment target, is not exercised) — Mitigation: none beyond the design; key commands are the fallback route; the history is domain-owned so a route failure cannot corrupt content. **Accepted residual risk**: the user accepted one runtime per platform on 2026-12-19; the plan names no `#available` path, so there is no known version difference to test.
2. Risk: IME composition corrupted by attribute rewriting or by a model write mid-composition — Mitigation: no model change and no attribute rewrite while a composition is open on iOS; Android keeps the composing range native through an identity offset mapping; both are covered by the real-IME boundary tests.
3. Risk: mark overhead makes a record cross a cap and the draft fail to persist because of formatting — Mitigation: the failure is truthful and visible (banner or leave dialog), text and marks stay on screen, the size matrix tests the real caps.
4. Risk: a Compose or UIKit upgrade changes text-input internals — Mitigation: model and fixtures are framework-free; only the thin adapters need re-checking.
5. Risk: the server's note-content search `q` matches mark names inside stored JSON — Mitigation: backend is not changed here; plain documents already contain the `marks` key; confirm with the backend owner before release.
6. Risk: a polite announcement for each "Pending sync" settle can be frequent while typing — Mitigation: the status node is a live region only in the settled state; if the boundary test shows interruption of typing or dictation, coalesce announcements in the ViewModel without changing the spec (A13 allows it).
7. Risk: an older build rewrites the unsaved formatted draft and loses its marks (text is kept) — Mitigation: additive record, stated in the data model; saved marked notes are never altered by older builds.
8. Migration/compatibility: no migration job. Old drafts and old notes open unchanged; builds without this change show marked notes read-only and byte-preserved.
9. Risk: Android APIs 29 to 33 are not exercised by the real-boundary tests (they run on API 34) — Mitigation: none beyond the design (no `SDK_INT` branch exists in those paths). **Accepted residual risk**: same acceptance of one runtime per platform on 2026-12-19.

## Explicit Assumptions

1. The Compose BOM stays at 2024.06.00 and the iOS deployment target at 18.0 for this change.
2. UTF-16 offsets are the shared span unit; the fixtures compare text and marks, not offsets, across platforms.
3. The stored mark names are exactly `bold`, `italic`, `underline`, `strikethrough` and `code`.
4. The revised content-classification scenario is promoted to `sharedContracts/test-scenarios/` by the first US-2 task so the delivered tests keep passing until then; the Android and iOS tests of the delivered change are updated in the same task.
5. Backend behavior is unchanged and not verified by this plan.
