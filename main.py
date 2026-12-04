#!/usr/bin/env python3
"""news-image-20261203 entrypoint: copy the pre-rendered entry.png to the
output directory. Stdlib only - the image is rendered at build time by
build_image.py; nothing here imports Pillow or any third-party package.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SRC, dest)
    return dest


if __name__ == "__main__":
    main()
