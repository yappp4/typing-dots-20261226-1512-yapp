# SPDX-License-Identifier: MIT
"""Write the one-liner entry to the grader output directory."""
import os
from pathlib import Path

LINE = (
    "47 seconds of dots, then nothing: my instant noodles went soft "
    "while I rehearsed 3 replies to a message that was probably just 'k'."
)


def output_dir() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured)
    return Path(__file__).resolve().parent / "output"


def main() -> None:
    target = output_dir()
    target.mkdir(parents=True, exist_ok=True)
    entry = target / "entry.txt"
    entry.write_text(LINE + "\n", encoding="utf-8")
    entry.chmod(0o644)


if __name__ == "__main__":
    main()
