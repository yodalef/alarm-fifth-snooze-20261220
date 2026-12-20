"""Entry program for the fifth-snooze alarm clock one-liner.

The clock has watched five snoozes go by. Rather than another generic
wake-up shout, it reports what it actually saw this morning: a single
foot venturing out, meeting the cold floor, and thinking better of it.
"""

import os
from pathlib import Path

# The gate allows at most 139 characters on a single line.
CHARACTER_CAP = 139

# Deadpan field report from the nightstand, fifth snooze edition.
# The comedy sits in the tiny expedition: one foot scouts the cold
# floor, lodges a formal complaint, and withdraws to the blanket,
# while the meeting the owner is dodging gets the last word.
CLOCKS_TEXT = (
    "Five snoozes: one brave foot touched the cold floor, filed a "
    "complaint, and retreated under the blanket. Your 9 a.m. meeting says hi."
)


def deliver() -> None:
    """Check the line fits the gate, then write it where the judge looks."""
    if "\n" in CLOCKS_TEXT:
        raise ValueError("entry must stay on one line")
    if not 1 <= len(CLOCKS_TEXT) <= CHARACTER_CAP:
        raise ValueError(f"entry is {len(CLOCKS_TEXT)} chars, cap is {CHARACTER_CAP}")

    destination = Path(os.environ.get("OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(CLOCKS_TEXT, encoding="utf-8")
    print(f"wrote {len(CLOCKS_TEXT)} characters")


if __name__ == "__main__":
    deliver()
