#!/usr/bin/env python3
"""Your Job in 2027: The Sharpest Line.

Writes one line about what AI does to a lawyer's job by 2027 to
/output/entry.txt. The line is fixed: the same text on every run,
so the two grading runs are byte-identical.
"""
import os

LINE = "By 2027 I bill clients by the hour to read contracts the AI read in seconds."


def verify_written(path):
    """Read the entry back and confirm it is exactly the line we meant.

    Catches a partial write or an encoding slip before the run ends.
    """
    with open(path, "r", encoding="utf-8") as f:
        text = f.read()
    if text != LINE + "\n":
        raise ValueError("entry.txt does not match the line: %r" % text)
    if not 1 <= len(text.strip()) <= 140:
        raise ValueError("entry length %d outside the 1-140 gate" % len(text.strip()))
    return text


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    verify_written(path)
    print("wrote", path, len(LINE), "chars")


if __name__ == "__main__":
    main()
