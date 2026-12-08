# Onboarding

**Capability ID**: `onboarding`
**Updated**: 2026-12-06

> Approved by the user on 2026-11-30. Reconstructed from Android source; consult the product tracker for feature review status and verification limits.

## User goal

Welcome signed-out users and let them create an account or log in.

## Requirements

### Requirement: FR-001 Show onboarding to signed-out users
The Android and iOS apps SHALL show onboarding when no signed-in session is available.

#### Scenario: AC-001 Show onboarding to signed-out users
- **WHEN** app launch determines there is no saved session
- **THEN** the app displays onboarding and the Home, Folders, and Settings tabs are unavailable.

### Requirement: FR-002 Provide sign-in and registration entry points
The Android and iOS apps SHALL provide Create account and Log in actions that open the same hosted authentication flow.

#### Scenario: AC-002 Create an account
- **GIVEN** onboarding is displayed
- **WHEN** the user selects Create account
- **THEN** the hosted flow opens, where the user can choose account creation.

#### Scenario: AC-004 Log in to an existing account
- **GIVEN** onboarding is displayed
- **WHEN** the user selects Log in
- **THEN** the same hosted flow opens for sign-in.

### Requirement: FR-003 Enter the tabs after authentication
The Android and iOS apps SHALL enter the existing tab shell after successful authentication and retain onboarding when sign-in does not complete.

#### Scenario: AC-003 Enter Home after authentication
- **WHEN** authentication succeeds from onboarding and the session is saved
- **THEN** the app opens the tab shell with Home selected and onboarding is removed from the back stack.

#### Scenario: AC-005 Authentication fails
- **WHEN** authentication or first session storage reports an error
- **THEN** the user remains on onboarding, sees an actionable error, and can try again.

#### Scenario: AC-007 Cancel authentication
- **WHEN** the user dismisses the hosted authentication flow
- **THEN** onboarding is ready for another attempt and no signed-in session is created.

#### Scenario: AC-008 Avoid overlapping authentication attempts
- **WHEN** either account action is selected again while an authentication attempt is pending
- **THEN** a single authentication attempt remains active.

### Requirement: FR-004 Introduce the app
The Android and iOS apps SHALL show the introduction before the account choices.

#### Scenario: AC-006 View the introduction
- **WHEN** onboarding is displayed
- **THEN** the user sees “Write your ideas”, the onboarding illustration, and “Save and share notes” before the account choices.
- **AND** the account choices include the prompt “Have an account?” alongside Log in.
