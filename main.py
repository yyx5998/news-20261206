#!/usr/bin/env python3
"""Publish the 6 December 2026 front page.

Copies entry.png (drawn by build_image.py) to /output/entry.png,
verifying the PNG signature before copying and the sha256 of the
written file afterwards. Exits non-zero on any mismatch.
"""
import hashlib
import os
import shutil
import struct
import sys

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
WANT_WIDTH, WANT_HEIGHT = 1024, 1024


def sha256_of(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def check_png(path):
    """The first eight bytes of a PNG file are its fixed signature."""
    with open(path, "rb") as f:
        head = f.read(8)
    if head != PNG_SIGNATURE:
        raise ValueError("not a PNG file: bad signature")


def check_dimensions(path):
    """Read the IHDR chunk and require a 1024x1024 image.

    After the 8-byte signature, a PNG starts with a 4-byte chunk length,
    the 4-byte chunk type 'IHDR', then width and height as 4-byte
    big-endian integers. Returns the (width, height) found.
    """
    with open(path, "rb") as f:
        data = f.read(33)
    if len(data) < 33 or data[12:16] != b"IHDR":
        raise ValueError("not a PNG file: missing IHDR chunk")
    width, height = struct.unpack(">II", data[16:24])
    if (width, height) != (WANT_WIDTH, WANT_HEIGHT):
        raise ValueError(
            "wrong image size: %dx%d, want %dx%d"
            % (width, height, WANT_WIDTH, WANT_HEIGHT))
    return width, height


def publish():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    check_png(SRC)
    width, height = check_dimensions(SRC)
    want = sha256_of(SRC)
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SRC, dst)
    got = sha256_of(dst)
    if got != want:
        raise ValueError("copied file sha256 mismatch: %s != %s" % (got, want))
    print("entry.png published: %dx%d, sha256 %s" % (width, height, got))
    return 0


if __name__ == "__main__":
    sys.exit(publish())
