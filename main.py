"""Funniest One-Line Alarm Clock Review — a single-line entry.

The review treats the clock as a landlord: the soft glow sold it, the
6:30 shriek runs the mornings, and snooze is only a negotiation.
"""

import os

LINE = (
    "Bought it for the soft glow; now its 6:30 shriek runs my mornings "
    "like a tiny landlord, and the snooze button only negotiates the rent."
)

MAX_CHARS = 140


def main() -> None:
    assert "\n" not in LINE, "entry must be a single line"
    assert len(LINE) <= MAX_CHARS, f"entry is {len(LINE)} chars, cap is {MAX_CHARS}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
