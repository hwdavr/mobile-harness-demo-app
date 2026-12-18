# Platform Capability Matrix

## Scope

- Feature: onboarding-authentication, Android and iOS.
- Minimum API: Android minSdk API 24. iOS deployment target 18.0.
- Target API: Android targetSdk API 34. iOS current SDK from Xcode 26.6. iOS simulator minimum runtime 18.0, and iPhone 16e 390 × 844 for design review.
- Resource owners: platform Auth0 Web Auth gateway for browser sessions, app-scoped session repository for protected storage and recovery, Home composition for authenticated transport. Only the active session owns profile and title data.

## Runtime Matrix

| Runtime/API | Capability under test | Test ID | Required behavior | Exact scoped runner command | Status |
|---|---|---|---|---|---|
| System Custom Tabs + manifest callback on API 24 and API 34 | Hosted Auth0 browser and app callback | TC-US-1-04 | The app opens the tab shell with Home selected and onboarding is removed from the back stack. | `ANDROID_SERIAL="$ANDROID_SERIAL" bash harness/scripts/run-android-instrumented-tests.sh --class com.example.notesapp.AccountJourneyTest#testOnboardingEnterHomeAfterAuthentication` | Planned |
| ASWebAuthenticationSession and the configured native callback on iOS 18+ | Hosted Auth0 browser and app callback | TC-US-1-04 | The app opens the tab shell with Home selected and onboarding is removed from the back stack. | `xcodebuild test -project NotesTakingAppiOS.xcodeproj -scheme NotesTakingAppiOS -destination 'platform=iOS Simulator,name=iPhone 16e' -derivedDataPath Build -only-testing:NotesTakingAppiOSUITests/AccountJourneyTests/testOnboardingEnterHomeAfterAuthentication` | Planned |
| AndroidKeyStore/AtomicFile on API 24 and API 34 | Secure store and process restore | TC-US-1-13 | The app opens the existing tabs with Home selected without showing onboarding. any unauthorized request from an expired session follows the renewal behavior. | `ANDROID_SERIAL="$ANDROID_SERIAL" bash harness/scripts/run-android-instrumented-tests.sh --class com.example.notesapp.AccountJourneyTest#testAuthenticationRestoreASavedSession` | Planned |
| Real Keychain across launch on iOS 18+ | Secure store and process restore | TC-US-1-13 | The app opens the existing tabs with Home selected without showing onboarding. any unauthorized request from an expired session follows the renewal behavior. | `xcodebuild test -project NotesTakingAppiOS.xcodeproj -scheme NotesTakingAppiOS -destination 'platform=iOS Simulator,name=iPhone 16e' -derivedDataPath Build -only-testing:NotesTakingAppiOSUITests/AccountJourneyTests/testAuthenticationRestoreASavedSession` | Planned |
| Shipping Retrofit/OkHttp on API 34 | Protected Notes requests and refresh | TC-US-2-01 | The app renews that session and retries the request once with the new access token. | `ANDROID_SERIAL="$ANDROID_SERIAL" bash harness/scripts/run-android-instrumented-tests.sh --class com.example.notesapp.AuthenticatedHomeJourneyTest#testAuthenticationRecoverAnUnauthorizedRequest` | Planned |
| Shipping URLSession on iOS 18+ | Protected Notes requests and refresh | TC-US-2-01 | The app renews that session and retries the request once with the new access token. | `xcodebuild test -project NotesTakingAppiOS.xcodeproj -scheme NotesTakingAppiOS -destination 'platform=iOS Simulator,name=iPhone 16e' -derivedDataPath Build -only-testing:NotesTakingAppiOSUITests/AuthenticatedHomeJourneyTests/testAuthenticationRecoverAnUnauthorizedRequest` | Planned |
| MainActivity on API 34 | Production tab return and retained title | TC-US-2-15 | The same account's titles remain visible. | `ANDROID_SERIAL="$ANDROID_SERIAL" bash harness/scripts/run-android-instrumented-tests.sh --class com.example.notesapp.AuthenticatedHomeJourneyTest#testNoteManagementReturnToHomeWithinTheSameSession` | Planned |
| XCUIApplication and shipping tab shell on iOS 18+ | Production tab return and retained title | TC-US-2-15 | The same account's titles remain visible. | `xcodebuild test -project NotesTakingAppiOS.xcodeproj -scheme NotesTakingAppiOS -destination 'platform=iOS Simulator,name=iPhone 16e' -derivedDataPath Build -only-testing:NotesTakingAppiOSUITests/AuthenticatedHomeJourneyTests/testNoteManagementReturnToHomeWithinTheSameSession` | Planned |

Replacement install retention (`authentication.md#AC-005`) has no runtime row: it is verified manually (user decision 2026-12-04; `summary.md` § Manual verification — TC-US-1-15).

## Real Platform Boundary Test

- Required: Yes on both platforms.
- Select only supported emulator/simulator or connected hardware with compatible app signing, system browser, TLS and callback registration. Use dedicated fixture identity and explicit test API configuration. Where supported, deterministic provider fixture uses the native browser. The release tenant and replacement-install verification require their declared real prerequisites.
- Observable boundaries: the browser returns to the shipping app at Home after durable write, protected Notes transport reports request/retry receipts, and restart restores only the current account. Direct repository fakes supplement those tests.
- Source indicators: MainActivity, XCUIApplication, WebAuthProvider, ASWebAuthenticationSession, AndroidKeyStore and Keychain as applicable. Review provenance separately from these mechanically detectable identifiers.
- Capture API/runtime, device model, app ID/build identity, app runner results, test counts, and redacted receipts under the slice evidence.

## Unsupported Environment Policy

- Policy: fail_loudly. Any missing Auth0 test registration, browser capability, stable signed upgrade artifacts, approved fixture service, device, runtime, matching review viewport, or scoped test runner is a nonzero outcome or Blocked.
- No passing evidence for an empty suite, skipped required runtime, release URL placeholder, or substituted fake platform callback.
- Evidence owners: platform test roles for each slice and its independent evaluator.
