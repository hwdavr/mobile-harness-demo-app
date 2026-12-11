# Pre-review findings — android (US-2 search states), pass 3 on the final source

Side-by-side images from `compose-ui-comparison.py` (design left, capture right), generated with `/usr/bin/python3`
(Pillow 11.3.0). Captures are Roborazzi renders at 390x844 dp (1 px = 1 dp), recorded in
`evidence/test-results/android/review-capture/` (11/11 passed). Pass 3 re-rendered all 11 states on the final source.

Pixel change: home-search-idle, -typing, -results, -no-matches, -loading, -failed and folders-search-no-matches,
-loading, -failed are identical to pass 1 (pass 2 not saved separately for Android, so pass 1 is the baseline).
folders-search-idle changed by 5,688 px (Shared note rows, tree rows) and folders-search-results by 1,333 px
(more column) against pass 1.

More-button column (measured from the pixels, 1 px = 1 dp): design 321.0–334.0 dp; capture 321.0–334.0 dp in every row of
folders-search-idle and folders-search-results. Folder rows and note rows share that column, as in the design.

### home-search-idle
- Unchanged. needs user decision — Major: the note card is about 190 dp tall against about 108 dp in the design; the
  minimum height 187 dp is the user-accepted production height (2026-12-07), not a capture artifact.
- Minor: system font; the Plans folder card is clipped at the right edge in both design and capture.

### home-search-typing
- Unchanged. needs user decision — Major: note card height (accepted 187 dp minimum).
- Minor: system font; "Review the project plan." wraps to two lines in the capture.

### home-search-results
- Unchanged. needs user decision — Major: note card height, as in home-search-typing.
- Minor: system font; the wrapped note body is the same two-line difference.

### home-search-no-matches
- Unchanged. None beyond minor system font.

### home-search-loading
- Unchanged. Minor: platform spinner (design: solid ring). Skeleton cards match the design.

### home-search-failed
- Unchanged. Minor: the message and Retry sit about 4 dp lower in the capture; apostrophe glyph differs.

### folders-search-idle
- Changed from pass 1. Resolved: the Shared rows are about 37 dp apart, as in the design (pass 1: about 49 dp).
- Changed from pass 1. Resolved: the Shared note rows' more buttons are now in the folder rows' more column, 321–334 dp,
  matching the design (pass 1 had them about 34 dp to the right).
- Minor: system font; the home indicator bar is not drawn in the capture.

### folders-search-results
- Changed from pass 1. Resolved: the note rows' more buttons (Day 1 plan, Hong Kong Itinerary, Quarterly roadmap, Untitled
  note, Release plan) share the folder rows' more column at 321–334 dp, as in the design.
- Minor: system font; the tile and search row offsets are within 4 dp.

### folders-search-no-matches
- Unchanged. Minor: the empty message sits about 5 dp higher in the capture. Tiles and search row match.

### folders-search-loading
- Unchanged. Minor: spinner styles differ (design: thin ring per tile and solid ring in the results area; capture: platform spinner).

### folders-search-failed
- Unchanged. Minor: the error text and Retry are about 5 dp higher in the capture; tile dashes match the design.

Summary: 0 Critical. Major items for the user: (1) Home note-card height 187 dp against about 108 dp (home-search-idle,
-typing, -results; user decision, not changed). Resolved from pass 1: Shared row spacing (49 to 37 dp) and the more-button
column in folders-search-idle and -results (both now 321–334 dp, as in the design).
