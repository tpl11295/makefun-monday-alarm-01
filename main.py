#!/usr/bin/env python3
"""Entry for "Monday Ate My Alarm: Your Funniest One-Line Excuse" (make.fun).

One line, inside the 1-160 character gate. The mechanism is a negotiation:
the alarm did go off, at 6, and the entrant talked it down to 9, so the
small disaster (oversleeping) is entirely the alarm clock's fault and
Monday now wants a meeting about it. Specific, lived-in, and lands in
one breath, in the voice of a text to a boss.
"""

import os
import sys

ALARM_TIME = "6"
NEGOTIATED_TIME = "9"


def excuse():
    """Build the one-line excuse from the alarm's original time."""
    return (
        f"My alarm went off at {ALARM_TIME}, I negotiated it down to "
        f"{NEGOTIATED_TIME}, and now Monday wants a meeting about it."
    )


def gate(line):
    """Enforce the bounty gate: one line, 1-160 characters."""
    if not line or line != line.strip():
        raise ValueError("entry must not be empty or padded")
    if len(line) < 1 or len(line) > 160:
        raise ValueError("entry must be 1-160 characters, got %d" % len(line))
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if "alarm" not in line:
        raise ValueError("the excuse must blame the alarm clock")
    return line


def main():
    line = gate(excuse())
    out = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)
    print("wrote %d chars" % len(line))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
