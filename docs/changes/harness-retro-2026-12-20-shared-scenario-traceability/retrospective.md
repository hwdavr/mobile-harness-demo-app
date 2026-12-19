# Shared scenario traceability

The iOS Note Editor Formatting US-2 Test gate rejected AC-040 because a supplemental test exercised paragraph identity with its own inputs. The same tag also identified the classification test that exercises the shared fixture. AC-041 had a separate gap because none of its tests used the fixture declared for the row.

**HARNESS_ENVIRONMENT.** The sliced acceptance view selected every tagged test in the layer, then applied the row's fixture requirement to each of them. A row declaring shared scenarios now resolves to tests that reference all of those scenarios, provided those tests cover every criterion on the row. When no qualifying set exists, the checker retains the original targets so it can report the missing fixture reference. Supplemental tests retain their tags.

The AC-041 iOS test now reads the shared plain document and checks that an edit preserves both paragraph IDs and writes a version-1 document.

The tagged-test contract covers mixed fixture and supplemental tests and a missing fixture owner. The US-2 source traceability check passed with 39 iOS rows and 46 Android rows. The simulator regression and its evidence are tracked separately in the [feature summary](../../../.scratch/2026-12-19-note-editor-formatting/summary.md).
