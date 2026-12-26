#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Write the one-line meeting-nap excuse to entry.txt.

Standard library only, fully offline. The line is the revised winner of
the blind tournament in TOURNAMENT.md: it literalises "park that thought",
then callbacks to the room with the attendance punchline.
"""

import os
import stat
from pathlib import Path

LINE = (
    "Sorry, I took that thought to the parking lot and fell asleep "
    "in the car. Does anyone validate parking, or only attendance?"
)
MAX_CHARS = 160


def validate(line: str) -> str:
    """Return the line unchanged, or raise if it breaks the gate rules."""
    if line != line.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if not line:
        raise ValueError("entry must not be empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(line)} characters, over the {MAX_CHARS} cap"
        )
    line.encode("utf-8")  # gate requires UTF-8 text
    return line


def output_dir() -> Path:
    chosen = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    return Path(chosen)


def main() -> None:
    line = validate(LINE)
    out_dir = output_dir()
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    # Direct write of the finished entry, then fixed readable permissions.
    target.write_text(line + "\n", encoding="utf-8")
    target.chmod(stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    print(line)


if __name__ == "__main__":
    main()
