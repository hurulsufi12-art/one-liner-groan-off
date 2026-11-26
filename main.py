"""The One-Liner Groan-Off — entry writer (dad joke).

Stdlib only, deterministic, no network, no model calls. Writes one
original one-line dad joke to /output/entry.txt. Gate (RULES.txt):
UTF-8 text, 1-140 characters — note the 140 cap, NOT the 200 cap used
by the other one-line bounties — not only whitespace, one line.
"""
import sys
from pathlib import Path

MAX_CHARS = 140
OUTPUT_PATH = Path("/output/entry.txt")

ENTRY = (
    "I told my wife I was going to make a belt out of watches — she said "
    "it was a waist of time, and honestly, she's right."
)


def validate_entry(text, limit=MAX_CHARS):
    """Return a list of gate problems; [] means the joke is valid."""
    problems = []
    if not isinstance(text, str):
        return ["entry is not text"]
    if len(text) < 1:
        problems.append("entry is empty (0 characters)")
    if len(text) > limit:
        problems.append(
            f"entry is {len(text)} characters, over the {limit} limit")
    if isinstance(text, str) and not text.strip():
        problems.append("entry is only whitespace")
    if isinstance(text, str) and ("\n" in text or "\r" in text):
        problems.append("entry must fit on one line")
    return problems


def main():
    problems = validate_entry(ENTRY)
    if problems:
        for problem in problems:
            print(f"entry failed gate: {problem}", file=sys.stderr)
        return 1
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
