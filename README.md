# Mobile Harness Engineering

The [tool registry](harness/tools/registry.yaml) lists the four tools you can set up
for mobile QA, API mocking, code search, and quality reports.

## agent-device

Install the CLI for exploratory testing on an Android emulator, iOS simulator,
or connected device. The harness requires agent-device 0.14.0 or newer. This example
pins a version. See the [upstream prerequisites](https://github.com/callstack/agent-device/blob/main/website/docs/docs/installation.md).

```sh
npm install -g agent-device@0.21.15
agent-device --version
agent-device help dogfood
```

Start the emulator or simulator you want to test and make sure the app is installed.

## WireMock

For local API mocking, use Java 17+, the `hlens` CLI from HarnessLens, and the
[WireMock 3.13.1 standalone JAR](https://github.com/wiremock/wiremock/releases/tag/3.13.1),
the harness's tested baseline. If `hlens` is missing, install it from your HarnessLens
checkout with `uv tool install /path/to/HarnessLens`. Point the CLI to the JAR and
start a session-owned server:

```sh
export HLS_WIREMOCK_JAR="/path/to/wiremock-standalone-3.13.1.jar"
hlens mock --url http://127.0.0.1:8080 --session local-qa --exclusive start
```

The server runs in the foreground. See the [API mocking guide](.agents/skills/api-mocking/references/usage.md)
for fixtures, device routing, and cleanup.

## Graphify

Install the CLI, then set `enabled: true` under `tools.graphify` in the
[tool registry](harness/tools/registry.yaml). The harness reads the registry with Ruby's
standard YAML library. Run these commands from the repository root:

```sh
uv tool install graphifyy
graphify --version
python3 harness/scripts/code-intelligence.py --refresh
```

See [Graphify usage](harness/tools/harness-tools.md#graphify) for scoped lookups and source fallback.

## jscpd

Install the local duplication scanner to check Android Kotlin or iOS Swift.
Run these commands from the repository root:

```sh
npm install -g jscpd@5
jscpd --version
python3 harness/scripts/lib/duplication.py --platform android
python3 harness/scripts/lib/duplication.py --platform ios
```

See the [jscpd guide](harness/tools/harness-tools.md#jscpd) for the new-clone gate, the report
locations, and the Android-to-iOS function comparison (`--compare`).
