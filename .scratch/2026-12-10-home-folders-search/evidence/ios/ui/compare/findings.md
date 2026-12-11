# iOS pre-review (conformance, iPhone 16e 390x844 pt), pass 3 on the final source

Captures are Swiftshot renders at 1170x2532 px (3x of 390x844 pt); comparison images scale them for display only.
Pass 3 re-rendered all 11 states after the implementer's final design fixes and compared them with pass 2 (pixel diff,
threshold 16/255 per channel). No Critical differences. The Home note-card height (187 pt minimum) is the user's decision
and is not changed.

Pixel change from pass 2: home-search-idle, -typing, -results, -no-matches, -failed identical; home-search-loading no pixel
above the threshold; folders-search-idle 75,603 px (tree and Shared rows); folders-search-results 67,919 px (more column,
name widths); folders-search-no-matches, -loading, -failed 1,346 px each (All Notes glyph).

More-button column (measured from the pixels, 3x captures, 1 pt = 3 px; design 1x): design 321.0–334.0 pt; capture
321.7–334.0 pt in every row of folders-search-idle and folders-search-results, note rows and folder rows alike. Both the
folder rows and the note rows now share that column, matching the design.

### home-search-idle
- Unchanged from pass 2. Major (user decision, not changed): note cards are at least 187 pt high (about 190 pt rendered)
  against about 108 pt in the design; the user accepted 187 pt on 2026-12-07.
- Minor: system font instead of Inter; tab bar full width, design shows a floating pill; home indicator not drawn.

### home-search-typing
- Unchanged from pass 2. Major (user decision): the same card height as home-search-idle.
- Minor: system font; tab bar style.

### home-search-results
- Unchanged from pass 2. Major (user decision): card height as in home-search-idle; result card content matches.
- Minor: system font; tab bar style.

### home-search-no-matches
- Unchanged. None beyond minor: the empty message and field match the design.
- Minor: system font; tab bar style.

### home-search-loading
- No pixel above the threshold changed from pass 2. Minor: spinner style (design ring, capture arc); skeleton cards match in
  count and position; system font; tab bar style.

### home-search-failed
- Unchanged. None beyond minor: the failure text and Retry match the design.
- Minor: system font; tab bar style.

### folders-search-idle
- Changed from pass 2. Resolved: the tree now matches the design: Personal expanded with Travel Plans, Hong Kong Itinerary
  and Health & Fitness; Work and Ideas collapsed. The Shared rows are about 37 pt apart, matching the design. The more
  column is 321.7–334.0 pt, matching the design's 321–334 pt.
- Minor: system font; the All Notes glyph is a plain notebook outline, the design's has spiral binding (Major only if the
  user counts glyph shape; recorded as Minor here); tab bar full width, design pill; home indicator not drawn.

### folders-search-results
- Changed from pass 2. Resolved: the note rows' more buttons share the folder rows' more column, at the design's
  position (321.7–334.0 pt). "Quarterly roadmap" is no longer truncated; it reads in full as in the design.
- Minor: system font; the All Notes glyph as in folders-search-idle; tab bar style; nested row indent about 4 pt wider
  than the design.

### folders-search-no-matches
- Changed in the All Notes glyph only (1,346 px). Minor: the glyph shape as in folders-search-idle. None beyond that:
  "No folders or notes match your search." and the tiles match the design.
- Minor: system font; tab bar style.

### folders-search-loading
- Changed in the All Notes glyph only (1,346 px). Minor: tile progress glyph and results spinner style; system font; tab bar style.

### folders-search-failed
- Changed in the All Notes glyph only (1,346 px). None beyond minor: "Couldn't load your collections." and Retry match the design.
- Minor: dash count placeholders and font.

Summary: 0 Critical. Major items left for the user: (1) Home note-card height 187 pt against about 108 pt (home-search-idle, -typing, -results; user decision, not changed). Resolved from pass 2: folders-search-idle tree content and Shared row spacing; folders-search-results and -idle more column alignment; the "Quarterly roadmap" truncation.
