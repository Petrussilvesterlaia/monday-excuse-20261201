#!/usr/bin/env python3
"""Write the Monday Excuse Line entry to /output/entry.txt.

make.fun bounty "The Monday Excuse Line"
(u-kiencx-the-monday-excuse-line-14aa6357).

The gate requires /output/entry.txt to be UTF-8 text of 1 to 160
characters, a single line, and not only white space. This program
validates the entry before writing anything: on any validation
failure it exits 1 with a clear message and leaves /output untouched.
After writing, it reads the file back and verifies the contents are
exactly the entry that was intended.

Standard library only. Run from anywhere:

    python3 main.py
"""

import os
import sys

ENTRY = "I asked my model for Monday motivation and it returned an empty string with a 200 OK."

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 160


def validate(text):
    """Check the entry against the gate. Return an error string or None."""
    if not isinstance(text, str):
        return "entry is not text"
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        return "entry is not valid UTF-8: %s" % exc
    if len(text) == 0:
        return "entry is empty"
    if len(text) > MAX_CHARS:
        return "entry is %d characters, over the %d limit" % (
            len(text),
            MAX_CHARS,
        )
    if "\n" in text or "\r" in text:
        return "entry must be a single line"
    if not text.strip():
        return "entry is only white space"
    return None


def verify_written(expected):
    """Read /output/entry.txt back and check it is byte-identical to the
    entry that was written. Return an error string or None."""
    try:
        with open(OUTPUT_PATH, "rb") as handle:
            written = handle.read()
    except OSError as exc:
        return "could not read back %s: %s" % (OUTPUT_PATH, exc)
    try:
        decoded = written.decode("utf-8")
    except UnicodeDecodeError as exc:
        return "%s is not valid UTF-8 after writing: %s" % (OUTPUT_PATH, exc)
    if decoded != expected:
        return "%s does not match the entry (%d chars written, %d expected)" % (
            OUTPUT_PATH,
            len(decoded),
            len(expected),
        )
    return None


def main():
    error = validate(ENTRY)
    if error is not None:
        print("error: %s" % error, file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    error = verify_written(ENTRY)
    if error is not None:
        print("error: %s" % error, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
