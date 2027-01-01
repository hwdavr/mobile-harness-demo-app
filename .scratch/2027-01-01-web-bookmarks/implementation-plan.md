# Implementation Plan — Web bookmarks in notes

**Feature ID**: `web-bookmarks`
**Workspace**: `.scratch/2027-01-01-web-bookmarks/`
**Workflow**: harness-planning
**Lane**: sliced
**Date**: 2027-01-02
**Status**: Approved — user, 2027-01-02 (plan and decisions 1–3)

## Product Requirements

| Artifact | Capability file | Requirement IDs | Approved SHA-256 | Approved by / date |
|---|---|---|---|---|
| `intent.md` | — | SC-001–003 | `3322523d032563e7822af98cf169cec158ddcf9a6aaaa91550a54663e318011c` | user, 2027-01-02 |
| `specs/web-bookmarks.md` | `docs/product/requirements/web-bookmarks.md` | ADDED FR-009; MODIFIED FR-002, FR-005, FR-007; retained FR-001, FR-003, FR-004, FR-006, FR-008 | `70abdd2aacd205b5f802c0a17e5b881df5023d3d2e23a7a375894990e724c266` | user, 2027-01-02 |
| `specs/document-blocks.md` | `docs/product/requirements/document-blocks.md` | MODIFIED FR-001 | `a50608918d63424c39d38be21951fc835fdaabf51d1605973b699ca3c30ea7e3` | user, 2027-01-01 |
| `specs/note-editor.md` | `docs/product/requirements/note-editor.md` | MODIFIED FR-017, FR-035 | `c39cc397ba618ae3a138ee7d52779c6afe62a8c713acdac8674b7d874d40b0c5` | user, 2027-01-01 |

## Summary

Add a bookmark as one more protected block in the existing editor, beside code and Mermaid blocks, stored inside the note's existing `content`. US-1 ships the whole bookmark with host-only details: add, edit, delete, open, save and recover. US-2 adds the page lookup on Save, which connects only to addresses the app has checked to be public.

## Technical Context

- **Platforms in scope**: Android and iOS.
- **Language/Version**: Kotlin 2.0.0 with JVM 17; Swift 5 language mode with Xcode 26.6.
- **Primary dependencies**: Compose, Hilt and OkHttp 4.12.0 on Android; SwiftUI, UIKit and Network.framework on iOS. No new library.
- **Storage**: version-1 note document and the existing protected draft records. No Room, SwiftData or server migration.
- **Network/API**: existing note read, create and version-checked save. New outbound GET from the device to the public HTTPS page the user saves (US-2).
- **Testing**: unit, codec and draft integration, loopback integration of the shipped note client and page client, production UI journeys, OS boundary tests, and review captures of the 15 approved states.
- **Target platform**: Android minSdk 29, targetSdk 34; iOS 18 deployment target, iOS 26.5 simulator.
- **Constraints**: one three-second deadline from Save; nothing but the page address leaves the device; the note is never changed by a failed, late or cancelled lookup.
- **Unknowns**: resolved in Phase 0, except the earlier stored format (Decisions for Approval, 1).

## Rule Applicability

| Rule ID | Rule document | Decision | Feature-specific trigger or reason | Planned work and evidence |
|---|---|---|---|---|
| ARCH | Common + platform | Required | New block, lookup service and browser handoff | The domain layer owns the bookmark, the address rule and the lookup interface; page fetching stays in the data layer; views only show state and hand over an address. Review both diffs and run the source architecture checks. |
| IMPL | Common | Required | New production behavior on both apps | Drive every shipped action, cancellation and failure from its real entry point; inspect for partial callbacks and placeholders. |
| TEST | Common + platform | Required | Document, recovery, network and UI behavior | Shared vectors for addresses, destinations, page details and stored blocks; coverage at 80% overall and 90% for new view models and use cases; executed evidence per slice. |
| SUI | Common + platform | Required | 15 approved states, one new text input | Stable identifiers, approved tokens and registered sheet components; real keyboard open, dismiss and restore for the address, body and title fields; conformance review in US-2. |
| L10N | Common + platform | Required | New labels, errors, progress and accessibility text | Platform string resources for all copy; existing unused bookmark strings are aligned with the approved copy or removed; page text and addresses are shown as data, direction-isolated. |
| NAV | Common + platform | Required | Leaving for the browser and returning; restoring unfinished input | Register and run a journey per slice on both platforms from production launch, asserting the original note after return. |
| API | Common | Not applicable — no endpoint, outer DTO, status or OpenAPI schema changes | The bookmark lives inside the existing opaque content field | Round-trip it through the existing loopback read, create and save contract. |
| OBS | Common + platform | Required | Lookup, save and browser failures around a private address | Log only the kind of outcome, never address, host, page text or error messages that contain them; inject failures and assert recovery; capture log output in tests and assert it is free of the address. |
| ANL | Common | Not applicable — analytics: none | No analytics contract requested | Review the diff for new events. |
| SEC | Common + platform | Required | User-entered address drives network requests and an OS handoff; untrusted HTML | Strict address rule, public-destination check on the connected address itself, normal certificate checks, bounded response and plain-text result; adversarial vectors per boundary; security review, secret scan and release-config check. |

