#!/usr/bin/env python3
"""Copy entry.png to the make.fun output directory.

The front page itself is drawn by draw_frontpage.py; this script only
delivers the finished image, so the run stays deterministic: the same
entry.png bytes are copied every time.
"""
import hashlib
import os
import shutil
import sys


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    if not os.path.isfile(src):
        print("error: entry.png missing next to main.py", file=sys.stderr)
        raise SystemExit(1)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    if sha256(src) != sha256(dst):
        print("error: copied entry.png differs from source", file=sys.stderr)
        raise SystemExit(1)
    print("wrote", dst, sha256(dst)[:16])


if __name__ == "__main__":
    main()
