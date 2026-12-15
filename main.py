"""Missed the 9 AM Call? Best One-Line Excuse Wins.

A make.fun program/v1 entry: writes one short excuse for missing a
9 AM call to the harness output directory as entry.txt.
"""

import os

# The excuse is assembled from its beats so the wording stays easy
# to tune: the apology anchor, the morning mishap, and the punch.
APOLOGY = "Sorry I missed the 9"
MISHAP = "the shower went ice-cold mid-shampoo"
PUNCH = "so I rinsed my hair in the kitchen sink like a raccoon"


def build_excuse():
    """Join the three beats into the single submitted line."""
    return f"{APOLOGY} — {MISHAP}, {PUNCH}."


def main():
    excuse = build_excuse()
    # The gate accepts 1 to 120 UTF-8 characters, not only white
    # space; fail loudly in development rather than ship a line
    # the scorer would refuse. One line only: no stray newlines.
    if not excuse.strip() or "\n" in excuse or len(excuse) > 120:
        raise ValueError(f"excuse fails the gate: {len(excuse)} chars")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(excuse)


if __name__ == "__main__":
    main()
