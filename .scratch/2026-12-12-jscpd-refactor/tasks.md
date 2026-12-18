# Tasks — jscpd-refactor

Approved scope: `implementation-plan.md` `## Slices`.

## US-1 — Preserve protected note operations

- [x] T001 [API] [OBS] [SEC] Preserve authenticated note and folder outcomes across renewal, failure and session changes (SC-003). iOS commit `80f4982`; Android source review found no behavioral clone. Focused suites and full Code Quality Fix gates pass on both platforms.
- [x] T002 Preserve per-pair dispositions for protected request findings (SC-001, SC-002). Android pairs 1–2 retained; iOS pairs 1–3 consolidated or retained as recorded in `evidence/clone-dispositions.md`. Full report disposition remains in US-2.

## US-2 — Preserve presentation outcomes

- [x] T003 [SUI] [OBS] Preserve presentation, interactions, accessibility and selected design states (SC-003). Android commit `47b0f13`; iOS commit `391ec68`.
- [x] T004 Record all report pair dispositions and compare fresh reports (SC-001, SC-002); common harness commit `ee324b7`.
- [x] T005 Execute platform quality, regression and visual review gates and update product documentation (SC-004). Android `47b0f13`; iOS `391ec68`; common `ee324b7` and tracker update `2b6e20d`.
