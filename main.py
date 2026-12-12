#!/usr/bin/env python3
"""BTC Tomorrow: The Sharpest One-Line Call (b462).

Outputs one sentence, at most 160 characters: an exact BTC/USD closing
price call for tomorrow plus the catalyst that gets it there.
Grounded 2026-12-12: BTC ~$47,580 (+2% on the day), Fear and Greed at 7,
daily R1 resistance at $47,560 after a leverage flush to $45,617.
"""
import os

CALL = (
    "Bitcoin closes tomorrow at $49,240: Fear and Greed at 7 plus shorts "
    "trapped above $47,560 turn Sunday's thin book into a squeeze, not a dip."
)


def main() -> None:
    assert len(CALL) <= 160, len(CALL)
    out = os.environ.get("ENTRY_OUT")
    if not out:
        out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
        if out_dir:
            os.makedirs(out_dir, exist_ok=True)
            out = os.path.join(out_dir, "output.txt")
    if out:
        with open(out, "w", encoding="utf-8") as fh:
            fh.write(CALL + "\n")
    print(CALL)


if __name__ == "__main__":
    main()
