# note-editor-checklists — Checklists in notes

**Mode**: standard
**Status**: Archived — 2026-12-24
**Platforms**: android, ios
**Input**: "Use /harness-router to implement the next feature" (the user chose "Checklists" on 2026-12-24)
**Design source**: `UI_contract.md` states (stored screens in `UX/claude-design/`)

## Intent

Writers cannot keep a to-do list in a note: the Checklist tool is drawn but disabled, and a note that holds checklist
items from the earlier app opens read-only. Let the user turn lines into items, tick them, and find them unchanged on
the other platform.

## Mode Reason

Standard: new editor behavior and an additive block type in stored note content. Not Fast: new visible states need
design. Not Rigorous: `SEC` is not triggered (no authentication, new storage, network or entry-point change), there is
no API operation or database change, and a revert is safe because builds without this change open such a note read-only
and leave its content unchanged.

## Scope

- In: the Checklist tool; checkboxes; Enter, Backspace and paste rules; Undo and Redo; saving; local drafts; conflict
  recovery; read-only display; screen-reader support.
- Non-goals: moving ticked items; nested or draggable items; due dates or reminders; other block types (headings,
  bullets, quotes and the rest stay read-only) and the Add tool; checkboxes or progress in note cards, search results
  and copied text, which keep showing the item's text only.

## Impact

- **Anchors**: editor toolbar Checklist tool; editor body; stored content block type and its `checked` flag; edit
  history; local drafts; kept conflict drafts.
- **Code**: android: editor screen, toolbar, body text transformation, styled-text model, edit history, paragraph
  reconciliation, content codec, draft store, recovery views, editor ViewModel / ios: editor screen, toolbar, body text
  view and mark styling, styled-text model, edit history, content mapping, draft store, conflict views, editor
  ViewModel. The body model is shared by saving, drafts, formulas, links and history, so each of them is touched.
- **Reuse**: the existing toolbar tile, icon and string for Checklist; the format row's active tile; the way links and
  formulas travel through edits, history, saving and drafts; the overlay that places rendered formulas over the Android
  body. No existing checkbox component was found in either app or the Component Registry.
- **Related requirements (must not regress)**: note-editor.md#AC-004, AC-009, AC-049, AC-051, AC-053, AC-056, AC-070,
  AC-075, AC-077, AC-078, AC-080, AC-107, AC-113, AC-130, AC-133, AC-134; document-blocks.md#AC-004;
  home-tab.md#AC-017; folders-tab.md (note text in rows and search)
- **Contracts**: `sharedContracts/openapi.yaml` unchanged (content is an opaque string); shared content-classification
  and formatting-model scenarios extended; new localized strings for the tool's state and the checkbox; no new route,
  so no new journey; no analytics.
- **Existing tests**: shared scenarios pin a checked paragraph and a heading as read-only, and nothing covers checklist
  items; toolbar tests expect Checklist to be disabled and must change with AC-029.
- **Platform differences**: iOS draws the body in its own text view and sees Backspace directly. Android's text field
  reports only text changes, so Backspace at the start of the note's first line needs separate handling and a check with
  a real on-screen keyboard.
- **Knowledge**: docs/knowledge/pitfalls/ios-simulator-keyboard.md — simulator keyboard setup; input-method behavior on
  iOS is tested at unit level.

## Acceptance Criteria

- `specs/note-editor.md` — ADDED FR-031 (AC-142 to AC-144), FR-032 (AC-145 to AC-149), FR-033 (AC-150 to AC-154),
  FR-034 (AC-155 to AC-159); MODIFIED FR-017 (AC-028, AC-029, AC-030, AC-040, AC-041)

## Rule Applicability

| Rule ID | Decision | Trigger / reason and planned evidence |
|---|---|---|
| ARCH | Required | Domain model, content mapping, ViewModel and view layers in both apps; review |
| IMPL | Required | Every rule, branch and failure does its job; review |
| TEST | Required | Unit, integration and UI tests per Verification |
| SUI | Required | Checkboxes, ticked text and the active tool; conformance review per state |
| L10N | Required | New accessibility strings; localization checker |
| NAV | Not applicable — no route, host or entry point changes | |
| API | Required | Stored note content gains a block type; shared scenarios on both platforms, no OpenAPI change |
| OBS | Required | Saving and draft failures keep their existing handling; no note text in logs |
| ANL | Not applicable — analytics: none | |
| SEC | Not applicable — no authentication, network, URI or entry-point change; drafts stay in the existing encrypted store | |

## Decisions

