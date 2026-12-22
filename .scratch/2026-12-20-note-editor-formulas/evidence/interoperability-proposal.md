# Formula interoperability proposal

This is a planning proposal. The exact syntax and renderer have not been approved, and the device boundaries have not been exercised.

## Candidate renderers

- AndroidMath at commit `170d8e373f3a345727ef1ada2ec34907de1fa1c8` and iosMath at `b2b19a892c54c5fd2b6cd87ee60d3339d5587550`. Both describe native rendering and list MIT as their project license. AndroidMath also includes FreeType and fonts with separate notices. Verify release availability, transitive dependencies and required notices before adding either library.
- Both platforms must validate with one shared syntax contract. Never accept an expression solely because the local renderer accepts it. Reject empty or whitespace-only input before parsing and use Android's error-reporting overload.
- The initial exploratory corpus demonstrates matching parse acceptance for its common examples, not semantic or rendering equivalence. `parser-corpus.md` records the inputs, platform differences, and the 226-name catalog. The three known mismatches `\ll`, `\gg` and `\diamond` need tested equivalent mapping or consistent rejection. `\therefore` also needs consistent treatment.
- Define an explicit shared grammar and symbol catalog from tested constructs before implementation approval. Check nested combinations, invalid syntax, Unicode, resource limits and semantic equivalence across both platforms. An untested catalog entry is not evidence of parity.

## Preserve unavailable formula content

- Represent a recognized formula child as an atomic element with its original source and any original data needed for a lossless save. A supported expression can be rendered and edited; an unsupported expression is represented by the approved fallback and is protected from modification while the surrounding note remains editable.
- Carry the original formula element through selection changes, paragraph edits, undo/redo, autosave, account-isolated draft persistence, conflict handling and cross-platform reopen. Never serialize a display placeholder as the original source.
- If a document or formula child cannot be recognized or preserved without loss, retain the existing unsupported-content guard. Test unknown properties, multiple formulas, text around a formula, paragraph boundaries, restart, save failure, conflicts and switching accounts. The previously accepted atomic selection and deletion behavior applies when the user explicitly deletes an unsupported formula; ordinary surrounding edits retain it.

## Evidence still needed

- Native Android and iOS proof of rendering, horizontal scrolling, accessibility, keyboard/selection behavior and atomic attachment placement. The JVM and macOS parser probes do not meet these boundaries.
- Offline rendering, parser and rendering resource bounds, malformed and untrusted input behavior, cross-platform save/reopen and lossless draft round trips.
- A complete design and reviewed contract, including the wide-formula frame and a compatible syntax definition.
