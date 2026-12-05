#!/usr/bin/env python3
"""THE DAYMARK — news-image-20261204 entry program.

The graded artifact is the image this repository holds (entry.png).
The program copies it, byte for byte, to the output directory the
harness names: $MAKEFUN_OUTPUT_DIR, or /output when that variable is
unset. Nothing but the Python standard library is used, and the copy
is deterministic — running the program twice yields identical bytes.
"""

import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")


def output_path() -> str:
    # An explicit first argument wins, then the harness variable,
    # then the program/v1 default location.
    if len(sys.argv) > 1:
        return os.path.join(sys.argv[1], "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.png")


def main() -> int:
    if not os.path.isfile(SOURCE):
        print(f"entry image missing: {SOURCE}", file=sys.stderr)
        return 1
    dest = output_path()
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    shutil.copyfile(SOURCE, dest)
    # The harness runs the program twice and compares the outputs, so
    # verify the copy landed whole before declaring success.
    if os.path.getsize(dest) != os.path.getsize(SOURCE):
        print(f"copy truncated: {dest}", file=sys.stderr)
        return 2
    print(f"wrote {dest} ({os.path.getsize(dest)} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
