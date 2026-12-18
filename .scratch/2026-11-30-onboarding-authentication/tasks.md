# Tasks — Onboarding and Authentication

**Feature ID**: `onboarding-authentication`
**Input**: [implementation-plan.md](implementation-plan.md)
**Slices**: [feature_list.json](feature_list.json)

## Slices

| Slice | Delivers | Requirements | Tasks | Depends on | Acceptance tests |
|---|---|---|---|---|---|
| US-1 | A user can launch the apps, sign in using hosted Auth0, access the existing tabs, identify the active session in Settings, and sign out. | onboarding.md#FR-001, onboarding.md#FR-002, onboarding.md#FR-003, onboarding.md#FR-004, authentication.md#FR-008, authentication.md#FR-001, authentication.md#FR-002, authentication.md#FR-004, authentication.md#FR-005, app-navigation-and-settings.md#FR-002, app-navigation-and-settings.md#FR-003, sample-tabs.md#FR-001, sample-tabs.md#FR-002, settings-tab.md#FR-001, settings-tab.md#FR-002 | T001–T014, T027–T030 | None | TC-US-1-01–TC-US-1-34 |
| US-2 | A signed-in user can load and retry their actual Home note titles, switch tabs, and recover an expired access token when refresh succeeds. | authentication.md#FR-003, authentication.md#FR-006, authentication.md#FR-007, note-management.md#FR-008 | T015–T026 | US-1 | TC-US-2-01–TC-US-2-15 |

## US-1: Enter the existing tabs and manage a saved session

**Slice**: `US-1`

**Requirements**: onboarding.md#FR-001, onboarding.md#FR-002, onboarding.md#FR-003, onboarding.md#FR-004, authentication.md#FR-008, authentication.md#FR-001, authentication.md#FR-002, authentication.md#FR-004, authentication.md#FR-005, app-navigation-and-settings.md#FR-002, app-navigation-and-settings.md#FR-003, sample-tabs.md#FR-001, sample-tabs.md#FR-002, settings-tab.md#FR-001, settings-tab.md#FR-002

**Independent test**: Tap Log in, complete the authorized fixture sign-in, and dismiss browser. Home is selected in the production shell and backing out cannot reveal onboarding.

**Acceptance tests**: TC-US-1-01–TC-US-1-34

### Prerequisites

- [x] T001 [US-1] [SEC] Configure tenant/callback build settings and verify the activity and shipped launch manifest in `android/app/build.gradle.kts`, `android/app/src/main/AndroidManifest.xml`

- [x] T002 [US-1] [SEC] Wire the Auth0 Swift package, allowlisted callback and bundled configuration in `ios/NotesTakingAppiOS.xcodeproj/project.pbxproj`, `ios/NotesTakingAppiOS.xcodeproj/project.xcworkspace/xcshareddata/swiftpm/Package.resolved`, `ios/Config/Secrets.example.xcconfig`, `ios/NotesTakingAppiOS/Info.plist`

- [x] T027 [US-1] [L10N] Rename the 55 iOS `sample_*` String Catalog keys to the `<screen>_<component>_<type>` form with identical English text and unchanged rendering in `ios/NotesTakingAppiOS/Localizable.xcstrings`, `ios/NotesTakingAppiOS/Views/Sample/FoldersScreen.swift`, `ios/NotesTakingAppiOS/Views/Sample/HomeScreen.swift`, `ios/NotesTakingAppiOS/Views/Sample/SampleComponents.swift`, `ios/NotesTakingAppiOS/Views/Sample/SampleTabsScreen.swift`, `ios/NotesTakingAppiOS/Views/Sample/SettingsScreen.swift`

- [x] T028 [US-1] [NAV] Declare Android state-driven navigation: `enum class AppScreen` and a host in the shipping activity that branches on every entry (`AppScreen.<entry> ->`), delegating to the existing `AuthRoot` and tab shell in `android/app/src/main/java/com/example/notesapp/ui/navigation/AppScreen.kt`, `android/app/src/main/java/com/example/notesapp/MainActivity.kt`

- [x] T029 [US-1] [NAV] Add the iOS authenticated root `MainTabView` (NavigationStack with typed `navigationDestination(for:)` over real routes only) hosting the existing tab shell in `ios/NotesTakingAppiOS/Views/Main/MainTabView.swift`, `ios/NotesTakingAppiOS/ContentView.swift`, `ios/NotesTakingAppiOS/Views/Sample/SampleTabsScreen.swift`

- [x] T030 [US-1] [TEST] Add the iOS fail-closed UI-test HTTP boundary: -UITesting-gated loopback launch configuration and the shared `UITestHTTPTestCase` fixture harness, and move fixture-dependent UI tests onto it in `ios/NotesTakingAppiOS/Support/UITestLaunchConfiguration.swift`, `ios/NotesTakingAppiOSUITests/UITestHTTPTestCase.swift`

### Implementation

- [x] T003 [US-1] Define Android session domain models and repo contract in `android/app/src/main/java/com/example/notesapp/domain/auth/model/Session.kt`, `android/app/src/main/java/com/example/notesapp/domain/auth/repository/SessionRepository.kt`