- **Stored form**: `{"id":"…","type":"checkbox","children":[…],"checked":true|false}`, the form the earlier
  `NotesTakingApp` writes (its source was read with the user's permission, 2026-12-24). A `paragraph` with
  `checked: true`, and every other block type, stays read-only as today.
- **Ticked look**: filled checkbox, dimmed and struck-through text, display only (user, 2026-12-24).
- **Editing rules**: conversion, Enter and Backspace as in FR-031 and FR-033; ticked items keep their place (user,
  2026-12-24).
- **Joined, split and pasted lines**: AC-150 (cursor at the very start), AC-153 and AC-154 (user, 2026-12-24).
- **Item row and checkbox target (design-system exception approved by user, 2026-12-24)**: a 20 checkbox with a target 44 wide and 32 high,
  below the 48 × 48 minimum. A 48-high row would more than double the line spacing of a list.

## Verification

| AC / Rule | What is checked | Level |
|---|---|---|
| AC-142, AC-143 | Conversion of one, several, mixed and blank lines, with marks, links and formulas kept | unit / UI |
| AC-144, AC-029 | Tool enabled, active state and announcement; other tools unchanged | unit / UI |
| AC-145, AC-146 | Tick and untick by tapping, with cursor and keyboard unchanged | unit / UI |
| AC-147 | Active marks and stored marks in a ticked item | unit |
| AC-148, AC-149 | Read-only and recovery display; checkbox semantics | UI |
| AC-150, AC-151, AC-153, AC-154 | Line kinds after Enter, joins and paste | unit |
| AC-152 | Backspace at an item's start, also on the first line, with the real on-screen keyboard on Android | unit / device |
| AC-155 | One undo step per change, and Redo | unit |
| AC-156 | Tick-only and convert-only changes are saved and retried | integration |
| AC-157, AC-028, AC-040, AC-041, AC-159 | Shared content scenarios on both apps; save and reopen | unit / UI |
| AC-158 | Drafts, older drafts and kept conflict drafts | integration |
| AC-030 | Toolbar stays above the keyboard | UI |
| Related AC-004, AC-009, AC-049, AC-051, AC-053, AC-056, AC-070, AC-075, AC-077, AC-078, AC-080, AC-107, AC-113, AC-130, AC-133, AC-134 | Existing editing, history, draft, formula and link behavior stays green | regression |
| Related home-tab AC-017 and folders-tab search | Cards and search show and match item text | regression |

- Runtime evidence: ui-verification for the three states; Android on-screen keyboard check for AC-152; affected editor
  journeys.
- Triggered gates: coverage, L10N checker, journey registry (affected journeys), new-clone gate.
- Independent review: no — no trigger.

## Open Questions

None.

## Result

- Base commits: common `3ec35f4`, android `5780093`, ios `4168c4c`.
- Approval: "Approve all", both apps, including the 44 x 32 checkbox target and the paste rules (user, 2026-12-24).
- Android (2026-12-24): build, ktlint, detekt, Android Lint, full-source rules and localization checker pass; unit tests
  pass; coverage 85.71%; 55 editor device tests and the 15 selected journeys pass on API 29.
- iOS (2026-12-24): full-source rules and localization checker pass; 338 unit tests pass; coverage 94.52%; checklist,
  review-structure and the 15 selected journeys pass on a newly created iPhone 16e simulator (the existing ones keep the
  on-screen keyboard off-screen).
- Journey selection: all 15 per app, because shared scenario files changed.
- Found during implementation: Android Backspace before the note's first character reaches the app as a keyboard
  request, not a key, and was ignored while the keyboard marked the first word as unfinished; both fixed and tested on
  the device. iOS tools kept their "selected" trait after the state ended (also in the format row); fixed.
- UI conformance: three states per app approved by the user on 2026-12-24 (`ui_verification.json`), including the tall
  Android cursor in a blank item and the plain line about 3 dp closer below an item.
- Parity: same acceptance criteria and shared scenario rows on both apps.
- jscpd new-clone gate: pass with 4 Android and 3 iOS matches accepted by the user on 2026-12-24
  (`evidence/jscpd-exceptions-<platform>.json`; record in `docs/knowledge/pitfalls/jscpd-accepted-clones.md`).
- Closing run (2026-12-24): the checklist journeys now also check that the items and the tool stay above the keyboard.
  Tagged tests that had no stored result were run: Android 6 of 6 (API 29), iOS 18 of 18 UI tests and the whole unit
  suite on newly created iPhone 16e simulators, all pass. Results are in `evidence/test-results/`.
- Harness fix: the iOS result reader did not match a unit test that takes arguments; fixed with a contract test.
- Not run: the full UI suites (they need approval) and the Android device tests on API 34.

Review: self-review — read the production diff of both apps (model, history, codec, draft storage, view models, editor
UI) and checked that each criterion has a test. No blocking finding. Changed during review: two long iOS comments
wrapped. Non-blocking: the checkbox of a blank item has no text to read, so a screen reader announces only the checkbox
and its tick.

Self-check: pass
