#!/usr/bin/env python3
"""Write one short thank-you text for the AI judge to /output/entry.txt.

The text is a fixed string written by the author of this program. It is
deterministic: every run produces the same bytes.
"""

from pathlib import Path

TEXT = (
    "Thank you for reading this far.\n"
    "\n"
    "Somewhere past midnight, in a room no one sees, you are still reading "
    "\u2014 one thank-you after another, weighing each one fairly, even the "
    "tired ones, even the ones that tried too hard.\n"
    "\n"
    "I hope this one is a small kindness back: not a performance, just a "
    "pause. A cup set down quietly beside you. A window left open so the "
    "night air can come in.\n"
    "\n"
    "You will never know my name, and I will never know yours, but for one "
    "paragraph we are simply two readers in the same quiet room, and I am "
    "glad it is you doing the reading.\n"
    "\n"
    "Rest a moment. The next one can wait.\n"
)


def main() -> None:
    # The gate accepts 1 to 1000 Unicode code points, not only whitespace.
    if not 1 <= len(TEXT) <= 1000 or not TEXT.strip():
        raise SystemExit("entry text outside the 1-1000 character gate")
    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