- [x] T004 [US-1] Define Swift session domain models and repo contract in `ios/NotesTakingAppiOS/Domain/Auth/Session.swift`, `ios/NotesTakingAppiOS/Domain/Auth/SessionRepository.swift`

- [x] T005 [US-1] [SEC] [OBS] Implement Android browser gateway, protected store and lifecycle repository in `android/app/src/main/java/com/example/notesapp/data/auth/remote/Auth0Gateway.kt`, `android/app/src/main/java/com/example/notesapp/data/auth/local/AndroidSessionStore.kt`, `android/app/src/main/java/com/example/notesapp/data/auth/repository/DefaultSessionRepository.kt`

- [x] T006 [US-1] [SEC] [OBS] Implement iOS browser gateway, protected store and lifecycle repository in `ios/NotesTakingAppiOS/Data/Auth/Auth0Gateway.swift`, `ios/NotesTakingAppiOS/Data/Auth/KeychainSessionStore.swift`, `ios/NotesTakingAppiOS/Data/Auth/DefaultSessionRepository.swift`

- [x] T007 [US-1] [NAV] Wire Hilt and the Android auth root into the shipping activity in `android/app/src/main/java/com/example/notesapp/NotesApplication.kt`, `android/app/src/main/java/com/example/notesapp/MainActivity.kt`, `android/app/src/main/java/com/example/notesapp/di/AuthModule.kt`, `android/app/src/main/java/com/example/notesapp/ui/auth/screen/AuthRoot.kt`

- [x] T008 [US-1] [NAV] Wire the iOS app-scoped service container and authenticated root in `ios/NotesTakingAppiOS/AppServices.swift`, `ios/NotesTakingAppiOS/NotesTakingAppiOSApp.swift`, `ios/NotesTakingAppiOS/ContentView.swift`

- [x] T009 [US-1] [SUI] [L10N] Render Android onboarding and Settings account display, pending/error and sign-out states in `android/app/src/main/java/com/example/notesapp/ui/auth/viewmodel/AuthViewModel.kt`, `android/app/src/main/java/com/example/notesapp/ui/auth/screen/OnboardingScreen.kt`, `android/app/src/main/java/com/example/notesapp/ui/sample/screen/SampleTabsScreen.kt`, `android/app/src/main/java/com/example/notesapp/ui/sample/screen/SampleSettingsScreen.kt`, `android/app/src/main/java/com/example/notesapp/ui/sample/screen/SampleHomeScreen.kt`, `android/app/src/main/res/values/strings.xml`

- [x] T010 [US-1] [SUI] [L10N] Render iOS onboarding and Settings account display, pending/error and sign-out states in `ios/NotesTakingAppiOS/ViewModels/AuthViewModel.swift`, `ios/NotesTakingAppiOS/Views/Auth/OnboardingScreen.swift`, `ios/NotesTakingAppiOS/Views/Sample/SampleTabsScreen.swift`, `ios/NotesTakingAppiOS/Views/Sample/SettingsScreen.swift`, `ios/NotesTakingAppiOS/Views/Sample/HomeScreen.swift`, `ios/NotesTakingAppiOS/Localizable.xcstrings`

### Tests

- [x] T011 [US-1] [API] Add auth endpoint, callback and logout shared fixture cases in `sharedContracts/test-scenarios/auth0-authorization.json`, `sharedContracts/test-scenarios/auth0-token-grants.json`, `sharedContracts/test-scenarios/auth0-logout.json`

- [x] T012 [US-1] [NAV] [SEC] Verify Android session model, real browser callback, secure store, upgrade, profile and tab graph in `android/app/src/test/java/com/example/notesapp/AuthSessionIntegrationTest.kt`, `android/app/src/test/java/com/example/notesapp/AuthViewModelTest.kt`, `android/app/src/androidTest/java/com/example/notesapp/AccountJourneyTest.kt`, `android/app/src/androidTest/java/com/example/notesapp/SampleTabsJourneyTest.kt`

- [x] T013 [US-1] [NAV] [SEC] Verify iOS session model, real browser callback, secure store, upgrade, profile and tab graph in `ios/NotesTakingAppiOSTests/AuthSessionIntegrationTests.swift`, `ios/NotesTakingAppiOSTests/AuthViewModelTests.swift`, `ios/NotesTakingAppiOSUITests/AccountJourneyTests.swift`, `ios/NotesTakingAppiOSUITests/SampleTabsJourneyTests.swift`

- [x] T014 [US-1] [NAV] Register and run the platform auth-entry journeys and amend the retained tab journey fixtures in `docs/product/journey-registry.yaml`

## US-2: Load note titles and recover a rejected request

**Slice**: `US-2`

**Requirements**: authentication.md#FR-003, authentication.md#FR-006, authentication.md#FR-007, note-management.md#FR-008

**Independent test**: Load notes in Home, tap Folders, and tap Home. Previously loaded titles remain visible and Home is selected.

