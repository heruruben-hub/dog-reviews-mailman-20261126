#!/usr/bin/env python3
"""The Dog Reviews the Mailman — make.fun entry.

Writes a single funny one-line review that a dog gives the mailman
(at most 200 characters) to /output/entry.txt, after validating it
against the competition gate: UTF-8 text, 1-200 characters, not only
white space, one line.
"""

LINE = (
    "Five stars: shows up every day like clockwork, never brings a "
    "treat, and still looks surprised when I bark at the gate. "
    "Would guard again."
)

MAX_CHARS = 200


def _validate(line: str) -> str:
    """Check one line against the competition gate and return it."""
    text = line.strip()
    if not text:
        raise SystemExit("line is empty")
    if "\n" in text or "\r" in text:
        raise SystemExit("line must be a single line")
    if any(ord(ch) < 32 for ch in text):
        raise SystemExit("line must not contain control characters")
    if len(text) > MAX_CHARS:
        raise SystemExit(
            f"line is {len(text)} chars, over the {MAX_CHARS} limit"
        )
    return text


def main() -> None:
    line = _validate(LINE)
    import os
    import sys

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)
    print(f"wrote {len(line)} characters to /output/entry.txt", file=sys.stderr)


if __name__ == "__main__":
    main()
