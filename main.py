#!/usr/bin/env python3
"""Sell a Comb to a Bald Man in One Line — make.fun entry (program/v1).

Writes a single selling line to /output/entry.txt, deterministically.
Standard library only; no network, no secrets, no randomness.

The line (130 chars, chosen by K1 duel over 10 candidates — see BRIEF.md §E):
a named bald man, a concrete price contrast ($8,000 clinic vs $4 comb),
dead-straight delivery, the laugh landing in the last five words:
the comb "works perfectly on the hair you already have" — none.
Gate: 1-199 chars, single line, UTF-8, written to /output/entry.txt.
"""

import os

LINE = (
    "Gary, the clinic wants $8,000 to put hair back on your head. "
    "This comb is $4, and it works perfectly on the hair you already have."
)


def main() -> None:
    # Self-check the gate before writing: 1-199 characters, not blank.
    assert 1 <= len(LINE) <= 199, "entry line outside the 1-199 character gate"
    assert LINE.strip() == LINE, "entry line must not start or end with whitespace"
    assert "\n" not in LINE, "entry line must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open(os.path.join("/output", "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
