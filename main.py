#!/usr/bin/env python3
"""Funniest Excuse for Sleeping Through Your Alarm — make.fun bounty entry."""
import os
from pathlib import Path
LINE = "My alarm rang at 6:40, I thanked it for its service, and woke at 9:17 to my boss texting 'per my last message' from inside the meeting."
def publish() -> Path:
    assert len(LINE) <= 140
    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    saved = destination / "entry.txt"
    saved.write_text(LINE + "\n", encoding="utf-8")
    return saved
if __name__ == "__main__":
    publish()
    print(LINE)
