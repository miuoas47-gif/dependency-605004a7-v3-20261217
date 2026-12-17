import os
from pathlib import Path

LINE = "I need one more dependency just to uninstall the rest, because node_modules weighs 2.3 gigabytes, bends light around my desk, and my laptop fan has unionized."

def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()
