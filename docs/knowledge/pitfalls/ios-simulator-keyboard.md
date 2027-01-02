# iOS simulator keyboard changes what typed UI tests do

**Symptom**: after `typeKey`, the editor shows the letter but Undo stays disabled and no edit is recorded
(`testHistoryToolsAndHardwareShortcutsAndReopen`, 2026-12-22).

**Cause**: a non-English keyboard (here `zh_Hans-Pinyin` on the `iPhone 16e` simulator) was active, so the letter was an
unfinished composition. The editor deliberately does not record uncommitted input-method text. It is not an app defect.

**Check first**: `textView.textInputMode?.primaryLanguage`, and the simulator's Settings → General → Keyboard → Keyboards.

**Source of the leak**: a Pinyin UI test switched keyboards and did not switch back. It was replaced on 2026-12-22 by a unit
test that calls `setMarkedText` on the real text view, so the simulator needs only English and Emoji keyboards.

**Avoid**: test input methods with `setMarkedText`, not by switching the simulator's keyboard. The `-AppleKeyboards` launch
argument does not override the simulator's keyboard.

## A long press or paste straight after a tap

**Symptom**: `testConflictDraftCopiedIntoLatestSavesOnLatestRevision` failed on every run: the saved text no longer held
"Server text" (2026-12-25).

**Cause**: the long press came while the tap was still being handled, so iOS selected the word under it and the paste
replaced that word. It is not an app defect.

**Avoid**: wait for the keyboard before the long press, and wait for the Paste menu item before choosing it. A faster wait
helper removes the second that hid this kind of race, so keep the keyboard waits on `waitForExistence`.

**Not explained**: pasting with Command-V failed on repeated simulator runs. Use the Paste menu item in tests.

## Connect Hardware Keyboard hides the software keyboard

**Symptom**: keyboard journeys fail with the keyboard never settling or appearing (2027-01-01, US-2 of `mermaid-diagrams`).

**Cause**: Simulator > I/O > Keyboard > Connect Hardware Keyboard was ticked for that simulator. Unticking it cleared the failures.

**Caught by**: `check-journey-registry.sh` now refuses to run journeys on such a simulator. It reads the saved setting and
does not change it. Direct `xcodebuild test` runs are not checked.

## A hardware-key journey leaves the software keyboard minimized

**Symptom**: "The keyboard did not settle", with the keyboard frame below the screen (y 844 or 922), although Connect
Hardware Keyboard is unticked (2027-01-02).

**Cause**: `testHistoryToolsAndHardwareShortcutsAndReopen` uses `typeKey`. It leaves `AutomaticMinimizationEnabled` true
in the simulator's `com.apple.keyboard.preferences`. The next boot starts with the keyboard minimized until a test calls
`typeText`, so a journey run passes on a clean device and breaks the next run on it. It is not an app defect.

**Fix**: before a run, on the booted simulator, then shut it down or run:
`xcrun simctl spawn <udid> defaults delete com.apple.keyboard.preferences AutomaticMinimizationEnabled`
