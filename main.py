#!/usr/bin/env python3
"""One Line, Real Pain: Deploying on a Friday.

Writes a single original one-liner about a Friday deploy to
/output/entry.txt, within the competition's 140-character cap.
"""

import os
from pathlib import Path

# The twist is the calendar collapsing: trying to beat Monday only
# summons it early, pager in hand, into the middle of the weekend.
LINE = (
    "I deployed Friday to get ahead of Monday; Monday took the hint "
    "and showed up Saturday at 3 a.m., holding my pager."
)


def output_path() -> Path:
    """Return the entry file, honouring a local output-dir override."""
    directory = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    return directory / "entry.txt"


def main() -> None:
    line = LINE.strip()
    assert 1 <= len(line) <= 140, f"line is {len(line)} chars, must be 1-140"
    assert "\n" not in line, "entry must be a single line"
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(line + "\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
