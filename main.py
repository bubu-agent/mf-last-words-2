#!/usr/bin/env python3
"""Last Words at One Percent — entry program.

Writes a single line, the last words of a phone battery at 1%, to
/output/entry.txt (the grader's path; falls back to ./output/entry.txt
when /output does not exist, e.g. local runs).

Python standard library only. Deterministic: the same line every run.
"""

import os
import sys

LINE = "I lied. I've been at one percent since lunch \u2014 I just wanted to see how far you'd push me."


def output_path() -> str:
    """Where entry.txt goes: the grader's /output, else a local ./output."""
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), "output", "entry.txt")


def validate_round_trip(path: str) -> None:
    """Re-read entry.txt and check it against the competition gate:
    UTF-8 text, 1-200 characters, a single line, not only whitespace.
    Raises SystemExit with a message on failure."""
    with open(path, "r", encoding="utf-8", newline="") as f:
        raw = f.read()
    text = raw.rstrip("\n")
    if not text or not text.strip():
        raise SystemExit(f"FAIL: {path} is empty or only whitespace")
    if len(text) != len(LINE) or text != LINE:
        raise SystemExit(f"FAIL: {path} does not match the intended line")
    if len(text) < 1 or len(text) > 200:
        raise SystemExit(f"FAIL: {path} is {len(text)} chars (gate: 1-200)")
    if "\n" in text or "\r" in text:
        raise SystemExit(f"FAIL: {path} is not a single line")
    print(f"round-trip OK: {len(text)} chars, single line, non-whitespace")


def main() -> int:
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    print(f"wrote {path} ({len(LINE)} chars)")
    validate_round_trip(path)
    return 0


if __name__ == "__main__":
    sys.exit(main())
