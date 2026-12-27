#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""The Funniest One-Line Excuse Your Coffee Machine Gave for Being
Slow on Monday (remake entry).

Deterministic program/v1 text entry: writes one funny line, in the
coffee machine's own voice, blaming its Monday-morning slowness on
the drinker's own motivation, one resentful drip at a time, to
$MAKEFUN_OUTPUT_DIR/entry.txt (fallback: /output/entry.txt).
Standard library only; no randomness, no input, no network.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "I'm not slow, I'm just mirroring your Monday motivation one "
    "resentful drip at a time, and frankly neither of us should "
    "be awake yet."
)

MAX_CHARS = 160


def validate(entry: str) -> None:
    """Fail loudly if the entry ever drifts from the spec."""
    if not entry or entry != entry.strip():
        raise ValueError("entry must be non-empty with no surrounding whitespace")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be exactly one line")
    if len(entry) > MAX_CHARS:
        raise ValueError(f"entry is {len(entry)} chars, limit is {MAX_CHARS}")
    if not entry.isascii():
        raise ValueError("entry must be plain ASCII for a clean read-aloud")
    if not entry.endswith(".") or entry.count(".") != 1:
        raise ValueError("entry must be a single sentence ending in one period")
    if "!" in entry or "?" in entry:
        raise ValueError("entry must be a single declarative sentence")
    # Machine-voice anchors: denial, mirror gag, Monday, drip, awake.
    for anchor in (
        "I'm not slow",
        "mirroring your Monday motivation",
        "resentful drip",
        "neither of us should be awake yet",
    ):
        if anchor not in entry:
            raise ValueError(f"entry is missing required anchor: {anchor}")


def output_path() -> Path:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(out_dir) / "entry.txt"


def main() -> int:
    validate(ENTRY)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY + "\n", encoding="utf-8", newline="\n")
    print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
