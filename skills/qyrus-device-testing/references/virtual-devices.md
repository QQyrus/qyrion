# Virtual devices: emulators and simulators

Scope: choosing between a real device and a virtual one (an Android emulator
or an iOS simulator), and getting a build that runs on a simulator. Read it
when the person asks for an emulator or simulator, when `qyrion devices list`
shows only virtual devices for the platform, or when the only iOS build you
have is a simulator build. Command syntax lives in `cli-contract.md`.

## Which kind to pick

Prefer real devices. Pick a virtual device only when the person asks for an
emulator or simulator, or when only a simulator build exists (for iOS) or no
real device of the platform is available. Say which kind you chose.

- `qyrion devices list --platform <p> --json` shows `device_kind` on each
  row (`real` or `virtual`); `--kind real|virtual` filters. If the team has
  no virtual devices switched on, every row is real and `--kind virtual`
  returns nothing: say so and use a real device.
- Never name the cloud provider behind the devices; say real device,
  emulator or simulator.

## Which build runs where

`qyrion apps list --json` shows `build_target` on each app (the Runs on
column): `real`, `virtual`, `both`, or `null` for "not checked yet".

| Build | Runs on |
|---|---|
| iOS `.ipa` | real iPhones only |
| iOS simulator `.app.zip` | simulators only |
| Android APK without native libraries, or with arm64 and x86_64 | real and virtual |
| Android APK with only arm libraries | real devices only; an emulator needs an x86_64 build |

An app fits a device when its target is `both` or equals the device's kind.
Pick the app that fits; the same iOS app usually has two builds (an `.ipa` and
a `.app.zip`) with the same name. If a start is refused because the app does
not fit, print the refusal as returned and offer the fix (upload the other
build, or choose the other device kind); do not retry with a guess.

## Building and uploading an iOS simulator app

A simulator build is made with the simulator SDK and no signing, then zipped
as the `.app` folder itself (not its contents):

```bash
xcodebuild -scheme MyApp -configuration Debug -sdk iphonesimulator \
  -destination "generic/platform=iOS Simulator" \
  -derivedDataPath ./build CODE_SIGNING_ALLOWED=NO build
ditto -c -k --sequesterRsrc --keepParent \
  ./build/Build/Products/Debug-iphonesimulator/MyApp.app MyApp.app.zip
qyrion apps upload ./MyApp.app.zip --platform ios --name "MyApp simulator" \
  --skip-if-uploaded --json
```

Add `-workspace MyApp.xcworkspace` when the repo uses a workspace. Use `ditto`, not `zip -r`: it keeps the bundle's symlinks and
metadata intact. If the upload is refused because the zip layout is wrong, the
zip's first entry must be `MyApp.app/`; rebuild it with the `ditto` line above.
Never upload a simulator build as a real-device build or the reverse; the
Runs on column shows what the server detected, so check it after the upload.
