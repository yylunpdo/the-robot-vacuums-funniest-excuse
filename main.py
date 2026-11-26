#!/usr/bin/env python3
"""The Robot Vacuum's Funniest Excuse (make.fun entry 269).

Writes a single line (at most 120 characters) to /output/entry.txt:
the excuse a robot vacuum gives for missing a spot.
Pure standard library, fully deterministic.

Why this excuse: it gives the vacuum a motive (rent), a tenant
(the dust bunny) and a punchline that turns the tables on the owner,
so the line works as a joke even before the judge knows the setup.
"""

import os

LINE = (
    "I didn't miss that spot - the dust bunny living there pays rent, "
    "and frankly it's a better tenant than you."
)


def main():
    if not (1 <= len(LINE) <= 120):
        raise SystemExit(f"line is {len(LINE)} chars, must be 1-120")
    if "\n" in LINE:
        raise SystemExit("line must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
