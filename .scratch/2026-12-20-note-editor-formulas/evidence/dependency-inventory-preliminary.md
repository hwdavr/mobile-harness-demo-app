# Preliminary renderer dependency inventory — 2026-12-21

Inspection only; no renderer is approved for integration or release by this inventory.

- AndroidMath at `170d8e373f3a345727ef1ada2ec34907de1fa1c8` identifies an MIT project license. Its library build declares bundled FreeType, native CMake/NDK 28.2.13676358, prebuilt gperf libraries, AndroidX dependencies, Kotlin stdlib, JUnit and Android test dependencies in implementation scope, and `com.github.jitpack:gradle-simple:1.0`. These require a resolved build-dependency and binary provenance review before adoption; the build file alone does not prove what ships.
- The bundled FreeType license file offers the FreeType License or GPLv2; the FreeType License has attribution obligations. Its source tree identifies additional BDF/PCF, zlib and HarfBuzz-derived notices that need inclusion as applicable to the actual build. The project bundles Latin Modern, TeX Gyre Termes and XITS fonts with separate license documents.
- iosMath at `b2b19a892c54c5fd2b6cd87ee60d3339d5587550` identifies an MIT project license; its Swift package copies the fonts directory, which includes separate GUST and SIL OFL documents for various fonts. Determine exactly which resources ship and include required notices.
- Android maps `diamond` to U+2662 as an ordinary atom, whereas iosMath maps it to U+22C4 as a binary operator. iosMath maps `therefore` to U+2234; the prior probe found no matching Android parser command. These differences need a verified equivalent mapping or another compatible renderer; no additional exclusion has been approved.
- On 2026-12-21, `adb devices` reported emulator-5554 as a device. `xcrun simctl list devices booted` succeeded with sandbox escalation and listed booted iOS 26.5 iPhone 16e simulators. This is availability only, not formula runtime evidence; the sandboxed command could not connect to CoreSimulatorService.

Do not represent the transitive inventory, license review, package provenance, supported syntax, resource bounds, or device feasibility as complete without further evidence.

## Parser mapping probe

An isolated JVM probe against the pinned Android parser called its public `MTMathAtom.addLatexSymbol` setup API before parsing, replacing `diamond` with binary-operator U+22C4 and registering `therefore` as relation U+2234. Offline Gradle execution exited 0. Parser atoms for `a\\diamond b` and `a\\therefore b` then reported the expected atom categories and characters; a fraction containing the corrected diamond and a leading therefore also parsed. This suggests a compatibility path without excluding either command. It does not prove nested semantic comparison, thread-safe one-time registration, glyph availability, rendered output, mobile runtime behavior or parity for all syntax; those remain to verify. User source must remain unchanged.

An additional offline JVM/macOS probe compared the factory atom category and nucleus for all 226 names in the previously identified shared symbol catalog. Both commands exited 0 and returned 226 entries. After accounting for the libraries' different numeric enum values for space and style atoms, the categories and nuclei agree for 223 entries; `diamond`, `ll`, and `gg` are the three differences already identified. This is a catalog comparison only: it does not compare spacing amounts, style attributes, composed expressions, glyph metrics, parser-only commands, or device rendering.

## Published Android artifact

On 2026-12-21, JitPack served the `v1.1.0` AAR over HTTPS; the checked-out local `v1.1.0` tag resolves to the assessed commit `170d8e373f3a345727ef1ada2ec34907de1fa1c8`. The downloaded artifact SHA-256 is `2fd80ca27109a7c342a9ee3d4a2f8e973d752d6c91fe5f657b099cd00bae487a`. Archive inspection shows native libraries for arm64-v8a, armeabi-v7a, x86 and x86_64 and three math fonts with font license files. Its bytecode exposes the symbol-registration API used in the JVM probe. A tag match and public method presence do not prove the binary was reproducibly built from that source; transitive POM, native-library provenance, notices, device behavior and rendering remain unverified. No dependency was added to either app.

