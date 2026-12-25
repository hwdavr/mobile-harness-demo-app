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
