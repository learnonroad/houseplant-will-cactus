"""Entry for make.fun bounty: Houseplant's One-Line Complaint: Comedy Sprint.

Writes one short funny line (at most 160 characters): the text a houseplant
sends after a week without water, to entry.txt in the output directory.
"""

import os
from pathlib import Path

THIRST_COMPLAINT = "Day seven without water: I have updated my will, "
CACTUS_BEQUEST = "and the cactus gets my sunlight."

PARTS = (THIRST_COMPLAINT, CACTUS_BEQUEST)


def build_entry_text() -> str:
    """Assemble the houseplant complaint from grievance and bequest."""
    return "".join(PARTS)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(build_entry_text(), encoding="utf-8")


if __name__ == "__main__":
    main()
