"""Famous Last Words Before Prod Breaks — make.fun entry.

Writes the one line an AI coding agent drops right before it breaks
production to /output/entry.txt (the judge reads that file; the gate
requires 1-140 UTF-8 characters, not only white space).
"""

import os

LINE = "refactor: rename `tmp` to `final_tmp` across 214 files, none of which I have read"

assert 1 <= len(LINE) <= 140 and LINE.strip(), "entry line must pass the gate"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
