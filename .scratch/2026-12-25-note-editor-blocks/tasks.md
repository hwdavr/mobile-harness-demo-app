# Tasks — note-editor-blocks

Approved scope: [intent.md](intent.md) · Resume at the first unchecked task.

Base commits: common `74ca674`, android `65362d3`, ios `f31c6ad` (branch `feat/note-editor-blocks` in each).

- [x] T001 A note with any basic block type opens editable and keeps its types through saving, drafts and reopening on either platform (AC-028, AC-040, AC-041, AC-183, AC-184, AC-185, AC-186) — android `860abf6`, ios `010c621`
- [x] T002 Typing continues and ends block types, each as one history step that is saved (AC-004, AC-051, AC-168, AC-169, AC-170, AC-171, AC-172, AC-173, AC-181, AC-182) — android `860abf6`, ios `010c621`; Android keyboard checks for AC-171 and AC-178 pass on an API 34 emulator
- [x] T003 Each block type is drawn and read to a screen reader (AC-164, AC-165, AC-166, AC-167) — android `5161c44`, ios `2e60e11`
- [x] T004 The Add tool opens the blocks panel and changes the touched lines (AC-001, AC-002, AC-029, AC-030, AC-160, AC-161, AC-162, AC-163, AC-187) — android `461cdb7`, ios `1bc6129`
- [x] T005 Toggle lines open and close (AC-174, AC-175, AC-176, AC-177, AC-178, AC-179, AC-180) — android `d56a838`, ios `aa0efd5`
