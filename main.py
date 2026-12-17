#!/usr/bin/env python3
"""Entry: The Heart Is Sleepy Too.

Validates the bundled entry.png (PNG signature, IHDR dimensions,
size limit) and copies it to /output/entry.png.
Standard library only.
"""

import binascii
import os
import shutil
import struct
import sys

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024
MAX_BYTES = 1048576  # 1 MiB


def validate_png(path):
    """Raise ValueError unless path is a 1024x1024 PNG of <= 1 MiB."""
    size = os.path.getsize(path)
    if size == 0 or size > MAX_BYTES:
        raise ValueError(f"entry.png size {size} outside 1..{MAX_BYTES} bytes")
    with open(path, "rb") as fh:
        header = fh.read(33)
    if len(header) < 33 or not header.startswith(PNG_SIGNATURE):
        raise ValueError("entry.png is missing the PNG signature")
    ihdr_len = struct.unpack(">I", header[8:12])[0]
    ihdr_type = header[12:16]
    if ihdr_type != b"IHDR" or ihdr_len != 13:
        raise ValueError("entry.png first chunk is not a 13-byte IHDR")
    stored_crc = struct.unpack(">I", header[29:33])[0]
    actual_crc = binascii.crc32(header[12:29]) & 0xFFFFFFFF
    if stored_crc != actual_crc:
        raise ValueError("entry.png IHDR CRC mismatch (corrupt header)")
    width, height = struct.unpack(">II", header[16:24])
    if (width, height) != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
        raise ValueError(
            f"entry.png is {width}x{height}, expected "
            f"{EXPECTED_WIDTH}x{EXPECTED_HEIGHT}"
        )
    return size, width, height


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    size, width, height = validate_png(src)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    if os.path.getsize(dst) != size:
        raise ValueError("copied /output/entry.png size does not match source")
    print(f"wrote {dst}: {width}x{height} PNG, {size} bytes")
    return 0


if __name__ == "__main__":
    sys.exit(main())
