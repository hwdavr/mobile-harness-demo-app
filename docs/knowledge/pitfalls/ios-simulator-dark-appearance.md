# Simulator reports dark but renders light

**Seen** 2027-01-01, Xcode 26.6, iOS 26.5 runtime, on a long-running and on newly created simulators.

**Symptom**: every `DarkThemeJourneyTests` dark assertion fails (the screen is about 96-99% light), while
`xcrun simctl ui <udid> appearance` says `dark`. It fails the same way on an unchanged checkout.

**Check before suspecting the app**: set dark, open Apple's Settings on that simulator and take a screenshot.
A light Settings screen means the simulator is not applying the appearance.

**Fix**: `xcrun simctl shutdown <udid>` then `xcrun simctl boot <udid>`, and rerun. The restart cleared it;
the underlying cause is not established.

**Seen again** 2027-01-02: on every newly created iPhone 16e (iOS 26.5), `testADeviceThemeChangeKeepsTheScreenAndTypedText`
failed during the device's first boot (4 of 4) and passed once that boot had run a test and the device was booted again.
Shutting down right after `simctl bootstatus` was not enough. Prepare a new simulator with one throwaway test run first.
