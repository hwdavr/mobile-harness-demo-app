# Implementation Plan — Onboarding and Authentication

**Feature ID**: `onboarding-authentication`
**Workspace**: `.scratch/2026-11-30-onboarding-authentication/`
**Workflow**: harness-planning
**Lane**: sliced
**Date**: 2026-12-01
**Status**: Approved — user, 2026-12-01; amendment (baseline conformance, T027–T030) approved — user, 2026-12-02

## Product Requirements

| Artifact | Capability file | Requirement IDs | Approved SHA-256 | Approved by / date |
|---|---|---|---|---|
| `intent.md` | — | SC-001–SC-006 | `e29afe4e2c545d9d3f28b14c1c4ba1f0dad5d368f507a41f0b689d06294692c9` | user, 2026-12-01 |
| `design.md` | — | US-1, US-2 | `32c00eef785a2f96f993a8df0d9a0f7f891ba9361dafd536a2d8f8e1285d94dd` | user, 2026-12-01 |
| `specs/app-navigation-and-settings.md` | `docs/product/requirements/app-navigation-and-settings.md` | MODIFIED FR-002, FR-003 | `e6273938ab98ba3a9f39e307bea2e078b8500c22a362899ca17585c82a022065` | user, 2026-12-01 |
| `specs/authentication.md` | `docs/product/requirements/authentication.md` | ADDED FR-008, MODIFIED FR-001–FR-007 | `8f8253151f5da29dfe56edf0987d8afe85711393f17926e1f480317d5c225ff1` | user, 2026-12-01 |
| `specs/note-management.md` | `docs/product/requirements/note-management.md` | ADDED FR-008 | `475153ea3a80712f6c2ed4ab4f3295faea0bd18c6b922ee662ad90b7db572175` | user, 2026-12-01 |
| `specs/onboarding.md` | `docs/product/requirements/onboarding.md` | MODIFIED FR-001–FR-004 | `2ce004bad0a2460ecf3a9ad500eb68dd0dbeca86b8f18f4bf7e303fe6ec2efe8` | user, 2026-12-01 |
| `specs/sample-tabs.md` | `docs/product/requirements/sample-tabs.md` | MODIFIED FR-001, FR-002 | `093704eaa6ec2898ac5ac97beaf44d842d361d82a786d421cf854290e54862dc` | user, 2026-12-01 |
| `specs/settings-tab.md` | `docs/product/requirements/settings-tab.md` | MODIFIED FR-001, FR-002 | `4e9ffdf07a6a937301b326c06b66248faa743971ea454d6075de8f3ea11e58b2` | user, 2026-12-01 |

## Summary

Put the existing Home, Folders, and Settings tabs behind a secure hosted Auth0 session on Android and iOS. US-1 ships launch, browser sign-in, session retention, Settings profile and sign-out. US-2 adds the protected read-only Home titles and a session-scoped single refresh/retry path for unauthorized requests. [Approved UI contract](UI_contract.md) maps all 16 states to the canonical design.

## Technical Context

