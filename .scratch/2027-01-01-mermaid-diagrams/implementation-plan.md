# Implementation Plan — Mermaid diagrams in notes

**Feature ID**: `mermaid-diagrams`
**Workspace**: `.scratch/2027-01-01-mermaid-diagrams/`
**Workflow**: harness-planning
**Lane**: sliced
**Date**: 2027-01-01
**Status**: Approved — user, 2027-01-01 (plan, decisions 1–3, and shared SVGs in light colors on white); amendment approved — user, 2027-01-01 (AC-038: a read-only diagram that cannot render shows its source read-only through Edit Code)

## Product Requirements

| Artifact | Capability file | Requirement IDs | Approved SHA-256 | Approved by / date |
|---|---|---|---|---|
| `intent.md` | — | SC-001–003 | `7e221c6800c92e787feff0b9c5a9fc3cefc54e9708a6736b915ff41dc9bfea0e` | user, 2027-01-01 |
| `specs/mermaid-diagrams.md` | `docs/product/requirements/mermaid-diagrams.md` | ADDED FR-007–008, MODIFIED FR-001–003, retained FR-004–006 | `466ce2cf81d97f8ae126e34d5623a145099b9a91d33cd5c9cddf5a57089836d7` | user, 2027-01-01 (AC-038 added at US-2 Orient) |
| `specs/document-blocks.md` | `docs/product/requirements/document-blocks.md` | MODIFIED FR-001 | `5e713b7bd03dfde8368c6b831f7364dc0fc3186795efdb469e0aa3b39b0d47af` | user, 2027-01-01 |
| `specs/note-editor.md` | `docs/product/requirements/note-editor.md` | MODIFIED FR-017, FR-035 | `562543ec1dbc3407e1f325604faee7d71e477e3095f2c2fdcaae9649018e3c31` | user, 2027-01-01 |

## Summary

Support a dedicated Mermaid block in the existing editor and document model. Ship authoring and preservation first, then add offline chart rendering, a fullscreen viewer and explicit SVG sharing. Official Mermaid 13, bundled in both apps, lays out the diagrams on the device; each app draws the result natively. Shared fixtures verify the supported syntax.

## Technical Context

- **Platforms in scope**: Android and iOS.
- **Language/Version**: Kotlin 2.0.0 with JVM 17, Swift 5 language mode with Xcode 26.6 available.
- **Primary dependencies**: Compose, AndroidX, Hilt, SwiftUI and UIKit already used by the apps. New: Mermaid 13.0.0 (`@mermaid-js/mermaid-base` and the flowchart, sequence, class and state packages; MIT), bundled as one script and run like highlight.js in `androidx.javascriptengine` (Android) and `JavaScriptCore` (iOS). No new Gradle or Swift package.
- **Storage**: Version 1 note document and existing protected draft envelopes. No Room, SwiftData, or server schema migration.
- **Network/API**: Existing note read, create and version-checked save. Native local rendering and export add no request.
- **Testing**: Domain and state tests, shared contract/codec tests, shipped-app loopback journeys, device-native drawing and system boundary tests, review captures for all 19 approved states.
- **Target platform**: Android minSdk 29 and targetSdk 34. iOS deployment target 18 with iOS 26.5 simulator available.
- **Constraints**: Preserve exact source and neighboring content, bound render work, isolate rendering and export from note mutations, follow approved focus and layout contracts.
- **Unknowns**: Resolved in Phase 0.

## Rule Applicability

