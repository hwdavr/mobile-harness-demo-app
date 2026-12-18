# Fix Plan Amendment Record

## Approved Amendment — Authenticated Home Preview Expectations

- Previous approved hashes: implementation `541b90129fb464893a16402877ebeb030fa6bb0150d21645a7c4d6d143947bd3`; test plan `f73a8d70a7d9330949987035408198159182d200024d8a565e8edcbfe6caf8d2`.
- New approved hashes: implementation `2ac56fa550c528bc4ac9e608a1e5ae6e7b0a482dcd1c069e2d4efef26aa5dec9`; test plan `6aafcb4276fa94a65b72cdc8e3b7ba643b5bb89e95d306cdce39c86710b4e2af`.
- User decision: “testNoteManagementDisplayAvailableNoteTitles(), is it because of the spec change? Please update the the plan.”
- No product acceptance criteria or product behavior changed. The additional Android test and shared-fixture alignment are included because both platforms consume that fixture and both existing journeys assert the same old behavior.

## Amendment Scope

- Add `android/app/src/androidTest/java/com/example/notesapp/AuthenticatedHomeJourneyTest.kt` and `ios/NotesTakingAppiOSUITests/AuthenticatedHomeJourneyTests.swift` to the planned test files.
- Update `testNoteManagementDisplayAvailableNoteTitles()` on both platforms to assert the readable body excerpts are displayed instead of asserting bodies are absent.
- Change `notes-authenticated-titles.json`'s expected `noteBodiesVisible` value to `true`.
- Preserve title fallback, sample-note exclusion, authentication, request-count, and navigation assertions.

## Approved Amendment — iOS Home Color Conformance

- User decision: “Align iOS colors and recapture (Recommended)” on 2026-12-05, in response to the UI comparison review. The choice explicitly authorized amending the plan to include the Home screen and shared header component, then recapturing.
- Previous approved hashes: implementation `2ac56fa550c528bc4ac9e608a1e5ae6e7b0a482dcd1c069e2d4efef26aa5dec9`; test plan `6aafcb4276fa94a65b72cdc8e3b7ba643b5bb89e95d306cdce39c86710b4e2af`.
- Amended approved hashes: implementation `0b659cf02092048dca7916f6ea3e4cba6fab3ef8cb8a95cdfc3c8cad32adabc4`; test plan `b2a57931ca69a161c62b7ca8c9800d88b50f6e52672d5aade996fdeb0013b5ff`.
- Scope: align the iOS Home title/body/supporting text, loading-folder fill, per-folder icon accents, floating add button, and shared search/profile header with the approved Home frames; the shared header also appears on Folders.
- Planned files: `ios/NotesTakingAppiOS/DesignSystem/AppColors.swift`, `ios/NotesTakingAppiOS/Views/Tabs/AppComponents.swift`, and `ios/NotesTakingAppiOS/Views/Tabs/HomeScreen.swift`.
- Verification: regenerate the six iOS Home review captures, rerun their structural checks, rerun the Folders production-shell structure test, and rerun the authenticated Home journey. No layout, card geometry, content, behavior, or product acceptance criteria change.
- This amendment is authorized by the user's choice above; it does not change the approved UI frames or add a design-system exception.

## Approved Clarification — Legacy Authenticated Journey Name

- User request: “testNoteManagementDisplayAvailableNoteTitles(), is it because of the spec change? Please update the the plan.”
- Clarify in `test-plan.md` that the journey method name predates the approved body-excerpt requirement in `FR-008/AC-017`. Its existing name stays stable, while its assertions on both platforms cover titles and readable body excerpts.
- This is explanatory plan text only. It does not change test scope, acceptance criteria, app behavior, or the previously approved verification commands.
- Approved implementation plan SHA-256 remains `0b659cf02092048dca7916f6ea3e4cba6fab3ef8cb8a95cdfc3c8cad32adabc4`; clarified test plan SHA-256: `0232d95b6f1f703d4583c7fab6b4ad4e1dcab6d6fccc05388135aaba051be3e2`.
