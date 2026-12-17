"""Entry for make.fun bounty: Houseplant's One-Line Complaint: Comedy Sprint.

Writes one short funny line (at most 160 characters): the text a houseplant
sends after a week without water, to entry.txt in the output directory.
"""

import os
from pathlib import Path

COMPLAINT = "Day seven without water: I have updated my will, "
BEQUEST = "and the cactus gets my sunlight."

ENTRY_TEXT = COMPLAINT + BEQUEST


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
