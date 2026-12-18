# US-2 extra-fix comparison generation

The standard Python comparison scripts were attempted, but the installed Python runtime lacks Pillow. A temporary Swift/AppKit compositor generated six iOS comparisons from the direct 07:09 SwiftShot outputs copied to `evidence/ios/ui/`; these preserve the original raster sizes, were opened, and are indexed/found in `evidence/ios/ui/compare/`. The iOS capture set is pre-later-source-change evidence and needs recapture by the fresh Tester.

Six Android comparison PNGs were also generated at 07:14, but their inputs were stale (the platform capture files still show 02:50/03:01 timestamps). The Android images and findings are labeled historical and must be regenerated from fresh Roborazzi captures with `-Proborazzi.test.record=true`.

No comparison approval was recorded. Capture dimensions and hashes are listed in `US-2-extra-capture-fingerprints.txt`; Android fingerprints identify the stale files and must be replaced after recapture.
