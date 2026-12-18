# Fix Plan Approval

- **Decision**: Approved by user on 2026-12-05: “Approve revised plan and transition.”
- **Scope approved**: Android and iOS fixes for readable note previews, uniform 96 × 103 folder cards, single-line folder labels, and localized compact note counts from 1,000 with exact accessible counts.
- **Original approved implementation plan SHA-256**: `1bf246d66778974d6eb5100a04bf6975964062fc17390f6a338ae3778d08e0ad`
- **Approved plan amendment**: User approved on 2026-12-05 adding `ios/NotesTakingAppiOS.xcodeproj/project.pbxproj` solely to register the planned Swift mapper in the app target; no behavior or acceptance criteria changed.
- **Amended approved implementation plan SHA-256**: `541b90129fb464893a16402877ebeb030fa6bb0150d21645a7c4d6d143947bd3`
- **Approved test plan SHA-256**: `f73a8d70a7d9330949987035408198159182d200024d8a565e8edcbfe6caf8d2`
- **Approved platform capability matrix SHA-256**: `e9c79b7b9cfd860849357f48ba30d0d4d9c43696b4d66e0e98cf51692e598393`
- **Approved Home UI contract snapshot SHA-256**: `408278d787bd4d53ce06065196433d552ea9eebbd40f2c861b6acf0e3fc1d3bb`
- **Tracker transition**: `home-recent-previews` marked Blocked because its pending US-2 verification is blocked by these defects; `fix-home-preview-rendering` moved to In Progress.
- **Post-approval evidence**: Android and iOS `bug-fixing implementation-plan` gates passed on 2026-12-05.
- **Approved plan amendment**: In response to the full-suite failure, the user asked, “testNoteManagementDisplayAvailableNoteTitles(), is it because of the spec change? Please update the the plan.” This approves aligning the existing authenticated Home journey with the already-approved `FR-008/AC-017` body-excerpt requirement. The related Android journey and shared fixture are included because they assert the same obsolete title-only behavior; no product acceptance criteria or behavior changed.
- **Plan hashes before this amendment**: implementation `541b90129fb464893a16402877ebeb030fa6bb0150d21645a7c4d6d143947bd3`; test plan `f73a8d70a7d9330949987035408198159182d200024d8a565e8edcbfe6caf8d2`.
- **Approved amended hashes**: implementation `2ac56fa550c528bc4ac9e608a1e5ae6e7b0a482dcd1c069e2d4efef26aa5dec9`; test plan `6aafcb4276fa94a65b72cdc8e3b7ba643b5bb89e95d306cdce39c86710b4e2af`.
- **Approved amendment — iOS Home color conformance**: The user chose “Align iOS colors and recapture (Recommended)” on 2026-12-05. This authorizes the plan amendment for `ios/NotesTakingAppiOS/DesignSystem/AppColors.swift`, `ios/NotesTakingAppiOS/Views/Tabs/AppComponents.swift`, and `ios/NotesTakingAppiOS/Views/Tabs/HomeScreen.swift`: align the loading-folder fill, per-folder icon accents, floating add button, and shared search/profile header to the approved Home frames. The header is shared with Folders. No layout, content, interaction, or acceptance criteria change. See `evidence/proposed-amendment.md` for scope and verification.
- **Amended approved hashes**: implementation `0b659cf02092048dca7916f6ea3e4cba6fab3ef8cb8a95cdfc3c8cad32adabc4`; test plan `b2a57931ca69a161c62b7ca8c9800d88b50f6e52672d5aade996fdeb0013b5ff`.
- **Post-amendment gates**: Android and iOS `bug-fixing analyze` and post-approval `bug-fixing implementation-plan` gates passed on 2026-12-05 before app-source edits.
- **Approved plan clarification**: On 2026-12-05 the user asked whether `testNoteManagementDisplayAvailableNoteTitles()` reflects the spec change and requested a plan update. The test plan now explains that this is a legacy title-only method name; the approved `FR-008/AC-017` requirement expanded its assertions to readable body excerpts on both platforms. No scope, acceptance criteria, behavior, or command changed.
- **Current approved plan hashes**: implementation `0b659cf02092048dca7916f6ea3e4cba6fab3ef8cb8a95cdfc3c8cad32adabc4`; clarified test plan `0232d95b6f1f703d4583c7fab6b4ad4e1dcab6d6fccc05388135aaba051be3e2`.
