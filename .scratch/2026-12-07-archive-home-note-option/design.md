# Archive from Home note options — Design

**Lane**: standard

## Screen States
| Screen | State ID | Requirement | Acceptance Criteria |
|---|---|---|---|
| Home | home-note-options-archive-enabled | FR-009 | AC-029 |
| Home | home-note-options-archive-failed | FR-011 | AC-031 |
| Home | home-note-options-archive-pending | FR-010 | AC-030 |

## User Flow and Navigation
A note card's options control opens a modal sheet for that note. For an editable note, Archive is enabled. Tapping it sends one archive request: the Archive row shows progress and is disabled, and the sheet stays open until the server answers. When the server merges the archive, the sheet closes and Home no longer shows the note. If the request fails (or the server answers conflict), the sheet closes and an error dialog appears over Home; dismissing it returns to Home, and the user can reopen the options to retry. For a read-only note, all four options stay disabled; that state is the already-approved `home-note-options-open` from `.scratch/2026-12-07-home-note-options/` and is reused, not redesigned (AC-032). Dismissing the sheet returns to Home without change.
