#!/usr/bin/env python3
"""Miftz Aff shopfront -- make.fun program/v1 entry.

Writes the pre-rendered entry.png (600x800 portrait, kept beside this
file) to /output/entry.png. Standard library only, no network,
deterministic: the output is a byte-for-byte copy of the bundled image.
"""

import os
import shutil
import sys


def find_source():
    # Locate the bundled image beside main.py first (cwd-independent),
    # then fall back to the working directory.
    here = os.path.dirname(os.path.abspath(__file__))
    for cand in (os.path.join(here, "entry.png"), "entry.png"):
        if os.path.exists(cand):
            return cand
    return None


def main():
    src = find_source()
    if src is None:
        print("entry.png not found", file=sys.stderr)
        return 1
    for out_dir in ("/output", "output"):
        try:
            os.makedirs(out_dir, exist_ok=True)
            shutil.copyfile(src, os.path.join(out_dir, "entry.png"))
            return 0
        except OSError:
            continue
    return 1


if __name__ == "__main__":
    sys.exit(main())
