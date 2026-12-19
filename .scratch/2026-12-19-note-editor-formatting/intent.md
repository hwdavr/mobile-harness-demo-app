# note-editor-formatting — Note editor formatting toolbar

**Mode**: rigorous
**Mode Reason**: User-confirmed Rigorous (2026-12-19). Triggers: the encrypted local draft format changes and existing drafts must still load (a migration of user data under rule `SEC`); the stored note content gains marks, and a build without this change must keep such notes lossless; undo and redo add editing-state concurrency with autosave and conflict recovery. The added US-1 (editor status and loading) brings no trigger of its own: no storage, network, navigation or contract change; it rides this change's mode and does not lower it.
**Author**: User
**Status**: Approved — user, 2026-12-19 (re-approved after the title-bar and top-bar status amendment); amendment — user, 2026-12-19: Android minSdk raised from 24 to 29
**Input**: "I reviewed last feature, no issue. Mark it done and continue." (continuing the earlier request to plan the note-editor formatting toolbar for Android and iOS together: bold, italic, underline, strikethrough, inline code, Body, Undo and Redo on the editor's bottom toolbar; formulas and links are a later change.) Scope addition by the user in chat, 2026-12-19 (paraphrased from the user's decisions, not a verbatim quote): fold in a new first story, "Editor status and loading", that moves the sync status out of the line above the title (it appears and disappears while typing and shifts the text) into the top bar, turns the editor's loading ring into a shimmering skeleton, and shares the Home folder-strip shimmer. Two behavior changes requested by the user in a design review, in chat, 2026-12-19 (paraphrased): (a) the loading skeleton also shows a title placeholder (the title does not load first), and (b) the read-only and unsupported-content messages move from the inline banner into the same top-bar status slot, leaving the banner for "Draft not saved locally" only.
**UI scope**: Yes — note editor (top bar with draft status, loading skeleton, fixed draft-not-saved banner, bottom toolbar, text-format row, formatted body, read-only formatted note, conflict recovery draft and latest views); Home folder-strip loading placeholders (appearance must not change)

## Problem

The editor's bottom toolbar is visible but every action is disabled, and the editor only handles plain text. Users cannot emphasise text, and cannot reverse a mistaken edit except with platform text-field shortcuts that know nothing about formatting. Notes that already carry formatting, written by older clients, open read-only.

The editor also moves under the user's hands. The draft status line sits above the title and appears and disappears while the user types ("Saving draft locally…", "Saved on this device · Pending sync", "Draft not saved locally"), so the title and body jump. While a note loads, the editor shows a centered progress ring and a label, unlike the skeleton placeholder style of the approved note-reader loading design and of the Home folder strip.

## Proposed Outcome

- The draft status leaves the line above the title. Passive states (saving, saved on this device with sync pending) show as short text with a small icon in the **top bar between Back and More**, so the title and body never move and Back and More never shift. The information-only states of a note that cannot be edited, **"Read-only"** and **"Editing unavailable"**, show in the same top-bar slot as passive text (never a banner), and the top bar shows at most one status at a time. The one state that needs action inline, **"Draft not saved locally" with Retry**, keeps a **fixed-position inline banner**; save failure, local draft persistence failure on leaving and conflict keep their existing dialogs.
- While a note loads, the editor shows a **skeleton with a shimmer**, following the approved "note-reader-loading" design for the body lines and adding a **title bar above them** (the title does not load first, so no real title is shown early), with Back visible; with the operating system's reduce-motion setting on, the skeleton is shown static.
- The Home folder-strip shimmer becomes **one shared shimmer component per platform**, used by the editor and by Home; Home looks and behaves as before.
- A **Format** tool on the toolbar opens the approved text-format row: Body, bold, italic, underline, strikethrough, link, inline code, formula and collapse. Link and formula are visible and disabled in this change.
- Users toggle bold, italic, underline, strikethrough and inline code on a selection or for new typing, and reset to Body.
- **Undo** and **Redo** on the toolbar and by keyboard reverse and restore body text and formatting edits within an editor session.
- Notes whose content is plain or limited to these five marks open editable; every other note stays read-only and byte-preserved. **BREAKING for older builds** only in the safe direction: builds without this change show such notes read-only.
- The toolbar stays directly above the keyboard while the body is being edited.
- Formatting survives autosave, local drafts and conflict recovery; the conflicting draft is shown formatted and read-only, and Copy draft copies plain text.