## Phase 0 — Research

| Unknown | Decision | Rationale | Alternatives considered |
|---|---|---|---|
| How can a lookup be limited to public destinations? | Resolve the name, require every returned address to be public, and connect to one of those checked addresses. Repeat for each redirect. | Checking first and letting a client resolve again leaves a gap: the second answer can be a private address. | Check, then use the ordinary client: has that gap. Inspect the address after connecting: the request may already be sent. Server-side lookup: a new backend endpoint is out of scope. |
| Android mechanism | A separate OkHttp client whose name resolver returns only checked addresses, with no proxy, cookies, cache, credentials or automatic redirects. | OkHttp connects to exactly what its resolver returns. Its 4.12.0 source shows that literal IP addresses skip the resolver, so those are checked before the call. | Sharing the Notes API client: shares configuration and connections with an authenticated service. |
| iOS mechanism | A small HTTP/1.1 GET over Network.framework, connecting to the checked address while TLS verifies the host name. | `URLSession` offers no control over the address it connects to. A probe on macOS connected to a chosen address, accepted a valid certificate and refused mismatched and expired ones. | `URLSession` with a prior check: has the gap above. `WKWebView` or `LinkPresentation`: load more than the page and hide the destination. |
| How are page details read? | Scan only the head of the HTML with a small reader per app: Open Graph title and description first, then `<title>` and the description meta tag. Both apps pass the same vectors. | Needs four values and no page structure. | jsoup on Android and another parser on iOS: two dependencies that would disagree on edge cases. |
| What did earlier versions store? | Unknown. The repos hold only leftover labels and a one-word test fixture with no address. | The apps' history was imported without the earlier editor. | Guessing a format: could misread real notes. See Decisions for Approval, 1. |

## Phase 1 — Design

### Design Decisions

| Concern | Decision |
|---|---|
| Block in the editor | A bookmark is a third kind of protected range in the styled-text model. It covers one line whose text is the saved address; title and description travel with the range. Everything that carries code and Mermaid ranges carries it too: history, conflict views, hidden lines, links, formula saving and drafts. |
| Text editing around it | The card has no text field. The cursor and selection stay in the surrounding text, and typing, paste, cut, Backspace and Delete next to a card never remove or join it. |
| Placement | Insert directly after the block that had focus when Add was chosen, opening a closed toggle first as code blocks do. A blank focused line is kept. With the title or nothing focused, append to the note. |
| Address rule | One domain rule, with shared vectors, decides what can be saved, decoded and opened. It works on the trimmed text itself and rejects userinfo, backslashes, control characters and invalid ports, so the app and the browser cannot disagree about the host. The address is kept as entered apart from trimming. |
| Opening | The platform boundary receives only an address that passes the rule again at the tap. Android targets a browser; iOS uses the system's default handling. Either reports failure to the view model, which shows the approved dialog. |
| Destination rule | Shared vectors list public and non-public addresses from the IANA special-purpose registries, including IPv4 embedded in IPv6. Single-label names and local-use suffixes are never looked up. Anything unrecognized counts as not public. |
| Lookup limits | HTTPS only, at most five redirects, 2xx HTML responses only, at most 512 KiB read and stopping at the end of the head. Title is cut at 300 characters and description at 1,000, with control and direction-override characters removed and whitespace collapsed. |
| Lookup identity | A generic client name and no referrer, cookies, credentials or note data. The site still sees the device's IP address, as with any visit. |
| Deadline | One monotonic three-second limit from Save covers resolving, connecting, redirects and reading. A blocked system name lookup is abandoned rather than waited for. |
| Commit | One submission owns one token tied to account, note, edit session and target. The result commits once, only if the token is current and the note is still editable; cancel, deadline and access loss retire it. |
| Unreadable bookmarks | When bookmarks are the only unsupported content, the editor shows a read-only projection: surrounding text plus a "Bookmark unavailable" placeholder. The projection can never be saved. Other unsupported notes look as they do today. |
| Test composition | A debug-only composition can map one reserved test host to the local test server and trust its certificate. Tests of the public-destination rule use the shipped rule. Release builds contain neither. |

