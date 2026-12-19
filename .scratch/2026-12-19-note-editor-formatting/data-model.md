# Data Model — Note editor formatting toolbar

Linked from `implementation-plan.md` Phase 1. Describes the framework-free styled-text model, the history model, the stored-content mapping, the additive local-draft record, the shared fixtures, and the status derivation. No remote contract changes: note content stays an opaque string.

## 1. Styled text (Domain, framework-free, identical semantics on both platforms)

- `Mark`: `bold`, `italic`, `underline`, `strikethrough`, `code`. `MarkSet` is a set in that canonical order. The stored names are exactly these five strings.
- `MarkSpan(start, end, marks)`: half-open range of **UTF-16 code units** (Kotlin `String` and Swift `NSString` agree), `0 <= start < end <= text.length`, `marks` not empty.
- `StyledText(text, spans)` invariants, restored by one `normalize`: spans sorted, non-overlapping, no empty span, adjacent spans with equal marks merged, spans never cover a `\n` (a line break carries no marks; paragraphs are separated by it).
- Pure operations (the only place formatting rules live; each is covered by the shared model fixture below):
  - `activeMarks(selection, typingOverride)`: collapsed cursor = the override when set, else the marks of the character before the cursor, or of the character after it at the start of a line (A2); selection = marks carried by **every** selected character (AC-063, AC-064).
  - `toggle(mark, selection)`: collapsed = flip the mark in the typing override (nothing recorded, AC-073); selection = if every selected character has the mark remove it from all, otherwise add it to all (A8, AC-043), other marks untouched (AC-044), applied per line (AC-045).
  - `clear(selection)` (Body): removes all marks in the selection; collapsed = empty typing override, nothing recorded (AC-003, AC-050).
  - `applyEdit(old, oldSel, newText, newSel, typingOverride)`: derives the edit from the platform value (section 2), shifts spans, and gives inserted text the marks of a pure insertion at the cursor (override, else the A2 rule), of the first removed character for a replacement, and none for a deletion. An inserted `\n` leaves the marks active before it as the new override (AC-004, AC-051). A paste arrives as plain text and takes the same insertion rule (AC-049).
  - The typing override is dropped when the selection moves without a text change (AC-048) and when the toggle is repeated back to the base marks (AC-046).
- Complexity: lookups are O(log n) in spans and a shift is O(k) for the spans after the edit; no operation copies the whole text except `plainText`.

## 2. Edit derivation (why both platforms report values, not events)

The platform reports `(newText, newSelection)` after each **committed** change (Android `onValueChange`, iOS `textViewDidChange` once `markedTextRange` is empty). The domain derives the edit:

1. Collapsed old selection at `c` and `newText = old[0..c] + ins + old[c..]` with `newSel.start = c + len(ins)`: insertion at `c`.
2. Non-collapsed old selection `[s,e)` and `newText = old[0..s] + ins + old[e..]`: replacement of the selection.
3. Otherwise (delete, backspace, autocorrect, composition rewrite): common prefix capped at `min(oldSel.start, newSel.start)` then the longest common suffix that does not overlap it.

This is the single rule that keeps selection-based tie-breaks (`aa` becoming `aaa`) identical on both platforms and keeps IME composition from being rewritten (no model change while a composition is open on iOS; Android passes the composing range through unchanged).

## 3. Edit history (Domain)

- Steps are deltas, never snapshots: `Replace(start, removed: StyledSlice, inserted: StyledSlice, selBefore, selAfter)` and `Format(range, spansBefore, spansAfter, selBefore, selAfter)`. Memory is proportional to the edit, not to the 4 MiB body.
- Merge: contiguous single-run insertions less than 1 s apart (injected `Clock`) form one step; a format change, a paste, a deletion, a selection jump, or a gap of 1 s or more starts a new step (A9, AC-080).
- Bound: the latest 100 steps; the 101st drops the oldest (AC-081). A new edit after an undo discards the redo side (AC-052).
- Cleared on: load/reopen, switch to the latest saved version after a conflict, replacement by newer saved content (AC-010, AC-082). Disabled and inert while the note is read-only, unsupported or in recovery (AC-083).
- An undo or redo returns the resulting `StyledText` plus the selection, and the ViewModel records it as an ordinary edit (autosave, draft, AC-053). The title never enters the history (AC-054).

## 4. Stored content mapping (Data)

