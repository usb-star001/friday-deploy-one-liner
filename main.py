"""Write the entry line for the Friday-deploy one-liner bounty.

The program writes one text to /output/entry.txt: a single funny line
about deploying code on a Friday, at most 140 characters.
"""

import os

LINE = (
    "Deployed to 1% Friday to be safe; the 1% was our biggest customer, "
    "who now knows my name, my manager's, and our rollback ETA."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, "entry line must be 1 to 140 characters"
    assert LINE.strip(), "entry line must not be only white space"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