| Rule ID | Rule document | Decision | Feature-specific trigger or reason | Planned work and evidence |
|---|---|---|---|---|
| ARCH | Common + platform | Required | Editor, persistence, script engine and native drawing boundaries | The domain layer owns the renderer interface and drawing types; the script engine stays in the data layer. Keep presentation and OS sharing separate; review both platform diffs and run the source architecture checks. |
| IMPL | Common | Required | Two observable changes through existing entry points | Drive every shipped action, cancellation, error and accessibility action from its real entry point; inspect for partial callbacks and placeholder behavior. |
| TEST | Common + platform | Required | Document, renderer, lifecycle, and UI behavior | Scoped unit, integration, UI and OS boundary regressions with shared vectors and deterministic loopback; project and new ViewModel/use-case coverage thresholds; executed evidence kept per slice. |
| SUI | Common + platform | Required | 19 approved editor and viewer states, including IME | Verify all 19 design states at their exact viewport with stable semantic IDs, approved tokens and the Android Sheet heading; test real IME opening, dismissal, focus and accessible controls on both platforms. |
| L10N | Common + platform | Required | Labels, errors, readout, and action descriptions | Platform resources for all UI and accessibility copy, locale-aware percentage formatting, text visibility at the contract viewport; template code is handled as source. |
| NAV | Common + platform | Required | Fullscreen destination and its return to the originating editor | Register and run the save/reopen and viewer/share-return journeys on both platforms from production launch, with stable IDs and observable post-return state. |
| API | Common | Not applicable — no endpoint, outer DTO, status, or OpenAPI schema changes | JSON stays inside the existing opaque content field | Round-trip the new value through the existing loopback read and save contract. |
| OBS | Common + platform | Required | Asynchronous script engine, persistence and export failure handling | Inject delayed save, unavailable engine, failed or timed-out render and failed export; assert recovery with no stale state or premature success; keep logs free of diagram text. |
| ANL | Common + platform | Not applicable — analytics: none | No analytics contract requested | Review the diff for new events. |
| SEC | Common + platform | Required | Third-party script processes note text; untrusted diagram input, clipboard, and exported SVG URI | Fixed bundled script with text passed only as data; strict mode; size, node and time bounds; no renderer requests; output limited to an allow-list of shapes; one scoped read-only URI grant and temporary-file cleanup. Check the five pinned Mermaid packages for advisories by hand, because `check-dependencies.py` does not cover bundled files; ship the MIT notice. Run the security review, full-source checks and the release-config check. |

## Phase 0 — Research

| Unknown | Decision | Rationale | Alternatives considered |
|---|---|---|---|
| Where does source live? | Reuse the legacy-compatible version-1 `mermaid` block shape in the shared classification fixture. Add a distinct atomic Mermaid range beside the code range. | Existing stored IDs and single text runs are viable and the codec already protects unrecognized structure. | Separate server field needs a contract migration. A code block with a magic language would change its identity and behavior. |
| Which renderer? | Official Mermaid 13.0.0 with only the four diagram packages, pinned exactly. | It needs no browser, has no third-party dependencies, and gave identical SVG in JavaScriptCore and V8 for every diagram compared. About 913 KB (337 KB compressed) per app. Details in [research.md](research.md). | Own parser and layout: most code, written twice. beautiful-mermaid: smaller project with a separate layout library. MermaidKit: Android package not on Maven Central, adds compiled Swift to Android. WebView: larger attack surface. |
| How is Mermaid's SVG drawn and shared? | One shared script checks the source, renders it, resolves CSS variables to plain colors and returns two things from the same result: a list of basic shapes and a plain SVG. Each app draws the shapes; Share sends the SVG. | Mermaid styles its SVG with CSS variables that many viewers cannot read. macOS also misplaced class names positioned on `tspan`, so text positions are written on `text`. | SVG libraries on each platform: new dependencies with the same CSS and `tspan` limits. |
| How to distinguish unsafe storage shapes from unsupported syntax? | Fail closed on ambiguous block structure. Preserve textual source even when its syntax is invalid, exceeds render limits, or is unsupported. | Users can recover and edit source, and their original note is protected when round-trip representation is uncertain. | Lossy decode, normalization of stored source, or abandoning the entire document because its diagram cannot render. |
| What can be shared? | Share the plain SVG of the current diagram on user request. Android uses a narrow non-exported FileProvider and Sharesheet with one read-only URI grant; iOS presents the file through its native activity sheet. | Shares the actual diagram with MIME/UTType SVG and limits exposure to an explicit action and one temporary file. | Sharing raw HTML, arbitrary note source, broad provider paths, or remote export. |
| How are rapid edits and viewer return handled? | Key render/export by block ID and source revision; cancel invalid work on change or dismiss and drop stale results. Reuse the editor's save pipeline. Keep fullscreen state in the editor-scoped navigation and presentation state. | Viewing never marks an edit dirty, and an earlier result cannot replace the current diagram. | Global viewer state, renderer-owned source or a second save pipeline. |

## Phase 1 — Design

### Design Decisions

