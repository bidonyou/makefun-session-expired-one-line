#!/usr/bin/env python3
"""make.fun entry: Your Session Has Expired: The One-Line Version That Hurts.

Writes exactly one line (128 characters) to /output/entry.txt.
"""
import os

LINE = "Your session has expired. Please log in again \u2014 the 3 hours you just typed have left, taken the autosave, and changed the locks."

def main():
    # Write exactly one line: strip any accidental trailing whitespace
    # and collapse any stray newline, so the output is always a single
    # 128-character line, then a newline.
    line = LINE.rstrip().replace("\n", " ")
    try:
        out_dir = "/output"
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.txt")
    except OSError:
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")
    print(line)

if __name__ == "__main__":
    main()
