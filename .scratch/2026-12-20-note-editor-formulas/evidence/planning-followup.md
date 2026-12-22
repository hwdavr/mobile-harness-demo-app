# Implementation planning follow-up — 2026-12-21

This is research, not an approved plan or proof of implementation feasibility.

## Proposed technical direction

Use the inspected AndroidMath and iosMath revisions recorded in `renderer-assessment.md` as the first native renderer candidates, with the Android error-reporting parser overload. Keep formula source and any unrecognized fields as the durable representation; render output is disposable. Apply a shared, versioned language policy before invoking either renderer, and fail closed on malformed input, unverified constructs, resource exhaustion, or rendering failure. For existing recognized formula elements, preserve the original payload through unrelated edits and provide the approved unavailable presentation; explicit deletion remains undoable. Unknown structures that cannot be preserved keep the existing document-level guard. No network or WebView dependency is proposed.

The language policy must accept the two required examples and consistently reject whole control words `\\ll` and `\\gg`. The observed `\\diamond` glyph difference needs a validated common semantic mapping; `\\therefore` needs an equivalent rendering path or a documented compatibility decision. Do not infer a complete grammar or semantic equivalence from matching parser acceptance. A shared corpus should exercise nested grammar, malformed syntax, Unicode, control-word boundaries, semantic symbols, and cross-platform round trips. Freeze the actual grammar and catalog as a reviewable artifact, with a rationale for any further exclusion consistent with the approved broadest-practical scope.

Bound source size, nesting, rendering time and memory before release; run adversarial boundary cases on actual mobile runtimes and verify graceful recovery. Numeric limits must be selected using measured device behavior and usability evidence rather than presented as established facts. Pin library revisions, inventory their transitive code and font licenses and ship required notices; resolve any incompatible terms before dependency integration. Verify offline rendering, native input/selection and accessibility, narrow-width horizontal scrolling, lifecycle and encrypted-draft recovery on both platforms. Missing devices, licenses, or failed boundary checks block release, and a failed approach returns to planning rather than silently narrowing scope.

## Remaining work

The specific grammar, semantic mapping, limit values and transitive license inventory have not been established here. The proposed mechanism and validation gates are suitable inputs to a plan, but are not an exact, reviewable interoperability contract. The existing `tasks.md` is the prior standard-mode artifact and has not been converted into the rigorous sliced-lane format. No implementation approval is inferred from earlier scope approval.