**Success criteria**

- **SC-001**: On both platforms, while a user types, saves and sees the draft status change, the vertical position of the title and the body, and the positions of Back and More, do not change by any amount; the status never appears above the title.
- **SC-002**: The top-bar status (any of the four) stays on one line with an ellipsis when it does not fit (long translation, largest text size), and a screen-reader user hears the settled status once, politely, without losing their place or being interrupted while typing.
- **SC-003**: Opening a note shows a skeleton, a title bar above seven body lines, with Back visible until the note or its error is shown, and never shows a real title early; with the operating system's reduce-motion setting on, no animation runs.
- **SC-004**: The editor skeleton and the Home folder strip use one shared shimmer per platform, and Home's loading looks and behaves exactly as before.
- **SC-005**: On both platforms a user can format a selection and new typing with any of the five marks, save, reopen, and see the same formatting; a note formatted on one platform shows the same formatting on the other.
- **SC-006**: A note containing anything beyond plain paragraphs and the five marks (links, formulas, mentions, other marks, other block types) stays read-only and its stored content is identical after opening, formatting controls and history controls included; a note without formatting is saved exactly as before this change.
- **SC-007**: Undo and Redo reverse and restore the latest 100 body-text and formatting steps in a session and are disabled whenever no step exists, the note is read-only or conflict recovery is shown.
- **SC-008**: Formatted unsaved text survives leaving the editor and app restart through the account's local draft, drafts written before this change still open, and conflict recovery shows both versions without merging them.
- **SC-009**: Formatting controls and history cannot change a read-only note, a note with unsupported content, or a note in conflict recovery.
- **SC-010**: Formatting works with each platform's real keyboard, selection handles and input methods without losing or altering typed text.
- **SC-011**: On both platforms a read-only note and a note with unsupported content show "Read-only" or "Editing unavailable" in the top bar from the first frame, as plain text announced once and politely, never as a banner; the top bar never shows more than one status; the inline banner appears only for "Draft not saved locally".

## Affected Users and Systems

- **Users**: Signed-in note users editing their own notes, users with read-only access, and users who open the same note on both platforms or on an older build.
- **Systems**: Note editor screen (top bar and editor status, the draft-not-saved banner, loading state, toolbar, text-format row, body), the shared loading shimmer and the Home folder-strip placeholders that adopt it, note content storage format, encrypted local drafts, conflict recovery, the shared note-editor content-classification scenarios. Home previews and search read note text and are not changed.

| Capability | Delta file | Change |
|---|---|---|
| `note-editor` | `specs/note-editor.md` | ADDED FR-019–FR-027; MODIFIED FR-001–FR-004, FR-009–FR-012, FR-015, FR-017 |

Retired within this change: **AC-097** (the read-only and unsupported inline banner, added earlier in this change and never delivered) is retired; its outcome is replaced by AC-107–AC-109 (top-bar status). New IDs added in the 2026-12-19 amendment: AC-106 (the title does not load first), AC-107 (read-only and unsupported statuses), AC-108 (one status at a time, by precedence), AC-109 (information-only statuses exposed and announced). AC-014, AC-028, AC-084–AC-088, AC-090–AC-096 and AC-098–AC-102 keep their IDs with revised wording; FR-025 and FR-026 are retitled. No other ID changes.

## User Scenarios

### US-1 — Editor status and loading (Priority: P1)

