"""Run a candidate's own device tests on a throwaway Android emulator. Candidate code runs only inside the emulator."""

import os
import re
import signal
import socket
import subprocess
import time
from contextlib import contextmanager
from pathlib import Path

from .registry import Invalid, require, safe_path

RUN_SECONDS = 1200


def sdk():
    for value in (os.environ.get("ANDROID_HOME"), Path.home() / "Library/Android/sdk", Path.home() / "Android/Sdk"):
        if value and (Path(value) / "emulator/emulator").is_file():
            return Path(value)
    raise Invalid("Device tests need the Android SDK with an emulator")


def free_port():
    # The emulator takes this even port for its console and the next one for adb.
    for port in range(5580, 5680, 2):
        try:
            with socket.socket() as first, socket.socket() as second:
                first.bind(("127.0.0.1", port))
                second.bind(("127.0.0.1", port + 1))
            return port
        except OSError:
            continue
    raise Invalid("No free emulator port")


class Device:
    def __init__(self, adb, serial, log):
        self.command, self.serial, self.log = [str(adb), "-s", serial], serial, log

    def adb(self, *args, seconds=120, check=True):
        try:
            done = subprocess.run([*self.command, *args], stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                                  stderr=subprocess.STDOUT, timeout=max(1, seconds))
        except subprocess.TimeoutExpired as exc:
            raise Invalid(f"adb {args[0]} timed out") from exc
        text = done.stdout.decode(errors="replace")
        require(not check or done.returncode == 0, f"adb {args[0]} failed: {text.strip()[-500:]}")
        return text

    def shell(self, *args, **options):
        return self.adb("shell", *args, **options)


@contextmanager
def emulator(avd, log, seconds=300):
    """Start a read-only copy of an existing AVD. Its changes are discarded and other emulators are left alone."""
    root = sdk()
    port = free_port()
    serial = f"emulator-{port}"
    with log.open("wb") as out:
        proc = subprocess.Popen(
            [str(root / "emulator/emulator"), "-avd", avd, "-port", str(port), "-read-only", "-no-snapshot",
             "-no-window", "-no-audio", "-no-boot-anim", "-gpu", "swiftshader_indirect"],
            stdin=subprocess.DEVNULL, stdout=out, stderr=subprocess.STDOUT, start_new_session=True)
    try:
        device = Device(root / "platform-tools/adb", serial, log)
        deadline = time.monotonic() + seconds
        while device.shell("getprop", "sys.boot_completed", check=False, seconds=20).strip() != "1":
            require(proc.poll() is None, f"The emulator {avd} stopped while starting; see {log.name}")
            require(time.monotonic() < deadline, f"The emulator {avd} did not start in {seconds} seconds")
            time.sleep(2)
        # The app under test must not reach the internet or this computer. The tests use a server inside the device.
        device.shell("cmd", "connectivity", "airplane-mode", "enable")
        for scale in ("window_animation_scale", "transition_animation_scale", "animator_duration_scale"):
            device.shell("settings", "put", "global", scale, "0")
        device.shell("input", "keyevent", "KEYCODE_WAKEUP")
        device.shell("wm", "dismiss-keyguard")
        yield device
    finally:
        try:
            os.killpg(proc.pid, signal.SIGTERM)
            proc.wait(timeout=30)
        except ProcessLookupError:
            pass
        except subprocess.TimeoutExpired:
            os.killpg(proc.pid, signal.SIGKILL)
            proc.wait()


def parse(text):
    """Return each test's outcome from `am instrument -r`. A test that started but never ended has failed."""
    outcomes, fields = {}, {}
    for line in text.splitlines():
        field = re.match(r"INSTRUMENTATION_STATUS: (class|test)=(.*)", line)
        code = re.match(r"INSTRUMENTATION_STATUS_CODE: (-?\d+)", line)
        if field:
            fields[field[1]] = field[2].strip()
        elif code and {"class", "test"} <= fields.keys():
            name = f'{fields["class"]}#{fields["test"]}'
            # 1 start, 0 passed, -3 ignored, -4 assumption not met; anything else is an error or a failure.
            outcomes[name] = {"0": "passed", "-3": "skipped", "-4": "skipped"}.get(code[1], "failed")
    return outcomes


def instrument(device, component, log, seconds, tests=()):
    selected = ["-e", "class", ",".join(tests)] if tests else []
    text = device.shell("am", "instrument", "-w", "-r", *selected, component, seconds=seconds, check=False)
    with log.open("a") as out:
        out.write(text)
    outcomes = parse(text)
    finished = re.search(r"^OK \(\d+ tests?\)|^FAILURES!!!", text, re.MULTILINE)
    return outcomes, bool(finished)


def run_device_tests(tree, config, log):
    """Install the candidate's APKs and run every device test. Failed tests get one more try, to rule out flakiness."""
    apks = [tree / safe_path(config[key]) for key in ("app", "tests")]
    for apk in apks:
        require(apk.is_file() and not apk.is_symlink() and apk.resolve().is_relative_to(tree.resolve()),
                f"Missing APK {apk.name}")
    log.write_text("")
    with emulator(config["avd"], log.with_suffix(".emulator.log")) as device:
        for package in (config["package"], config["package"] + ".test"):
            device.adb("uninstall", package, check=False)
        for apk in apks:
            device.adb("install", "-r", "-t", str(apk), seconds=300)
        component = f'{config["package"]}.test/{config["runner"]}'
        first, finished = instrument(device, component, log, RUN_SECONDS)
        outcomes = dict(first)
        retry = sorted(name for name, result in first.items()
                       if result == "failed" and name not in config.get("known_failures", []))
        for name in retry:
            again, _ = instrument(device, component, log, 300, [name])
            outcomes[name] = again.get(name, "failed")
    return judge(outcomes, finished, retry, config)


def judge(outcomes, finished, retried, config):
    """`known_failures` failed before the task and are ignored. `advisory` failures are reported but do not decide."""
    known = set(config.get("known_failures", []))
    advisory = set(config.get("advisory", []))
    outdated = sorted(name for name in advisory if outcomes.get(name) == "failed")
    failed = sorted(name for name, result in outcomes.items() if result == "failed" and name not in known | advisory)
    skipped = sorted(name for name, result in outcomes.items() if result == "skipped" and name not in known)
    counted = sum(name not in known for name in outcomes)
    details = {"executed": counted, "minimum": config["minimum"], "failed": failed, "advisory_failed": outdated,
               "skipped": skipped, "finished": finished,
               "flaky": sorted(name for name in retried if outcomes[name] == "passed")}
    return finished and not failed and not skipped and counted >= config["minimum"], details
