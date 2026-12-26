#!/usr/bin/env python3
"""Late Again: The One-Line Excuse Contest - one-liner for the make.fun bounty.

Late excuse: GPS and I had a disagreement, it rerouted through my excuses.
"""
import os
from pathlib import Path

LINE = "Sorry I'm late: my GPS and I had a disagreement, so it rerouted me through every excuse I've ever used."
LIMIT = 160


def emit() -> str:
    assert 1 <= len(LINE) <= LIMIT, len(LINE)
    assert "\n" not in LINE
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    return LINE


if __name__ == "__main__":
    print(emit())