| Concern | Decision |
|---|---|
| Diagram ranges | The editor's styled-text domain model owns atomic Mermaid ranges beside code ranges. Every site that rebuilds styled text passes them through: undo/redo, conflict views, formatting, saved-line matching, formula serialization and recovery. |
| Render pipeline | A domain interface takes source and theme and returns shapes, plain SVG, or `empty`, `invalid`, `unsupported` or `failed`. The data layer runs the bundled script behind it. Both apps ship the same script files, verified by checksum and built by a checked-in, pinned build step. |
| Supported syntax | The shared script accepts only the FR-003 baseline before calling Mermaid, because Mermaid accepts more. Anything else is reported as unsupported. |
| Android script engine | Android allows one JavaScript sandbox connection per process and the code highlighter owns it today. Move the connection to a shared owner; highlighting and Mermaid each get their own isolate, so a failure or timeout in one does not stop the other. |
| Theme | The app passes its own design-system colors for light and dark; the exported SVG uses the light colors on a white background. |
| Persistence | The existing note codec and protected draft store are extended; there is no second save path. |
| View state | The existing editor view model owns source/chart mode, render requests and viewer coordination, reusing its edit, recovery and sync transitions. |
| Editor UI | The existing field coordinator, route owners and Advanced blocks panel are reused. New views cover the source card, chart, options and fullscreen viewer. Focus, selection and caret stay within one atomic segment. |
| Block actions | Each mutating action resolves the block again against current editor state and still requires edit access. |
| Sharing | A data-layer adapter writes the plain SVG to a temporary file; the platform UI boundary presents the share sheet. Android needs a manifest provider entry. |
| Shared test vectors | Extend the content classification scenario; add one Mermaid behavior scenario and one render scenario used by both apps. |

### Data Model & Persistence

- A diagram is a version-1 block with a stable nonempty ID, `type: "mermaid"`, one child with exact source text and no marks, and `checked: false`. Read the lossless earlier shape with absent `checked` or marks. Reject extra fields, duplicate identity or ambiguous child shape through the existing unsupported-document path.
- Preserve whitespace, Unicode, line endings, empty source and position through ordinary and formula-aware saving, saved notes, drafts, kept conflicts and reconciliation. Normalize input for parsing only. Keep diagram IDs out of the ordinary line matching pool so edits never remap sibling IDs unexpectedly.
- Keep source text in the existing draft body and add optional `bodyMermaids` range records within the encrypted draft payload. Missing field reads as empty. Invalid records follow existing safe draft failure policy instead of degrading diagrams to mutable plain text. No change to account scoping, encryption, optimistic version checks or acknowledgement retry.
- Latest app versions read existing compatible Mermaid blocks. Older readers can still fetch the note, with unsupported documents remaining protected by their current read-only fallback. No backfill or forced app upgrade.
- Copy only the source of the selected block after user action. SVG excludes note metadata and unrelated content, escapes all text as plain XML and keeps only allow-listed elements and attributes with finite numeric geometry. No executable markup, links, custom styles or external resources. Use isolated randomized temporary files, platform share dismissal/completion cleanup and stale-file pruning without touching other files.

### API Contract Changes

- **Classification**: none. `GET /v1/items`, `POST /v1/notes` and `PATCH /v1/notes/{itemID}` keep the same outer schema and access semantics. Use the existing note fixture endpoints rather than a live service.
- **Force update required**: no.
- **OpenAPI status**: Existing note operations already defined in `sharedContracts/openapi.yaml`. No external renderer or upload.
- **Shared JSON scenarios**: reuse `note-editor-create-replay.json` and `note-editor-sync-save.json`; add Mermaid vectors for read/edit/save/reopen and for accepted and rejected source, shapes and SVG results, testing the saved version and decoded editor state through the shipped client.

### UiState Design

Extend the platform editor state with a block-ID keyed presentation model. Each diagram exposes source or chart mode plus render state `idle`, `rendering`, `ready(shapes)`, `empty`, `invalid`, `unsupported`, or `failed`. An unavailable engine, a timeout or a script error is `failed` and uses the approved error state with the source kept. Carry request identity separately from saved state. Source-edit actions, pending template replacement and options depend on the existing access checks and current block identity. Render only the charts the user opens or that must be shown for read-only viewing. Late results cannot publish after a newer request, dismissal or access loss.

The editor keeps its existing bottom toolbar above the keyboard for `editor_body`. Extend this behavior to `mermaid_source` so Undo and Redo remain reachable while editing. Respect actual keyboard insets and keep the title behavior unchanged. The iOS toolbar exception for source focus is an explicit plan approval decision below.

Fullscreen presentation owns origin, current diagram identity and local transform. Opening starts at 100%; zoom and Fit update the current readout and canvas without changing source. Preserve pan/zoom on share-sheet cancel or failure and return to the originating editor and diagram on Back. Saved and conflict states continue through existing editor status and recovery components.

