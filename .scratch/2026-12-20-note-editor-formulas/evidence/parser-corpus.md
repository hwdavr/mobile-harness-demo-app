# Exploratory native parser corpus

Android: AndroidMath commit `170d8e373f3a345727ef1ada2ec34907de1fa1c8`, Kotlin parser on JVM using its error-reporting overload; Gradle `run` exit 0. iOS: iosMath commit `b2b19a892c54c5fd2b6cd87ee60d3339d5587550`, `swift test --filter FormulaCorpusProbe` exit 0, 1 test, macOS host. Neither exercised mobile rendering or integration.

| Input | Android | iosMath |
|---|---|---|
| `\square` | accept | accept |
| `\therefore` | reject | accept |
| `x^2` | accept | accept |
| `\frac{a}{b}` | accept | accept |
| `\sqrt{x}` | accept | accept |
| `x_i` | accept | accept |
| `\alpha+\beta` | accept | accept |
| `\sum_{i=1}^n i` | accept | accept |
| `\int_0^1 x dx` | accept | accept |
| `\lim_{x\to 0} x` | accept | accept |
| `\sin(x)` | accept | accept |
| `\log{x}` | accept | accept |
| `\pi` | accept | accept |
| `\infty` | accept | accept |
| `\sqrt[3]{x}` | accept | accept |
| `\binom{n}{k}` | accept | accept |
| `\left(\frac{1}{x}\right)` | accept | accept |
| `\vec{x}` | accept | accept |
| `\hat{x}` | accept | accept |
| `\overline{AB}` | accept | accept |
| `\cdot` | accept | accept |
| `\times` | accept | accept |
| `\leq` | accept | accept |
| `\neq` | accept | accept |
| `\mathbb{R}` | accept | accept |
| `\mathbf{x}` | accept | accept |
| `\begin{matrix}a&b\\c&d\end{matrix}` | accept | accept |
| `\frac{` | reject | reject |
| `\notarealcommand{x}` | reject | reject |
| `<empty>` | accept | accept |

Each parser accepts empty input, so the product must reject it separately. The Android overload without an error argument returned a non-null result for `\frac{`, unlike the error-reporting overload. The original 28 outcomes agreed; `\therefore` exposed a difference in the extended 30-input sample, while both accept `\square` despite differing symbol catalogs; this is not a complete syntax definition, a semantic comparison, or mobile runtime evidence. The temporary harnesses and build logs are at `/private/tmp/formula-parser-check`, `/private/tmp/formula-android-probe.log`, `/private/tmp/formula-iosmath/iosMathTests/FormulaCorpusProbe.m`, and `/private/tmp/formula-ios-probe.log`.

The symbol enumeration APIs reported 227 Android names, 365 iOS names and 226 exact name overlaps at the pinned commits. Catalog membership is not equivalent to parser acceptance: `\square` was not in the iOS enumeration but parsed successfully. The catalogs alone cannot define the shared grammar.

Both parsers were also run on each of the 226 shared enumerated symbol names as a standalone backslash command: outcomes matched for all 226, with 225 accepted and `\&` rejected by both. This checks parse acceptance only, not equivalent mathematical meaning, combinations or rendering. The 226 names are retained in `common-symbol-catalog.txt`; this catalog is evidence, not an approved syntax contract.

A subsequent direct comparison of the two libraries' atom `nucleus` values found three differences among the 226 names: Android maps `\diamond` to `♢` and iOS to `⋄`; Android maps `\gg` to `≪` and iOS to `≫`; Android maps `\ll` to `≫` and iOS to `≪`. The latter two reverse the conventional mathematical meaning. Do not include these commands in an accepted shared syntax without a verified correction or a consistent rejection policy. This comparison did not inspect atom types, combinations, rendering, or every command outside the shared enumerations.
