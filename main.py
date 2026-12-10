#!/usr/bin/env python3
"""Moon's Review of Earth — deterministic one-line entry writer.

Writes exactly one line (the champion review) to /output/entry.txt.
No network, no randomness, no LLM calls, no stdout output.
The champion line is 129 characters, one sentence, ASCII only.
"""
import os

ENTRY = "Four billion years as their landlord, pulling the tides and steadying the tilt, and the rent is still four billion years overdue."
# The champion line is frozen at this exact byte count; any drift means it was altered.
EXPECTED_CHAMPION_LENGTH = 129


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    os.makedirs(out_dir, exist_ok=True)
    data = ENTRY.encode("utf-8")
    assert len(data) == EXPECTED_CHAMPION_LENGTH, "champion line no longer matches its frozen length"
    assert 1 <= len(data) <= 140, "entry must be 1-140 bytes"
    assert ENTRY == ENTRY.strip(), "no leading/trailing whitespace"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "single line only"
    assert all(ord(ch) < 128 for ch in ENTRY), "ASCII only"
    with open(path, "wb") as f:
        f.write(data)
    with open(path, "rb") as f:
        back = f.read()
    assert back == data, "read-back mismatch"


if __name__ == "__main__":
    main()