- **Platforms in scope**: Android and iOS.
- **Language/Version**: Kotlin 2.0.0 on JVM 17, Compose, Swift 5 language mode with SwiftUI and Xcode 26.6 in the current checkout.
- **Primary dependencies**: Existing Android Hilt, Auth0.Android 2.10.2, Retrofit 2.11 and OkHttp 4.12. iOS adds Auth0.swift 3.3.1 by Swift Package Manager, uses Apple Security and URLSession. [Auth0.swift release](https://github.com/auth0/Auth0.swift/releases/tag/3.3.1) · [Auth0 Android SDK](https://github.com/auth0/Auth0.Android)
- **Storage**: One versioned secure session payload per installation. Android uses an AndroidKeyStore AES-GCM key and encrypted AtomicFile under no-backup storage. iOS uses a single Keychain generic-password item marked AfterFirstUnlockThisDeviceOnly. Note titles are held in memory for the current session only.
- **Network/API**: Hosted Auth0 Authorization Code + PKCE, Auth0 token grant and SDK browser-session logout, and the existing protected `GET /v1/items?type=note` operation in `sharedContracts/openapi.yaml`.
- **Verification layers**: JVM / Swift unit and integration, production-entry UI and OS tests, deterministic design state checks.
- **Targets**: Android minSdk 24 and targetSdk 34. iOS minimum 18.0. Review frame size 390 × 844 logical units. Device tooling, credentials, and protected service requirements are in the [platform capability matrix](platform-capability-matrix.md).
- **Constraints**: App provides no secret to Auth0 as a public client. Provider callbacks, auth profile data, and backend data cross trust boundaries. English design copy comes from platform resources. The existing illustrative Folders and sample Settings controls retain their approved treatment. Ready Settings name/email and pending sign-out match the canonical frames.
- **Unknowns**: None for architecture. Release and test environments need valid application registrations, test user policy and a non-placeholder HTTPS service URL. Absent configuration fails closed and blocks relevant runtime evidence.

## Rule Applicability

| Rule ID | Rule document | Decision | Feature-specific trigger or reason | Planned work and evidence |
|---|---|---|---|---|
| ARCH | `android-architecture.md` / `ios-architecture.md` | Required | App-scoped session ownership and layer boundaries | Domain contracts, platform-specific data implementations, scoped UI models, architecture source gates. |
| IMPL | `implementation-rules.md` | Required | Production session and request state machines | End-to-end mapped scenarios and reviewed state transitions. |
| TEST | `testing-strategy.md` | Required | Auth, session and Notes behavior on both platforms | Scenario coverage and scoped unit, integration, and platform-bound commands. |
| SUI | `compose-rules.md` / `swiftui-rules.md` | Required | New onboarding and changed Home and Settings states | Use named visual tokens, resource-backed labels, and approved design references. The explicit December 1 onboarding and retained sample appearance exceptions apply to their documented visual boundaries. |
| L10N | `localization-rules.md` | Required | Status, errors, labels, and accessibility copy | Android string resources and iOS String Catalog plus platform localization checks. |
| NAV | `navigation-rules.md` | Required | Signed-in root replacement, hosted callback return, and tab return | Real production-entry journeys with post-return assertions for both slices. |
| API | `api-contract-rules.md` | Required | Auth0 grant/logout and new consumption of existing Notes DTO | Use provider SDK contract and shared OpenAPI. Bound and map Notes item data, exercise each request using fixtures. |
| OBS | `observability.md` | Required | Asynchronous browser, storage, renewal and retry failures | Redacted event categories using Android Log or iOS Logger and inspectability evidence. |
| ANL | `analytics-rules.md` | Not applicable — analytics: none | No analytics events are in approved scope | Review for absence of profile, token or note telemetry. |
| SEC | `android-security.md` / `ios-security.md` | Required | OAuth, callback allowlists, auth storage, TLS and protected client | Exact callback registration, app-owned token lifecycle, privacy coverage and shipping-entry device checks. |

## Phase 0 — Research

| Unknown | Decision | Rationale | Alternatives considered |
|---|---|---|---|
| Native hosted authorization | Existing Auth0.Android 2.10.2 and Auth0.swift 3.3.1 Web Auth. Use the vendor browser adapter for Authorization Code with PKCE, state, and session-bound callback validation. | Retains Auth0 hosted flow and platform presentation. Native app remains a public client. | Handwritten OAuth browser callback/token exchange, embedded WebView. |
| Trusted profile | Use available name/email from the initial authenticated, SDK-validated ID token of the current OIDC subject. Sanitize display values, keep them within the session, and preserve them on renewal when omitted. | Uses already requested profile and email scopes. Avoids a second profile endpoint or decoding user identity from the access token. | Additional UserInfo request, fabricated name, inferred identity. |
| Restore and unauthorized behavior | Application-owned encrypted persistence stores the original usable access-token snapshot and renews on protected request 401. App logic serializes persistence and renewal with a per-session generation and access-token snapshot check. | Gives precise single-retry and stale-result semantics with omitted optional fields and testable durability. | SDK storage that implicitly renews on startup, removing credentials after temporary network failures. |
| Notes and scope | Reuse `GET /v1/items?type=note`, map only a nonblank stable ID and optional title, and use state-scoped Home loading. Keep the approved dummy folder strip static in loaded Home. | Provides production recovery through the existing catalog API and keeps decorative folder fixtures independent of the account. | New titles API, local note database, folder sync, synthetic hidden request. |
| Sign-out order | While signing out, disable duplicate action and preserve active profile display. Use SDK browser-session clearing first. Clear secure storage and publish signed-out state only after success. Cancellation or failure keeps the matching active session and reports a recoverable error. | Prevents reporting sign-out before local credentials are removed and honors the approved failure state. | Clear credentials before an external cancellation can be handled, add another account UI surface. |
| Deterministic tests and release boundary | Use explicit dedicated test target or test-only composition inputs. The actual shipping entry points and transport are exercised with controlled network and browser endpoints in device suites. Require HTTPS for real environments. | Prevents production credential use and excludes bypasses from release builds. | Tests through composable/view previews alone, test networking that silently falls back to production. |

## Phase 1 — Design

### Project Structure

| Layer | Files affected | Change type |
|---|---|---|
| Android bootstrap and build | `android/app/build.gradle.kts`, `android/app/src/main/AndroidManifest.xml`, `android/app/src/main/java/com/example/notesapp/NotesApplication.kt`, `android/app/src/main/java/com/example/notesapp/MainActivity.kt` | Modify configuration, backed callback restrictions and Hilt composition |
| Android auth domain/data | `android/app/src/main/java/com/example/notesapp/domain/auth/model/Session.kt`, `android/app/src/main/java/com/example/notesapp/domain/auth/repository/SessionRepository.kt`, `android/app/src/main/java/com/example/notesapp/data/auth/remote/Auth0Gateway.kt`, `android/app/src/main/java/com/example/notesapp/data/auth/local/AndroidSessionStore.kt`, `android/app/src/main/java/com/example/notesapp/data/auth/repository/DefaultSessionRepository.kt`, `android/app/src/main/java/com/example/notesapp/di/AuthModule.kt` | New |
| Android auth UI | `android/app/src/main/java/com/example/notesapp/ui/auth/viewmodel/AuthViewModel.kt`, `android/app/src/main/java/com/example/notesapp/ui/auth/screen/AuthRoot.kt`, `android/app/src/main/java/com/example/notesapp/ui/auth/screen/OnboardingScreen.kt`; `android/app/src/main/java/com/example/notesapp/ui/sample/screen/SampleTabsScreen.kt`, `android/app/src/main/java/com/example/notesapp/ui/sample/screen/SampleSettingsScreen.kt`, `android/app/src/main/res/values/strings.xml` | Add auth screens/state and wire existing tabs, account row and strings |
| Android Notes | `android/app/src/main/java/com/example/notesapp/domain/notes/model/NoteTitle.kt`, `android/app/src/main/java/com/example/notesapp/domain/notes/repository/NoteTitleRepository.kt`, `android/app/src/main/java/com/example/notesapp/data/notes/remote/NotesService.kt`, `android/app/src/main/java/com/example/notesapp/data/notes/repository/DefaultNoteTitleRepository.kt`, `android/app/src/main/java/com/example/notesapp/ui/notes/viewmodel/HomeViewModel.kt`; `android/app/src/main/java/com/example/notesapp/ui/sample/screen/SampleHomeScreen.kt` | New contracts/data/state and modify existing Home |
| iOS bootstrap and configuration | `ios/NotesTakingAppiOS.xcodeproj/project.pbxproj`, `ios/NotesTakingAppiOS.xcodeproj/project.xcworkspace/xcshareddata/swiftpm/Package.resolved`, `ios/Config/Secrets.example.xcconfig`, `ios/NotesTakingAppiOS/Info.plist`, `ios/NotesTakingAppiOS/NotesTakingAppiOSApp.swift`, `ios/NotesTakingAppiOS/ContentView.swift`, `ios/NotesTakingAppiOS/AppServices.swift` | Modify build/runtime config and app entry, add package lock and composition |
| iOS auth domain/data | `ios/NotesTakingAppiOS/Domain/Auth/Session.swift`, `ios/NotesTakingAppiOS/Domain/Auth/SessionRepository.swift`, `ios/NotesTakingAppiOS/Data/Auth/Auth0Gateway.swift`, `ios/NotesTakingAppiOS/Data/Auth/KeychainSessionStore.swift`, `ios/NotesTakingAppiOS/Data/Auth/DefaultSessionRepository.swift` | New |
| iOS auth UI | `ios/NotesTakingAppiOS/ViewModels/AuthViewModel.swift`, `ios/NotesTakingAppiOS/Views/Auth/OnboardingScreen.swift`; `ios/NotesTakingAppiOS/Views/Sample/SampleTabsScreen.swift`, `ios/NotesTakingAppiOS/Views/Sample/SettingsScreen.swift`, `ios/NotesTakingAppiOS/Localizable.xcstrings` | Add auth screens/state and wire existing tabs, account row and strings |
| iOS Notes | `ios/NotesTakingAppiOS/Domain/Notes/NoteTitle.swift`, `ios/NotesTakingAppiOS/Domain/Notes/NoteTitleRepository.swift`, `ios/NotesTakingAppiOS/Data/Notes/NotesService.swift`, `ios/NotesTakingAppiOS/Data/Notes/DefaultNoteTitleRepository.swift`, `ios/NotesTakingAppiOS/ViewModels/HomeViewModel.swift`; `ios/NotesTakingAppiOS/Views/Sample/HomeScreen.swift` | New contracts/data/state and modify existing Home |
| Baseline conformance — Android | `android/app/src/main/java/com/example/notesapp/ui/navigation/AppScreen.kt`, `android/app/src/main/java/com/example/notesapp/MainActivity.kt` | New enum plus host branching; satisfies the navigation checker's state-driven layout (no Navigation Compose files). Existing `AuthRoot.kt` is the branch target. |
| Baseline conformance — iOS | `ios/NotesTakingAppiOS/Views/Main/MainTabView.swift`, `ios/NotesTakingAppiOS/ContentView.swift`, `ios/NotesTakingAppiOS/Support/UITestLaunchConfiguration.swift`, `ios/NotesTakingAppiOSUITests/UITestHTTPTestCase.swift`, `ios/NotesTakingAppiOS/Localizable.xcstrings`, `ios/NotesTakingAppiOS/Views/Sample/FoldersScreen.swift`, `ios/NotesTakingAppiOS/Views/Sample/HomeScreen.swift`, `ios/NotesTakingAppiOS/Views/Sample/SampleComponents.swift`, `ios/NotesTakingAppiOS/Views/Sample/SettingsScreen.swift` | New root and test boundary; rename the 55 `sample_*` keys. |
| Shared | `docs/product/journey-registry.yaml`, `sharedContracts/test-scenarios/auth0-authorization.json`, `sharedContracts/test-scenarios/auth0-token-grants.json`, `sharedContracts/test-scenarios/auth0-logout.json`, `sharedContracts/test-scenarios/notes-authenticated-titles.json` | Update journey ownership and add shared fixtures |
| Verification source | Planned paths and scoped method names in [test-plan.md](test-plan.md). Keep runtime-only input in each platform’s test target or debug-only QA entry. | Add planned verification while preserving the shipped tab graph |

### Baseline conformance (amendment 2026-12-02)

`check-full-source-rules.sh` was red on the unmodified tree on both platforms, which blocked Verify Baseline. The Android Compose-token (`SampleColors.kt` into `AppColors.kt`) and edge-to-edge insets violations were repaired before Implement and are recorded in `summary.md`. The rest is planned here as US-1 Prerequisites T027–T030, so each slice closes with both full-source bundles at exit 0, no suppressions:

- **Android navigation**: use the checker's state-driven layout. `AppScreen` lists the root screens (restoring, onboarding, signed-in tabs). The host lives in `MainActivity.kt`, which is also the production activity mounted by the planned instrumented journeys, satisfying the production-test mount rule. No Navigation Compose graph is introduced.
- **iOS navigation**: `MainTabView` becomes the authenticated root hosting the existing tab shell inside a `NavigationStack`. The shipped app has no pushed destination, so the checker's typed `navigationDestination(for:)` requirement is a documented false positive. `Exception — approved by user, 2026-12-02`: no placeholder route or enum is added (rule `IMPL`); the single remaining iOS NAV diagnostic ("root navigation must handle typed routes with navigationDestination(for:)") is recorded as an accepted exception in `summary.md`, with no suppression directive. The exception ends when a real pushed destination is added; that change adds the typed route and removes the exception.
- **iOS localization**: rename the 55 `sample_*` keys mechanically; English text, accessibility labels and rendered pixels must not change (approved sample-tabs captures remain the reference).
- **iOS UI-test boundary**: add the loopback, `-UITesting`-gated fail-closed launch configuration and shared HTTP test case that the auth fixtures in US-1 need anyway.

### Verification exception — mock Auth0 setup (2026-12-02)

`Exception — approved by user, 2026-12-02`: the user will not sign in by hand on every run, so the repeatable Auth0-dependent rows (Android TC-US-1-04 and the TC-US-1-12 token-storage part, and the iOS real-Auth0 rows) are verified with the planned mock setup (fake gateway/fixtures) instead of a new real-hosted-login test class. No `androidx.test.uiautomator` dependency or test account is added.

- **Boundary:** applies only to the hosted login and logout steps. Session storage, restore, profile, sign-out ordering, navigation and the shipped `MainActivity` / iOS app entry stay under their planned on-device tests.
- **What stays true:** mock-based rows are supplemental evidence. They never count as a real hosted-login PASS. `summary.md` records the real hosted-login boundary as "not verified by automation" with the observed manual facts (hosted page reached, scope, cancel path).
- **Ends when:** the user asks for a real-boundary test class or provides a fixture account.
- **Additional US-1 exceptions, approved by user, 2026-12-02:** (1) `TC-US-1-15` (replacement install) is removed from `real_boundary_test_ids` and is reported as not verified, because no earlier and newer signed builds exist; (2) the Android coverage shortfall (52.22% against the 80% target, with the device-only `AndroidSessionStore` and `Auth0WebAuthGateway` outside the JVM Kover report) is accepted and documented, with no build change; (3) the Android API matrix for US-1 is API 33 only, with API 24 and 34 recorded as not run.
- **Gate effect:** `TC-US-1-04` is removed from `real_boundary_test_ids` in `feature_list.json` (user-approved 2026-12-02), and the Android and iOS `J-AUTH-ENTRY-*` journey boundary text in `docs/product/journey-registry.yaml` says mock-verified. Real-boundary row `TC-US-1-13` (keystore and keychain restore) stays in the list.
- **US-1 exception, approved by user, 2026-12-04:** `TC-US-1-15` (replacement install) is removed from the test plan, `feature_list.json`, the capability matrix, and both apps' test suites. `authentication.md#AC-005` is verified manually instead (`summary.md` § Manual verification — TC-US-1-15); the Spec Coverage Matrix marks FR-005, AC-005, and SC-002 `Out of scope — verified manually`.

### Data Model & Persistence

- Model Session as an opaque identity, authenticated generation, access token and optional refresh/ID token, expiry metadata and optional display profile values. Only trimmed nonblank provider values feed display. Same name and email render once. Repo retains credentials in data/domain boundaries and exposes token-free identity and state to ViewModels.
- Serialize session writes and invalidation. Authenticate and commit the complete encrypted record before replacing onboarding with Home. On app boot resolve an existing verified local payload once. If absent or unreadable, onboarding remains usable. Store schema version and key/item namespace are stable across updates. No Room or SwiftData changes. Existing minimum entry builds contain no shipped session format to import.
- During sign-out, mark the matching generation pending and clear local storage and current in-memory profile only after the hosted flow reports success. Invalidate pending work by generation. A failure preserves the current generation and displays a recoverable error. Keep a new account isolated from callbacks and note data from a prior one.
- Notes mapping returns stable ID plus display title. Missing or blank title uses the resource-backed Untitled note label. Body, timestamps and user data stay outside presentation and persistence. Home state belongs to the session, retaining its titles across tab changes and discarding old results when generation changes.
- For protected requests, capture generation and access credential at send time. On 401 coalesce one in-flight renewal per generation and reuse an already committed newer credential from the same generation if the response was stale. Apply refresh only if still current, preserving omitted optional credentials, and commit before one retry. Repeated 401 invalidates only the matching current generation and matching access credential. Definitive refresh denial goes to sign-in. Transient timeout, connectivity failure, 429/5xx or storage failure preserves the session for later recovery. Each call has at most one replay.

### API Contract Changes

- **Classification**: None to the existing backend contract.
- **Force update required**: No. Existing clients and service fields remain compatible.
- **OpenAPI status**: Existing `GET /v1/items?type=note`, bearerAuth, item ID/name and 401 contract. Provider OAuth is external to the Notes OpenAPI, accessed by the pinned platform SDKs.
- **Shared JSON scenarios**: `auth0-authorization.json`, `auth0-token-grants.json`, `auth0-logout.json`, and `notes-authenticated-titles.json`, all under `sharedContracts/test-scenarios/`. Verify configured callback targets and provider error classification. Do not add a Notes mutation or folder endpoint.

### UiState Design

| Owner | State | Transitions |
|---|---|---|
| AuthRoot ViewModel | Restoring / signed out ready / pending / recoverable error / session expired / signed in | Launch restore, browser cancellation or success with durable write, logout success, definitive session invalidation. Session expiry text uses a localized resource. |
| Settings account content | Available profile values / one value / generic signed-in status, paired with idle / signing out / failed | Render auth state and send one Sign out event. Keep current profile visible while signing out. Preserve tabs and action/progress geometry. |
| Home ViewModel | Initial shell / loading / populated / empty / retriable error | New/current session starts one request. Read-only titled cards obey the approved original Recent Folders and Notes in Ideas visuals in loaded Home. Consider the preview folder counts and highlight presentation-only. |

### UI State Stages

| Stage ID | Reused registered components | Implementation |
|---|---|---|
| UI-01 | None — no registered component applies | Restoration status from the shipped auth root. |
| UI-02 | None — no registered component applies | Existing onboarding artwork, account actions, and localized copy. |
| UI-03 | None — no registered component applies | Pending hosted login and disabled duplicate actions. |
| UI-04 | None — no registered component applies | Recoverable localized sign-in error. |
| UI-05 | None — no registered component applies | Expired session prompt. |
| UI-06 | None — no registered component applies | Existing tabs behind signed-in root. |
| UI-07 | None — no registered component applies | Loading titles in Home. |
| UI-08 | None — no registered component applies | Original Home folders preview and read-only title grid. |
| UI-09 | None — no registered component applies | Empty Notes result. |
| UI-10 | None — no registered component applies | Retryable Notes error. |
| UI-11 | None — no registered component applies | Existing Folders preview with active tab navigation. |
| UI-12 | None — no registered component applies | Active account name and email plus Sign out. |
| UI-13 | None — no registered component applies | Single available identity value. |
| UI-14 | None — no registered component applies | Generic signed-in status. |
| UI-15 | None — no registered component applies | Inline sign-out progress with retained identity. |
| UI-16 | None — no registered component applies | Recoverable sign-out error with retained identity. |

## Platform Capability & Environment Contract

- **Platform-bound**: Yes — see [platform-capability-matrix.md](platform-capability-matrix.md).
- Missing browser, callback registration, supported device runtime, signing/configuration, authorized test account, or safe fixture endpoint blocks the corresponding verification. Missing release Notes configuration must not fall back to the checked-in placeholder URL.

## Test Strategy

See [test-plan.md](test-plan.md) for acceptance, deterministic fixture coverage, real platform journeys and design conformance.

## Delivery

[tasks.md](tasks.md) orders work for US-1 and US-2. [feature_list.json](feature_list.json) defines both slices and their initial status. US-1 can ship the gated tabs, protected account state and Settings sign-out. US-2 adds the real Notes title list and recovery, and owns the full UI conformance review. Follow the lifecycle gate for the active tracker before starting the generator.

## Risks & Migration Notes

1. Tenant app registration mismatch blocks browser return. Configure exact per-platform native-client callback and logout URLs for each app ID, require the SDK PKCE/state checks and use platform-associated HTTPS callback where supported and provisioned for the release identity. Use only the allowlisted private callback configured for the test identity otherwise. Verify the effective merged app registration.
2. Session renewal races can misapply a previous account’s token or titles. Bind operations to their generation and original credential, serialize encrypted updates and drop results from ended generations.
3. The checked-in tab journeys expect direct launch. Update those fixtures to establish a signed-in session through the shipping app before verifying tab navigation and preserve the tab return behavior.
4. Replacement-update evidence requires the same app identity/signing and existing app data. Keep secure namespaces stable. Missing supported before/after builds or device runner blocks this claim.

## Explicit Assumptions

1. Onboarding entry remains system-browser hosted. Both onboarding actions request the same tenant flow and share its verified callback path.
2. Session profile hydration uses Auth0-provided claims only. The folder sample items are static visuals and never use Notes service data.
3. Programmatic restore has no live backend dependency until the signed-in Home loads notes. Store reads are off the Android main thread, and SwiftUI state changes stay on the main actor.
