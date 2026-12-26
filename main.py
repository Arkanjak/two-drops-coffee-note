"""Write the passive-aggressive coffee machine note to entry.txt."""

import os
from pathlib import Path

NOTE = (
    "Amazing — two drops, perfectly preserved. "
    "If you finish the coffee, please brew more. "
    "This pot is not a museum exhibit."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(NOTE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
