#!/usr/bin/env python3
"""Design-token gate: the app token files and the design file use exactly the colors in design_tokens.json.

Fails (exit 1) when
  - a mapped constant in an app token file has a different value than its token,
  - a token required for a platform (`apps`) has no constant there,
  - an app token file defines a color that no token maps (untracked),
  - the design file contains a color that is not a token value,
  - a declared text/background pair is below its contrast minimum.
Exit 2 for a usage or configuration error (unreadable tokens, missing openpencil when the design file is read).
"""
import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

HEX = re.compile(r"^#[0-9a-fA-F]{6}$")


def die(message):
    print(f"ERROR: {message}", file=sys.stderr)
    sys.exit(2)


def luminance(hex_value):
    channels = [int(hex_value[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    lin = [c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4 for c in channels]
    return 0.2126 * lin[0] + 0.7152 * lin[1] + 0.0722 * lin[2]


def contrast(a, b):
    high, low = sorted((luminance(a), luminance(b)), reverse=True)
    return (high + 0.05) / (low + 0.05)


def parse_kotlin(text):
    colors = {}
    for name, argb in re.findall(r"val\s+(\w+)\s*=\s*Color\(0x[0-9A-Fa-f]{2}([0-9A-Fa-f]{6})\)", text):
        colors[name] = "#" + argb.upper()
    for name in re.findall(r"val\s+(\w+)\s*=\s*Color\.White\b", text):
        colors[name] = "#FFFFFF"
    for name in re.findall(r"val\s+(\w+)\s*=\s*Color\.Black\b", text):
        colors[name] = "#000000"
    return colors


def swift_component(raw):
    raw = raw.strip()
    match = re.fullmatch(r"([0-9.]+)\s*/\s*([0-9.]+)", raw)
    value = float(match[1]) / float(match[2]) if match else float(raw)
    return round(value * 255)


def parse_swift(text):
    colors = {}
    pattern = r"static\s+let\s+(\w+)\s*=\s*Color\(\s*red:\s*([^,]+),\s*green:\s*([^,]+),\s*blue:\s*([^)]+)\)"
    for name, red, green, blue in re.findall(pattern, text):
        colors[name] = "#%02X%02X%02X" % (swift_component(red), swift_component(green), swift_component(blue))
    for name in re.findall(r"static\s+let\s+(\w+)\s*=\s*Color\.white\b", text):
        colors[name] = "#FFFFFF"
    return colors


def fig_colors(args, root):
    if args.fig_colors_json:
        data = json.loads(Path(args.fig_colors_json).read_text())
    else:
        source = args.fig
        if not source:
            config = root / "UX" / "design-tool.json"
            if not config.is_file():
                die("no design file: pass --fig or provide UX/design-tool.json")
            source = json.loads(config.read_text())["source"]
        try:
            run = subprocess.run(["openpencil", "analyze", "colors", str(root / source), "--json"],
                                 capture_output=True, text=True)
        except FileNotFoundError:
            die("openpencil is not installed; the design file cannot be checked")
        if run.returncode:
            die(f"openpencil analyze colors failed: {run.stderr.strip()}")
        data = json.loads(run.stdout)
    return {c["hex"].upper(): c.get("count", 0) for c in data["colors"]}


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--project-root", default=".")
    parser.add_argument("--tokens", default="docs/product/design_tokens.json")
    parser.add_argument("--fig", help="design file (default: UX/design-tool.json source)")
    parser.add_argument("--fig-colors-json", help="saved `openpencil analyze colors --json` output (tests)")
    args = parser.parse_args()
    root = Path(args.project_root).resolve()

    try:
        spec = json.loads((root / args.tokens).read_text())
        tokens = spec["tokens"]
    except (OSError, ValueError, KeyError) as exc:
        die(f"cannot read {args.tokens}: {exc}")
    by_name = {}
    for token in tokens:
        if not HEX.match(token.get("light", "")) or token["name"] in by_name:
            die(f"invalid or duplicate token: {token.get('name')}")
        if token.get("dark") is not None and not HEX.match(token["dark"]):
            die(f"invalid dark value for {token['name']}")
        by_name[token["name"]] = token

    failures = []
    # App token files.
    for platform, parser_fn in (("android", parse_kotlin), ("ios", parse_swift)):
        files = {}
        for relative in spec["tokenFiles"][platform]:
            path = root / relative
            if not path.is_file():
                failures.append(f"{platform}: token file missing: {relative}")
                continue
            files[path.name] = parser_fn(path.read_text())
        mapped = {(f, n) for t in tokens for f, names in t.get(platform, {}).items() for n in names}
        for token in tokens:
            if platform not in token.get("apps", []):
                continue
            entries = token.get(platform, {})
            if not any(entries.values()):
                failures.append(f"{platform}: token '{token['name']}' ({token['light']}) has no constant")
            for file_name, names in entries.items():
                for name in names:
                    actual = files.get(file_name, {}).get(name)
                    if actual is None:
                        failures.append(f"{platform}: {file_name} has no constant '{name}' for token '{token['name']}'")
                    elif actual != token["light"].upper():
                        failures.append(f"{platform}: {file_name} {name} is {actual}, token '{token['name']}' is "
                                        f"{token['light'].upper()}")
        for file_name, colors in files.items():
            for name, value in colors.items():
                if (file_name, name) not in mapped:
                    failures.append(f"{platform}: {file_name} {name} ({value}) is not a design token")

    # Design file.
    allowed = {t["light"].upper() for t in tokens} | {t["dark"].upper() for t in tokens if t.get("dark")}
    foreign = {h: n for h, n in fig_colors(args, root).items() if h not in allowed}
    for hex_value, count in sorted(foreign.items(), key=lambda item: -item[1]):
        failures.append(f"design file: {hex_value} used {count}x is not a design token")

    # Contrast.
    for pair in spec.get("contrast", []):
        fg, bg = by_name.get(pair["fg"]), by_name.get(pair["bg"])
        if not fg or not bg:
            die(f"contrast pair names an unknown token: {pair}")
        ratio = contrast(fg["light"], bg["light"])
        if ratio < pair["min"]:
            failures.append(f"contrast: {pair['fg']} on {pair['bg']} is {ratio:.2f}:1, needs {pair['min']}:1")
    if failures:
        print(f"FAIL: {len(failures)} design-token violation(s)")
        for line in failures:
            print(f"  - {line}")
        return 1
    print(f"PASS: {len(tokens)} tokens match the app token files and the design file")
    return 0


if __name__ == "__main__":
    sys.exit(main())