A user opens a note and sees a shimmering skeleton, a title bar above the body lines, with Back available, instead of a ring and a label; with reduce-motion on it is static. Once the note shows, the user types: the saving and saved-on-this-device status shows in the top bar between Back and More, truncated with an ellipsis when long and announced politely to a screen reader, and the title and body never move. A note that cannot be edited shows "Read-only" or "Editing unavailable" in the same top-bar slot, one status at a time, instead of a banner. "Draft not saved locally" with Retry appears in a banner at a fixed position, while save failure and conflict keep their dialogs. The shimmer is the Home folder strip's, extracted into one shared component that Home also uses unchanged.

**Why this priority**: It fixes the layout jump users see on every edit, and the formatting stories add a new toolbar and format row on top of the same top bar and body, so their designs must start from this layout.
**Independent Test**: On each platform, open a note and watch the skeleton, with and without reduce-motion; type, pause and wait for the status to change while measuring that the title, body, Back and More do not move; use a long translation and the largest text size; read the status with TalkBack and VoiceOver; open a read-only note and a note with unsupported content to see their top-bar statuses (and one that is both, for precedence), and force a local draft failure to see the banner; confirm the dialogs of save failure and conflict are unchanged; load Home and compare its folder-strip placeholders with the earlier build.
**Requirements**: note-editor.md#FR-012, note-editor.md#FR-015, note-editor.md#FR-025, note-editor.md#FR-026, note-editor.md#FR-027

### US-2 — Format text (Priority: P2)

A user editing a note opens Format from the toolbar and applies bold, italic, underline, strikethrough or inline code to a selection or for new typing, or chooses Body to clear formatting. The format row shows which marks are active. The formatting is saved with the note, kept in local drafts, shown identically on both platforms, and shown formatted but read-only in conflict recovery. Read-only notes and notes with unsupported content cannot be changed by the controls. Undo and Redo stay disabled until US-3. The editor shows the top-bar status and the banner from US-1.

**Why this priority**: Formatting is the user-visible value and defines the editing model that undo and redo operate on.
**Independent Test**: On each platform, format a selection and new typing, reset with Body, save, reopen and open the same note on the other platform; leave and restart with an unsaved draft; open a note with a link and a read-only note and confirm nothing changes; open the conflict recovery with a formatted draft.
**Requirements**: note-editor.md#FR-001, note-editor.md#FR-002, note-editor.md#FR-003, note-editor.md#FR-004, note-editor.md#FR-011, note-editor.md#FR-017, note-editor.md#FR-019, note-editor.md#FR-020, note-editor.md#FR-021, note-editor.md#FR-022, note-editor.md#FR-023

### US-3 — Undo and redo (Priority: P3)

A user reverses and restores the latest body text and formatting edits with the toolbar Undo and Redo tools or the keyboard shortcuts. History belongs to the editor session: it is bounded, merges quick typing, and is cleared on reopening, on switching to the latest saved version after a conflict and when newer saved content replaces the editor's. An undo is saved like any edit. It builds on the editing model from US-2.

**Why this priority**: Undo is valuable only after there are formatting edits to reverse, and depends on US-2's editing model.
**Independent Test**: On each platform, make text and formatting edits, undo and redo them with the toolbar and the shortcuts, exceed the history limit, reopen, trigger conflict recovery and a content replacement, and open a read-only note.
**Requirements**: note-editor.md#FR-009, note-editor.md#FR-010, note-editor.md#FR-011, note-editor.md#FR-017, note-editor.md#FR-024

## Key Entities

- **Mark**: One of bold, italic, underline, strikethrough or inline code, applied to a span of body text; marks combine freely.
- **Formatted note content**: Version-1 document of paragraph blocks whose text spans carry marks; the only formatted content the editor can edit.
- **Draft status**: What the editor knows about the account's local draft of the open note: none, saving, saved on this device with sync pending, or not saved locally. The first three are passive; the last needs action.
- **Editor status**: The single top-bar line: "Saving…", "Pending sync", "Read-only" or "Editing unavailable"; or none. Read-only and unsupported statuses come from the note's access and content, not from the draft.
- **Skeleton**: A title bar and placeholder body lines drawn while a note loads, with an optional shimmer; static when the operating system reduces motion.
- **Edit history**: Per editor session, ordered steps of body text and formatting changes with an undo side and a redo side; never saved.
- **Local draft**: As in the delivered editor, now also holding the formatting of the unsaved body, still encrypted and isolated by account; kept and conflicting drafts keep formatting.

