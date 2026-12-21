#!/usr/bin/env python3
"""A one-line excuse for sleeping through the alarm, saved as entry.txt.

The entry: an alarm thanked for its service, and a boss already
texting from inside the meeting at 9:17.
"""
import os
from pathlib import Path

LINE = (
    "My alarm rang at 6:40, I thanked it for its service, and woke at 9:17 to my boss "
    "texting 'per my last message' from inside the meeting."
)
CAP = 140


def entry_text() -> str:
    """Return the one line, checked against the bounty cap."""
    assert len(LINE) <= CAP, "one short line, no more"
    assert "\n" not in LINE, "exactly one line"
    return LINE


def publish() -> Path:
    """Write the line to entry.txt in the output directory."""
    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    saved = destination / "entry.txt"
    saved.write_text(entry_text() + "\n", encoding="utf-8")
    return saved


if __name__ == "__main__":
    publish()
    print(entry_text())
