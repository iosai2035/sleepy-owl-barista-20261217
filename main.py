#!/usr/bin/env python3
"""Deliver the sleepy owl barista image for make.fun program/v1.

Validates the shipped entry.png (PNG signature, IHDR dimensions
1024x1024, size at most 1 MiB), copies it byte-for-byte to
$MAKEFUN_OUTPUT_DIR/entry.png (default /output/entry.png), then
verifies the copy by size and SHA-256. Standard library only,
no network.
"""

import hashlib
import os
import struct
import sys
from pathlib import Path

EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024
MAX_BYTES = 1024 * 1024  # 1 MiB
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def fail(message):
    print(f"error: {message}", file=sys.stderr)
    return 1


def png_dimensions(data):
    """Return (width, height) from a CRC-valid IHDR, or None if invalid.

    Beyond the signature this checks the first chunk really is a
    13-byte IHDR whose stored CRC-32 matches its type+payload, and
    that the file ends with the standard IEND trailer — cheap guards
    against a truncated or corrupted shipped image.
    """
    import zlib

    if len(data) < 45 or not data.startswith(PNG_SIGNATURE):
        return None
    ihdr_length = struct.unpack(">I", data[8:12])[0]
    if data[12:16] != b"IHDR" or ihdr_length != 13:
        return None
    stored_crc = struct.unpack(">I", data[29:33])[0]
    if zlib.crc32(data[12:29]) & 0xFFFFFFFF != stored_crc:
        return None
    if not data.endswith(b"\x00\x00\x00\x00IEND\xaeB`\x82"):
        return None
    width, height = struct.unpack(">II", data[16:24])
    return width, height


def main():
    here = Path(__file__).resolve().parent
    source = here / "entry.png"
    if not source.is_file():
        return fail(f"missing shipped image: {source}")

    data = source.read_bytes()
    if len(data) > MAX_BYTES:
        return fail(f"entry.png is {len(data)} bytes, over the 1 MiB cap")
    if not data.startswith(PNG_SIGNATURE):
        return fail("entry.png does not start with the PNG signature")
    dims = png_dimensions(data)
    if dims is None:
        return fail("entry.png has no readable IHDR chunk")
    if dims != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
        return fail(f"entry.png is {dims[0]}x{dims[1]}, expected 1024x1024")

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    destination = output_dir / "entry.png"
    destination.write_bytes(data)

    copied = destination.read_bytes()
    source_hash = hashlib.sha256(data).hexdigest()
    copy_hash = hashlib.sha256(copied).hexdigest()
    if len(copied) != len(data) or copy_hash != source_hash:
        return fail("copied entry.png does not match the shipped image")

    print(f"entry.png: {dims[0]}x{dims[1]}")
    print(f"bytes: {len(data)}")
    print(f"sha256: {source_hash}")
    print(f"written: {destination}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
