# note-editor — Note editor and bottom toolbar

**Mode**: rigorous
**Mode Reason**: Concurrent autosave, conflict recovery and durable local drafts require coordinated data handling; existing content can be overwritten irreversibly.
**Author**: User
**Status**: Approved — user, 2026-12-14; scope amendment approved — user, 2026-12-14; amendment approved — user, 2026-12-16
**Input**: "Use harness-router to implement the note editor and the bottom tool bar UI"
**UI scope**: Yes — note editor, conflict dialog and Home and Folders entry/navigation

## Problem

Users cannot reliably open and edit their notes from the current Home and Folders flows. Editing must preserve existing content, including unsupported documents and concurrent changes.

## Proposed Outcome

Android and iOS users open existing notes or create a note, edit supported text, and return knowing that changes are saved or recoverable. Delivery is split: the first slice stores edits as clearly marked, encrypted, account-isolated local drafts; remote synchronization and eligible More mutations follow only after the backend contract is independently approved and verified. The bottom toolbar is visible but its actions are deferred.

**Success criteria**

- **SC-001**: An editable text note can be opened, edited, saved and reopened with its changes on both platforms.
- **SC-002**: Save failures, conflicts, and leaving or restarting with unsaved edits preserve the user's recoverable draft when local persistence succeeds; a local persistence failure keeps unsaved text visible and offers Retry and Discard before leaving. No conflicting saved version is silently overwritten.
- **SC-003**: Unsupported or ambiguous document content remains unchanged and read-only.
- **SC-004**: Home and Folders reach the editor through their existing note entry and creation controls; deferred toolbar actions cannot change data.
- **SC-005**: The editor More menu presents the approved eight rows; supported actions respect permissions and do not race with saves or discard drafts.

## Affected Users and Systems

- **Users**: Signed-in note users, including users with read-only access.
- **Systems**: Home, Folders, editor, note storage and synchronization.

| Capability | Delta file | Change |
|---|---|---|
| `note-editor` | `specs/note-editor.md` | ADDED FR-012–FR-018; existing FR-001–FR-010 retained as deferred scope |
| `folders-tab` | `specs/folders-tab.md` | MODIFIED FR-001, FR-007, FR-009, FR-016 |

## User Scenarios

### US-1 — Open and locally draft supported notes (Priority: P1)

A user opens an existing note from Home or Folders, or starts a note from Home, and edits supported text. The app stores changes as an encrypted, account-isolated local draft and clearly shows that the changes are pending sync. The same account can recover the draft after leaving or restarting. Read-only and unsupported notes are protected; toolbar actions remain disabled; More is available with mutations disabled until the backend contract is verified.

**Why this priority**: Secure local recovery makes the editor useful while remote mutation guarantees are being established.
**Independent Test**: On both platforms, enter through Home and Folders, edit a supported note, leave and restart, verify same-account recovery and account isolation, and exercise local-write Retry/Discard. Confirm no remote-saved state is shown.
**Requirements**: note-editor.md#FR-012, note-editor.md#FR-013, note-editor.md#FR-015, note-editor.md#FR-017, note-editor.md#FR-018, folders-tab.md#FR-001, folders-tab.md#FR-007, folders-tab.md#FR-016

### US-2 — Synchronize and manage notes safely (Priority: P2)

After the backend contract is independently approved and verified, a user can synchronize supported drafts, create notes from Folders, recover save failures and conflicts without overwriting either version, and use eligible More actions. The existing Home and Folders journeys reach the resulting saved note.

**Why this priority**: Remote writes and mutations depend on verified server guarantees for atomic updates, idempotent creation, and format safety.
**Independent Test**: With the approved contract and real PostgreSQL evidence, create, save, retry, conflict, reopen, and manage notes from production entry points on both platforms; verify saved revisions, preserved drafts, and no duplicate or stale writes.
**Requirements**: note-editor.md#FR-013, note-editor.md#FR-014, note-editor.md#FR-015, note-editor.md#FR-016, note-editor.md#FR-017, note-editor.md#FR-018, folders-tab.md#FR-009, folders-tab.md#FR-016

## Key Entities

- **Note**: Account-scoped title and content, permissions, location and saved revision.
- **Local draft**: Account-scoped unsaved title and body tied to its existing note or a new note; retained until saved or explicitly discarded.
- **Saved version**: The latest persisted version, distinct from a conflicting draft.

## User Flow and Navigation

- **Entry**: A note selected on Home or in a Folders tree, search result or non-archive collection opens the editor. Home's new-note control opens a new editor; successful Folders note creation opens its editor.
- **Back/cancel**: Return to the originating screen after unsaved changes are safely stored in a recoverable local draft. If local draft persistence fails, remain in the editor with the unsaved text visible and offer Retry and Discard before leaving.
- **Success**: Saving leaves the editor available; returning shows the updated note.
- **More**: The editor More control opens the original eight-row sheet. Existing permitted Favorite, Move, Rename and Archive actions operate only when safe; the other four rows are disabled.
- **Error recovery**: Save errors expose Retry. A conflict offers the local draft and latest saved version, allowing the user to copy from draft into the latest without automatic overwrite.

