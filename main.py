#!/usr/bin/env python3
"""Funniest One-Line Excuse for Being Late (make.fun).

Writes a single original excuse, at most 200 characters, to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set, for
local testing). Standard library only; deterministic: every run
writes the exact same bytes.
"""

import os
from pathlib import Path

LINE = "Sorry I'm late \u2014 I held a meeting with myself about coming, and I lost the vote 1-0."


def output_path() -> Path:
    base = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(base) / "entry.txt"


def verify_output(path: Path) -> None:
    """Re-read the written bytes and enforce the competition gate."""
    raw = path.read_bytes()
    text = raw.decode("utf-8")
    assert 1 <= len(text) <= 200, f"length {len(text)} outside 1-200"
    assert "\n" not in text, "must be a single line"
    assert "  " not in text, "no double spaces"
    assert text == text.strip(), "no leading/trailing whitespace"
    assert text.endswith("1-0."), "punchline must land last"


def main() -> None:
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(LINE, encoding="utf-8")
    verify_output(path)


if __name__ == "__main__":
    main()