## Constraints

- Android and iOS; keep access permissions, account isolation, design system, accessibility and supported OS versions (Android minSdk 29, raised from 24 by the user on 2026-12-19; iOS 18.0).
- Preserve note data: content the editor does not fully understand stays read-only and is never rewritten, including by formatting or history controls.
- No backend or contract change; note content stays an opaque stored string. Older builds treat notes with marks as read-only and never alter them.
- Drafts written before this change must still load; the draft format change must not lose or expose any draft.
- New UI follows `docs/product/design_system.md`; the Format row follows the approved "Note Edit - Text Format" design (UX/NotesApp.fig 0:363), and new frames are required for active and inactive states, selection versus collapsed cursor, Undo and Redo enabled and disabled, disabled link and formula, and the toolbar above the keyboard.
- Status, banners and loading follow the approved design frame "note-reader-loading" (UX/NotesApp.fig 0:3464, inspected read-only through a copy): Back at the top left, and seven skeleton lines of 14 points with 7-point corners in two paragraphs. The frame's Notion-specific parts (source line, read-only chip, progress ring and message) are not part of the editor skeleton. The editor skeleton adds one **title bar above the seven lines**, taller than a body line and narrower than the body lines; it is a deliberate addition that the reference frame does not have (user, 2026-12-19). New frames are needed for the top-bar status (saving, saved on this device with sync pending, read-only, editing unavailable), the one fixed banner (draft not saved locally with Retry), and the loading skeleton with and without a shimmer; the UX Design output written before the 2026-12-19 amendment (banner frames for read-only and unsupported notes, a skeleton without a title bar) must be revised. The revised frames supersede, for this change, the status-above-the-title frames `editor-ready`, `editor-new`, `editor-pending-sync`, `editor-new-pending-sync` (UI-02, UI-03, UI-29, UI-30) and the loading frame `editor-loading` (UI-01) of the delivered change `.scratch/2026-12-13-note-editor/UI_contract.md`, which stays unedited as history.
- The harness rule committed in 046872b applies to this change's UI contract: every editable input state (the title and the body, with the top-bar status, each banner, the toolbar and the format row) needs a designed keyboard-open frame with the real keyboard; an instrumented-only keyboard state is rejected. The formatting frames show the new top-bar status.
- One shared shimmer component per platform, registered as a planned entry in `docs/product/design_system.md` and in the platform component registries at the plan stage (not edited in this specification stage), is reused by the editor skeleton and by Home.
- Platform-bound: the reduce-motion setting (Android "remove animations", iOS Reduce Motion) and the screen-reader announcements (TalkBack, VoiceOver) need a capability matrix and a real on-device boundary test per platform, as the keyboard and input-method behavior does.
- Platform-bound: real on-device boundary tests per platform for keyboard, selection and input-method behavior; a missing runtime fails loudly.
- Home must not change: its folder-strip placeholders keep their size, shape, colors, timing, accessibility and reduced-motion behavior.

**Out of scope**

- Formulas (FR-005), internal links (FR-006–FR-008), Add, Checklist, Mention, Comment and Smile tools; link and formula stay disabled.
- Heading, list, quote and other block styles; formatting of the title; formatting in Home previews or search; keyboard shortcuts for formatting marks; rich clipboard formats.
- Automatic conflict merge; viewing local history; changes to note sharing, More actions or the backend.
- Changing the text of the dialogs for save failure, local draft persistence failure and conflict, or turning them into banners; showing the read-only and unsupported messages as banners; a new Home loading design; loading skeletons for screens other than the editor.

**Assumptions** (the user can correct each at the approval stop)