## Constraints

- Android and iOS; use existing access permissions, account isolation, design system and accessibility conventions.
- Preserve note data; never infer safe editability from a lossy preview. Editability is decided from the stored content itself: unformatted version-1 documents and non-JSON text are editable; rich, unknown, malformed or ambiguous documents are read-only.
- A successfully persisted local draft survives leaving the editor and app restart and is associated with the correct account; it must not appear to another account. A failed local write cannot be represented as a durable draft.
- Preserve saved content and draft independently through conflicts and failed loads.
- More is separate from the bottom formatting toolbar; its four approved existing management actions are in scope.
- Rich formatting and other toolbar actions, including history, are deferred; existing rich-editing requirements remain documented for future delivery and are outside this change.

**Out of scope**

- Executing toolbar actions, rich document editing, automatic conflict merge, and editing archived notes.
- Backend changes are included as a planning dependency. Backend specification, implementation approval, and real PostgreSQL evidence gate US-2 remote create/save/conflict and More mutation work; they do not block US-1 local-only editor and draft work. The backend specification `NotesAppBackend/docs/product/2026-12-16-note-editor-sync/spec_v1.md` (approved by the user 2026-12-16) supersedes the [backend plan proposal](backend-plan-proposal.md).

**Assumptions**

| # | Assumption | Risk if wrong |
|---|---|---|
| A1 | A Home-created note starts at the root when no folder destination is supplied. | A different expected destination would change placement. |
| A2 | Draft retention ends after successful persistence of the exact draft or an explicit discard. | Indefinite retention could consume storage; premature removal loses edits. |

## Product Decisions

| Decision | Chosen | Alternatives considered | Reason |
|---|---|---|---|
| Platforms | Both Android and iOS | One platform | User requested both. |
| Toolbar | Visible, disabled actions | Active rich editing | User deferred actions. |
| More actions | Existing Favorite, Move, Rename and Archive when eligible; Share, Add comment, View comments and Export disabled | Enable all actions or disable More | User approved the original eight-row sheet and this release scope. |
| Unsupported content | Read-only | Lossy conversion | Preserve content. |
| Unsaved changes | Durable local draft | Block departure or discard | User chose local drafts. |
| Local draft write failure | Keep text visible; offer Retry or Discard before leaving | Leave silently or claim a durable draft exists | User explicitly chose both actions. |
| Conflict | Dialog offers draft and latest saved version, with manual copy | Silent overwrite or automatic merge | User approved preserving both. |
| New note | Folders opens after successful named creation; Home creates on first nonblank edit | Create immediately on Home | User approved. |

## Open Questions

None.

## Clarifications

### Session 2026-12-13

- Q: Which platforms? → A: Both Android and iOS.
- Q: Scope of editor and toolbar? → A: Editable note with toolbar UI; actions deferred and disabled.
- Q: Which entry points and save behavior? → A: Home and Folders, existing new-note controls, autosave with visible error and retry; unsupported rich content read-only.
- Q: What happens on conflict? → A: Use a dialog, preserve the local draft and latest saved version without overwriting either, and let the user copy draft content into the latest.
- Q: What happens to unsaved changes when leaving? → A: Create a local draft.
- Q: When are new notes created? → A: Folders opens its created note immediately; Home creates on the first nonblank edit.
- Q: What does More offer? → A: Enable More; preserve the original order of all eight rows. Enable existing Favorite, Move, Rename and Archive with appropriate permission, draft and save gating; Share, Add comment, View comments and Export stay disabled. Preserve drafts and avoid races.
- Q: Include backend planning to support safe saves, creation retry, and content format? → A: “Ok, include the backend plan also.”

### Session 2026-12-14

- Q: What happens if the local draft cannot be persisted before leaving? → A: Keep unsaved text visible and offer both Retry and Discard before leaving.
- Approved scope amendment: User replied “Yes, allow” to splitting the work so editor and local-draft behavior can proceed while remote create/save/conflict and More mutations wait for the independently approved and verified backend contract. The final product requirements remain in scope.

### Success criteria amendment — 2026-12-14

- **SC-006**: Before remote sync is enabled, supported edits to existing notes and Home-created notes are encrypted, isolated to the active account, recoverable for that account after leaving or restarting, and clearly marked as pending sync. If local persistence fails, text remains visible and Retry and Discard are offered.

### Session 2026-12-16

- Q: How is editable content identified? → A: From the content string itself; the backend adds no format field. User: “It's a json string with format”.
- Q: May older bare-text notes be edited? → A: “Yes, ok” to editing bare text and unformatted documents, saving both as unformatted documents, with rich and unrecognized content read-only.
- Q: How does the editor save? → A: One new version-checked title and body route; existing routes get the same atomic check; one shared item version.

## Review Checklist

- [x] No open questions remain here or in `specs/`.
- [x] The capability table matches the files in `specs/`.
- [x] Every story lists its requirements, and every ADDED/MODIFIED requirement belongs to a story.
- [x] UI scope is declared.
- [x] Success criteria are measurable and technology-agnostic.
- [x] Scope and assumptions are explicit.
