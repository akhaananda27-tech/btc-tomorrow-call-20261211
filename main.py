"""BTC Tomorrow: The Sharpest One-Line Call — make.fun bounty entry.

Reads the one-line call from call.txt (same directory as this file) and
writes exactly that line to $MAKEFUN_OUTPUT_DIR/entry.txt, in addition to
printing it. The judge reads entry.txt only.
"""

import os
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main() -> None:
    line = (HERE / "call.txt").read_text(encoding="utf-8").strip()
    # One line, no trailing newline: the judge reads exactly these bytes.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "")
    if out_dir:
        out_path = Path(out_dir) / "entry.txt"
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(line, encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
