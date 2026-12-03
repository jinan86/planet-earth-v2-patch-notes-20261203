#!/usr/bin/env python3
"""Planet Earth v2.0 Patch Notes entry (program/v1).

Writes one original one-line patch note for Planet Earth v2.0 to
/output/entry.txt. Deterministic, Python 3 standard library only,
no network access, no clock, no randomness.
"""

import os
import sys

# The entry: exactly one line, 114 characters.
PATCH_NOTE = (
    "Fixed: humans now charge to 100% overnight; known issue: "
    "battery still drains to 20% by 10 a.m. with no apps open."
)

OUTPUT_PATH = "/output/entry.txt"
MIN_LENGTH = 1
MAX_LENGTH = 180


def validate_entry(text):
    """Self-check gate. Returns an error message, or None when valid."""
    if not isinstance(text, str):
        return "gate failed: entry is not text"
    if not MIN_LENGTH <= len(text) <= MAX_LENGTH:
        return "gate failed: %d characters (allowed %d-%d)" % (
            len(text),
            MIN_LENGTH,
            MAX_LENGTH,
        )
    if not text.strip():
        return "gate failed: entry is blank"
    if "\n" in text or "\r" in text:
        return "gate failed: entry is not a single line"
    text.encode("utf-8")  # raises UnicodeEncodeError if not valid UTF-8
    return None


def write_entry(path, text):
    """Write the entry and verify the written bytes match exactly."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    with open(path, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != text:
        return "gate failed: written file does not match entry"
    return None


def main():
    try:
        error = validate_entry(PATCH_NOTE)
    except UnicodeEncodeError:
        print("gate failed: entry is not valid UTF-8", file=sys.stderr)
        return 1
    if error is not None:
        print(error, file=sys.stderr)
        return 1

    try:
        error = write_entry(OUTPUT_PATH, PATCH_NOTE)
    except OSError as exc:
        print("write failed: %s" % exc, file=sys.stderr)
        return 1
    if error is not None:
        print(error, file=sys.stderr)
        return 1
    print("wrote %d characters to %s" % (len(PATCH_NOTE), OUTPUT_PATH))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
