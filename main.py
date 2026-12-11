"""Write the one-line BTC tomorrow close call for the make.fun bounty.

Deterministic, standard library only: no network, no files read, no clock.
Writes exactly one line of 108 characters to <output>/entry.txt with no
trailing newline.
"""

import os
from pathlib import Path

LINE = (
    "BTC closes tomorrow at $45,400 as spot ETF outflows accelerate after "
    "November CPI printed 3.7% year on year."
)

# The sealed gate accepts 1 to 160 characters. Fail loudly here rather
# than shipping a line the gate would refuse.
if not 1 <= len(LINE) <= 160:
    raise ValueError(f"entry line is {len(LINE)} characters, must be 1-160")


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
