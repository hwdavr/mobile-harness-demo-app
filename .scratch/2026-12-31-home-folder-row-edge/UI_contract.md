# UI Contract — Home folder row edge and empty message

**Project design system**: `UX/design-system/README.md`
**Related spec**: `intent.md` in this workspace
**Reference status**: Approved — user, 2026-12-06 (the frames are unchanged in substance; their node IDs moved when `UX/NotesApp.fig` was edited later)

The exporter adds a transparent border for the frame's shadow (394x850). Each image is that export cropped to the frame, not resized.

## Screen States

| Screen | State ID | Design source | Design node ID | Design node role | Design image | Viewport | Required regions | State controls | Reused components | Runtime fixture | Plan stage |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Home | folder-border-populated | UX/NotesApp.fig | 0:5556 | screen-frame | design/mockup_folder-border-populated.png | 390x844 | primary-content; state-controls; persistent-controls; system-status-bar; recent-folders; notes; tab-navigation | All Notes selected; Empty, Projects and Plans unselected; heading "Notes"; Home, Folders and Settings enabled | None — no registered common component applies | home_folder_filter_populated | UI-1 |
| Home | folder-border-plans-selected | UX/NotesApp.fig | 0:5642 | screen-frame | design/mockup_folder-border-plans-selected.png | 390x844 | primary-content; state-controls; persistent-controls; system-status-bar; recent-folders; notes; tab-navigation | Plans selected; others unselected; heading "Notes in Plans"; Home, Folders and Settings enabled | None — no registered common component applies | home_folder_filter_plans_selected | UI-2 |
| Home | folder-border-empty-selected | UX/NotesApp.fig | 0:5603 | screen-frame | design/mockup_folder-border-empty-selected.png | 390x844 | primary-content; state-controls; persistent-controls; system-status-bar; recent-folders; notes; tab-navigation | Empty selected; others unselected; heading "Notes in Empty"; empty message; Home, Folders and Settings enabled | None — no registered common component applies | home_folder_filter_empty_selected | UI-3 |
