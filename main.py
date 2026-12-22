#!/usr/bin/env python3
"""The Funniest One-Line Excuse Your Printer Gave for Jamming Again.

Writes the entry line to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt when that is set). The brief: exactly
one line of English, 160 characters or fewer, in the printer's own
first-person voice, excusing a jam at the worst possible moment,
judged on concrete petty detail, a convincing machine voice and a
punchline in the back half. Eight candidates were drafted in
CANDIDATES.md; the ignored low-toner light won, then was revised to
name the light, stretch the page count, and time the flight.
"""

import os
from pathlib import Path

ENTRY = (
    "You ignored my blinking low-toner light for 1,214 pages, so I "
    "saved the jam for your boarding pass, flight in 40 minutes, "
    "to finally be heard."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(ENTRY + "\n", encoding="utf-8")

    written = target.read_text(encoding="utf-8").strip()
    assert written == ENTRY
    assert "\n" not in written
    assert 1 <= len(written) <= 160, len(written)
    print(f"wrote {len(written)} characters to {target}")


if __name__ == "__main__":
    main()
