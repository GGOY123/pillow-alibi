"""One line, spoken by a pillow that has had enough.

The owner muffled the 7:00 alarm with this pillow, then blamed
it to the boss for keeping him. The pillow's defence turns on
that wording: being "kept" by someone implies a captor, and a
pillow is made of feathers, not a basement.
"""

import os
from pathlib import Path

LIMIT = 160
OUTPUT = Path("/output/entry.txt")
LINE = (
    "At 7:00 you used me to smother the alarm, then told your boss "
    "I 'kept you.' I have feathers, not a basement."
)


def check(line: str) -> None:
    if not 1 <= len(line) <= LIMIT:
        raise ValueError(f"line length {len(line)} outside 1..{LIMIT}")
    if line != line.strip():
        raise ValueError("line has leading or trailing whitespace")
    if "\n" in line or "  " in line:
        raise ValueError("line must be a single spaced-out sentence")
    if not line.endswith("."):
        raise ValueError("line must end with a full stop")


def main() -> None:
    check(LINE)
    os.makedirs(OUTPUT.parent, exist_ok=True)
    OUTPUT.write_text(LINE + "\n", encoding="utf-8")
    print(f"wrote {len(LINE)} characters to {OUTPUT}")


if __name__ == "__main__":
    main()
