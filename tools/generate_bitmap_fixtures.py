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


TINY_FONT: dict[str, tuple[str, ...]] = {
    "0": ("111", "101", "101", "101", "111"),
    "1": ("010", "110", "010", "010", "111"),
    "2": ("111", "001", "111", "100", "111"),
    "3": ("111", "001", "111", "001", "111"),
    "4": ("101", "101", "111", "001", "001"),
    "5": ("111", "100", "111", "001", "111"),
    "6": ("111", "100", "111", "101", "111"),
    "7": ("111", "001", "010", "010", "010"),
    "8": ("111", "101", "111", "101", "111"),
    "9": ("111", "101", "111", "001", "111"),
    " ": ("000", "000", "000", "000", "000"),
    "O": ("111", "101", "101", "101", "111"),
    "R": ("110", "101", "110", "101", "101"),
    "G": ("111", "100", "101", "101", "111"),
    "I": ("111", "010", "010", "010", "111"),
    "N": ("101", "111", "111", "111", "101"),
}


def draw_text(rows: list[list[bool]], x: int, y: int, text: str, scale: int = 2) -> None:
    for char in text:
        glyph = TINY_FONT.get(char.upper(), TINY_FONT[" "])
        for gy, line in enumerate(glyph):
            for gx, value in enumerate(line):
                if value != "1":
                    continue
                for sy in range(scale):
                    for sx in range(scale):
                        px = x + gx * scale + sx
                        py = y + gy * scale + sy
                        if 0 <= py < len(rows) and 0 <= px < len(rows[py]):
                            rows[py][px] = True
        x += (len(glyph[0]) + 1) * scale


def printable_area_calibration_rows(width: int = 812, height: int = 1218) -> list[list[bool]]:
    rows = [[False for _ in range(width)] for _ in range(height)]
    insets = [0, 2, 4, 8, 16, 24]

    for inset in insets:
        for t in range(2):
            left = inset + t
            right = width - 1 - inset - t
            top = inset + t
            bottom = height - 1 - inset - t
            if left > right or top > bottom:
                continue
            for x in range(left, right + 1):
                rows[top][x] = True
                rows[bottom][x] = True
            for y in range(top, bottom + 1):
                rows[y][left] = True
                rows[y][right] = True

    marker = 44
    for y in range(marker):
        for x in range(marker):
            if x < 10 or y < 10 or abs(x - y) <= 2:
                rows[y][x] = True
            if x >= width - marker and (width - 1 - x < 10 or y < 10):
                rows[y][x] = True
            if y >= height - marker and (x < 10 or height - 1 - y < 10):
                rows[y][x] = True
            if x >= width - marker and y >= height - marker and (width - 1 - x < 10 or height - 1 - y < 10):
                rows[y][x] = True

    for inset in insets:
        for x in range(inset, min(width, inset + 72)):
            if 0 <= inset < height:
                rows[inset][x] = True
            if 0 <= height - 1 - inset < height:
                rows[height - 1 - inset][x] = True
        for y in range(inset, min(height, inset + 72)):
            if 0 <= inset < width:
                rows[y][inset] = True
            if 0 <= width - 1 - inset < width:
                rows[y][width - 1 - inset] = True

    draw_text(rows, 34, 34, "ORIGIN", scale=3)
    label_y = 78
    for inset in insets:
        draw_text(rows, 60 + inset * 7, label_y + inset, str(inset), scale=2)
        draw_text(rows, 34, 120 + inset * 8, str(inset), scale=2)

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

    calibration = printable_area_calibration_rows()
    write_p4(out_dir / "printable-area-calibration-4x6.pbm", 812, 1218, pack_rows(calibration))

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
