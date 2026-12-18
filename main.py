"""Houseplant complaint: a breakup text after seven dry days."""

import os
from pathlib import Path

ENTRY = (
    "Seven days dry, so I left you for the cactus. "
    "He's prickly, but at least he's emotionally and hydrologically available."
)


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
