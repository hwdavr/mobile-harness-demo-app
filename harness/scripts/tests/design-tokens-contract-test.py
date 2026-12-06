#!/usr/bin/env python3
"""check-design-tokens.py accepts matching token files and rejects each kind of drift."""
import json
import subprocess
import sys
import tempfile
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "check-design-tokens.py"

TOKENS = {
    "tokenFiles": {"android": ["app/AppColors.kt"], "ios": ["ios/AppColors.swift"]},
    "tokens": [
        {"name": "background", "light": "#F4F7FF", "dark": "#121212", "apps": ["android", "ios"],
         "android": {"AppColors.kt": ["Background"]}, "ios": {"AppColors.swift": ["background"]}},
        {"name": "textSecondary", "light": "#686380", "dark": None, "apps": ["android", "ios"],
         "android": {"AppColors.kt": ["Secondary"]}, "ios": {"AppColors.swift": ["secondary"]}},
    ],
    "contrast": [{"fg": "textSecondary", "bg": "background", "min": 4.5}],
}
KOTLIN = "object AppColors {\n    val Background = Color(0xFFF4F7FF)\n    val Secondary = Color(0xFF686380)\n}\n"
SWIFT = ("enum AppColors {\n    static let background = Color(red: 244 / 255, green: 247 / 255, blue: 1)\n"
         "    static let secondary = Color(red: 104 / 255, green: 99 / 255, blue: 128 / 255)\n}\n")
FIG = {"colors": [{"hex": "#f4f7ff", "count": 5}, {"hex": "#686380", "count": 9}]}


def run(kotlin=KOTLIN, swift=SWIFT, tokens=TOKENS, fig=FIG):
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        (root / "app").mkdir()
        (root / "ios").mkdir()
        (root / "app/AppColors.kt").write_text(kotlin)
        (root / "ios/AppColors.swift").write_text(swift)
        (root / "tokens.json").write_text(json.dumps(tokens))
        (root / "fig.json").write_text(json.dumps(fig))
        return subprocess.run(
            [sys.executable, str(SCRIPT), "--project-root", str(root), "--tokens", "tokens.json",
             "--fig-colors-json", str(root / "fig.json")], capture_output=True, text=True)


def expect(result, code, text=None):
    assert result.returncode == code, (result.returncode, result.stdout, result.stderr)
    if text:
        assert text in result.stdout + result.stderr, (text, result.stdout, result.stderr)


expect(run(), 0, "PASS")
expect(run(kotlin=KOTLIN.replace("F4F7FF", "F0F5FF")), 1, "Background is #F0F5FF")
expect(run(swift=SWIFT.replace("244 / 255", "240 / 255")), 1, "background is #F0F7FF")
expect(run(kotlin=KOTLIN.replace("}\n", "    val Stray = Color(0xFF123456)\n}\n")), 1, "Stray (#123456) is not a design token")
expect(run(kotlin="object AppColors {\n    val Background = Color(0xFFF4F7FF)\n}\n"), 1, "no constant 'Secondary'")
expect(run(fig={"colors": FIG["colors"] + [{"hex": "#abcdef", "count": 3}]}), 1, "#ABCDEF used 3x is not a design token")
low = json.loads(json.dumps(TOKENS))
low["tokens"][1]["light"] = "#C0C0D0"
expect(run(tokens=low, kotlin=KOTLIN.replace("686380", "C0C0D0"), swift=SWIFT.replace("104 / 255, green: 99 / 255, blue: 128 / 255",
       "192 / 255, green: 192 / 255, blue: 208 / 255"), fig={"colors": [{"hex": "#f4f7ff", "count": 1}, {"hex": "#c0c0d0", "count": 1}]}),
       1, "contrast: textSecondary on background")
missing = subprocess.run([sys.executable, str(SCRIPT), "--project-root", tempfile.gettempdir(), "--tokens", "absent.json"],
                         capture_output=True, text=True)
expect(missing, 2, "cannot read")
print("PASS: matching files pass; value drift, extra constants, missing constants, foreign design colors and low contrast fail; unreadable tokens exit 2")
