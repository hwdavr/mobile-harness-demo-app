# note-editor-code-blocks — Code blocks in notes, and dark mode

**Mode**: rigorous
**Author**: hwdavr
**Status**: Archived — 2026-12-27
**Platforms**: android, ios
**Input**: "Use harness-router to implement the next feature" (the user then chose "Code blocks")
**UI scope**: Yes — every screen of both apps (dark mode); the Theme row and its choices in Settings; note editor (code card, code block options sheet, language
choice, blocks panel), conflict-recovery draft view

## Mode Reason

A new third-party highlighting library processes user note text (rule `SEC`), and a sideways-scrolling code card does
not fit the single-text-field note body, so the editor body architecture changes in both apps.

## Problem

Writers cannot put code in a note. The Code tile is shown but disabled, and a note that already holds a code block opens
as "Editing unavailable".

Both apps also draw only light colors, even on a device set to dark, although the design system says the dark theme
follows the device.

## Proposed Outcome

- Code in the blocks panel adds a code card: language, line numbers and more options, a bottom sheet with Copy and
  Delete.
- Code is highlighted for the chosen language; long lines scroll sideways.
- A selection stays inside one code block or inside the text between blocks; Select All selects only the one that
  holds the cursor.
- Only Delete in the card's options sheet removes a code block; Undo restores it.
- Copied code pastes as plain text everywhere; only the Code tile adds a block.
- Notes that hold code blocks become editable and show the same code on Android and iOS.
- Every screen of both apps has a light and a dark theme.
- Settings offers Light, Dark or System (the default, following the device), kept on the device.
- The add-name, rename and description sheets end 12 above an open keyboard, as other bottom sheets do
  (design system, Bottom Buttons; added with the user's approval, 2026-12-26).

**Success criteria**

- **SC-001**: A code block written on one platform opens on the other with every character and the same language.
- **SC-002**: Code copied from a block and pasted anywhere equals the code exactly, as plain text, and adds no block.
- **SC-003**: Each of the 15 languages other than Plain Text highlights a sample of that language on both platforms.
- **SC-004**: Notes without code blocks are stored exactly as before this change.
- **SC-005**: No Backspace, Delete key, Cut, typing or paste removes a code block, and none made outside a block changes
  its code, on either platform.
- **SC-006**: With the dark theme in effect, every screen in the Impact inventory is dark and meets the design system's
  contrast ratios, on both platforms.
- **SC-007**: With the light theme in effect, screens without a code block look as before this change, apart from the
  Theme row in Settings and the keyboard gap of SC-009.
- **SC-008**: A chosen theme is still in effect after a restart and a sign-out, on both platforms.
- **SC-009**: With the keyboard open, the add-name, rename and description sheets leave 12 (pt / dp) between their
  buttons and the keyboard, on both platforms.

## Affected Users and Systems

- **Users**: people who keep snippets in notes, people who open notes that already hold code blocks, and everyone
  who uses a dark theme or picks one.
- **Systems**: note editor, blocks panel, conflict recovery, local drafts, stored note content, Home and Folders
  previews and search (unchanged behavior).

| Capability | Delta file | Change |
|---|---|---|
| `code-blocks` | `specs/code-blocks.md` | ADDED FR-006 to FR-011; MODIFIED FR-001 to FR-005 |
| `note-editor` | `specs/note-editor.md` | MODIFIED FR-017, FR-019, FR-035 |
| `document-blocks` | `specs/document-blocks.md` | MODIFIED FR-001 |
| `app-navigation-and-settings` | `specs/app-navigation-and-settings.md` | ADDED FR-005 |
| `settings-tab` | `specs/settings-tab.md` | ADDED FR-007 |

## User Scenarios

### US-1 — Write, keep and copy code (Priority: P1)

The writer chooses Code, types or pastes a snippet, goes on writing text around it, copies or deletes it from the block's options, and finds it
unchanged later on either platform, also offline and after a conflict.

**Why this priority**: it delivers the block itself and makes existing notes with code editable.
**Independent Test**: with every block shown as Plain Text, add, edit, copy, delete, save and reopen code blocks on both
apps.
**Requirements**: code-blocks.md#FR-001, code-blocks.md#FR-004, code-blocks.md#FR-005, code-blocks.md#FR-006, code-blocks.md#FR-007, code-blocks.md#FR-008, code-blocks.md#FR-009, code-blocks.md#FR-010, code-blocks.md#FR-011, note-editor.md#FR-017, note-editor.md#FR-019, note-editor.md#FR-035, document-blocks.md#FR-001

### US-2 — Highlight code by language (Priority: P2)

The writer picks a language for a block and reads it highlighted.

**Why this priority**: it improves reading; US-1 is useful without it. It carries the third-party library.
**Independent Test**: on an existing code block, choose each language, save, reopen on the other platform, and open
blocks with an unknown or missing language.
**Requirements**: code-blocks.md#FR-002, code-blocks.md#FR-003

### US-3 — Use the app in dark theme (Priority: P3)

A user whose device is set to dark sees every screen of the app dark and readable.

**Why this priority**: it is separate from writing code and reaches every screen; the code stories are useful without it.
**Independent Test**: set the device to dark and visit every screen, sheet and dialog on both apps, switch the setting
while the app is open, and compare the light theme with today's.
**Requirements**: app-navigation-and-settings.md#FR-005
`code-blocks.md#AC-057` (in FR-007) is verified with this story, since no screen is dark before it.

### US-4 — Choose the theme in Settings (Priority: P4)

A user picks Light, Dark or System in Settings, whatever the device is set to.

**Why this priority**: it needs the dark theme of US-3, which is usable without it by following the device.
**Independent Test**: choose each option with the device set to light and to dark, change the device setting, restart,
sign out and sign in again.
**Requirements**: settings-tab.md#FR-007

## Key Entities

- **Code block**: one ordered item of a note body, between text lines: its code (any number of lines of plain text), its
  highlighting language and an identity kept across edits. It has no marks, links, formulas or line type.

## Constraints

- Android and iOS, same stored note content; the service contract is unchanged.
- Highlighting uses a third-party library in each app (user decision); choosing it belongs to the implementation plan.
- No note text leaves the device, is logged or is kept elsewhere because of highlighting (see A8).
- `UX/design-system/README.md` applies; a monospaced face is used only inside code blocks. No Code card design existed before this change.

**Out of scope**

- Turning existing text into code or code into text; moving or reordering blocks; running code; guessing the language;
  keeping text formatting or line types through copy and paste; adding a code block by pasting; choosing a highlighting color theme; color themes other than light and dark; syncing the theme choice between
  devices or accounts; wrapping long lines; full-screen code view; search inside a block; auto-indent, bracket
  completion and Tab handling; typed shortcuts such as three backticks; the other advanced blocks; changes to the inline
  code mark.

**Assumptions**

| # | Assumption | Risk if wrong |
|---|---|---|
| A1 | With a selection, the block is added after the last touched line | Block lands where not expected |
| A2 | A blank line of any type (list, to-do, heading and so on) is replaced, and its type and tick are dropped | An intended empty item disappears |
| A3 | A code block is never part of a list, quote, callout or toggle; it ends the lines a toggle hides; a closed toggle opens before Code adds a block under it | Lines a toggle hid stay visible |
| A4 | No auto-capitalization, autocorrect or smart punctuation in code | Comments in code get no spelling help |
| A5 | An unknown stored language is kept until the user picks another | Stale value stays stored |
| A6 | Copy uses the system clipboard as copying selected note text does today; Copy in the conflict draft view stays on the device where Copy draft already does | A snippet with a secret reaches other devices of the user |
| A7 | Copy is disabled in the options sheet of an empty block; Delete stays available | None significant |
| A8 | The highlighting library works on the device only, with no network or telemetry, under a licence that allows shipping | Library choice is narrower than needed |
| A9 | Colors may differ between Android and iOS, since each app uses its own library (stated in the question the user answered) | Users see different colors per platform |
| A10 | Search and previews treat code as plain text, as they do today | None; existing behavior |
| A11 | Stored code blocks carry no language under another name; one that does stays read-only and unchanged | Some older notes stay read-only |
| A12 | An empty code block counts as note content the same way a line type does today | An empty block is saved in a new note |
| A13 | Select All selects only the current code block, or only the current run of text lines between blocks; without code blocks it covers the whole body, as today | Selecting or clearing a whole note with code takes one step per part |
| A14 | If the format row is open when the cursor enters code, its controls are disabled and collapse still works | The user cannot reach Undo without collapsing |
| A15 | The hardware Delete key never removes a block or joins text to code; it removes only a blank Body line before a block | Hardware keyboard users see a different rule |
| A16 | A Body line started by tapping empty space is an ordinary line: one Undo step, saved, kept until removed | Stray blank lines stay in notes |
| A18 | "Only can delete the code block there" drops the Backspace highlight of Q3 and now means only Delete in the card's options sheet: no key, selection, Cut, typing or paste removes a block. Inside one block, editing and deleting work normally, so a block can be emptied and stays | A user expects a selection to remove blocks |
| A19 | Backspace at the start of a text line after a block does nothing | Looks like a dead key |
| A20 | After Backspace removes a blank line after a block, the cursor goes to the end of the code | Cursor lands where not expected |
| A24 | Copied code pastes as plain text without line numbers or language name, following the existing paste rules of the line it lands in | None; follows the current paste |
| A29 | Choosing Copy or Delete closes the options sheet; closing it without a choice changes nothing | None significant |
| A30 | Copy feedback shows on the card, after the sheet has closed | Feedback is missed |
| A31 | Delete in the sheet acts at once, without a confirmation, as decided for delete in Q1 | A stray tap removes a block; Undo restores it |
| A32 | Read-only notes and the recovery draft keep the more-options control, and its sheet offers Copy only | Copying takes an extra tap |
| A33 | After either sheet closes, the keyboard stays closed also when it was open before; the next tap in code or text opens it | One extra tap to go on typing |
| A35 | Colors with no dark value in the design system are proposed by the designer and approved with the design; a color that is not in its tables gets a row there first | Dark colors the user did not expect |
| A36 | The light theme keeps today's appearance, apart from what this change adds | None; no change asked |
| A37 | The hosted sign-in web page and other screens drawn outside the app follow the device, whatever is chosen; the keyboard, alerts and menus over the app follow the app's theme where the platform allows | A page in the other theme appears |
| A38 | Illustrations and images keep their artwork; what surrounds them goes dark | Bright art on a dark screen |
| A39 | The launch screen the system draws before the app runs follows the device; every screen the app draws is in the theme in effect from the first | A brief screen in the other theme at start when the choice differs from the device |
| A40 | The debug-only API routing dialog is included, since every screen is | None significant |
| A41 | Dark theme is the third story and the Settings choice the fourth, after the two code stories | The user wanted them first |
| A42 | The default is System | A user expects light until they choose dark |
| A43 | The choice belongs to the device, not the account: it is kept after sign-out, applies to every account and to onboarding, and is not synced | Another account on the device sees a theme it did not pick |
| A44 | The row is under General; how the three choices are presented is for UX Design | The row is expected elsewhere |
| A45 | A picked choice applies at once, with no confirmation | None significant |

## Product Decisions

| Decision | Chosen | Alternatives considered | Reason |
|---|---|---|---|
| Code on a line with text | Empty block after the line; a blank line is replaced | Turn the line into code | No existing text is moved or lost (user) |
| Highlighting languages | Plain Text, Kotlin, Swift, Java, JavaScript, Python, JSON, Shell, TypeScript, HTML, CSS, SQL, C, C++, Go, Rust | Common 8 only | User choice |
| Highlighter | Third-party library | Own highlighter | User choice |
| Long code lines | Scroll sideways | Wrap | User choice |
| Deleting a block from its card | At once; one Undo restores code and language | Confirmation | User choice |
| Text around blocks | Enter adds a code line; tapping empty space starts a Body line | Enter on a blank last line leaves the block | User choice |
| Removing a block | Only Delete in the card's options sheet | Highlight on Backspace, delete on a second press (chosen first, then dropped) | User choice, to keep it simple |
| Copy and delete controls | A more-options control on the card opens a bottom sheet with Copy and Delete; language stays on the card | Separate Copy and delete controls on the card | User design feedback |
| Paste of copied code | Plain text; no block is added | Recreate the code blocks (chosen first, then dropped) | User choice |
| Selection | Stays inside one code block or the text between blocks | Runs across blocks and text (chosen first, then dropped) | User choice, to make it simpler |
| Tools with the cursor in code | Undo and Redo only | Keep Add enabled | User choice |
| Language of a new block | Plain Text | Last chosen | User choice |
| Keyboard after the language or options sheet | Stays closed | Open it again | User choice |
| Highlighting in dark theme | Readable there too; colors come from the design system | Light colors only | User design feedback |
| Reach of dark mode | Every screen on both apps, in this feature | The code card only; a separate change | User choice |
| Theme choice | Light, Dark or System in Settings, saved on the device | Follow the device only (recommended) | User choice |

## Open Questions

None.

## Clarifications

### Session 2026-12-26

- Q: Which feature next? → A: Code blocks, on Android and iOS.
- Q: What happens when Code is chosen on a line that has text? → A: An empty code block is inserted after that line; a
  blank line is replaced by the block; no existing text is moved or lost (updated `code-blocks.md#FR-001`).
- Q: How should highlighting be built? → A: A third-party library; selecting it belongs to the implementation plan
  (updated `code-blocks.md#FR-002`).
- Q: What should a line wider than the card do? → A: Scroll sideways, no wrap (updated `code-blocks.md#FR-007`).
- Q: Which languages are highlighted? → A: Plain Text, Kotlin, Swift, Java, JavaScript, Python, JSON, Shell, TypeScript,
  HTML, CSS, SQL, C, C++, Go, Rust (updated `code-blocks.md#FR-002`).
- Q1: How is deleting a code block protected? → A: Delete at once, no confirmation; one Undo restores code and language
  (updated `code-blocks.md#FR-005`).
- Q2: How does the user write text below, above or between code blocks? → A: Enter always adds a code line; tapping
  empty space above, below or between blocks starts a Body line there (updated `code-blocks.md#FR-006`, `#FR-008`).
- Q3: What does Backspace do at the edges of a code block? → A: "Second press deletes": Backspace just after a block
  first highlights it, a second press deletes the whole block; holding Backspace must not wipe code. Replaced by the
  second-round answer below.
- Q4: Can one selection cross a code block? → A: "Yes, across blocks": select, copy and delete work across code and text
  (updated `code-blocks.md#FR-008`). Replaced by the plan review below.
- Q5: Which toolbar tools work with the cursor in code? → A: Undo and Redo only (updated `code-blocks.md#FR-006`,
  `note-editor.md#FR-017`, `#FR-019`, `#FR-035`).
- Q6: Which language does a new block start with? → A: Plain Text (updated `code-blocks.md#FR-002`).
- Q7 to Q12 (second round), answered in one message: "7. Pasting in the app create code block. Make it simple, add a
  delete option for code block, only can delete the code block there". Read as follows, and told to the user in this
  form; the approval review confirms it.
- Q7: What does copy or cut of text and code give back? → A: Pasting in the app recreates the code blocks; outside the
  app it is plain text. Replaced by the specification review below.
- Q3 and Q8: → A: The card's delete is the only way to delete a code block; no Backspace highlight or second press.
  Deleting or typing over a mixed selection removes only the selected characters (updated `code-blocks.md#FR-005`,
  `#FR-008`). The mixed-selection rule is replaced by the plan review below.
- Q9: Which tools work on a mixed selection? → Not answered; no longer applies after the plan review below.
- Q10: What do other actions do to a highlighted block? → No longer applies.
- Q11: What does Backspace do at a block's start? → A: Nothing, also in an empty block (updated `code-blocks.md#FR-008`).
- Q12: What does Backspace do on a blank line after a block? → A: It removes that line; the block stays (updated
  `code-blocks.md#FR-008`).
- Specification review (not approved yet), verbatim: "Select All, then Delete. Code block text cannot be deleted" and
  "Copying any code, even one word, then pasting into text in the app. This should be a plain text."
- Q: When should a paste in the app create a code block? → A: "Never": copied code always pastes as plain text; new
  blocks come only from the Code tile (replaces Q7; updated `code-blocks.md#FR-010`).
- Q: What does deleting a selection over text and code remove? → A: Only the text; code inside blocks is left unchanged
  (the orchestrator's reading of the first quote). Editing within one block works normally (replaces Q8; updated
  `code-blocks.md#FR-008`). Cut, typing and paste follow the same rule. The rules for selections over text and code are
  replaced by the plan review below.
- Design feedback (2026-12-26, after the specification approval of that day), verbatim: "For copy and delete buttons,
  turn it into a bottom sheet options" (updated `code-blocks.md#FR-004`, `#FR-005`, `#FR-009`, `#FR-011`). The changed
  specification needs a new approval.
- Design questions (2026-12-26), verbatim: "1. Add the dark mode 2. Leave the keyboard closed". Read as: code
  highlighting is readable in dark theme too, with colors added to the design system (updated `code-blocks.md#FR-007`);
  the keyboard stays closed after the language sheet or the options sheet closes (updated `code-blocks.md#FR-002`,
  `#FR-011`).
- Q: How far should dark mode go, given that both apps draw only light colors? → A: "Whole app now": every screen on
  both apps, as part of this feature (added `app-navigation-and-settings.md#FR-005` and US-3; drops A34).
- Q13: Should the apps only follow the device's light or dark setting, or can the theme also be chosen in the app? → A:
  "Choose in Settings": Light, Dark or System, saved on the device (added `settings-tab.md#FR-007` and US-4; updated
  `app-navigation-and-settings.md#FR-005`).

- Design feedback, verbatim: "The gaps between buttons and keyboard is too big in the bottom sheet". Asked "Do you
  approve the 5 keyboard-open screens, and adding the app-side gap fix to the implementation plan?", the user
  answered "Approved" (2026-12-26). This adds SC-009; it changes no requirement of `specs/`. Both apps were read,
  not run, and likely leave 46 instead of 12 in the three sheets.
- Implementation plan review (not approved yet), verbatim: "Make it simpler, don't select the text across code and
  text". Read as: a selection stays inside one code block or inside the text between blocks (replaces Q4 and the rules
  for selections over text and code; updated `code-blocks.md#FR-006`, `#FR-008`, `#FR-010`, `note-editor.md#FR-017`,
  `#FR-019`; removed AC-018 and AC-033). Select All follows as A13. The changed specification needs a new approval.

