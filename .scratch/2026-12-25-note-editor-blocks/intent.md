# note-editor-blocks — Headings, lists and other basic blocks

**Mode**: standard
**Status**: Archived — 2026-12-25
**Platforms**: android, ios
**Input**: "Use harness-router to implement the next feature" (the user chose "Headings and lists", then all 11 block types, on 2026-12-25)
**Design source**: `UI_contract.md` states (frames in `UX/NotesApp.fig`)

## Intent

Writers cannot structure a note: the Add tool is drawn but disabled, and a note that holds a heading, list, quote,
callout or toggle from the earlier app opens read-only. Let the user set each line's type, edit such notes, and find
them unchanged on the other platform.

## Mode Reason

Standard: new editor behavior, new visible states and more block types in stored note content. Not Fast: needs design.
Not Rigorous: `SEC` is not triggered, there is no API operation or database change, and a revert is safe because builds
without this change open such a note read-only and leave its content unchanged.

## Scope

- In: the Add tool and its blocks panel below the toolbar, with Text, Heading 1–4, Bulleted list, Numbered list, To-do
  list, Toggle list, Callout and Quote, and the six advanced blocks shown disabled; how each is drawn; Enter, Backspace, join and paste rules; collapsing a toggle; Undo and
  Redo; saving, drafts, conflict recovery; read-only display; screen-reader support.
- Non-goals: working Code, Web bookmark, Mermaid or chart blocks (each a later change); nesting or indenting; dragging or reordering lines; typed shortcuts such as "# "; keyboard shortcuts for
  block types; styles in Home previews, search results or copied text; choosing a callout icon or color; images,
  tables and voice; notes holding any of these or an advanced block stay read-only; Mention, Comment and Smile.

## Impact

- **Anchors**: editor toolbar Add tool; editor body; stored block types `heading_1`–`heading_4` (and the older
  `heading`), `bulleted`, `numbered`, `toggle` with its `expanded` flag, `callout`, `quote`; edit history; local drafts.
- **Code**: android: editor screen, toolbar, body text transformation and line spacing, checkbox overlay, styled-text
  model, checklist rules, paragraph reconciliation, content codec, draft store, recovery views, editor ViewModel /
  ios: editor screen, toolbar, body text view and mark styling, checkbox overlay, styled-text model, checklist rules,
  content mapping, draft store, conflict views, editor ViewModel. The body is one text field on each platform, so every
  block type is drawn inside it.
- **Reuse**: the checklist's per-line state and how it travels through edits, history, saving and drafts (to widen
  from "item" to "line type"); the checkbox overlay for bullets, numbers, the quote bar and the toggle arrow; the
  existing Add tool tile, icon and string; the earlier app's panel as the visual reference.
- **Related requirements (must not regress)**: note-editor.md#AC-009, AC-049, AC-053, AC-056, AC-070, AC-075, AC-077,
  AC-078, AC-107, AC-113, AC-130, AC-133, AC-134, AC-142 to AC-159; home-tab.md and folders-tab.md (note text in rows
  and search); document-blocks.md#AC-004, AC-005
- **Contracts**: `sharedContracts/openapi.yaml` unchanged (content is an opaque string); shared content-classification
  scenarios change (a heading stops being read-only) and a shared block-rules scenario is added; new localized strings;
  no new route or analytics.
- **Existing tests**: shared scenarios pin a heading as read-only; toolbar tests expect Add to be disabled.
- **Platform differences**: iOS draws the body in its own UIKit text view and sees Backspace directly; Android's text
  field reports only text changes. Hiding a toggle's lines inside one text field is new on both and is the main risk.
- **Knowledge**: docs/knowledge/pitfalls/ios-simulator-keyboard.md.

## Acceptance Criteria

- `specs/note-editor.md` — ADDED FR-035 (AC-160 to AC-163, AC-187), FR-036 (AC-164 to AC-167), FR-037 (AC-168 to AC-173),
  FR-038 (AC-174 to AC-180), FR-039 (AC-181 to AC-186); MODIFIED FR-004 (AC-004, AC-051), FR-017 (AC-028, AC-029,
  AC-030, AC-040, AC-041)
- `specs/document-blocks.md` — MODIFIED FR-001 (AC-001), FR-002 (AC-002)

## Rule Applicability

| Rule ID | Decision | Trigger / reason and planned evidence |
|---|---|---|
| ARCH | Required | Domain model, content mapping, ViewModel and view layers in both apps; review |
| IMPL | Required | Every type, rule and failure does its job; review |
| TEST | Required | Unit, integration and UI tests per Verification |
| SUI | Required | New panel and line styles; conformance review per state |
| L10N | Required | Block names and screen-reader strings; localization checker |
| NAV | Not applicable — the panel is part of the editor; no route or entry point changes | |
| API | Required | Stored note content gains block types; shared scenarios on both platforms, no OpenAPI change |
| OBS | Required | Saving and draft failures keep their existing handling; no note text in logs |
| ANL | Not applicable — analytics: none | |
| SEC | Not applicable — no authentication, network, URI or entry-point change; drafts stay in the existing encrypted store | |

## Decisions