| # | Assumption | Risk if wrong |
|---|---|---|
| A1 | Formatting applies to the body only; the title and Home previews stay plain (user-accepted Q7). | Users expect formatted titles or previews. |
| A2 | Marks active at a collapsed cursor are those of the character before it, or of the character after it at the start of a line; a toggled mark for new typing is discarded when the cursor or selection moves. | Typing at span edges receives surprising marks. |
| A3 | Marks are independent and any combination is allowed, including inline code with other marks. | A combination should be exclusive. |
| A4 | Canonical mark order is bold, italic, underline, strikethrough, code; a mark entry that repeats or is not a plain string makes the document read-only; marks in another order are accepted and normalised when the note is edited and saved. | An older document is wrongly treated as unsupported or reordered. |
| A5 | Copy and cut from the editor place plain text on the clipboard, and paste inserts plain text carrying the marks at the cursor; copying formatted text within or between notes loses formatting. | Users expect formatting to travel with copy and paste. |
| A6 | While the title is focused with the keyboard visible the toolbar is dismissed, as today; only a focused body keeps it above the keyboard. | Users expect the toolbar while editing the title. |
| A7 | The format row stays open until collapsed, across keyboard hide and show, and is closed when the editor is reopened. | Row state should reset or persist differently. |
| A8 | Toggling over a mixed selection applies the mark to all of it, and toggling again removes it from all of it (user-accepted Q7). | Users expect mixed toggles to remove first. |
| A9 | Typing merges into one history step when characters are less than one second apart; a formatting change, paste or deletion starts a new step (user-accepted Q5, with this step definition assumed). | Steps feel too coarse or too fine. |
| A10 | An empty text span is not saved; Body or a toggle on an empty line affects only new typing. | Users expect empty marked spans to persist. |
| A11 | Android undo and redo shortcuts are Ctrl+Z, Ctrl+Shift+Z and Ctrl+Y; iOS uses the system shortcuts (user-accepted Q7). | A different shortcut set is expected. |
| A12 | The inline fixed-position banner covers only "Draft not saved locally" (user, 2026-12-19: read-only and unsupported moved to the top bar); save failure, local draft persistence failure on leaving and conflict keep their approved modal dialogs, because they are dialogs today (UI-05, UI-28, UI-08). The draft-not-saved banner carries a Retry on both platforms (iOS has one today, Android does not; approved 2026-12-19, unchanged). | Users expect save failure and conflict as banners, or no Retry on Android. |
| A13 | Screen readers: the saving state is not announced and the settled "saved on this device, sync pending" state is announced each time it is reached, politely; the read-only and unsupported statuses are announced politely once when the note opens (or when the note becomes read-only); the draft-not-saved banner is announced assertively; the loading skeleton announces "Loading note…" once. | Too many or too few announcements; the plan may coalesce announcements without changing the spec. |
| A14 | The top-bar status copy is **"Saving…"** (saving) and **"Pending sync"** (saved on this device, sync pending), each with a small icon; the user chose this shorter wording on 2026-12-19. The screen reader reads the settled state in full as "Saved on this device, pending sync". The status never claims the note reached the service. "Draft not saved locally" is unchanged. | The text is still too long or too unclear that the draft is safe on the device. |
| A15 | During loading, More stays as it is today (visible, mutations disabled), the skeleton shows a title bar above the body lines (user, 2026-12-19; the title and body come from one note load, so no real title is shown early) but no visible label, and "Loading note…" remains only as the accessibility announcement. | More should be hidden while loading. |
| A16 | Each platform's static look when motion is reduced is its Home look today (Android a fixed highlight, iOS the plain fill); the editor skeleton uses the component's static look with the editor skeleton colors. | The two platforms should look the same when static. |
| A17 | Reduced motion follows the existing Home rule: Android animators turned off (remove animations), iOS Reduce Motion; the setting is read when the skeleton appears. | A change of the setting while a note is loading should take effect at once. |
| A18 | The Home-unchanged scenario (AC-104) lives in this change's `note-editor` delta (FR-027) because Home behavior is not modified; no `home-tab` delta is written. | A Home capability delta is wanted instead. |
| A19 | The top-bar copy of the information-only statuses is **"Read-only"** (today's banner text, unchanged) and **"Editing unavailable"** (today's "Editing unavailable for this note." shortened to fit the slot, as A14 shortened "Saved on this device · Pending sync"); the screen reader reads "Read-only" and "Editing unavailable for this note." in full. Each has a small icon. **Added by the planner for the user's correction at re-approval.** | The shortened unsupported copy is unclear, or the full sentence should be shown with an ellipsis. |
| A20 | Status precedence (one at a time): "Read-only" over "Editing unavailable" over the draft statuses; read-only and unsupported notes cannot be edited and so show no draft status; when a note becomes read-only while open, "Read-only" replaces any draft status at once. The draft-not-saved banner and the dialogs apply only to editable notes. **Added by the planner for the user's correction at re-approval.** | A note that is both read-only and unsupported should show the unsupported status instead. |

