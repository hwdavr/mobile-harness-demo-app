# Install App To Device

## Android

- Device: `emulator-5554`, API 33.
- Install: `adb -s emulator-5554 install -r app/build/outputs/apk/debug/app-debug.apk` — exit 0 (`Success`).
- Launch: `adb -s emulator-5554 shell am start -n com.example.notesapp/.MainActivity` — exit 0.
- Runtime screenshot: `.qa-artifacts/2026-12-05T043236Z-android-folder-count/screenshots/home-folder-counts-installed.png`. The populated Home screen shows Business 0, Report 3, Health 4, and My Family 2 notes; body excerpts display readable note content rather than serialized JSON.

## iOS

- Device: iPhone 16e simulator `D3D6FFF4-004C-4541-BB09-1391776102CB`, iOS 26.5.
- Install: `xcrun simctl install D3D6FFF4-004C-4541-BB09-1391776102CB Build/Build/Products/Debug-iphonesimulator/NotesTakingAppiOS.app` — exit 0.
- Launch: `xcrun simctl launch D3D6FFF4-004C-4541-BB09-1391776102CB com.example.notesapp` — exit 0; process launched as PID 12418.

## Post-review fix reinstall

After the JSON-like legacy mapper correction, both rebuilt apps were installed and launched again:

- Android: `adb -s emulator-5554 install -r app/build/outputs/apk/debug/app-debug.apk` — exit 0; launched `com.example.notesapp/.MainActivity` — exit 0.
- iOS: `xcrun simctl install D3D6FFF4-004C-4541-BB09-1391776102CB Build/Build/Products/Debug-iphonesimulator/NotesTakingAppiOS.app` — exit 0; launched `com.example.notesapp` — exit 0.
- Fresh Android Home capture: `evidence/android-home-after-json-fix.png`. It shows Business 0, Report 3, Health 4, and My Family 2 notes, with readable note excerpts instead of serialized JSON.