**Acceptance tests**: TC-US-2-01–TC-US-2-15

### Implementation

- [x] T015 [US-2] [API] [SEC] [OBS] Add Android Notes transport, title DTO mapping and scoped single-flight renewal in `android/app/src/main/java/com/example/notesapp/domain/notes/model/NoteTitle.kt`, `android/app/src/main/java/com/example/notesapp/domain/notes/repository/NoteTitleRepository.kt`, `android/app/src/main/java/com/example/notesapp/data/notes/remote/NotesService.kt`, `android/app/src/main/java/com/example/notesapp/data/notes/repository/DefaultNoteTitleRepository.kt`, `android/app/src/main/java/com/example/notesapp/data/auth/repository/DefaultSessionRepository.kt`, `android/app/src/main/java/com/example/notesapp/di/AuthModule.kt`

- [x] T016 [US-2] [API] [SEC] [OBS] Add iOS Notes transport, title DTO mapping and scoped single-flight renewal in `ios/NotesTakingAppiOS/Domain/Notes/NoteTitle.swift`, `ios/NotesTakingAppiOS/Domain/Notes/NoteTitleRepository.swift`, `ios/NotesTakingAppiOS/Data/Notes/NotesService.swift`, `ios/NotesTakingAppiOS/Data/Notes/DefaultNoteTitleRepository.swift`, `ios/NotesTakingAppiOS/Data/Auth/DefaultSessionRepository.swift`, `ios/NotesTakingAppiOS/AppServices.swift`

- [x] T017 [US-2] [SUI] [L10N] Implement title state, same-session retention and approved original Home sections in Compose in `android/app/src/main/java/com/example/notesapp/ui/notes/viewmodel/HomeViewModel.kt`, `android/app/src/main/java/com/example/notesapp/ui/sample/screen/SampleHomeScreen.kt`, `android/app/src/main/java/com/example/notesapp/ui/sample/screen/SampleTabsScreen.kt`, `android/app/src/main/res/values/strings.xml`

- [x] T018 [US-2] [SUI] [L10N] Implement title state, same-session retention and approved original Home sections in SwiftUI in `ios/NotesTakingAppiOS/ViewModels/HomeViewModel.swift`, `ios/NotesTakingAppiOS/Views/Sample/HomeScreen.swift`, `ios/NotesTakingAppiOS/Views/Sample/SampleTabsScreen.swift`, `ios/NotesTakingAppiOS/Localizable.xcstrings`

### Tests

- [x] T019 [US-2] [API] Add Notes endpoint shared title/empty/error/401/refresh fixtures in `sharedContracts/test-scenarios/notes-authenticated-titles.json`

- [x] T020 [US-2] [SEC] [NAV] Verify Android HTTP receipts, renewal races and tab persistence through the shipping entry in `android/app/src/test/java/com/example/notesapp/NotesSessionIntegrationTest.kt`, `android/app/src/test/java/com/example/notesapp/HomeViewModelTest.kt`, `android/app/src/androidTest/java/com/example/notesapp/AuthenticatedHomeJourneyTest.kt`

- [x] T021 [US-2] [SEC] [NAV] Verify iOS HTTP receipts, renewal races and tab persistence through the shipping entry in `ios/NotesTakingAppiOSTests/NotesSessionIntegrationTests.swift`, `ios/NotesTakingAppiOSTests/HomeViewModelTests.swift`, `ios/NotesTakingAppiOSUITests/AuthenticatedHomeJourneyTests.swift`

- [x] T022 [US-2] [NAV] Register the Home note-retention journey for each affected platform in `docs/product/journey-registry.yaml`

- [x] T023 [US-2] [SUI] Run all 16 Android production screen captures and native structural checks in `android/app/src/test/java/com/example/notesapp/roborazzi/OnboardingReviewCaptureTest.kt`, `android/app/src/test/java/com/example/notesapp/OnboardingStructureTest.kt`

- [x] T024 [US-2] [SUI] Run all 16 iOS Swiftshot previews and XCUITest structural checks in `ios/NotesTakingAppiOS/ReviewPreviews/OnboardingReviewPreviews.swift`, `ios/NotesTakingAppiOSUITests/OnboardingStructureTests.swift`

### Final checks

- [x] T025 [US-2] Run both app full-source and quality checks, required device suites, coverage and conformance checks before claiming pass in `.scratch/2026-11-30-onboarding-authentication/summary.md`

- [x] T026 [US-2] After required review, archive verified deltas, reconcile capability documentation, and install the approved debug builds in `docs/product/product.md`, `.scratch/2026-11-30-onboarding-authentication/summary.md`

## Dependencies & Execution Order

- US-1 owns auth configuration, secure persistence and the gated root. US-2 extends the same repository with protection for Home requests.
- Within each slice, complete domain and infrastructure before UI and verification. Use the current evidence-receipt workflow.
- Execution can start only when the tracker allows this work to become the one active feature.

## Parallel Opportunities

- Android and iOS implementation and verification can proceed independently against the shared approved product spec and fixtures.