## Product Decisions

| Decision | Chosen | Alternatives considered | Reason |
|---|---|---|---|
| Scope | Editor status and loading (FR-012, FR-015, FR-025–FR-027), formatting (FR-001–FR-004), history (FR-009–FR-010) and read-only guard (FR-011); formulas and links are a later change | One change for all of the editor's rich features | User decision Q1 (accepted 2026-12-19). |
| Slices | US-1 Editor status and loading, then US-2 Format text, then US-3 Undo and redo | One slice; status and loading as a separate change | User decision (2026-12-19): the new story goes first because the formatting frames build on the new top bar; undo builds on the formatting editing model. |
| Editable notes | Version-1 documents of unchecked paragraphs whose children have only text and marks, marks limited to the five; anything else read-only and byte-preserved; modifies FR-017 (AC-028–AC-030, AC-040, AC-041) and the 2026-12-16 unformatted-only rule | Keep formatted notes read-only; edit more content types | User decision Q2. |
| Toolbar | Format, Undo and Redo enabled; Add, Checklist, Link, Mention, Comment, Smile stay disabled; Format opens the "Note Edit - Text Format" row with link and formula disabled; toolbar stays above the keyboard while the body is focused | Enable more tools; keep toolbar dismissed by the keyboard | User decision Q3. |
| Conflict recovery | Draft keeps formatting in storage, shown formatted and read-only; Copy draft copies plain text; no auto-merge | Strip formatting from drafts; merge | User decision Q4. |
| Undo and redo | Body text and formatting only; per session; 100 steps; typing merged within 1 s; reset on reopen, on switching to the latest version after a conflict and on newer content replacing the editor's; disabled for read-only notes and during recovery; an undo is saved like an edit | Persist history; include the title; unlimited steps | User decision Q5. |
| Body | Clears all marks in the selection; at a collapsed cursor clears typing marks; no block styles exist | Offer heading and list styles | User decision Q6. |
| Defaults | As listed in Assumptions A1, A8, A9, A11 | Other defaults | User decision Q7. |
| Downgrade | Older builds show notes with marks read-only, losslessly; drafts written before this change must still load | Block older builds; lose old drafts | User decision Q8. |
| Status placement | Passive states (saving, saved on this device with sync pending) in the top bar between Back and More as short text with a small icon; one line, ellipsis, never moves Back or More; "Draft not saved locally" in a fixed inline banner; save failure, local draft persistence failure and conflict keep their dialogs; modifies the delivered status-above-the-title behavior (UI-02, UI-03, UI-29, UI-30), FR-015 and FR-012. Amended by Q16: the read-only and unsupported messages also go to the top bar | Keep the line above the title and reserve its space; show all statuses in the top bar | User decision Q9 (accepted recommendation, 2026-12-19), amended by Q16. |
| Information-only statuses | "Read-only" and "Editing unavailable" are top-bar status text in the same slot, plain text and not controls, announced politely once; one status at a time with precedence read-only, unsupported, draft statuses; the inline banner remains only for "Draft not saved locally" with Retry; retires AC-097 | Keep these two as inline banners; a second slot or chip | User decision Q16 (design review, chat 2026-12-19). |
| Loading | A skeleton with a shimmer following "note-reader-loading", Back visible, replacing the centered ring and label; amended by Q15: a title bar (taller than a body line, narrower than the body lines) above the seven body lines | Keep the ring; a skeleton without a shimmer; show the real title early | User decision Q10 (accepted recommendation), amended by Q15 (design review, chat 2026-12-19). |
| Reduced motion | With the OS reduce-motion setting on, the skeleton is static | Always animate | User decision Q11 (accepted recommendation). |
| Shared shimmer | Extract the Home folder-strip shimmer into one component per platform, used by the editor and Home; register it in the design system as a planned entry; Home unchanged (AC-104) | Copy the shimmer into the editor; redesign Home loading | User decision Q12 (accepted recommendation). |

