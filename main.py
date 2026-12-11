#!/usr/bin/env python3
"""Write the letter entry for the make.fun bounty."""

import os
from pathlib import Path

LETTER = """Hey,
I know that sick, quiet feeling — phone glowing in the dark, thumb refreshing the chart after you bought near the top at 2 a.m., as if staring could undo it. I did the same, then felt too embarrassed to tell anyone.

The one lesson I kept: only risk money you can watch fall and still sleep. If a drop can steal your rest, you bought too much — not because you're weak, but because no coin is worth your peace.

This was a beginner's mistake, not a verdict on you. Rest tonight; learn slowly tomorrow. You can survive this, and one day you'll tell it as the night you got steadier.

I'm here. You're not doing this alone.
— Your friend"""


def main() -> None:
    if not (1 <= len(LETTER) <= 700):
        raise ValueError(f"entry must be 1-700 characters, got {len(LETTER)}")
    if not LETTER.strip() or LETTER != LETTER.strip():
        raise ValueError("entry must be non-whitespace with no surrounding whitespace")

    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(LETTER, encoding="utf-8")
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
