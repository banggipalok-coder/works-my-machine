#!/usr/bin/env python3
"""Validate the one-line entry and write it to /output/entry.txt.

Falls back to a local output/entry.txt when /output is not writable
(e.g. running outside the make.fun sandbox).
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent
line = (ROOT / "entry.txt").read_text(encoding="utf-8").strip()
assert line, "entry must not be empty"
assert "\n" not in line, "entry must be one line"
assert len(line) <= 200, f"entry is {len(line)} characters (max 200)"

try:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(line + "\n", encoding="utf-8")
except OSError:
    out = ROOT / "output" / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(line + "\n", encoding="utf-8")

print(line)
print(f"({len(line)}/200 characters) -> {out}")
