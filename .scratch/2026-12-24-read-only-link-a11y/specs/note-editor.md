# Note editor — delta

## MODIFIED Requirements

### Requirement: FR-029 Follow and remove a link
The apps SHALL show an internal link label in link style and let the user open its target or remove the link.

#### Scenario: AC-135 Tap in an editable note
- **WHEN** the user taps a link label in an editable note
- **THEN** the cursor is placed there and Open and Remove link are offered.

#### Scenario: AC-136 Open the target
- **WHEN** the user chooses Open
- **THEN** the target note opens in the editor, and Back returns to the note that holds the link with its edits kept as on leaving the editor.

#### Scenario: AC-137 Remove the link
- **WHEN** the user chooses Remove link
- **THEN** the label text and its marks stay and it is no longer a link.

#### Scenario: AC-138 Tap in a read-only note
- **WHEN** the user taps a link label in a read-only note or during conflict recovery
- **THEN** the target opens directly and the note is not changed.

#### Scenario: AC-141 Screen reader in a read-only note
- **GIVEN** a screen reader is on, in a read-only note or in the draft shown during conflict recovery
- **WHEN** the screen reader reaches a link
- **THEN** each link is announced as a link with its label
- **AND** activating it opens the target as AC-138 does, with the unavailable messages of AC-139 and AC-140.
