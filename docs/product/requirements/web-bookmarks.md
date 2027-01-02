# Web Bookmarks

**Capability ID**: `web-bookmarks`
**Updated**: 2027-01-02

> Approved by the user on 2026-11-30. Reconstructed from implementation; the tracker records this feature as awaiting review.

## User goal

Save a web address in a note and revisit it later.

## Requirements

### Requirement: FR-001 Validate bookmark addresses
The app SHALL accept only absolute HTTP or HTTPS bookmark addresses with a host, no embedded credentials or internal whitespace, and at most 2,048 characters after trimming surrounding whitespace.

#### Scenario: AC-001 Valid address
- **WHEN** the user saves an address with surrounding whitespace
- **THEN** the saved address excludes the surrounding whitespace.

#### Scenario: AC-002 Invalid address
- **WHEN** the address is blank, malformed, missing its host, uses another scheme, contains credentials or internal whitespace, or exceeds the length limit
- **THEN** Save is disabled and the address cannot be saved.

### Requirement: FR-002 Resolve bookmark details
The apps SHALL attempt to obtain plain-text page details only when a new or changed public HTTPS address is saved, using a single deadline for the entire lookup.

#### Scenario: AC-003 Details unavailable
- **WHEN** the HTTPS preview fails, returns no usable details or is unavailable offline
- **THEN** the bookmark is saved with the address host as its title and an empty description.

#### Scenario: AC-004 Unchanged address
- **WHEN** the user saves an existing bookmark without changing its validated address
- **THEN** its existing title and description are retained and no lookup runs.

#### Scenario: AC-013 Details found
- **WHEN** the public HTTPS page returns usable title or description text within the deadline
- **THEN** the bookmark keeps its entered address and shows the available plain-text details, with the address host as title if only a description was available and an empty description if only a title was available.

#### Scenario: AC-014 HTTP or non-public destination
- **WHEN** the user saves a valid HTTP address or an HTTPS address with a non-public or unverified destination
- **THEN** the app makes no page preview request to it and saves the bookmark with the address host as title and an empty description.

#### Scenario: AC-015 Deadline reached
- **WHEN** the lookup has not returned usable page details within three seconds of Save, including redirects
- **THEN** the preview wait ends and the bookmark edit proceeds with the address host as title and an empty description.

#### Scenario: AC-016 Redirect to an ineligible destination
- **WHEN** the page redirects to HTTP or to a non-public or unverified destination
- **THEN** the app does not request that destination and saves the original address with host-only details.

#### Scenario: AC-017 Response after the wait ends
- **WHEN** a result arrives after the deadline, cancellation, or loss of access to the editing session
- **THEN** it neither inserts a bookmark nor changes any saved or pending bookmark details.

#### Scenario: AC-025 Repeated Save while fetching
- **WHEN** the user attempts to submit the same address editor again during the preview wait
- **THEN** only one preview operation and one bookmark edit can result from the submission.

#### Scenario: AC-030 Request privacy
- **WHEN** the apps request preview details for a public HTTPS address
- **THEN** the request contains no note text, note identifiers, app account credentials or cookies, and diagnostic output excludes the entered address and page content.

#### Scenario: AC-031 Progress while waiting
- **WHEN** a preview request is pending after Save
- **THEN** the address editor exposes progress and does not report the note as synced. After the preview wait, the editor uses the existing note save and sync states.

#### Scenario: AC-032 Edit access lost during preview
- **WHEN** the current note or account loses edit access during a bookmark preview
- **THEN** the preview does not grant access or commit an edit to that note or to another note or account.

### Requirement: FR-003 Place and save bookmarks
The app SHALL insert a new bookmark after the focused block, or at the end of the note when no block is focused, and save the updated note.

#### Scenario: AC-005 Insert bookmark
- **GIVEN** an editable note with a focused block
- **WHEN** the user saves a new bookmark
- **THEN** the bookmark is inserted immediately after that block.

#### Scenario: AC-006 No focused block
- **WHEN** a new bookmark is saved with no focused block
- **THEN** it is appended to the note.

### Requirement: FR-004 Edit existing bookmarks
The app SHALL update an existing bookmark in place when the user saves changes to it.

#### Scenario: AC-007 Edit bookmark
- **GIVEN** an editable note with a saved bookmark
- **WHEN** the user changes its address and saves
- **THEN** the existing bookmark is updated in its current position.

### Requirement: FR-005 Preserve unfinished address input
The apps SHALL restore unfinished address input when the bookmark editor is recreated and discard it when the user explicitly cancels the edit.

