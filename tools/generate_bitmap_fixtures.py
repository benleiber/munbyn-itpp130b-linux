from __future__ import annotations

import argparse
import struct
import zlib
from pathlib import Path


def pack_rows(rows: list[list[bool]]) -> bytes:
    width = len(rows[0])
    width_bytes = (width + 7) // 8
    data = bytearray(width_bytes * len(rows))
    for y, row in enumerate(rows):
        if len(row) != width:
            raise ValueError("all rows must have the same width")
        for x, black in enumerate(row):
            if black:
                data[y * width_bytes + x // 8] |= 0x80 >> (x % 8)
    return bytes(data)


def write_p4(path: Path, width: int, height: int, data: bytes) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(f"P4\n{width} {height}\n".encode("ascii") + data)


def write_png_gray(path: Path, width: int, height: int, pixels: bytes) -> None:
    def chunk(kind: bytes, payload: bytes) -> bytes:
        body = kind + payload
        return struct.pack(">I", len(payload)) + body + struct.pack(">I", zlib.crc32(body) & 0xFFFFFFFF)

    raw = bytearray()
    for y in range(height):
        raw.append(0)
        raw.extend(pixels[y * width:(y + 1) * width])
    png = (
        b"\x89PNG\r\n\x1a\n"
        + chunk(b"IHDR", struct.pack(">IIBBBBB", width, height, 8, 0, 0, 0, 0))
        + chunk(b"IDAT", zlib.compress(bytes(raw)))
        + chunk(b"IEND", b"")
    )
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(png)


def bitmap_pattern_rows() -> list[list[bool]]:
    return [
        [True, False, True, False, True, False, True, False, True, False, True, False, True, False, True, False, True],
        [False, True, False, True, False, True, False, True, False, True, False, True, False, True, False, True, False],
        [True] * 8 + [False] * 9,
    ]


def png_pattern_pixels(width: int = 16, height: int = 8) -> bytes:
    pixels = bytearray()
    for y in range(height):
        for x in range(width):
            pixels.append(0 if (x == y or x == width - y - 1 or (x // 4 + y // 2) % 2 == 0) else 255)
    return bytes(pixels)


def visible_png_test_pixels(width: int = 240, height: int = 160) -> bytes:
    pixels = bytearray()
    for y in range(height):
        for x in range(width):
            border = x < 8 or x >= width - 8 or y < 8 or y >= height - 8
            diagonal = abs(x - y) < 4 or abs((width - 1 - x) - y) < 4
            bars = 24 <= y < 48 and (x // 16) % 2 == 0
            block = 152 <= x < 220 and 96 <= y < 140
            pixels.append(0 if border or diagonal or bars or block else 255)
    return bytes(pixels)


def border_rows(width: int = 812, height: int = 1218, border: int = 8) -> list[list[bool]]:
    rows: list[list[bool]] = []
    for y in range(height):
        row: list[bool] = []
        for x in range(width):
            edge = x < border or x >= width - border or y < border or y >= height - border
            center_cross = abs(x - width // 2) < 3 or abs(y - height // 2) < 3
            corner_square = (x < 80 and y < 80) or (x >= width - 80 and y < 80)
            tick = (x % 203 < 6 and y < 40) or (y % 203 < 6 and x < 40)
            row.append(edge or center_cross or corner_square or tick)
        rows.append(row)
    return rows


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate deterministic v0.2.0 bitmap fixtures.")
    parser.add_argument("--out-dir", default="experiments/fixtures")
    args = parser.parse_args()
    out_dir = Path(args.out_dir)

    pattern = bitmap_pattern_rows()
    write_p4(out_dir / "bitmap-pattern-17x3.pbm", 17, 3, pack_rows(pattern))

    png_pixels = png_pattern_pixels()
    write_png_gray(out_dir / "bitmap-pattern-16x8.png", 16, 8, png_pixels)

    visible_png = visible_png_test_pixels()
    write_png_gray(out_dir / "test-008-visible-pattern-240x160.png", 240, 160, visible_png)

    border = border_rows()
    write_p4(out_dir / "border-4x6-203dpi.pbm", 812, 1218, pack_rows(border))

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
