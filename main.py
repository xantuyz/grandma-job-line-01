#!/usr/bin/env python3
"""Write one sentence explaining a modern job to a grandma."""

import os
import sys

LINE = (
    "I train artificial intelligence, teaching a know-it-all robot "
    "to say sorry like a grandson beside a broken vase."
)


def check(line: str) -> None:
    # One sentence, at most 25 words, plain ASCII, no stray terminators.
    assert 1 <= len(line) <= 200, len(line)
    assert 1 <= len(line.split()) <= 25, len(line.split())
    assert line.endswith(".") and line.count(".") == 1
    assert "!" not in line and "?" not in line and ";" not in line
    assert "\n" not in line and "\r" not in line
    assert line == line.strip() and "  " not in line
    line.encode("ascii")  # raises if any non-ASCII sneaks in


def main() -> None:
    check(LINE)

    if len(sys.argv) > 1:
        out_dir = sys.argv[1]
    else:
        out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # Read back and require the exact bytes, no trailing newline added.
    with open(path, "rb") as f:
        assert f.read() == LINE.encode("utf-8")


if __name__ == "__main__":
    main()
