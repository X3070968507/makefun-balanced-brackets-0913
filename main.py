#!/usr/bin/env python3
"""Balanced brackets checker (make.fun program/v1).

Reads the only file in /input (named <id>.in) and writes /output/<id>.out
with one "true"/"false" line per input line, in order.

Rules:
- Lines are split only on LF (0x0A); every line, including the last,
  ends with LF. An empty last line means the file ends with two LFs.
  (splitlines is never used: VT, FF, U+0085, U+2028, U+2029 are
  ordinary in-line characters.)
- Only the six ASCII brackets ( ) [ ] { } count. Every other byte is
  ignored: quotes, backslashes, angle brackets, lookalike Unicode
  brackets, a BOM, and NUL bytes have no effect.
- A line is balanced when its brackets nest properly within that
  line. A line with no brackets (including an empty line) is true;
  "([)]" is false.
"""

import os

INPUT_DIR = "/input"
OUTPUT_DIR = "/output"

# Opener byte -> the closer byte it requires.
EXPECTED_CLOSER = {40: 41, 91: 93, 123: 125}  # ( -> )   [ -> ]   { -> }
CLOSERS = frozenset((41, 93, 125))  # ) ] }


def line_is_balanced(line: bytes) -> bool:
    """Return True iff the brackets in one line nest properly."""
    stack = []
    for byte in line:
        closer = EXPECTED_CLOSER.get(byte)
        if closer is not None:
            stack.append(closer)
        elif byte in CLOSERS:
            if not stack or stack[-1] != byte:
                return False
            stack.pop()
        # Any other byte is ignored.
    return not stack


def solve(data: bytes) -> bytes:
    """Map raw input-file bytes to raw output-file bytes."""
    # Every line ends with LF, so splitting on LF yields one extra
    # empty piece after the final LF; drop exactly that one piece.
    # e.g. b"a\n\n" -> [b"a", b""], b"\n" -> [b""].
    lines = data.split(b"\n")
    if lines and lines[-1] == b"":
        lines.pop()
    verdicts = [b"true" if line_is_balanced(line) else b"false"
                for line in lines]
    if not verdicts:
        return b""
    return b"\n".join(verdicts) + b"\n"


def main() -> None:
    names = sorted(os.listdir(INPUT_DIR))
    inputs = [name for name in names if name.endswith(".in")]
    if not inputs:
        inputs = names
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    for name in inputs:
        with open(os.path.join(INPUT_DIR, name), "rb") as handle:
            data = handle.read()
        stem = name[:-3] if name.endswith(".in") else name
        out_path = os.path.join(OUTPUT_DIR, stem + ".out")
        with open(out_path, "wb") as handle:
            handle.write(solve(data))


if __name__ == "__main__":
    main()