### Data Model & Persistence

- **Stored block** (gap of UI-05, UI-09, UI-14): `id`, `type: "web_bookmark"`, `url`, optional `description`, `checked: false`, and one unmarked child whose text is the title. Keeping the title in the child makes existing Home previews show it with no change.
- **Reading**: accept absent `checked`, `marks` and `description`. A missing or invalid `url`, extra fields, marks, links, several children or a repeated identity leave the note read-only with its content untouched.
- **Writing**: exact title, description and address; opening writes nothing. Bookmark identities stay out of the text-line matching, so edits never move an identity to another block.
- **Insert, update and delete by identity** (UI-06, UI-11): each is one history step. Updating keeps identity and position; an unchanged address keeps its details and makes no history step.
- **Address session** (UI-03, UI-05, UI-08): mode, target, draft text and submission state live in the editor's view model, apart from the note. Android also keeps them in saved instance state, so they survive process recreation. They are never written to a note draft; Cancel or Back discards them.
- **Drafts and conflicts** (UI-17, UI-18): add an optional bookmark list to the encrypted draft body on both platforms. A missing list reads as empty; an invalid one follows the existing safe failure policy. Copying a conflict draft yields the address in the card's place.
- **Migration**: none. App versions without this feature keep showing such notes as read-only.

### API Contract Changes

- **Classification**: none. The note operations keep their schema and meaning.
- **Force update required**: no.
- **OpenAPI status**: already defined in `sharedContracts/openapi.yaml`. Page lookups go to public websites, not the Notes API.
- **Shared JSON scenarios**: extend `note-editor-content-classification.json`; reuse `note-editor-create-replay.json` and `note-editor-sync-save.json`; add bookmark scenarios for addresses, destinations, page details, and edit, save and reopen.

### UiState Design

The editor state gains one optional address session and one optional bookmark prompt.

- **Address session**: `editing(mode, draft, validation)` or `lookingUp(mode, address)`. Save is available only for a valid draft. `lookingUp` is not a note save state.
- **Prompt**: `actions(id)`, `confirmDelete(id)` or `browserError`.
- Every changing action finds the bookmark again by identity and checks edit access. If the target is gone, the prompt closes and nothing changes.
- States covered: the 15 in `UI_contract.md`.

## Slices

| Slice | Title | Priority | Depends on | Independent test | Affects UI | Visual verification | Journey required | Journey reason |
|---|---|---|---|---|---|---|---|---|
| US-1 | Save and revisit an address | 1 | none | From the note editor add, edit, delete and undo a bookmark, save and reopen it, and open it from a read-only note. | Yes | No | Yes | Leaves for the browser and returns to the same note; restores input and drafts after recreation. |
| US-2 | Recognize a page from its details | 2 | US-1 | Save an address with a controlled page, a slow page and an ineligible destination; reopen and compare details. | Yes | Yes | Yes | The looked-up details must persist after the address sheet closes and the note is reopened. |

US-1 makes no page request: every bookmark gets its host as title. US-2 adds the lookup and progress state, and reviews all 15 states.

## Verification Strategy

### Acceptance Coverage

| User story | Test layer | Requirements |
|---|---|---|
| US-1 | Address rule unit, shared vectors | `web-bookmarks#FR-001, AC-001–002, AC-028` |
| US-1 | Editor state unit | `web-bookmarks#FR-003–004, FR-006, AC-005–007, AC-009, AC-020, AC-026` |
| US-1 | Codec integration, shared vectors | `web-bookmarks#AC-024, AC-033–034; note-editor#FR-017, AC-040` |
| US-1 | Draft and save recovery integration | `web-bookmarks#AC-021–023` |
| US-1 | Shipped note client loopback integration, shared JSON scenarios | `web-bookmarks#FR-009, AC-019, AC-027; note-editor#AC-041; intent#SC-001` |
| US-1 | Production editor UI | `web-bookmarks#FR-008, AC-012, AC-018; document-blocks#FR-001, AC-001; note-editor#FR-035, AC-028–029, AC-160–163, AC-187–188` |
| US-1 | Production keyboard UI | `note-editor#AC-030` |
| US-1 | Production recreation journey | `web-bookmarks#FR-005, AC-008` |
| US-1 | Browser handoff and return boundary | `web-bookmarks#FR-007, AC-010–011, AC-029; intent#SC-002` |
| US-2 | Lookup use case and editor state unit, virtual time | `web-bookmarks#AC-003–004, AC-015, AC-017, AC-025, AC-032` |
| US-2 | Destination rule integration, shared vectors | `web-bookmarks#AC-014, AC-016` |
| US-2 | Shipped page client loopback TLS integration | `web-bookmarks#FR-002, AC-030` |
| US-2 | Production lookup journey | `web-bookmarks#AC-013, AC-031; intent#SC-003` |

