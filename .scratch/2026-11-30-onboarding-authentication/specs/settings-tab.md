# Settings Tab — delta

## MODIFIED Requirements

### Requirement: FR-001 Display account information
The Android and iOS apps SHALL show the active Auth0 account’s available name and email in the Settings Account row.

#### Scenario: AC-001 Show name and email
- **GIVEN** the signed-in profile contains a usable name and a distinct usable email
- **WHEN** the user opens Settings
- **THEN** the Account row displays the name as its primary value and the email as its secondary value.

#### Scenario: AC-002 Profile unavailable
- **GIVEN** the active session has neither a usable name nor a usable email
- **WHEN** the user opens Settings
- **THEN** the Account row displays “Signed in”.

#### Scenario: AC-010 Name available alone
- **GIVEN** the signed-in profile has a usable name and no usable email
- **WHEN** the user opens Settings
- **THEN** the name is the Account row’s only identity value.

#### Scenario: AC-011 Email available alone
- **GIVEN** the signed-in profile has a usable email and no usable name
- **WHEN** the user opens Settings
- **THEN** the email is the Account row’s only identity value.

#### Scenario: AC-012 Name and email have the same text
- **GIVEN** the signed-in profile’s name and email have the same text after trimming whitespace
- **WHEN** the user opens Settings
- **THEN** the Account row displays that value once.

### Requirement: FR-002 Sign out
The Android and iOS apps SHALL provide Sign out in the Account section of the signed-in Settings tab.

#### Scenario: AC-003 Successful sign-out
- **WHEN** the user selects Sign out and the operation succeeds
- **THEN** the app returns to onboarding as described in [Authentication FR-004](authentication.md#fr-004-sign-out).

#### Scenario: AC-013 Sign-out is pending
- **WHEN** the user starts sign-out and the operation is pending
- **THEN** Settings shows “Signing out…” and retains the active account row.
- **AND** Sign out cannot be triggered again while the operation is pending.