## Impact

- **Anchors**: Settings Theme row and the saved theme choice; blocks panel Code tile; code block options sheet; editor body; toolbar; stored block type `code`; note content editability; edit
  history; local drafts; conflict draft view and Copy draft; clipboard; previews and search; code highlighting; color tokens, system bars, launch screen, icons, images and
  formula rendering in both themes; the bottom spacing of the add-name, rename and description sheets.
- **Code**: android: editor screen and its one-field body with its text transformation, line decorations, backspace,
  paste and composition handling, toolbar, blocks panel, recovery views, styled-text and line-type model, line
  reconciliation, content codec, draft store, editor ViewModel; other users of the content codec and draft format are
  sync and conflict handling; for the theme also the Settings screen,
  the app theme setup, system bars and a device-local preference / ios: editor screen, body text view and its undo manager and paste handling, mark styling,
  line decorations, toolbar, blocks panel, conflict views, styled-text model, document mapping, draft store and sync
  record, editor ViewModel. Today the body is one text field in each app; offsets, selection, history, drafts and
  toggle hiding all assume it. For the theme, also the Settings screen,
  the app entry and a device-local preference.
- **Risks for the plan**: code cards that scroll sideways do not fit the one text field each app uses today, and each
  code block and run of text lines keeps its own selection, Select All included. The clipboard carries plain text only;
  pasted content stays untrusted input, and Copy draft stays device-only where it does today.
