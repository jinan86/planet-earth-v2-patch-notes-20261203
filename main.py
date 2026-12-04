#!/usr/bin/env python3
"""Planet Earth v2.0 Patch Notes entry (program/v1).

Emits one original one-line patch note for Planet Earth v2.0 into
/output/entry.txt. Fully deterministic: Python 3 standard library
only, no network access, no clock reads, no randomness.
"""

import os
import sys

# The entry itself: exactly one line, 114 characters.
# Changelog voice: a shipped fix, then the known issue it leaves behind.
ENTRY_TEXT = (
    "Fixed: humans now charge to 100% overnight; known issue: "
    "battery still drains to 20% by 10 a.m. with no apps open."
)

ENTRY_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 180


def fail(message):
    """Print a gate failure to stderr and return exit code 1."""
    print("gate failed: %s" % message, file=sys.stderr)
    return 1


def check_entry(text):
    """Validate the entry against the sealed scorer's rules."""
    if not isinstance(text, str):
        return "entry is not text"
    if len(text) < MIN_CHARS or len(text) > MAX_CHARS:
        return "%d characters (allowed %d-%d)" % (
            len(text),
            MIN_CHARS,
            MAX_CHARS,
        )
    if not text.strip():
        return "entry is blank"
    if "\n" in text or "\r" in text:
        return "entry is not a single line"
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        return "entry is not valid UTF-8"
    return None


def save_entry(path, text):
    """Write the entry, then read it back and confirm an exact match."""
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    with open(path, "r", encoding="utf-8", newline="") as handle:
        stored = handle.read()
    if stored != text:
        return "written file does not match entry"
    return None


def run():
    problem = check_entry(ENTRY_TEXT)
    if problem is not None:
        return fail(problem)
    try:
        problem = save_entry(ENTRY_PATH, ENTRY_TEXT)
    except OSError as exc:
        print("write failed: %s" % exc, file=sys.stderr)
        return 1
    if problem is not None:
        return fail(problem)
    print("wrote %d characters to %s" % (len(ENTRY_TEXT), ENTRY_PATH))
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
