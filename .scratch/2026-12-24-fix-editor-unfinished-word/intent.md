# fix-editor-unfinished-word — Insert and Undo while a word is unfinished

**Mode**: standard
**Status**: Archived — 2026-12-24
**Platforms**: android
**Input**: "Yes for both" (to: "fix the two Android typing problems, the misplaced formula insert and Undo dropping the word")
**Design source**: note-editor-formulas `UI_contract.md` state UI-01 formula-format-row (nothing visible changes)

## Intent

While the keyboard's word is unfinished, the editor's data does not have it yet. Inserting a formula then puts it
before the word, and Undo drops the word so that Redo cannot bring it back.

Root cause (read in code, reproduced by the formulas review): typed text is reported only when the keyboard ends its
word, while the toolbar and format row act on the data as it was before that word. Opening an existing formula
already hands the word over first; inserting, Undo and Redo do not.

## Mode Reason

A bug with a known cause whose reproduction needs a screen-level test. No Rigorous trigger: no storage, rendering,
permission, network or contract change.

## Scope

- In: a formula inserted from the format row lands at the cursor, after what was typed; toolbar Undo and Redo keep the
  unfinished word in the history; the "Known limitation" note under `note-editor.md#AC-005` is removed once fixed.
- Non-goals: iOS (not checked); bold and the other marks while a word is unfinished (not checked); hardware keyboard
  shortcuts (already ignored mid-word); Undo staying disabled when the unfinished word is the only change.

## Impact

- **Anchors**: editor body field, format row formula tool, toolbar Undo and Redo, edit history
- **Code**: android: editor screen (body field) and the actions offered to the toolbar and format row — the same
  hand-over already used when an existing formula is opened
- **Reuse**: that hand-over step; nothing new is needed in the data or history layers
- **Related requirements (must not regress)**: note-editor.md#AC-005, note-editor.md#AC-009, note-editor.md#AC-049,
  note-editor.md#AC-052, note-editor.md#AC-053
- **Contracts**: none — no API, journey, analytics, component or string change
- **Existing tests**: insert, undo, redo and input-method typing are covered one at a time; none acts mid-word except
  opening an existing formula
- **Platform differences**: the apps use different text fields; iOS is not assessed
- **Knowledge**: docs/knowledge/pitfalls/ios-simulator-keyboard.md — unfinished words are deliberately not recorded
  (iOS); this change hands them over only when the user acts

## Acceptance Criteria

- No behavior change to the specification. Existing `note-editor.md#AC-005`, `note-editor.md#AC-009`,
  `note-editor.md#AC-052` and `note-editor.md#AC-053` must hold while a word is unfinished.

## Rule Applicability

| Rule ID | Decision | Trigger / reason and planned evidence |
|---|---|---|
| ARCH | Required | Screen reports text to the existing view model; no new layer. |
| IMPL | Required | The real toolbar and format row actions. |
| TEST | Required | Screen-level tests with a stand-in keyboard, then the real keyboard on an emulator. |
| SUI | Required | Keyboard input change; no visual change. |
| L10N | Not applicable — no copy change | |
| NAV | Not applicable — no route change | |
| API | Not applicable — no contract change | |
| OBS | Not applicable — no async, storage or logging change | |
| ANL | Not applicable — analytics: none | |
| SEC | Not applicable — no storage, rendering, permission or trust boundary changes | |

## Decisions

- Where to hand the word over: in one place for every toolbar and format row action that reads the text, rather than
  in each action.
- Redo while a word is unfinished: the word counts as a new edit, so the redo steps are discarded and the word stays
  (the rule AC-052 already states). Today the word is lost instead.

## Verification

| AC / Rule | What is checked | Level |
|---|---|---|
| AC-005 | A formula inserted mid-word comes after the typed text | UI |
| AC-009 | Undo mid-word removes the word and Redo restores it | UI |
| AC-052 | Redo mid-word keeps the word and leaves nothing to redo | UI |
| AC-053 | The handed-over word is saved like any edit | UI |
| AC-049 | Input-method typing still loses nothing | regression |

- Runtime evidence: both problems tried with the real keyboard on the API 34 emulator; the unchanged format row screen
  is recaptured for your approval at close
- Triggered gates: unit tests, static checks, source rules, duplicate-code check, coverage
- Independent review: no — no trigger

## Open Questions

None.

## Result

Implemented. Format row screenshot approved by the user, 2026-12-24.


- 2026-12-24: approved by the user ("yes, approve the plan including the redo behavior"). Baselines: common `3ac9836`, Android `a1705fb`.

**Change**: the body field offers a hand-over of its unfinished word; Undo, Redo and both ways of opening the formula
sheet call it first (`ui/editor/screen/UnfinishedWord.kt`, `EditorScreen.kt`). It replaces the hand-over that only
opening an existing formula had. Bold, the other marks and Body are unchanged (non-goal).

**Fail first**: the three new screen tests and both new device tests failed without the fix and pass with it.

| Check (Android) | Result |
|---|---|
| ktlint, detekt, lint, assemble, coverage gate (`./gradlew`) | exit 0; line coverage 85.88% |
| Unit tests | 599 run, 0 failed |
| `check-full-source-rules.sh` | exit 0 |
| `duplication.py --new-since a1705fb` | PASS, no new clones |
| `NoteEditorFormattingPlatformTest`, API 34 emulator | 19/19 |
| Affected journeys, API 34 emulator | 14/14 |

**Real keyboard** (Gboard, API 34, temporary harness test since removed): with "word" unfinished, Undo removed it,
Redo restored it, and an inserted formula landed after it.

Review: self-review — diff read; unchanged text only moves the cursor, so a keyboard marking an existing word does not
discard redo steps.

Self-check: pass

Evidence rerun, 2026-12-24: the original raw results were deleted by accident. `evidence/test-results/` now holds a
rerun on Android `f7e8c68` plus uncommitted harness changes, not the original runs:
Android 652/652 unit tests and 35/35 tagged device tests (API 34).
