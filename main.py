#!/usr/bin/env python3
"""make.fun entry: Restart Required to Update — The Honest One-Line Popup.

Writes a single brutally honest "Restart Required to Install Updates"
popup line to /output/entry.txt. Standard library only, fully
deterministic: the same line on every run.
"""

import os

LINE = (
    "Restart required to install updates. We waited 3 weeks to pick this "
    "exact moment: 47 unsaved tabs and 'FINAL_final_v7.docx', "
    "deadline in 9 minutes. Restarting anyway."
)


def main() -> None:
    assert 1 <= len(LINE) <= 199, "line length %d out of gate" % len(LINE)
    assert LINE.strip() == LINE and "\n" not in LINE, "must be one clean line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(path, 0o644)
    if os.path.getsize(path) == 0:
        raise SystemExit("entry.txt is empty")


if __name__ == "__main__":
    main()
