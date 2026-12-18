# US-2 additional UI fix round approval

On 2026-12-05, the requesting user approved one additional Implementer fix round beyond the normal three review loops. The approved scope is limited to:

- Match the approved per-folder icon sequence (notebook, lightbulb, star, heart) on Android and iOS.
- Match the iOS folder-card fill order (gray, mint, yellow, purple).
- Use the approved design-system primary `#6A5AE0` for selected Home tabs on both platforms, with white selected text.
- Expose the existing iOS note-card container bounds to the structure tests while keeping title/body children accessible and cards read-only.
- Correct the iOS DEBUG SwiftShot UI-06 fixture to include all four approved note cards, with the first title-only.

This does not authorize changes to the approved design, UI contract, intent, requirements, acceptance criteria, navigation behavior, or unrelated minor loading/shimmer differences. The Tester hook rejected edits to `ios/NotesTakingAppiOS/ReviewPreviews/AppTabsReviewPreviews.swift` because the Tester role may edit tests and evidence but not app source. The authorized fix will therefore be performed by an Implementer; no hook bypass is allowed.
