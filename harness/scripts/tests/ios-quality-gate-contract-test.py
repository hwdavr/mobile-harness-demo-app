#!/usr/bin/env python3
"""iOS quality gate uses the explicit destination and conditional dependency exclusion."""
import os
import subprocess
import sys
from pathlib import Path

lib = Path(__file__).resolve().parents[1] / "lib"
program = """
import sys
sys.path.insert(0, sys.argv[1])
import stage_gates
commands = stage_gates.gate_commands('ios', stage_gates.CODE_QUALITY)
assert commands[2][:2] == ['python3', 'harness/scripts/check-test-simulator.py'] and commands[2][2] == sys.argv[2]
assert commands[4][commands[4].index('-destination') + 1] == sys.argv[2]
assert commands[5][-2:] == ['--exclude-target-if-present', 'Auth0']
"""
for destination in (None, "platform=iOS Simulator,id=portable-test-id"):
    env = dict(os.environ)
    env.pop("HARNESS_IOS_DESTINATION", None)
    if destination is not None:
        env["HARNESS_IOS_DESTINATION"] = destination
    expected = destination or "platform=iOS Simulator,name=iPhone 16e"
    subprocess.run([sys.executable, "-c", program, str(lib), expected], env=env, check=True)
print("PASS: default and overridden iOS destinations and conditional coverage target are wired to the gate, after the simulator size check")
