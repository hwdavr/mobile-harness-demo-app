# Authentication and Session Persistence

**Capability ID**: `authentication`
**Updated**: 2026-12-06

## User goal

Stay signed in when updating or reopening the Android app while the saved Auth0 session can still be recovered securely.

## Requirements

### Requirement: FR-001 Sign in and store credentials
The Android and iOS apps SHALL securely store credentials issued by Auth0 web authentication before granting signed-in access.

#### Scenario: AC-001 Sign in and store credentials
- **WHEN** the user completes Auth0 web sign-in requesting openid, profile, email, and offline access
- **THEN** the app securely stores the access token and any refresh and ID tokens returned by Auth0 before opening the tabs.

### Requirement: FR-002 Restore a saved session
The Android and iOS apps SHALL recover saved sessions without asking users to authenticate again at launch while credentials remain available.

#### Scenario: AC-002 Restore a saved session
- **WHEN** app launch finds a saved access token
- **THEN** the app opens the existing tabs with Home selected without showing onboarding.
- **AND** any unauthorized request from an expired session follows the renewal behavior.

### Requirement: FR-003 Recover an unauthorized request
The Android and iOS apps SHALL attempt to recover authenticated requests rejected with a 401 and retry each rejected request at most once.

#### Scenario: AC-003 Recover an unauthorized request
- **WHEN** an authenticated request receives a 401 and the same session can be renewed with a refresh token
- **THEN** the app renews that session and retries the request once with the new access token.

#### Scenario: AC-008 Retry is rejected
- **WHEN** the retried request also receives a 401
- **THEN** the app makes no further retry and the rejected session requires sign-in again if it is still current.
- **AND** the user whose session was cleared sees onboarding with a sign-in-again message.

#### Scenario: AC-009 No renewal credential
- **WHEN** an authenticated request receives a 401 and the rejected session has no refresh token
- **THEN** the app makes no retry and the rejected session requires sign-in again if it is still current.
- **AND** the user whose session was cleared sees onboarding with a sign-in-again message.

### Requirement: FR-004 Sign out
The Android and iOS apps SHALL clear saved credentials and signed-in state when the user completes sign-out.

#### Scenario: AC-004 Sign out
- **WHEN** the user completes sign-out
- **THEN** the app clears the session, returns to onboarding, and no longer offers back navigation into signed-in destinations.
- **AND** a subsequent launch remains signed out.

### Requirement: FR-005 Retain credentials across updates
The Android and iOS apps SHALL keep saved credentials available across a supported replacement update that preserves app data.

#### Scenario: AC-005 Retain credentials across updates
- **WHEN** the signed-in app is replaced by a compatible update that preserves app data and identity
- **THEN** the updated app can restore the saved session without requiring sign-in.

### Requirement: FR-006 Preserve renewal credentials
The Android and iOS apps SHALL securely save renewed session credentials before retrying an authenticated request.

#### Scenario: AC-006 Preserve renewal credentials
- **WHEN** renewal succeeds and the renewed session remains current
- **THEN** the new access token and returned rotated credentials are saved before retry.
- **AND** omitted refresh and ID tokens retain their prior values.

### Requirement: FR-007 Handle concurrent and failed renewal
The Android and iOS apps SHALL coordinate renewal per session and distinguish temporary failures from definitive rejection.

#### Scenario: AC-007 Share renewal across concurrent requests
- **WHEN** multiple unauthorized requests require renewal of the same session concurrently
- **THEN** they share one renewal and each request is eligible for at most one retry.

#### Scenario: AC-010 Ignore stale session results
- **WHEN** a sign-out or a newer sign-in changes the active session while an earlier session's request or renewal is in flight
- **THEN** the earlier result cannot restore the signed-out session, invalidate the newer one, or retry under the newer account.

#### Scenario: AC-011 Preserve a session during temporary failure
- **WHEN** renewal fails temporarily
- **THEN** the affected request fails without another attempt in the same operation and the app keeps the current credentials available for subsequent recovery.

#### Scenario: AC-012 Require login after definitive renewal rejection
- **WHEN** the identity provider definitively rejects the current session's renewal credentials
- **THEN** the app clears that session and shows onboarding with a sign-in-again message.

### Requirement: FR-008 Keep account profile details scoped to the session
The Android and iOS apps SHALL make the active Auth0 account’s available name and email accessible to Settings for the duration of that session.

#### Scenario: AC-013 Read the active account profile
- **WHEN** successful Auth0 authentication provides profile name or email values for the active account
- **THEN** those values are available to the Settings Account row.
- **AND** any saved profile details are protected with the session and excluded from logs and analytics.

#### Scenario: AC-014 Restore account profile details
- **WHEN** a saved session with previously available name or email is restored
- **THEN** Settings can display the same active account’s previously available values.

#### Scenario: AC-015 Discard the earlier account profile
- **WHEN** the active session ends or is replaced
- **THEN** the previous account’s name and email are cleared from the signed-in app state.
- **AND** late results from that earlier session cannot populate Settings for a newer account.

## Verification evidence

Verification qualification: synthetic recovery and encrypted-storage tests were reported passing. Live tenant behavior, production Activity restoration and replacement-install acceptance remain unverified.
