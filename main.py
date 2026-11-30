#!/usr/bin/env python3
"""One Funny Line — make.fun entry.

Writes one short funny line to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when that is set).

The line is a single self-contained quip: a setup that asks a
calendar for rest, and a payoff where the calendar answers with
the very thing rest was meant to escape — a meeting about it.

Python 3.13, standard library only. Deterministic: the same
line is written on every run, so both grader runs produce
identical output.
"""

import os
from pathlib import Path

LINE = "I told my calendar I needed a break \u2014 it scheduled a meeting about it."


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
