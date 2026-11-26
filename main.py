#!/usr/bin/env python3
"""The Funniest Sick-Day Excuse — make.fun entry (program/v1).

Writes a single original sick-day excuse line to /output/entry.txt.
The line must be 1-200 characters, one line, no trailing newline.
Stdlib only, fully deterministic.
"""

import os

LINE = (
    "My smart fridge locked me out of the kitchen for a 2am snack "
    "and is now holding my breakfast hostage until I apologise — "
    "negotiations are ongoing, and it has my eggs."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} chars, cap is 200"
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
    assert LINE.strip() == LINE, "line must not have leading/trailing whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
