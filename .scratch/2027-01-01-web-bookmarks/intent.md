# web-bookmarks — Web bookmarks in notes

**Mode**: rigorous
**Mode Reason**: Untrusted web addresses are opened through the operating system and used for external HTTPS requests. Rule `SEC` applies.
**Author**: Codex
**Status**: Approved — user, 2027-01-01; amendment (tapping the card opens the website, no Open button) approved — user, 2027-01-02
**Input**: “Use harness-router to implement the next feature”
**Selection**: “And select web bookmark” — Web bookmarks on Android and iOS.
**UI scope**: Yes — note editor, Advanced blocks panel, bookmark editor, bookmark card and actions, and browser-opening feedback.

## Problem

Web bookmark is disabled in the current note editor on both platforms. Users cannot create a dedicated bookmark card or open one through that editor.

## Proposed Outcome

- Users can place, edit, delete and revisit bookmarks in notes. Users with read-only access can follow saved addresses.
- Saving a new or changed public HTTPS address tries to retrieve page details. An unavailable or ineligible preview still leaves a usable bookmark.

**Success criteria**

- **SC-001** A bookmark saved on either platform reopens on both with its address, details, and order intact.
- **SC-002** Tapping a bookmark launches a compatible external browser from editable and read-only notes, or explains a failure while keeping the bookmark.
- **SC-003** A public HTTPS address can supply a plain-text title and description. A lookup that fails or reaches the deadline saves usable host-only details. HTTP and private addresses never trigger a page preview request.

## Affected Users and Systems

- **Users**: Android and iOS note authors and readers, including readers with view-only access.
- **Systems**: note editor, ordered note content, undo and redo, drafts and sync, external browser and public HTTPS page details.

| Capability | Delta file | Change |
|---|---|---|
| `web-bookmarks` | `specs/web-bookmarks.md` | MODIFIED FR-002, FR-005 and FR-007. ADDED FR-009. Retain FR-001, FR-003, FR-004, FR-006 and FR-008. |
| `document-blocks` | `specs/document-blocks.md` | MODIFIED FR-001 to enable the Web bookmark tile. |
| `note-editor` | `specs/note-editor.md` | MODIFIED FR-017 and FR-035 to recognize safely preservable bookmark blocks and enable the tile. |

## User Scenarios

### US-1 — Save and revisit an address (Priority: P1)

An author adds, edits or deletes a bookmark from the note editor. A reader opens the saved address in a browser. The bookmark works with host-only details through saves, drafts and recovery.

**Why this priority**: A durable address that readers can revisit delivers the core bookmark behavior independently of preview availability.
**Independent Test**: Add a bookmark, reopen it on either platform, open it from a read-only note, and verify edit, confirmed deletion and undo in an editable note.
**Requirements**: web-bookmarks.md#FR-005, web-bookmarks.md#FR-007, web-bookmarks.md#FR-009, document-blocks.md#FR-001, note-editor.md#FR-017, note-editor.md#FR-035

**Retained capability requirements**: `web-bookmarks.md#FR-001`, `web-bookmarks.md#FR-003`, `web-bookmarks.md#FR-004`, `web-bookmarks.md#FR-006` and `web-bookmarks.md#FR-008` remain in scope for US-1 as defined in the living capability.

### US-2 — Recognize a page from its details (Priority: P2)

An author saves a new or changed address. A public HTTPS page can supply details within a bounded wait. The bookmark keeps working when the lookup cannot run or does not succeed.

**Why this priority**: Page details make bookmarks recognizable and build on the usable bookmark flow in US-1.
**Independent Test**: Save with a controlled public HTTPS success, deadline, and ineligible destination. Reopen the resulting bookmarks and verify their saved addresses and details.
**Requirements**: web-bookmarks.md#FR-002

## Invariants

