# Home note options — verification evidence map

Standard-mode evidence map; the approved scope is in intent.md.

## UI State Verification — android
| Stage ID | Review capture (test#method) | Structural check (test#method) | Command |
|---|---|---|---|
| UI-01 | `app/src/test/java/com/example/notesapp/roborazzi/HomeFolderFilterReviewCaptureTest.kt#homeNoteOptionsOpen` | `app/src/test/java/com/example/notesapp/roborazzi/HomeFolderFilterReviewCaptureTest.kt#homeNoteOptionsOpenStructure` | `./gradlew testDebugUnitTest --tests "com.example.notesapp.roborazzi.HomeFolderFilterReviewCaptureTest" -Proborazzi.test.record=true` |
| UI-02 | `app/src/test/java/com/example/notesapp/roborazzi/HomeFolderFilterReviewCaptureTest.kt#homeNoteOptionsClosed` | `app/src/test/java/com/example/notesapp/roborazzi/HomeFolderFilterReviewCaptureTest.kt#homeNoteOptionsClosedStructure` | `./gradlew testDebugUnitTest --tests "com.example.notesapp.roborazzi.HomeFolderFilterReviewCaptureTest" -Proborazzi.test.record=true` |

## UI State Verification — ios
| Stage ID | Review capture (test#method) | Structural check (test#method) | Command |
|---|---|---|---|
| UI-01 | `NotesTakingAppiOS/ReviewPreviews/HomeFolderFilterReviewPreviews.swift#home-note-options-open` | `NotesTakingAppiOSUITests/AuthenticatedHomeJourneyTests.swift#testHomeNoteOptionsAreDisabledAndDismissWithoutMutation` | `swiftshot run --devices "iPhone 16e" --previews "home-note-options-open"; xcodebuild test -only-testing:NotesTakingAppiOSUITests/AuthenticatedHomeJourneyTests/testHomeNoteOptionsAreDisabledAndDismissWithoutMutation` |
| UI-02 | `NotesTakingAppiOS/ReviewPreviews/HomeFolderFilterReviewPreviews.swift#home-note-options-closed` | `NotesTakingAppiOSUITests/AuthenticatedHomeJourneyTests.swift#testHomeNoteOptionsButtonFitsWithinNoteCard` | `swiftshot run --devices "iPhone 16e" --previews "home-note-options-closed"; xcodebuild test -only-testing:NotesTakingAppiOSUITests/AuthenticatedHomeJourneyTests/testHomeNoteOptionsButtonFitsWithinNoteCard` |