## Native Android rendering probe

A temporary app built against the published v1.1.0 AAR ran on emulator-5554 on 2026-12-21. It instantiated actual `MTMathView` instances, measured them, and drew each to an Android bitmap. `x^2`, `\\frac{a}{b}` and `\\sqrt{x}` reported `ErrorNone` with nonzero ink (respectively 353, 467 and 536 non-white pixels); malformed `\\frac{` reported `MismatchBraces`. This shows the shipped native library can draw those samples on this emulator, not correctness of appearance, inline attachment, accessibility, scrolling or broad syntax. The temporary app was uninstalled after the probe.

The same real-device probe revealed that reusing an `MTMathView` after a malformed expression leaves `lastError` set even after valid input; explicitly calling `lastError.clear()` before setting the next expression restored `ErrorNone`. Any integration must clear the previous error before each parse or use a fresh instance, and must test invalid-to-valid recovery. The AAR's published POM also declares Android test libraries, JUnit and `gradle-simple` as runtime dependencies, which need exclusion or independent review before shipping.

## Native iOS renderer probe

On the booted iOS 26.5 iPhone 16e simulator, `xcodebuild` ran the candidate iosMath project's `MTMathUILabelSizingTest` (5 tests, 0 failures) and `MTInkClippingRenderTest` (2 tests, 0 failures). These exercise native label measurement and bitmap ink containment in the library's test target. They do not establish the notes app's inline integration, accessible source, wide-formula scrolling, or cross-platform semantic equivalence. Source and security rule bundles also exited 0 on Android and iOS before these temporary probes.

## Nesting measurement

Temporary real-runtime probes measured nested `\\sqrt{...}` expressions on 2026-12-21. Android emulator parsing and measurement returned `ErrorNone` for depths 8, 32, 64, 128 and 256 (1, 6, 26, 57 and 290 ms in this single run). iOS simulator layout accepted depths 64, 70 and 74, and returned its nesting-too-deep error (code 15) at 75, 76, 80 and 128. An initial test expecting success at all depths failed; a follow-up measuring error behavior passed. The iOS source limits internal recursive calls to 150; nested square roots use more than one call per level. These samples show a real cross-platform boundary and justify bounded validation, but timings from one emulator/simulator are not a production performance guarantee or a complete bound for all constructs. The probe app was uninstalled from Android.

## Dependency integration and source length

The apps now build with AndroidMath `v1.1.0` and iosMath revision `b2b19a892c54c5fd2b6cd87ee60d3339d5587550`. The Android dependency is non-transitive; the resolved debug runtime dependency tree contains no `gradle-simple`, Android test runner or JUnit descendants from that artifact. The resolved AAR SHA-256 matches the earlier download. Android's APK includes the renderer's four ABI libraries and the added MIT, FreeType and font notices; the iOS build includes its notice folder and the Swift package's bundled fonts. These checks do not establish reproducible binary provenance or independent license review.

Temporary runtime probes measured repeated `x` expressions at lengths 256, 1024, 2048 and 4096 UTF-16 units. Android emulator parse plus measurement took 6, 45, 67 and 92 ms in one run; allocation deltas varied with garbage collection and do not establish peak memory. The iOS simulator accepted all four lengths; the first cold run took 129 ms and later measurements took 1.9, 4.5 and 12 ms. The shared preflight now limits new validated source to 4096 UTF-16 units and explicit groups to 64; those bounds are measured starting points, not proof against every costly expression. Work remains on adversarial patterns, real devices, rendering limits, integration and independent review.

Both native validators pass the shared representative corpus in `sharedContracts/test-scenarios/note-editor-formula-validation.json`, including `x^2`, fractions, matrices, the explicit exclusions, and the Android mappings for `\\diamond` and `\\therefore`. A matching 34-case parser outcome set does not prove complete syntax or semantic parity. Validation is not yet wired to the editor.