## Slices

| Slice | Title | Priority | Depends on | Independent test | Affects UI | Visual verification | Journey required | Journey reason |
|---|---|---|---|---|---|---|---|---|
| US-1 | Author and preserve a diagram | 1 | none | Start in the note editor, insert and edit a diagram, choose a template, save and reopen; verify its exact source, identity and position on both platforms. | Yes | No | Yes | Insert from shipped editor, recover after leave or restart and reload the server-stored note. |
| US-2 | Inspect and reuse a diagram | 2 | US-1 | Open a saved block, render it offline, zoom or fit it fullscreen, copy source or share SVG and go back to the same note. | Yes | Yes | Yes | Cross the fullscreen destination and OS share return through real gestures, then observe the original note. |

US-1 ships an authorable source view with real insertion, template, copy and delete actions. Chart and fullscreen entry are added with their working behaviors in US-2. US-2 owns the complete 19-state conformance review.

## Verification Strategy

### Acceptance Coverage

| User story | Test layer | Requirements |
|---|---|---|
| US-1 | Editor state unit | `mermaid-diagrams#AC-002, AC-015–018, AC-020, AC-031–032` |
| US-1 | Codec integration | `mermaid-diagrams#AC-010, AC-036; note-editor#FR-017, AC-040` |
| US-1 | Draft and save recovery integration | `mermaid-diagrams#AC-008, AC-021` |
| US-1 | Shipped-client loopback integration | `mermaid-diagrams#FR-007, AC-007, AC-009, AC-034, AC-037; note-editor#AC-041; intent#SC-001` |
| US-1 | Production editor UI | `mermaid-diagrams#FR-001–002, AC-001, AC-019, AC-022, AC-030; document-blocks#FR-001, AC-001; note-editor#FR-035, AC-028–029, AC-160–163, AC-187` |
| US-1 | Production IME UI | `mermaid-diagrams#AC-014; note-editor#AC-030` |
| US-1 | Production restart journey | `mermaid-diagrams#AC-035` |
| US-2 | Shared render vectors and native canvas UI | `mermaid-diagrams#FR-003, AC-024–027; intent#SC-002` |
| US-2 | Render script security unit | `mermaid-diagrams#AC-029` |
| US-2 | Chart presentation integration | `mermaid-diagrams#AC-023` |
| US-2 | Native chart UI | `mermaid-diagrams#AC-003, AC-028, AC-038` |
| US-2 | Fullscreen viewer journey | `mermaid-diagrams#FR-004, FR-006, AC-004, AC-006, AC-012` |
| US-2 | Clipboard and OS share boundary | `mermaid-diagrams#FR-005, AC-005; intent#SC-003` |
| US-2 | Offline device boundary | `mermaid-diagrams#FR-008, AC-013` |
| US-2 | Shipped-client loopback, no write or request | `mermaid-diagrams#AC-011, AC-033` |

## Platform Capability & Environment Contract

- **Platform-bound**: Yes — native software keyboard and field selection, protected draft recovery, clipboard, the JavaScript engine, native diagram drawing and OS SVG sharing.
- **Real boundary tests**: TC-US-1-PLATFORM, TC-US-2-PLATFORM
- **Real boundary signal**: MainActivity|XCUIApplication|WindowInsetsCompat|ClipboardManager|UIPasteboard|UIActivityViewController|UiAutomation

### Platform Capability Matrix

- Platform: Android; boundary: production Activity and IME, JavaScript sandbox service, ClipboardManager, native canvas and FileProvider/Sharesheet.
- Minimum API: 29; Target API: 34.
- Single resource owner: editor host owns input, viewer owns zoom and share action, share adapter owns the private export file and URI lease.

#### Runtime Matrix

| Runtime/API | Capability under test | Required behavior | Version-specific reason | Test ID | Status |
|---|---|---|---|---|---|
| API 34 | Real source IME and draft recovery | Existing toolbar restores on dismissal; source selection stays in its field and exact draft comes back through app restart | — | TC-US-1-PLATFORM | Planned |
| API 34 | Drawing, clipboard and OS share | Render offline through the real script engine in the native viewer, observe zoom/fit, read exact copied source and grant a receiving activity access to one valid SVG | — | TC-US-2-PLATFORM | Planned |

#### Unsupported Environment Policy

- Policy: `fail_loudly`. Missing API 34 emulator, visible system IME, or observable native viewer/clipboard/share result blocks the affected slice.
- If no compatible share destination is available, display the approved share failure message. Controlled failure tests supplement a successful OS boundary run.

