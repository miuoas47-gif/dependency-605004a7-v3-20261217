#!/usr/bin/env python3
"""Just One More Dependency — one clean sentence justifying one more dependency."""
import os
from pathlib import Path

LINE = (
    "I need one more dependency, a lockfile therapist that explains why "
    "214 packages changed overnight and gently asks which of us is "
    "actually in control."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
