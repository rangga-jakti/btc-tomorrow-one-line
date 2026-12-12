"""BTC tomorrow close call, one line, 126 characters.

Writes the entry line to entry.txt inside MAKEFUN_OUTPUT_DIR
(or /output when the variable is unset), with no trailing newline.
"""

import os
from pathlib import Path

LINE = (
    "Long-gamma dealers buy every dip under the $104k call wall and sell "
    "every rip; spot pins at $104,250 into the 00:00 UTC close."
)

if not 1 <= len(LINE) <= 160:
    raise ValueError(f"entry line is {len(LINE)} characters, must be 1-160")


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