- Platform: iOS; boundary: SwiftUI/UIKit input and presentation, protected draft recovery, JavaScriptCore, native canvas, UIPasteboard and activity controller.
- Minimum API: iOS 18; Target API: iOS 26.5 simulator.
- Single resource owner: editor host owns input, fullscreen presentation owns zoom and share action, share adapter owns the private export file.

#### Runtime Matrix

| Runtime/API | Capability under test | Required behavior | Version-specific reason | Test ID | Status |
|---|---|---|---|---|---|
| iOS 26.5 | Real source IME and draft recovery | Existing toolbar restores on dismissal; source selection stays in its field and exact draft comes back through app restart | — | TC-US-1-PLATFORM | Planned |
| iOS 26.5 | Drawing, pasteboard and activity UI | Render offline through the real script engine in the native viewer, observe zoom/fit, paste exact copied source and exercise the activity UI with a real SVG item | — | TC-US-2-PLATFORM | Planned |

#### Unsupported Environment Policy

- Policy: `fail_loudly`. Missing simulator, visible system IME, or observable native viewer/pasteboard/share result blocks the affected slice.
- If native share cannot be prepared, show the approved recoverable share error. Controlled failure tests supplement a successful OS boundary run.

The maintained share journey must exercise the shipped OS presenter and observe a shareable file or system activity result plus return. A test-only external receiver or system Files target can verify the handoff. Native screenshots and semantics prove the visual and accessible presentation, while the shared render fixtures prove specific graph and output content. No full device suite is assumed approved.

## Risks & Migration Notes

1. Stored source or adjacent formula payloads could be changed by a reused conversion. Include mixed-block round trips with exact source, IDs, formula payloads and neighboring content, in normal encoding, saving with formulas, draft recovery and older-document classification.
2. Someone can paste a large or ambiguous diagram. Bound rendering to 16 KiB UTF-8 source, 256 nonblank statements and 128 nodes/participants, checked before Mermaid runs and again through its own limits. Android also has heap and time limits; `JavaScriptCore` has no public time limit, so iOS relies on the size bounds and runs off the main actor. Cancel stale requests, show the unsupported message and keep the source.
3. Mermaid 13.0.0 is two weeks old and was tried only on a Mac. Older Android WebViews, the sandbox heap limit, and speed on phones are unproven. The first US-2 task proves both engines in the apps; if either fails, stop and return to the user before building on it. Pin the exact version; an upgrade reruns the shared render vectors.
4. Share may outlive the composer or viewer. Stage only one per-request file with no note or account identifiers in its name; use read-only access and scoped expiration/cleanup that allows the OS recipient to consume it. Failure or user cancellation cannot write to the note.
5. The change to the shared sandbox connection could break code highlighting. Rerun its existing tests, and test that each feature survives a failure of the other.
6. Text is measured with Mermaid's built-in font metrics, so device fonts may fit labels differently. Check long, Chinese and emoji labels in the review captures.
7. Unsupported older app versions retain the existing protection path. Reading and saving a note with no diagrams needs no conversion or new migration.

## Explicit Assumptions

1. Mermaid runs only from the bundled script, on the device, with no WebView and no network access. The render bounds protect resource use without restricting source storage, editing, or copying.
2. Fullscreen is presented within the current editor host using Android fullscreen modal presentation and iOS fullscreen presentation. Use one typed destination carrying only the block ID. It has no public URL or external entry.
3. Reuse the note's save and conflict semantics, including retry and existing protected draft format. Scope is the approved design package, with no changes to API semantics, analytics, dependency versions or release runtime support.

## Decisions for Approval

1. Approve bundling Mermaid 13.0.0 (MIT, about 913 KB per app) to lay out the approved syntax subset, with native drawing in each app and the render limits in Risks & Migration Notes. This also moves the Android sandbox connection that code highlighting uses to a shared owner.
2. Approve the narrow iOS toolbar exception to rule SUI for `mermaid_source` focus while the software keyboard is visible. The approved design shows Undo and Redo directly above the keyboard, matching the existing editor-body and code-block pattern. Prove visibility, no overlap and restoration in the shipped runtime. Apply the remaining SUI requirements to all affected states.
3. Approve a non-exported Android FileProvider limited to the Mermaid SVG cache directory, with one read-only URI grant per explicit share, and the iOS native activity sheet for the same user action.
