#!/usr/bin/env python3
"""Restart Required to Update: The Honest One-Line Popup.

Writes the winning popup line (140 chars, one line) to /output/entry.txt.
The line is the popup itself: a brutally honest restart notice that lands
in the worst possible moment, a screen already shared with 40 people.
"""
import os
from pathlib import Path

ENTRY = "Restart required to install updates. Your screen is already shared with 40 people, and the update has waited all week for this exact second."

def main():
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")

if __name__ == "__main__":
    main()
