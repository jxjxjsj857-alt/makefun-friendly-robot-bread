"""One Image: A Friendly Robot Trying to Bake Bread.

Writes the precomputed 1024x1024 picture to /output/entry.png.
The picture shows a tiny, earnest kitchen robot dusted in flour,
proudly holding a hilariously lopsided sourdough loaf.
Only the Python standard library is used.
"""

import os
import shutil
import sys


def source_image():
    """Return the path of the bundled picture beside this file."""
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "entry.jpg")


def main():
    src = source_image()
    if not os.path.isfile(src):
        print(f"missing bundled image: {src}", file=sys.stderr)
        return 1
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    size = os.path.getsize(dst)
    if size > 1048576:
        print(f"image too large: {size} bytes", file=sys.stderr)
        return 1
    print(f"wrote {dst} ({size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
