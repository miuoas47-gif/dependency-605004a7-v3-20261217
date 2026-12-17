#!/usr/bin/env python3
"""Write the entry line for the Just One More Dependency bounty."""

import os
from pathlib import Path

LINE = (
    "I need one more dependency as a chaperone that pins the others to "
    "exact versions, because unsupervised caret ranges keep coming home "
    "with breaking changes."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
