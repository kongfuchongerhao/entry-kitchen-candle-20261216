#!/usr/bin/env python3
"""Emit a kitchen candle recipe card as entry.txt.

The bounty asks for a short DIY scented-candle recipe inspired by
Mahogany Teakwood, built only from its public notes (rich mahogany,
black teakwood, dark oak, frosted lavender), within 1000 characters.
This program stores that card, checks the length window, prints it,
and writes entry.txt into $MAKEFUN_OUTPUT_DIR (default /output).
"""

from __future__ import annotations

import os
import sys
from pathlib import Path

# One source line per output line, so the length check below counts
# exactly what gets joined and written. Amounts are weighable on a
# 0.1 g kitchen scale and add up: 200 g wax + 16 g fragrance = 216 g,
# and the four-note blend below sums to that same 16.0 g.
RECIPE_LINES = (
    "KITCHEN CANDLE - inspired by Mahogany Teakwood (original blend, public notes only)",
    "One 216 g candle, 75 mm amber jar.",
    "Blend (16.0 g fragrance oils): rich mahogany 5.6 g, black teakwood 4.8 g, dark oak 3.2 g, frosted lavender 2.4 g. Wood first; lavender lifts cooking smells, never sweet.",
    "You need: soy-coconut wax 200 g (8% fragrance load), CDN-12 wick, thermometer, 0.1 g scale, double boiler.",
    "1. Stick the wick dead-center; warm the jar so wax grips the glass.",
    "2. Melt wax in the double boiler to 75C, never over direct heat.",
    "3. Off heat at 65C, stir in the 16.0 g blend slowly for 2 minutes so it binds, not sweats out.",
    "4. Pour at 55C in one slow stream, tap out bubbles, center the wick, leave untouched to set.",
    "Cure 10 days; trim wick to 5 mm; first burn 2-3 hours until the melt pool reaches the glass. Light 20 minutes before cooking.",
    "Safety: heatproof surface, never unattended or in a draft, max 4 hours a burn, stop for good at 10 mm of wax left.",
)

MIN_CHARS = 1
MAX_CHARS = 1000


def build_entry() -> str:
    """Join the stored lines into the final entry text."""
    return "\n".join(RECIPE_LINES)


def validate(entry: str) -> int:
    """Return the character count, raising if outside the window.

    Beyond length, guard the parts the brief asks for: the four
    public notes, wax and fragrance grams, a wick size, the melt /
    mix / pour steps, a curing time and a burn-safety note.
    """
    size = len(entry)
    if not entry.strip() or size < MIN_CHARS or size > MAX_CHARS:
        raise ValueError(
            "entry length %d is outside %d-%d characters"
            % (size, MIN_CHARS, MAX_CHARS)
        )
    required = (
        "rich mahogany 5.6 g",
        "black teakwood 4.8 g",
        "dark oak 3.2 g",
        "frosted lavender 2.4 g",
        "wax 200 g",
        "CDN-12 wick",
        "Cure 10 days",
        "Safety:",
    )
    missing = [marker for marker in required if marker not in entry]
    if missing:
        raise ValueError("entry is missing required parts: %r" % (missing,))
    return size


def output_path() -> Path:
    """Work out where entry.txt belongs, creating the folder."""
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    folder.mkdir(parents=True, exist_ok=True)
    return folder / "entry.txt"


def run() -> int:
    entry = build_entry()
    size = validate(entry)
    destination = output_path()
    destination.write_text(entry + "\n", encoding="utf-8")
    sys.stdout.write(entry + "\n")
    sys.stdout.write("\n[%d characters -> %s]\n" % (size, destination))
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
