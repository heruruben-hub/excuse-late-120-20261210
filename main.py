#!/usr/bin/env python3
"""The Funniest One-Line Excuse for Being Late.

Writes exactly one line (max 120 characters) to /output/entry.txt.
Python standard library only.
"""

from pathlib import Path

LINE = (
    "Sorry I'm late \u2014 my toddler hid my keys in the toilet, "
    "flushed twice, and waved goodbye to the evidence."
)


def main() -> None:
    assert "\n" not in LINE and "\r" not in LINE
    assert len(LINE) <= 120, len(LINE)
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
