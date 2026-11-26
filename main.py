#!/usr/bin/env python3
"""Office Artifacts: write one museum placard line to /output/entry.txt.

The placard catalogues an ordinary office sticky note as a sacred tablet
of the god TODO. It follows the catalogue format -- name, date, material,
donor -- and then confidently misreads the object's purpose: the priests
stuck it to the wall and never read it again.
"""

import os

ENTRY = (
    "Sacred Tablet of the God TODO, c. 2019, adhesive paper. "
    "Gift of the Department of Urgent Things. "
    "Priests stuck it to walls; none ever read it again."
)


def main() -> None:
    # The sealed gate accepts only a single line of 1-180 characters:
    # refuse to write anything that would fail it.
    if not 1 <= len(ENTRY) <= 180 or "\n" in ENTRY:
        raise ValueError(f"entry is {len(ENTRY)} chars; must be 1-180, one line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # The grader collects outputs as another user: keep the file readable.
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