- **Reuse**: the disabled Code tile, icon and name; the line-type identity reconciliation and history; the draft and
  sync flow; the existing clipboard handling (selected-text copy and Copy draft); the monospaced face of the inline code
  mark; the shared sheet parts for the options sheet, and for the language choice if it is a sheet. No code card, language picker or highlighter exists
  (searched both apps' current source and the Android history).
- **Related requirements (must not regress)**: note-editor.md#AC-001 to AC-004, AC-009, AC-049, AC-052, AC-053, AC-056,
  AC-058 to AC-066, AC-070, AC-078, AC-080 to AC-083, AC-107, AC-113, AC-124, AC-128, AC-142 to AC-159, AC-161 to AC-186;
  document-blocks.md#AC-002 to AC-007; home-tab.md#AC-005, AC-017; folders-tab.md#FR-002, FR-016;
  note-management.md#AC-003; mermaid-diagrams.md and web-bookmarks.md blocks stay unavailable.
- **Contracts**: `sharedContracts/openapi.yaml` unchanged (content is an opaque string). The shared content
  classification scenarios change (a code block stops being read-only) and need code and language cases; no stored
  language entry is defined yet, so the plan defines one for both apps. Component Registry gains the code card if it is
  reusable; new localized strings; no route, journey-registry entry or analytics event. New dependency per app, with
  its licence notice.
- **Existing tests**: shared scenarios, codec and document tests, and line-type model tests cover the current read-only
  treatment and block types; the iOS blocks-panel UI test expects Code to be disabled. Gaps: no code block editing,
  highlighting, copy, sideways scroll or multi-field editor behavior is covered.
- **Platform differences**: iOS uses its own UIKit text view and sees Backspace directly; Android's text field reports
  text changes only. Copy draft is device-only on iOS and a normal clipboard copy on Android. Each app gets its own
  highlighting library.
- **Knowledge**: docs/knowledge/pitfalls/ios-simulator-keyboard.md — test input methods with `setMarkedText`; wait for
  the keyboard and Paste menu item. docs/knowledge/pitfalls/jscpd-accepted-clones.md for duplicate-code gates.

### Dark mode sweep (2026-12-26)

- **Android**: colors come from one set of fixed light constants (no color literals elsewhere; used throughout the UI);
  the app theme wraps Material with its default light scheme, so dialogs and fields follow that; the system bars are
  set to the light style at start; vector icons carry fixed colors, so icons drawn without a tint need one; formulas are
  rendered as images in a fixed dark ink; nothing reads the device's dark setting; a theme change recreates the activity
  by default (the manifest declares no `configChanges`), so the state kept by AC-010 (open sheets, inputs, caret, undo
  history) is a risk for the plan. For the in-app choice: the
  activity is a plain `ComponentActivity` and minSdk is 29, so neither AppCompat's night mode nor the system's per-app
  night mode (API 31+) covers it unaided; the saved choice must be read before the first frame.
- **iOS**: two sets of fixed light constants, plus literal white and black in Settings, Home, the tab bar, the Folders
  tree and sheets, Move, the item action sheets and conflict views; the editor's UIKit text takes its colors from the
  constants; onboarding images are raster; the launch screen has no color set; nothing handles the color scheme. The chosen
  theme must also reach sheets, alerts, the keyboard and the UIKit editor text.
- **Settings and requirements**: no theme row, saved theme or theme requirement exists in either app or in
  `settings-tab.md`. Both apps keep a device identifier in local preferences, the pattern to reuse for the choice.
  `note-editor.md#AC-104` speaks of unchanged shimmer colors; it stays true for the light theme.
- **Design system**: it states a dark theme that follows the device, so its wording needs the Settings choice; `neutralFill`, `sheetGrabber`, `sheetButton`,
  `accentPurple`, `accentMint`, `accentYellow`, `selectedOutline`, `avatar` and `iconStar` have no dark value, and some
  app colors have no token.
- **Related requirements (must not regress)**: settings-tab.md#AC-001 to AC-013; app-navigation-and-settings.md#AC-001 to
  AC-007; home-tab.md and folders-tab.md states; note-editor.md#AC-084, AC-085, AC-090 to AC-092, AC-103 to AC-105.
- **Existing tests**: none covers dark mode; review captures and previews are light only.

**Screens for UX Design (dark mode), both apps unless noted**

1. Onboarding, with signing-in and error states; session restoring.
2. Tab bar; Home with folder cards, note cards, search, loading, empty and error.
3. Folders tree, Shared section, search results, loading, empty and error; collection lists.
4. Settings: upgrade card, account and sign-out states, connected apps, general and other rows; new in light and dark:
   the Theme row under General and its Light, Dark and System choices with the current one marked.
5. Item option sheets, add sheets, rename and description dialogs, Move screen, confirmations and error dialogs.
6. Note editor: loading, load error, editing, read-only and unsupported status, draft banner, save and draft dialogs,
   conflict recovery views, toolbar, format row, blocks panel, More sheet, formula sheet, link bar, every block type,
   and the new code card, its options sheet and language choice.
7. Link picker with loading, empty and error.
8. Debug API routing dialog (debug builds); system bars and launch screen.

## Review Checklist

- [x] No open questions remain here or in `specs/`.
- [x] The capability table matches the files in `specs/`.
- [x] Every story lists its requirements, and every ADDED/MODIFIED requirement belongs to a story.
- [x] `**UI scope**` says Yes exactly when a screen's appearance or states change.
- [x] Success criteria are measurable and technology-agnostic.
- [x] Scope and assumptions are explicit; no implementation details.
