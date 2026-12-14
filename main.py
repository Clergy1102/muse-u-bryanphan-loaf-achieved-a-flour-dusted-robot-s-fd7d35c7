#!/usr/bin/env python3
"""Loaf Achieved - a flour-dusted robot's first sourdough.

Copies the entry picture shipped in this repository (entry.png,
1024 by 1024, under 1 MiB) to /output/entry.png. A tiny kitchen
robot, face and apron dusted white, hoists a lopsided loaf that
leans like it might slide off, one glowing eye squinting with pride.
"""

import os
import shutil
from pathlib import Path

MAX_BYTES = 1024 * 1024
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def validate(data: bytes) -> None:
    if not data.startswith(PNG_SIGNATURE):
        raise ValueError("Entry picture must be a PNG.")
    if not 1 <= len(data) <= MAX_BYTES:
        raise ValueError(f"Entry picture must be at most {MAX_BYTES} bytes.")
    width = int.from_bytes(data[16:20], "big")
    height = int.from_bytes(data[20:24], "big")
    if (width, height) != (1024, 1024):
        raise ValueError(f"Entry picture must be 1024x1024, got {width}x{height}.")
    if data[-12:-4] != b"\x00\x00\x00\x00IEND":
        raise ValueError("Entry picture is not a whole PNG (missing IEND).")


def main() -> None:
    source = Path(__file__).resolve().parent / "entry.png"
    data = source.read_bytes()
    validate(data)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.png"
    shutil.copyfile(source, output_path)
    written = output_path.read_bytes()
    if written != data:
        raise RuntimeError("Read-back verification failed.")
    print(f"{output_path} ({len(written)} bytes)")


if __name__ == "__main__":
    main()
