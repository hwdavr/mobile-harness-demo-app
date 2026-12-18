# UI Contract — Home note options

**Project design system**: `docs/product/design_system.md`
**Related spec**: `design.md` and `specs/home-tab.md`
**Reference status**: Approved — user, 2026-12-07; lint findings ignored at user request

## Research Decisions
- Existing Home screens: `android/app/src/main/java/com/example/notesapp/ui/tabs/screen/HomeScreen.kt` and `ios/NotesTakingAppiOS/Views/Tabs/HomeScreen.swift`; cards currently lack options controls.
- User chose four disabled actions and no API integration.
- Editable input inventory: none.
- Design-system exception: iOS native drag indicator replaced with one custom indicator for design fidelity — approved by user, 2026-12-07; native swipe dismissal retained.
- User accepted existing 187 dp/pt note-card height in place of the 110 dp reference, and the native iOS sheet inset/bottom corners, on 2026-12-07. The final Android capture with 56 dp action rows beginning at y=565 dp was approved on 2026-12-07.
- Reused registered components: none; both registries are empty.

## Screen States
| Screen | State ID | Design source | Design node ID | Design node role | Design image | Viewport | Required regions | State controls | Reused components | Runtime fixture | Plan stage |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Home | home-note-options-open | `UX/NotesApp.fig` | 0:5739 | screen-frame | `design/mockup_home-note-options-open.png` | 390x844 | primary-content; state-controls; persistent-controls; scrim; sheet | note title; Add to Favorites disabled; Move to disabled; Rename disabled; Archive disabled; native dismissal | None — platform registries empty | home-note-options-fixture | UI-01 |

| Home | home-note-options-closed | `UX/NotesApp.fig` | 0:5691 | screen-frame | `design/mockup_home-note-options-closed.png` | 390x844 | primary-content; state-controls; persistent-controls | note options button | None — platform registries empty | home-note-options-closed-fixture | UI-02 |

## System Chrome
- Status bar height: 24 dp.
- Dim scrim states: home-note-options-open.

## State Details

### UI-02 — home-note-options-closed
- Requirements: home-tab FR-009 AC-029.
- Entry/exit and selected controls: Home shows an options button on the note card; tapping opens the sheet.
- Primary content and deterministic values: populated Home with Nested.
- State controls: note options button.
- Persistent controls: Home navigation and folder controls.
- Exact copy and interactions: options button opens the sheet.
- Accessibility/responsive behavior: accessible label and minimum 48 dp touch target; title remains readable.
- Visual anchors and icon identities: horizontal ellipsis at the top right of the note card.
- Design-system exception: iOS native indicator replaced with one custom indicator — approved by user, 2026-12-07; native swipe dismissal retained.
- Pen export check: Render viewed; lint findings excluded by user instruction.

### UI-01 — home-note-options-open
- Requirements: home-tab FR-009 AC-029.
- Entry/exit and selected controls: note options button opens the sheet; scrim, back, or swipe dismisses it.
- Primary content and deterministic values: Home populated with a note titled “Nested”.
- State controls: Add to Favorites, Move to, Rename, Archive are disabled.
- Persistent controls: Home content and bottom navigation appear beneath a dim scrim.
- Exact copy and interactions: four labels as above; no action changes data.
- Accessibility/responsive behavior: labeled options entry; disabled semantics; native dismissal; readable text and 48 dp targets.
- Visual anchors and icon identities: sheet on surface with one grabber (custom on iOS), title, star, folder, pencil and archive icons; 56 dp action rows.
- Design-system exception: iOS native indicator replaced with one custom indicator — approved by user, 2026-12-07; native swipe dismissal retained.
- Pen export check: Render viewed; lint findings excluded by user instruction.
