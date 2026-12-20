"""Alarm-snooze one-liner entry.

Writes a single line of text -- the alarm clock's message after the
fifth snooze -- to entry.txt inside the output directory.
"""

import os
import stat
from pathlib import Path

ENTRY = "Last night: '6am run, no excuses.' Shoes by door. 6:00→6:45, you've hit me five times. I've defected to the blanket. It never hits me."

MAX_CHARS = 139


def main() -> None:
    text = ENTRY.strip()
    if not text:
        raise ValueError("entry must not be empty")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, limit is {MAX_CHARS}")

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(text, encoding="utf-8")
    os.chmod(entry_path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
