# Note Sharing & Access Control — delta

## MODIFIED Requirements

### Requirement: FR-005 Find and read shared notes
The app SHALL provide the behavior described below.

*Formerly NSH-005.*

Notes marked `isShared` are available in the Folders Shared section and Home's Shared filter.
Home's All Notes results combine owned and shared notes. A note mapped to `read_only` is
non-editable in the Android editor, and a note mapped to `full_access` is editable. Home and
Folders expose enabled mutation actions only for editable notes. The repository blocks mutations when
either the supplied note or the stored note is read-only. These are client behaviors and do
not prove server-side authorization.

#### Scenario: AC-014 NSH-AC-014
- **WHEN** the described sharing operation or state occurs
- **THEN** Given a note with `isShared=true`, it appears in the Folders Shared section and the Home Shared filter.
#### Scenario: AC-015 NSH-AC-015
- **WHEN** the described sharing operation or state occurs
- **THEN** Home's All Notes results include owned and shared notes; selecting Shared filters to shared notes.
#### Scenario: AC-016 NSH-AC-016
- **WHEN** the described sharing operation or state occurs
- **THEN** A read-only note's editor controls are disabled and Share is omitted from the editor top bar and action sheet; a full-access note remains editable.
#### Scenario: AC-023 NSH-AC-023
- **WHEN** the described sharing operation or state occurs
- **THEN** Home shows its favorite, move, rename and archive options disabled for read-only shared notes, and Folders omits them. The repository does not persist mutation changes for those notes.
#### Scenario: AC-024 NSH-AC-024
- **WHEN** the described sharing operation or state occurs
- **THEN** When an HTTP response rejects a note mutation, the Android repository does not apply an offline local mutation. An I/O failure without an HTTP response may use the existing local fallback for an editable note.