- Read (strict, fail closed): editable only for empty content, non-JSON text, or `{"version":1,"blocks":[…]}` whose blocks are unchecked `paragraph` blocks with a non-blank unique `id`, keys limited to `id`, `type`, `children`, `checked`, and whose `children` have only the keys `text` and `marks`, a string `text` without `\n`, and `marks` absent or an array of distinct strings from the five names (any other entry, a repeat, a non-array or `null` makes the whole note read-only). Marks in another order are accepted; the order is normalised when the note is edited and saved. Opening never rewrites (AC-041).
- Write: one `paragraph` block per line, ids reconciled by the existing line diff (a formatting-only change keeps the id because the line text is unchanged); children are the paragraph's runs with canonical marks, adjacent equal runs merged, empty runs dropped; a paragraph without text keeps one empty unmarked child. A document with no marks anywhere is written by the **unchanged** plain encoder so it is byte-identical to before (AC-070, AC-071).
- `NoteParagraph` (Android) and `NoteDocument.Paragraph` (iOS) gain `spans` with an empty default, so every unformatted call site and test compiles and behaves as before.

## 5. Local draft record (Data, additive, backward compatible)

- Encryption envelope, key alias, directory (`editor-drafts-v2` on Android; `drafts.container` version 1 on iOS) and AAD are **unchanged**; no record is rewritten on open and no migration job exists.
- New optional keys, written only when non-empty so an unformatted draft keeps today's exact shape:
  - record: `bodyMarks`: `[{"start":int,"end":int,"marks":["bold",…]}]` over the plain `body` string (the `body` string stays plain text, so an older build still reads the text);
  - `sync.paragraphs[]` items and `sync.pending.paragraphs[]` items: optional `marks` with the same span shape over that paragraph's `text`;
  - `sync.pending.bodyMarks` and `sync.kept.bodyMarks`: the same shape (the pending `content` string and the base `content` already carry marks as the stored document).
- Read: a missing key means no formatting (old drafts, AC-075). A present key is validated (sorted, non-overlapping, inside the text, known marks, count not above the text length). **Invalid marks never cost the text**: the text is recovered, the marks are dropped, and one content-free diagnostic is logged. Any other malformed field keeps today's `CORRUPT` handling.
- Caps (actual constants today): Android 4 MiB per record (`seal`, `INVALID_INPUT`), 16 MiB per container, 1024 records, 1024-character ids; iOS 32 MiB per container, 10,000 records, no per-record cap. Formatting adds roughly 40 bytes per span, so a record near the cap can now fail to persist **because of formatting**; the failure is the existing draft-persistence failure (banner or leave dialog, text and marks stay visible).
- Downgrade: an older build opens the draft, shows its text without formatting, and a later write by that build drops the marks of that unsaved draft; the text is never lost. Saved notes are not affected (older builds show marked notes read-only and byte-preserved).

## 6. Shared scenarios

- `sharedContracts/test-scenarios/note-editor-content-classification.json` (revised, proposed copy in `fixtures/` of this workspace; promoted by the first US-2 task): existing cases kept, the old `rich marks` case replaced by editable cases with `runs`, new read-only cases (link entry, child with other keys, formula, mention, unknown or case-different mark names, repeated mark, non-array or non-string or `null` marks, line break inside a span, duplicate ids), and `writeCases` for canonical output. Runs are compared as `(text, marks)` lists, never as raw JSON, because the two platforms serialise key order differently today.
- `sharedContracts/test-scenarios/note-editor-formatting-model.json` (new, written in US-2): `{name, text, spans, selection, typingOverride, op, expected}` rows for `toggle`, `clear`, `activeMarks`, `applyEdit` (insert, replace, delete, newline, repeated characters, surrogate pairs, paste) and, in US-3, `history` rows (steps, merge by injected time, bound of 100, reset events). Both platforms run the same rows against their own `StyledText` implementation, which is the cross-platform proof for SC-005.

## 7. Status derivation (Presentation)

One pure function in each ViewModel maps `(loading, loadError, sessionEnded, access, content support, draft state, banner, dialog, conflict view)` to `EditorStatus` and `showBanner`:

| Condition (first match wins) | Top-bar status | Banner |
|---|---|---|
| loading, load error, session ended, conflict recovery (draft or latest view), any dialog | none | none |
| no edit permission | `Read-only` | none |
| unsupported content | `Editing unavailable` | none |
| draft not persisted while editing | none | `Draft not saved locally` + Retry |
| write in progress | `Saving…` | none |
| draft durably stored, sync pending | `Pending sync` | none |
| otherwise | none | none |

Full accessibility wording: `Saved on this device, pending sync`, `Read-only`, `Editing unavailable for this note.`; `Saving…` is not announced. The same table drives the iOS ViewModel and the Android ViewModel so the order of AC-108 and AC-100 is one tested rule per platform.
