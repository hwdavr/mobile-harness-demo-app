# US-2 Setup Runtime Check

## Android

- Command from `android/`: `adb devices -l`.
- Exit 0; `emulator-5554` is attached with state `device` (Google ARM64 emulator).

## iOS

- Command from `ios/`: `xcrun simctl list devices booted`.
- Exit 0; iPhone 16e simulator `D3D6FFF4-004C-4541-BB09-1391776102CB` is booted on iOS 26.5. iPhone 16 and iPhone 17 Pro are also booted.
