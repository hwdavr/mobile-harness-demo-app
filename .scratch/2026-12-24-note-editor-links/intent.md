# note-editor-links — Internal note links

**Mode**: standard
**Status**: Archived — 2026-12-24
**Platforms**: android, ios
**Input**: "Use harness-router to pick up the next feature" (the user chose "Internal note links" on 2026-12-24)
**Design source**: approved `UI_contract.md` states (frames in `UX/NotesApp.fig`)

## Intent

Writers cannot connect one note to another: the Link tools are drawn but disabled (FR-006 to FR-008 are
not built). Let the user link text to another note from a searchable picker, follow that link, and
remove it, on both apps, with one stored format.

## Mode Reason

Standard: a new screen and route (the picker) and an additive field in stored note content. Not Rigorous:
no authentication, storage, network or entry-point change (`SEC` not triggered), no API operation or
database change, and a revert is safe because older builds open a linked note read-only and leave its
content unchanged.

## Scope

- In: Link on the toolbar and the format row; full-screen picker with search and All Notes style cards with a two-line text preview; inserting a link on a
  selection or at the cursor; showing links; Open and Remove link; the unavailable-target message;
  saving, drafts, conflict recovery and Undo/Redo keeping links.
- Non-goals: web (URL) links, which stay read-only as today; linking to folders or to a place inside a
  note; backlinks; renaming labels when the target is renamed; creating a note from the picker.

## Impact

- **Anchors**: editor toolbar Link tool and format row link control; editor body; new link picker route;
  the editor route (opened again for a target); note content version-1 text children; local drafts.
- **Code**: android: editor screen, format row, toolbar, styled-text model, edit history, content codec,
  draft store, editor ViewModel, app navigation host / ios: editor screen, format row, toolbar, text view
  and mark styling, styled-text model, edit history, content mapping, draft store, editor ViewModel, main
  navigation.
- **Reuse**: the note-title load (title, searchable body, shared and full-access flags) and the Home search
  matching rules for the picker; the search field and error dialog components; the "Move to" full-screen
  header layout; the inline-formula path as the model for carrying an inline element through edits,
  history and drafts.
- **Related requirements (must not regress)**: note-editor.md#AC-029, AC-040, AC-041, AC-056, AC-058,
  AC-059, AC-067, AC-068, AC-069, AC-070, AC-074, AC-108, AC-113
- **Contracts**: `sharedContracts/openapi.yaml` unchanged (content is an opaque string); shared content
  classification and formatting scenarios extended; a new journey for the picker route; new localized
  strings; no analytics.
- **Existing tests**: shared content-classification scenarios cover links only as read-only content;
  nothing covers picking, following or removing a link.
- **Platform differences**: Android navigates with a route-based host, iOS with its own navigation stack;
  each applies marks to its own text view.
- **Knowledge**: docs/knowledge/pitfalls/ios-simulator-keyboard.md — keyboard behavior on the simulator
  needs the documented setup.

## Acceptance Criteria

- `specs/note-editor.md` — ADDED FR-029 (AC-135 to AC-138), FR-030 (AC-139, AC-140); MODIFIED FR-006
  (AC-006, AC-124 to AC-128), FR-007 (AC-007, AC-129, AC-130), FR-008 (AC-008, AC-131, AC-132), FR-017
  (AC-028 to AC-030, AC-040, AC-041), FR-019 (AC-058 to AC-062), FR-021 (AC-067 to AC-071, AC-133, AC-134)

## Rule Applicability

| Rule ID | Decision | Trigger / reason and planned evidence |
|---|---|---|
| ARCH | Required | Domain model, data mapping, ViewModel and view layers in both apps; review |
| IMPL | Required | Every control, branch and failure does its job; review |
| TEST | Required | Unit, integration and UI tests per Verification |
| SUI | Required | New picker, link styling, link bar, dialog; conformance review per state |
| L10N | Required | New copy and accessibility labels; localization checker |
| NAV | Required | New picker route and opening a note from a note; journey and navigation tests |
| API | Required | Stored note content gains a field; shared scenarios on both platforms, no OpenAPI change |
| OBS | Required | Loading candidates and opening a target can fail; errors shown and logged without note text |
| ANL | Not applicable — analytics: none | |
| SEC | Not applicable — no authentication, storage, network, URI or entry-point change; a stored target id is only looked up among the account's own loaded notes | |

## Decisions

- **Stored form**: keep a paragraph child and add `linkTargetId` and `inlineId`, both the target note id:
  `{"text":"Roadmap","marks":[],"linkTargetId":"<id>","inlineId":"<id>"}`. This is the form the earlier
  `NotesTakingApp` writes, chosen over a new link mark or a `notesapp://` address so existing content stays
  compatible. A child whose `inlineId` differs from `linkTargetId`, or whose target is blank, stays
  read-only and unchanged.
- **Tap**: editable note shows a link bar (Open note, Remove link) above the toolbar while the cursor is
  inside a label; a read-only note opens the target directly (user, 2026-12-24).