## Platform Capability & Environment Contract

- **Platform-bound**: Yes — external browser handoff and return, native keyboard, saved state and draft recovery, system name resolution and TLS.
- **Real boundary tests**: TC-US-1-PLATFORM, TC-US-2-PLATFORM
- **Real boundary signal**: MainActivity|XCUIApplication|UiAutomation|UiDevice|com.apple.mobilesafari

### Platform Capability Matrix

- Platform: Android; boundary: production Activity and keyboard, saved instance state, browser Activity, system resolver and TLS sockets.
- Minimum API: 29; Target API: 34.
- Single resource owner: the editor host owns input and the browser handoff; the page client owns its connections.

#### Runtime Matrix

| Runtime/API | Capability under test | Required behavior | Version-specific reason | Test ID | Status |
|---|---|---|---|---|---|
| API 34 | Browser handoff, keyboard and recreation | The browser requests the exact saved address; Back shows the same note; unfinished input survives recreation | — | TC-US-1-PLATFORM | Planned |
| API 34 | Page lookup through the shipped client | Details arrive over real TLS sockets, persist after reopen, and carry no credentials or note data | — | TC-US-2-PLATFORM | Planned |

#### Unsupported Environment Policy

- Policy: `fail_loudly`. A missing API 34 emulator, installed browser, visible system keyboard or local test server blocks the slice.
- Explicit fallback with no browser: the approved failure dialog, covered by TC-US-1-PLATFORM.

- Platform: iOS; boundary: SwiftUI and UIKit input, system URL opening, system resolver and Network.framework TLS.
- Minimum API: iOS 18; Target API: iOS 26.5 simulator.
- Single resource owner: the editor host owns input and the browser handoff; the page client owns its connections.

#### Runtime Matrix

| Runtime/API | Capability under test | Required behavior | Version-specific reason | Test ID | Status |
|---|---|---|---|---|---|
| iOS 26.5 | Browser handoff, keyboard and recreation | Safari requests the exact saved address; returning shows the same note; unfinished input survives view recreation | — | TC-US-1-PLATFORM | Planned |
| iOS 26.5 | Page lookup through the shipped client | Details arrive over real TLS sockets, persist after reopen, and carry no credentials or note data | — | TC-US-2-PLATFORM | Planned |

#### Unsupported Environment Policy

- Policy: `fail_loudly`. A missing simulator, Safari, visible system keyboard or local test server blocks the slice.
- Explicit fallback when the system cannot open the address: the approved failure dialog, covered by TC-US-1-PLATFORM.

## Risks & Migration Notes

1. Risk: the iOS page client is our own HTTP code. — Mitigation: GET only, HTTP/1.1, no compression, strict limits, and malformed-response vectors. The first US-2 task proves it in the simulator; if it fails, stop and return to the user.
2. Risk: fewer previews. Networks that need a proxy, VPNs with private DNS ranges, pages over HTTP/2 only, and pages that build their title with scripts save host-only details. — Mitigation: none needed; the bookmark still works, as AC-003 and AC-014 require.
3. Risk: on IPv6-only networks with a carrier-specific translation prefix, a private IPv4 address could look public. — Mitigation: the well-known prefix is decoded and checked, and a valid certificate for the host is still required. The remaining case is accepted.
4. Risk: a site that the browser never serves the same way could show a misleading title. — Mitigation: the card always shows the saved address, and page text is plain and direction-isolated.
5. Risk: the new range kind could disturb code or Mermaid blocks. — Mitigation: mixed-block round trips and the existing code, Mermaid, draft and conflict tests run in US-1.
6. Migration/compatibility: no data migration or forced update.

## Explicit Assumptions

1. "Recreated" in AC-008 means the same edit session. On iOS, quitting the app ends that session, so an unfinished address is not kept. Note drafts are unaffected.
2. The browser receives the address as saved, including HTTP addresses. Whether it warns or upgrades is the browser's choice.
3. Maintained tests use local servers only; no test contacts a live website.

## Decisions for Approval

1. **Older bookmarks.** Approve the stored format above. No record of the earlier version's format was found, so an older bookmark stored any other way opens read-only with its data kept. If such notes exist, one sample lets its format be supported in US-1.
2. **Page lookup.** Approve a separate OkHttp client on Android and a small purpose-built client on iOS, with the stated limits and no new library.
3. **Opening on iOS.** Android always opens a browser. iOS opens the website in the default browser unless an installed app has claimed that site; Apple gives apps no supported way to prevent this.
