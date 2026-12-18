# iOS US-1 Replacement-Install Prerequisite

## Result

**Blocked — no authentic signed replacement-install proof is available in this environment.** The planned `TC-US-1-15` is not implemented as a replacement-install journey; `ios/NotesTakingAppiOSUITests/AccountJourneyTests.swift:215-216` unconditionally throws `UITestBlocked` with the missing artifact reason. No upgrade artifact configuration or install driver is present in the iOS test target.

## Evidence collected

- `security find-identity -v -p codesigning` → exit 0; `0 valid identities found`.
- `codesign -dv --verbose=4 ios/Build/Build/Products/Debug-iphonesimulator/NotesTakingAppiOS.app` → exit 0; `Signature=adhoc`, `Identifier=com.example.notesapp`, and `TeamIdentifier=not set`. This is a simulator build product, not a team-signed earlier/newer artifact pair.
- `find ios -maxdepth 5 \( -name '*.ipa' -o -name '*.app' -o -name '*.xcarchive' -o -name '*.mobileprovision' \) -print` → only current simulator `.app` products were found; no `.ipa`, `.xcarchive`, or provisioning profile was found.
- `xcrun simctl list devices available` with the approved simulator command permission → exit 0; iPhone 16 and iPhone 17 Pro simulators are available. Runtime availability does not supply the missing signing identity or artifacts.
- Existing full-suite evidence in `ios-us1-full-suite-rerun.log` reaches `TC-US-1-15` and fails with: `BLOCKED: replacement-install verification needs a signed earlier debug build and a newer signed build under the same app identity; neither artifact is configured.` That prior run was then stopped by the orchestrator (exit 130); it does not establish complete-suite or coverage results.

## Boundary and next action

Ad-hoc simulator signing is not presented as team-signed update evidence. Do not skip or suppress `TC-US-1-15`. To complete this boundary, provide the genuine earlier and newer debug app artifacts signed for the same app identity, plus a maintained test driver that installs the earlier app, creates the session, installs the newer app as an update, and asserts session restoration. Re-run the full iOS test suite and coverage gate with those inputs. No app production source was changed.