- **Lost target**: keep the link and report it (user, 2026-12-24). The earlier app deleted the label; that
  is not carried over.
- **Candidates**: all non-archived notes including shared ones, matched on title and text (user,
  2026-12-24).
- **Selection limits (proposed)**: Link is disabled for a selection that spans lines or touches a link or
  formula; to retarget, remove the link and add it again.
- **Picker row**: the existing All Notes card (title, two-line preview, "Untitled note"), shared as one component on each app (user, 2026-12-24).
- **Link bar**: two equal buttons with icons, Remove link on the left (outlined, error colour) and Open note on the right (filled).
- **Label (proposed)**: the label is ordinary text; it does not follow later renames of the target.

## Verification

| AC / Rule | What is checked | Level |
|---|---|---|
| AC-006, AC-124, AC-125 | Candidate set and search matching | unit |
| AC-126, AC-127 | Picker loading, empty, failure with Retry, cancel | unit / UI |
| AC-128 | When Link is disabled | unit / UI |
| AC-007, AC-008, AC-129, AC-130, AC-131, AC-132 | Label text, boundaries and history | unit |
| AC-135, AC-137, AC-138 | Link bar, removal, read-only tap | UI |
| AC-136 | Open the target and come back | journey |
| AC-139, AC-140 | Unavailable and unreachable target | unit / UI |
| AC-028, AC-040, AC-041, AC-068, AC-069, AC-070, AC-133 | Shared content scenarios on both apps | unit |
| AC-134 | Draft and conflict recovery keep links | integration |
| AC-029, AC-030, AC-058, AC-059, AC-060, AC-061, AC-062 | Toolbar and row with Link enabled | UI |
| AC-067, AC-071 | Formatted notes save and reopen as before | unit |
| Related AC-056, AC-074, AC-108, AC-113 | Unsupported content, drafts, status and formulas stay as they are | regression |

- Runtime evidence: ui-verification for the nine states; a journey note → picker → link → open → back.
- Triggered gates: coverage, L10N checker, journey registry.
- Independent review: no — no trigger.

## Open Questions

None.

## Result

Base commits before implementation: common `d65c593`, android `2be91ed`, ios `96a80b8`.

Executed evidence (test results under `evidence/test-results/<platform>/`):

- Android: build, ktlint, detekt, Android Lint and full-source rules pass; 649 unit tests pass; coverage 85.31%;
  localisation checker passes.
- iOS: full-source rules and localisation checker pass; 315 unit tests pass; coverage 94.28%.
- Journeys (`--run-affected`): 15 on each platform pass, including J-NOTE-LINK-ANDROID and J-NOTE-LINK-IOS. The link
  journey tests were then extended with real-keyboard checks and rerun: pass on both.
- Android instrumented suite on API 34: 207 of 210 passed before the last changes; the two reduced-motion tests pass
  with animations off, and the formula image export helper runs only through Gradle. API 29 had further failures.
- UI conformance: nine states approved by the user on both platforms (`ui_verification.json`); both validators pass.
- Parity: same acceptance criteria on both apps.
- Added by the user during review: state messages are centered (design system "State Messages" rule).
- jscpd new-clone gate: pass with 10 Android and 2 iOS matches accepted by the user on 2026-12-24
  (`evidence/jscpd-exceptions-<platform>.json`; record in `docs/knowledge/pitfalls/jscpd-accepted-clones.md`).

Review: self-review — read the production diff of both apps (model, codec, draft storage, view models, editor UI).
A link target is matched against the loaded item list and never placed in a URL. No blocking finding. Non-blocking:
links in a read-only note are not exposed as screen-reader actions; iOS `linkTarget(of:)` returns an unusual
tuple type.

Added after review at the user's request: UI tests run without animations (iOS launch flag, Android runner), and full
UI suites now need the user's approval.

- After those changes: both completion gates pass; on a new simulator the toolbar, format, review-structure, motion,
  remaining tagged and link UI tests pass; full-source rules, ktlint, detekt and both jscpd gates pass.
- Not run: the two iOS Reduce Motion "on" tests (they need that simulator setting); the full iOS UI suite (stopped at
  the user's request).

Self-check: pass

Evidence rerun, 2026-12-24: the original raw results were deleted by accident. `evidence/test-results/` now holds a
rerun on Android `f7e8c68` and iOS `e30797b` plus uncommitted harness changes, not the original runs:
Android 652/652 unit tests and 35/35 tagged device tests (API 34);
iOS 318/318 unit tests and 44/44 tagged device tests (newly created iPhone 16e simulators).

Checklist tests, 2026-12-25: `note-editor-checklists` added tests that carry this feature's tags. Their results are in
`checklist-rerun/` under each platform: Android 676/676 unit tests and 3/3 tagged device tests (API 34); iOS 338/338
unit tests and 3/3 tagged device tests (newly created iPhone 16e simulator). The app code is Android `a87e82c` and
iOS `415a7d6`; only harness files changed after those commits.