#### Scenario: AC-008 Recreate editor
- **GIVEN** an unfinished address draft
- **WHEN** the bookmark editor is recreated for the same note and edit session
- **THEN** the draft remains available for editing and does not create a duplicate block.

#### Scenario: AC-018 Cancel address editing
- **WHEN** the user cancels or backs out of the bookmark editor
- **THEN** they return to the originating note, the unfinished address is discarded, and the bookmark content is unchanged.

### Requirement: FR-006 Respect note access
The app SHALL prevent bookmark changes in a read-only note.

#### Scenario: AC-009 Read-only note
- **GIVEN** a read-only note
- **WHEN** a bookmark update is attempted
- **THEN** the note is not changed.

### Requirement: FR-007 Open bookmarks in a browser
The apps SHALL open a saved bookmark in a compatible external browser when the user taps its card, including from a read-only note.

#### Scenario: AC-010 Open a supported address
- **WHEN** the user taps the card of a bookmark with a valid address, outside its actions control, and a compatible browser is available
- **THEN** the browser is launched with the saved address.

#### Scenario: AC-011 Browser unavailable
- **WHEN** the app cannot launch the bookmark address
- **THEN** the editor gives browser-opening feedback and the bookmark remains intact.

#### Scenario: AC-028 Invalid stored address
- **WHEN** a bookmark has an invalid stored address
- **THEN** opening it cannot dispatch that address to the browser.

#### Scenario: AC-029 Return to the note
- **WHEN** the user returns from the browser
- **THEN** they return to the originating note with its edits preserved under the existing editor draft rules.

### Requirement: FR-008 Confirm bookmark deletion
The app SHALL require confirmation before removing a bookmark from an editable note.

#### Scenario: AC-012 Cancel or confirm deletion
- **WHEN** the user selects Delete from the bookmark actions
- **THEN** the editor prompts for confirmation.
- **AND** dismissing the prompt retains the bookmark while confirming removes it.

### Requirement: FR-009 Preserve bookmarks in notes and drafts
The apps SHALL preserve each supported bookmark's identity, address, title, optional description and position through note editing, saving and recovery.

#### Scenario: AC-019 Cross-platform reopen
- **WHEN** a saved note with one or more bookmarks is reopened on either platform
- **THEN** the same bookmark cards show the same addresses and saved details in the same order alongside the surrounding content.

#### Scenario: AC-020 Undo and redo a bookmark edit
- **WHEN** the user undoes a bookmark insertion, address change, or confirmed deletion
- **THEN** one step restores the previous note content and Redo reapplies the same edit with the same details.

#### Scenario: AC-021 Draft recovery after restart
- **WHEN** a local note draft containing a committed bookmark edit is recovered after a restart
- **THEN** the bookmark edit and surrounding draft content are preserved under the existing editor draft rules.

#### Scenario: AC-022 Save failure, retry or unknown outcome
- **WHEN** saving the note fails or reports an unknown outcome after a bookmark edit, and the user retries
- **THEN** the existing note save and recovery behavior retains the pending edit without claiming success early or duplicating the block.

#### Scenario: AC-023 Conflict recovery
- **WHEN** an edited bookmark is in a conflicting draft
- **THEN** the draft retains the bookmark and the saved version is preserved according to existing conflict recovery rules.

#### Scenario: AC-024 Unpreservable bookmark content
- **WHEN** a stored bookmark has unrecognized or invalid data that cannot be safely preserved on edit
- **THEN** the note stays read-only and the original data is retained.

#### Scenario: AC-026 Ordinary note edits near a bookmark
- **WHEN** typing, pasting, cutting or using Backspace or Delete would otherwise replace or remove a bookmark as part of a text edit
- **THEN** the bookmark remains intact. It can be removed through confirmed deletion or Undo of its insertion.

#### Scenario: AC-027 Opening a stored note
- **WHEN** a saved note containing a bookmark is opened without making an edit
- **THEN** the stored note is not rewritten and no page details are fetched.

#### Scenario: AC-033 Bookmarks created before the upgrade
- **WHEN** a note from an earlier version contains a bookmark that meets the supported data and address rules
- **THEN** the note retains the bookmark's saved address and details. Unsupported data is protected as in AC-024.

#### Scenario: AC-034 Existing notes without bookmarks
- **WHEN** an otherwise supported note without bookmarks is opened and edited
- **THEN** its content, editability and save behavior follow the existing note editor rules.