| ID | Must always hold | Scope | Proven by | Stories |
|---|---|---|---|---|
| INV-1 | Bookmark changes preserve unrelated content and the original data of a document that cannot be safely edited. | Logic + UI | `web-bookmarks#AC-019`, `web-bookmarks#AC-020`, `web-bookmarks#AC-021`, `web-bookmarks#AC-022`, `web-bookmarks#AC-023`, `web-bookmarks#AC-024`, `web-bookmarks#AC-026`, `web-bookmarks#AC-027`, `web-bookmarks#AC-033`, `web-bookmarks#AC-034`, `note-editor#AC-028` | US-1, US-2 |
| INV-2 | Viewing a bookmark never grants permission to change it. The browser opens only a validated address selected by the user. | Logic + UI | `web-bookmarks#AC-009`, `web-bookmarks#AC-010`, `web-bookmarks#AC-011`, `web-bookmarks#AC-028`, `web-bookmarks#AC-029`, `web-bookmarks#AC-032` | US-1, US-2 |
| INV-3 | Preview failures never prevent saving a valid bookmark. Preview requests on save contact only eligible public HTTPS destinations and never carry note data or session credentials. | Logic + UI | `web-bookmarks#AC-003`, `web-bookmarks#AC-004`, `web-bookmarks#AC-014`, `web-bookmarks#AC-015`, `web-bookmarks#AC-016`, `web-bookmarks#AC-017`, `web-bookmarks#AC-025`, `web-bookmarks#AC-030`, `web-bookmarks#AC-031` | US-2 |

## Key Entities

- **Web bookmark**: an ordered block with a stable identity, a validated address, a display title, and an optional description. The entered address remains the link target when page details are retrieved through a redirect.
- **Address draft**: unfinished add or edit input tied to the current note and, for edits, the bookmark being edited.

## User Flow and Navigation

- **Add**: In an editable note, choose Add, then Web bookmark. Enter an address and choose Save. Insert the bookmark after the focused block, or at the end when no block has focus.
- **Edit and delete**: Use the bookmark's actions. Editing keeps the block in place. Deleting requires confirmation.
- **Cancel**: Cancel or Back from the address editor returns to the note without committing a bookmark change.
- **Open**: Tap the saved bookmark card. The external browser opens the address, and returning brings the user back to the same note. If opening fails, the note remains visible and the editor gives feedback.

## Constraints

- Both platforms retain editor access, autosave, draft and conflict protections. Bookmark actions and feedback follow the design system and are accessible with stable test identifiers.
- Page details are bounded plain text. A preview request carries only the address needed for the request and sends no note content, app account credentials or cookies.

**Out of scope**

- Charts, inline web links, preview images or embedded pages, manually editing preview details, background refresh after Save, new backend endpoints, and changes to note sharing.

**Assumptions**

| # | Assumption | Risk if wrong |
|---|---|---|
| A1 | The short preview deadline is three seconds total, including redirects. | Longer loads may fall back even when the page is reachable. A longer wait delays returning to the note. |
| A2 | Bookmark insertion, edit and confirmed deletion each use one step in the existing editor history. | A different history model would change the Undo behavior users know from other blocks. |

## Product Decisions

| Decision | Chosen | Alternatives considered | Reason |
|---|---|---|---|
| Preview eligibility | Attempt preview on save only for new or changed public HTTPS addresses. Save valid HTTP and non-public HTTPS addresses with the host as title and an empty description. | Require an explicit preview request for every address. | User confirmed automatic preview for public HTTPS only, 2027-01-01. |
| Preview timing | Keep the save in progress for a short bounded wait, then commit one bookmark change with the available details. | Save immediately and update the card later. | User confirmed the bounded wait, 2027-01-01. It leaves a single result when the user returns to the note. |
| Opening a bookmark | Tap anywhere on the card except its actions control. | A separate Open button on the card. | User asked for it, 2027-01-02. The button repeated the card's main action and made the card taller. |

## Open Questions

None.

## Clarifications

### Session 2027-01-01

- Q: Should automatic page details be limited to public HTTPS URLs? → A: “Yes to both.” Confirmed in `web-bookmarks.md#FR-002`.
- Q: Should Save give the preview request a short deadline before falling back? → A: “Yes to both.” Confirmed in `web-bookmarks.md#FR-002`.

### Session 2027-01-02

- Q: Is the Open button redundant when tapping the bookmark can open the website? → A: Yes. The card itself opens the address. Confirmed in `web-bookmarks.md#FR-007`.

## Review Checklist

- [x] Scope and assumptions are explicit. No open product questions remain.
- [x] The capability table matches the deltas and their requirements are assigned to stories.
- [x] Each invariant identifies its stories and the applicable acceptance criteria.
- [x] UI scope and measurable outcomes are recorded.
