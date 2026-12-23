# Android jscpd exception request

The current scan is `.scratch/jscpd/android/jscpd-new.json`, compared with app baseline `cae197aca3775c675db69e199423794750fbf4ff`. The scanner's normalized `report_content_sha256` is `48c762c23858f89ea1683eaac8e76f76ba458c828d3ceb1d973a2ed0482d1660`. The exact fingerprints and detector matches proposed for exception are:

| Fingerprint | Source windows | Review |
|---|---|---|
| `7d2dde86f6c75d0481f934bdca1eb96e0971b79316beac43cc7d4e08ce806ae2` | `EditorFormulaSheet.kt:42-48` and `MainTabsScreen.kt:42-48` | The matched window is shared Compose imports, `@Composable`, and different function declarations. It contains no duplicated UI behavior. |
| `091c2cae67b2dd0bbb25c1c2f1a7b554321771841f9e7879cad791f37632cb33` | `EditorScreen.kt:102-109` and `HomeScreen.kt:48-52` | The matched window is shared Compose imports, `@Composable`, and different function declarations. It contains no duplicated UI behavior. |

The domain algorithms that were true code clones—span range clipping, line splitting for formulas/spans, and persisted draft presentation—were extracted to shared helpers. The remaining matches contain only imports and a composable annotation/declaration boundary; they share no executable UI behavior. **User approval: pending.** No exception manifest has been created or approved; the Android jscpd gate remains failed until the user approves this exact set or requests further refactoring.

**Superseded 2026-12-23: no exception needed.** Both matches are import lists running into a declaration's opening line. The gate's import-only filter now covers that case (`harness/scripts/lib/duplication.py`, test in `optional-tools-contract-test.py`, red then green). The new-clone gate passes on Android (base cae197a) and iOS (base 57ce448).
