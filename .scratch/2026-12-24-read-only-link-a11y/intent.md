# read-only-link-a11y — Screen readers can follow links in read-only notes

**Mode**: fast
**Kind**: behavior
**Platforms**: android, ios
**Status**: Archived — 2026-12-24
**Input**: "In a note that cannot be edited, internal note links open on tap but are not exposed to TalkBack or VoiceOver as actions, on either app." (self-review finding on the Internal note links change)
**Design source**: approved `.scratch/2026-12-24-note-editor-links/UI_contract.md` link style (`editor-link-ready`) on the read-only editor. Nothing visible changes.

## Intent

A read-only link opens only through a raw tap gesture, so a screen reader can neither find nor activate it.
Expose each link to TalkBack and VoiceOver in the read-only body and in the conflict draft.

Confirmed: Android read-only body semantics hold only plain text, no link node or action (Robolectric
semantics dump, 2026-12-24). iOS body: the text view sets no link attribute and is not selectable, and the
only handler is a tap recognizer (code). Android draft: same raw gesture (code). iOS draft: a SwiftUI
`Text` with link attributes, which VoiceOver normally exposes; to be checked by test, changed only if it fails.

## Entry Check

- [x] Layers: existing screens' views and strings only
- [x] No new screen, route, deep link, storage, API, permission, dependency or analytics event; a revert undoes it
- [x] UI: no visible change, registered components and tokens only
- [x] One capability, no ADDED requirement, 1 new AC (AC-141)
- [x] Bug fixes and refactors only (not applicable)

## Acceptance Criteria

`specs/note-editor.md` — MODIFIED FR-029 (AC-141; AC-138 unchanged)

## Rule Applicability

| Rule ID | Decision | Trigger / reason and planned evidence |
|---|---|---|
| ARCH | Required | UI layer only; reuses the existing open-link callback |
| IMPL | Required | Each link's action calls the real open-link path |
| TEST | Required | Tagged UI-semantics test on Android, tagged test on iOS, red then green |
| SUI | Required | Accessibility change to the editor views |
| L10N | Required | Spoken link label is a string resource where the platform does not supply "link" |
| NAV | Not applicable — same destination through the same callback | |
| API | Not applicable — no contract change | |
| OBS | Not applicable — no new async or error boundary | |
| ANL | Not applicable — analytics: none | |
| SEC | Not applicable — no new entry point; no URL or intent leaves the app | |

## Decisions

- Android: Compose here (BOM 2024.06) has no link annotation or link role, so each link gets an invisible
  accessibility node over its text, read as "Link, <label>", with a click action. It takes no touch input. No Compose upgrade.
- iOS: the read-only text view exposes one accessibility element per link with the link trait and the
  label, activating the same open call.
- No state or ViewModel change. Editable notes are unchanged (the cursor bar already offers Open).

## Verification

| AC / Rule | What is checked | Level |
|---|---|---|
| AC-138 | A tap on a read-only link still opens it and leaves the note unchanged (existing tests) | UI |
| AC-141 | Each link in the read-only body and the draft is exposed with its label and opens its target when activated | UI |
| Structure | Read-only body keeps its identifiers; editable body exposes no extra link nodes | UI |

- RED: `./gradlew testDebugUnitTest --tests '*EditorLinkScreenTest'` → 8 tests, 2 failed (the two read-only AC-141 tests), `evidence/red/android`; `xcodebuild … -only-testing:NotesTakingAppiOSTests/NoteLinkAccessibilityTests test` → failed, no link elements, `evidence/red/ios`
- GREEN: `./gradlew testDebugUnitTest ktlintCheck detekt assembleDebug` → 652 tests, 0 failures; iOS unit tests → 312 passed

## Result

Implementation and checks done 2026-12-24; the user approved both screens on both apps.

- Android: unit tests 652/0, ktlint, detekt, assembleDebug, lintDebug, compose and full-source rules: exit 0.
- iOS: unit tests 318 passed; `EditorLinkJourneyTests`, `EditorLinkReviewStructureTests` and
  `EditorLinkReviewCaptureTests` 16 passed; two read-only and draft structure tests passed; full-source and SwiftUI
  rules exit 0; SwiftLint reports no warning in the changed files.
- Android journey `NoteLinkJourneyTest#linkANoteOpenItAndComeBack` passed on an API 29 emulator.
- iOS draft needed no code change: its link is exposed as a link (UI test).
- Captures for both states on both apps are byte-identical to the previously approved ones.
- Not run: full UI suites; a manual TalkBack or VoiceOver pass on a device.
- Evidence: `evidence/`, `ui_verification.json`.

Self-check: pass
