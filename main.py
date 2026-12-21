#!/usr/bin/env python3
"""The excuse, muttered half asleep to the boss, printed and saved as entry.txt.

The excuse: the alarm rang at 6:40, got thanked for its service, and the
sleeper woke at 9:17 to the boss texting from inside the meeting.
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
