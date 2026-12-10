#!/usr/bin/env python3
"""The Funniest One-Line Excuse for Being Late.

Writes exactly one line (max 120 characters) to /output/entry.txt.
Python standard library only.

How the joke is built, in three beats:
1. Setup -- a mundane apology ("Sorry I'm late") plus a plausible
   culprit: a toddler, the universal agent of household chaos.
2. Escalation -- the keys are not merely lost but hidden in the
   toilet and flushed twice, so recovery is hopeless and the
   lateness is clearly not the speaker's fault.
3. Punchline -- the toddler waves goodbye to the evidence, treating
   the crime scene like a cheerful farewell and giving the excuse
   its memorable final image.
"""

from pathlib import Path

MAX_LINE_LENGTH = 120
OUTPUT_PATH = Path("/output/entry.txt")

LINE = (
    "Sorry I'm late \u2014 my toddler hid my keys in the toilet, "
    "flushed twice, and waved goodbye to the evidence."
)


def validate(line: str) -> None:
    """Guard the contest rules: a single line within the length cap."""
    assert "\n" not in line and "\r" not in line
    assert len(line) <= MAX_LINE_LENGTH, len(line)


def main() -> None:
    validate(LINE)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