- Types in scope: all 11 (user, 2026-12-25).
- Choosing a type changes the touched lines, not inserts one (user, 2026-12-25); replaces document-blocks AC-002.
- No nesting (user, 2026-12-25).
- The picker follows the earlier app's panel, supplied by the user on 2026-12-25; advanced blocks are shown disabled
  (user, 2026-12-25).
- The toolbar keeps its current nine tools; only Add gains the filled open state seen in the supplied design.
- Collapsing a toggle hides the Body lines below it, up to the next non-Body line (user, 2026-12-25); the earlier app
  hid the toggle's own text instead.
- Assumed, correct at approval:
  - Numbering starts at 1 after any line that is not numbered.
  - A toggle's open or closed state is saved and is one Undo step; in a read-only note it can be opened but is not saved.
  - An edit that would change hidden lines opens the toggle first.
  - An older `heading` block opens as Heading 1 and is saved as `heading_1` once the note is edited.
  - Text marks work in every type; a heading is large and bold without adding a mark.
  - The panel's "Text" sets the plain line type; the format row's "Body" still only clears marks.
  - The panel does not mark the current line's type, as the supplied design does not.

## Verification

| AC / Rule | What is checked | Level |
|---|---|---|
| AC-001, AC-187 | Both sections; advanced tiles are disabled | UI |
| AC-002 | A chosen type changes the touched lines | unit + UI |
| AC-004, AC-051 | Enter keeps marks; the new line's type follows AC-168 to AC-170 | unit |
| AC-028, AC-040, AC-041 | Which documents are editable and how they are saved | unit + shared scenarios |
| AC-029, AC-030 | Add enabled; toolbar stays above the keyboard | UI / device |
| AC-160 | The panel opens below the toolbar, hides the keyboard and lists the tiles | UI / device |
| AC-161 | Touched lines change type; text, marks, links and formulas stay | unit + UI |
| AC-162 | Each way of closing changes no block | UI |
| AC-163 | Add is disabled when the note cannot be edited | UI |
| AC-164 | Heading levels are drawn distinctly | UI |
| AC-165 | Bullets and numbering, with restarts | unit + UI |
| AC-166 | Quote bar and callout box | UI |
| AC-167 | Screen reader names the type | UI |
| AC-168 | Enter after a heading or toggle gives the right next line | unit |
| AC-169 | Enter continues a list, to-do, quote or callout | unit |
| AC-170 | Enter on a blank typed line gives Body | unit |
| AC-171 | Backspace at the start gives Body; also first line | unit + device |
| AC-172 | Joined lines take the first line's type | unit |
| AC-173 | Pasted lines take the right types | unit |
| AC-174 | Collapse hides the right lines | unit + UI |
| AC-175 | Expand shows them unchanged | unit + UI |
| AC-176 | A toggle with nothing below flips only its arrow | unit |
| AC-177 | Enter on a collapsed toggle opens it first | unit |
| AC-178 | Hidden lines are never edited unseen | unit + device |
| AC-179 | Read-only toggle opens without saving | unit + UI |
| AC-180 | Open state is saved and restored | unit |
| AC-181 | One Undo step per block change | unit |
| AC-182 | A type-only change is saved like a text change | unit |
| AC-183 | Same content on both platforms | shared scenarios |
| AC-184 | Drafts keep types; older drafts open | unit |
| AC-185 | Notes without the new types save as before | unit |
| AC-186 | An older heading opens as Heading 1 | unit |
| Related AC-142 to AC-159 | Checklists behave as before | regression |
| Other related AC in Impact | Editor, links, formulas, drafts, previews and search stay green | regression |

- Runtime evidence: ui-verification for the UI_contract states; Android on-screen keyboard check for AC-171 and
  AC-178; affected editor journeys.
- Triggered gates: coverage, L10N checker, journey registry (affected journeys), new-clone gate.
- Independent review: no — no trigger.

## Open Questions

None.

## Result

- Base commits: common `74ca674`, android `65362d3`, ios `f31c6ad`.
- Approval: intent, spec deltas, six screens and the 44 x 32 toggle arrow target (user, 2026-12-25). Screen conformance on
  both apps and 12 duplicate-code exceptions (4 Android, 8 iOS): "Approved, all six screens on both apps, and the
  duplicate-code exceptions" (user, 2026-12-25).
- Android: assembleDebug, unit tests, ktlint, detekt, Android Lint, Compose rules, full-source rules and localization
  pass; coverage 86.14%; 77 editor device tests (six classes) pass on API 34.
- iOS: 352 unit tests, full-source rules, SwiftUI rules and localization pass; coverage 94.55%; 86 editor UI tests pass
  on newly created iPhone 16e simulators. The shared simulator keeps the on-screen keyboard off-screen (the same test
  fails there on the base commit), and in long batches a new one can too; those classes passed when run on their own.
- Older tests that expected Add to be disabled, or hidden toggle text to show, were updated on both apps.
- UI: `ui_verification.json`; accepted difference: plain Text lines keep the editor's existing line spacing.
- Not checked: block styles in the draft recovery views were not reviewed visually.
- Known limitation: on iOS, VoiceOver reads the text a closed toggle hides through the text view's value.
- Review: author review of the diff; no independent review trigger (no security, auth or network change). No findings
  that needed a change.
- Self-check: pass.
