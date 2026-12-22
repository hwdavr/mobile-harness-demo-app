# Reuse existing screens and combine equivalent design states

## Incident

The inline formula design had two identical references for the editor with its keyboard closed. Comparing their PNGs and extracted layouts confirmed that both inputs could share one reference. The title keyboard layout also had an approved reference in `UX/NotesApp.fig` at `0:14348`. The formula contract now links to that frame directly and uses the existing Rename sheet layout as the basis for the formula sheets.

Moving the formula frames into a grid produced seven intersections with existing artboards. The archived design checks passed because they validate individual frames and preservation. The intersections appeared in the canvas view. Moving the formula grid below the existing artboards left a 206 px gap and zero intersections on reopen. The prior checks and coordinate findings are recorded in `.scratch/2026-12-20-note-editor-formulas/summary.md`, under Stage Evidence.

## Cause and invariant

**Classification:** `WORKFLOW_GAP`. The UX design skill already permits approved references, but its inventory step does not say to compare existing frames and group equivalent outcomes before commissioning new artwork. Its visual review checks one frame at a time and does not require checking the placement of new frames on the canvas.

**Invariant:** The UI contract groups equivalent visual outcomes under one reference, identifies existing screens reused directly or as bases, and retains distinct visuals and runtime evidence where required. A fresh canvas check confirms each new frame clears the existing artboards and the other new frames.

## Skill change

The user approved the three changes below on 2026-12-20. The only protected file edited was `.agents/skills/ux-design/SKILL.md`.

1. During inventory, compare each affected layout with the approved design and UI contracts. Link an existing frame directly when it covers the required controls, viewport, and visual outcome. Group equivalent scenarios under one state row and retain the scenario references and behavior checks. Multiple inputs can point to the same closed or dismissed state when the screen is visually equivalent.
2. For changed states, start from the closest existing layout and modify the affected region. Batch eligible text and visibility variants using the existing variant rules. Keep separate review references for meaningful visual differences, including keyboard layouts and fallbacks that need their own conformance review.
3. Before placing new artboards, inspect the occupied bounds on the destination page. After saving and reopening, check the candidate frames against the surrounding artboards and record the result with the design evidence. Keep per-frame render and layout checks.

The skill now applies these checks during the inventory, design, and fresh-reopen steps. It uses the existing UI contract and variant mechanisms.

## Verification

- `python3 harness/scripts/tests/shared-ui-contract-test.py` passed. The formula workspace is the concrete example of direct reuse and shared closed-state coverage.
- `bash harness/scripts/check-feature-lifecycle.sh` passed with 16 tracked features.
- `git diff --check` passed after the approved skill edit.
- The current formula inventory checks on Android and iOS detected a stale layout hash for `mockup_formula-format-row.layout.json`. That is separate from the reuse procedure and needs refreshed evidence before the candidate is next submitted for review.

No application code changed during this retrospective. App build and runtime gates are outside this documentation change.