## Open Questions

None.

## Clarifications

### Session 2026-12-19

- Q0: Is the previous note-editor feature accepted and closed? → A: User: "I reviewed last feature, no issue. Mark it done and continue." The feature was archived and marked Complete on 2026-12-19.
- Q1: Scope of this change? → A: FR-001–FR-004 and FR-009–FR-011 only; formulas and links (FR-005–FR-008) are a later change. Slices were US-1 Format text and US-2 Undo and redo; renumbered US-2 and US-3 when US-1 Editor status and loading was added (Q13). (User-accepted recommendation; confirmed in chat 2026-12-19.)
- Q2: Which notes are editable? → A: Version-1 documents of unchecked paragraphs with children limited to text and marks, marks limited to bold, italic, underline, strikethrough and code; everything else read-only and byte-preserved; unformatted notes save as today; modifies FR-017 and the 2026-12-16 rule. (User-accepted.)
- Q3: Which toolbar tools act? → A: Format, Undo and Redo; the other six stay disabled; Format opens the approved text-format row with link and formula disabled; toolbar stays above the keyboard while the body is focused. (User-accepted.)
- Q4: What happens to a formatted draft in conflict recovery? → A: Kept formatted in storage, shown formatted and read-only; Copy draft copies plain text; no auto-merge. (User-accepted.)
- Q5: How does history behave? → A: Body text and formatting only; per editor session; 100 steps; typing merged within one second; reset on reopen, on switching to the latest saved version after a conflict and on remote refresh; disabled for read-only and during recovery; an undo saves like an edit. (User-accepted.)
- Q6: What does Body do? → A: Clears all marks in the selection, or typing marks at a collapsed cursor; no block styles. (User-accepted.)
- Q7: Defaults? → A: Body-only formatting; mixed selection toggles apply to all then remove from all; active state shows marks at the cursor or common to the selection; canonical order and merged spans on save; Android Ctrl+Z, Ctrl+Shift+Z, Ctrl+Y and iOS system shortcuts. (User-accepted.)
- Q8: Downgrade and old drafts? → A: Older builds read marked notes read-only and losslessly; old encrypted drafts still load through a draft-format migration. (User-accepted.)
- Confirmation: the user confirmed in chat that the recommended answers to Q1–Q8 are accepted as stated. This records no approval of this specification.
- Q9: Where does the editor's draft status show, given that the line above the title makes the text jump while typing? → A: Passive states (saving, saved on this device with sync pending) show as short text with a small icon in the top bar between Back and More, so the body never moves and Back and More never shift; one line with an ellipsis for long text; screen-reader behavior specified (FR-025). States that need action keep an inline fixed-position banner, or their dialog (FR-026). (User-accepted recommendation, chat 2026-12-19; amended by Q16: read-only and unsupported also in the top bar, the banner only for draft not saved.)
- Q10: What does the editor show while a note loads? → A: A skeleton following the design frame "note-reader-loading" with a shimmer, and Back visible, instead of the centered ring and label (FR-012). (User-accepted.)
- Q11: What about users who reduce motion? → A: With the OS reduce-motion setting on, the skeleton is shown static. (User-accepted.)
- Q12: How is the shimmer shared? → A: The Home folder-strip shimmer becomes one shared component per platform, registered in the design system as a planned entry, used by the editor and Home; Home's behavior is unchanged and recorded as an acceptance scenario (FR-027). (User-accepted.)
- Q13: How is the new work split? → A: A new first story, US-1 Editor status and loading; the formatting stories become US-2 Format text and US-3 Undo and redo. (User decision, chat 2026-12-19.)
- Q14: How short should the settled status be? → A: "Pending sync" (12 characters), with "Saving…" for the saving state; the full wording stays the accessibility label (user choice, 2026-12-19, option 2). Updates A14.
- Confirmation: the user's Q9–Q13 decisions were delivered in chat on 2026-12-19. They record no approval of this specification.
- Confirmation (2026-12-19, in chat; **superseded**, see "Re-approval required" below): the user approved this `intent.md` and `specs/note-editor.md` (three stories) and answered yes to the four planner questions: banner versus dialogs (A12), Retry on the Android banner (AC-098), screen-reader announcements (A13), and loading More/skeleton (A15). No implementation plan approval is recorded; that comes at Stage 3.
- Re-approval (2026-12-19, in chat): the user approved the amended `intent.md` and `specs/note-editor.md`, including A19 ("Editing unavailable") and A20 (precedence), and asked for the design to be revised. This supersedes the re-approval-required note above. No implementation plan approval is recorded.
- Q15: Does the loading skeleton show a title placeholder? → A: Yes. The title does not load first (title and body come from one note load), so the skeleton gets a taller, narrower title bar above the seven body lines; the reference frame "note-reader-loading" has only body lines, and the title bar is a deliberate addition. The real title is not shown early (AC-084, AC-106; A15 updated). (User request in a design review, chat 2026-12-19.)
- Q16: Where do the read-only and unsupported-content messages show? → A: In the top-bar status slot between Back and More as passive text (short, one line, ellipsis, icon, plain text and not a control, full wording for the screen reader, announced politely once when the note opens), not in the inline banner; the banner remains only for "Draft not saved locally" with Retry on both platforms, and the save failure, local draft persistence failure on leaving and conflict dialogs stay unchanged; the settled wording "Pending sync" / "Saving…" (A14) is kept; the top bar shows at most one status, with precedence read-only, unsupported, draft statuses (FR-025, FR-026; A12, A13, A19, A20; AC-097 retired). (User request in a design review, chat 2026-12-19; the copy of A19 and the precedence of A20 are planner proposals for the user's correction.)
- Re-approval required (2026-12-19): the user requested the two changes of Q15 and Q16 after approving this specification, which re-opens it. The earlier approval (the confirmation above) does not cover the amended FR-012, FR-025, FR-026 and the new AC-106–AC-109. This `intent.md` is reset to `Clarified`; **no approval of the amended specification is recorded**. The UX Design output (not approved) must be revised after re-approval.
- Finding (not a decision): the living `note-editor.md` and the delivered intent state the pending-sync status only as SC-006 and in the delivered UI contract (UI-02, UI-03, UI-29, UI-30), not in an FR-012–FR-018 scenario; the delta therefore adds FR-025 and FR-026 and modifies FR-012 and FR-015.

## Review Checklist

- [x] No open questions remain here or in `specs/`.
- [x] The capability table matches the files in `specs/`.
- [x] Every story lists its requirements, and every ADDED/MODIFIED requirement belongs to a story.
- [x] `**UI scope**` says Yes exactly when a screen's appearance or states change.
- [x] Success criteria are measurable and technology-agnostic.
- [x] Scope and assumptions are explicit; no implementation details beyond the platform mechanisms the user asked to be specified (polite live region, polite announcement).
