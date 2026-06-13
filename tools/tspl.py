#!/usr/bin/env python3
import argparse
from pathlib import Path


DOTS_PER_MM_203 = 8


def lines(*items: str) -> bytes:
    return ("\r\n".join(items) + "\r\n").encode("ascii")


def text_label(text: str, width_mm: float, height_mm: float, gap_mm: float, density: int, speed: int) -> bytes:
    return lines(
        f"SIZE {width_mm:g} mm,{height_mm:g} mm",
        f"GAP {gap_mm:g} mm,0 mm",
        f"DENSITY {density}",
        f"SPEED {speed}",
        "SET TEAR ON",
        "CLS",
        f'TEXT 20,20,"0",0,1,1,"{text}"',
        "PRINT 1",
    )


def black_rect(
    width_mm: float,
    height_mm: float,
    gap_mm: float,
    density: int,
    speed: int,
    rect_w_dots: int,
    rect_h_dots: int,
) -> bytes:
    width_bytes = (rect_w_dots + 7) // 8
    row = bytes([0xFF]) * width_bytes
    raster = row * rect_h_dots
    return bitmap_label(width_mm, height_mm, gap_mm, density, speed, 20, 20, width_bytes, rect_h_dots, raster)


def bitmap_label(
    width_mm: float,
    height_mm: float,
    gap_mm: float,
    density: int,
    speed: int,
    x: int,
    y: int,
    width_bytes: int,
    height_dots: int,
    raster: bytes,
    mode: int = 1,
) -> bytes:
    expected = width_bytes * height_dots
    if len(raster) != expected:
        raise ValueError(f"raster length {len(raster)} does not match {width_bytes} * {height_dots} = {expected}")
    header = lines(
        f"SIZE {width_mm:g} mm,{height_mm:g} mm",
        f"GAP {gap_mm:g} mm,0 mm",
        f"DENSITY {density}",
        f"SPEED {speed}",
        "SET TEAR ON",
        "CLS",
    )
    bitmap = f"BITMAP {x},{y},{width_bytes},{height_dots},{mode},".encode("ascii") + raster + b"\r\n"
    return header + bitmap + lines("PRINT 1")


def read_token(data: bytes, pos: int) -> tuple[str, int]:
    n = len(data)
    while pos < n and data[pos] in b" \t\r\n":
        pos += 1
    if pos < n and data[pos:pos + 1] == b"#":
        while pos < n and data[pos] not in b"\r\n":
            pos += 1
        return read_token(data, pos)
    start = pos
    while pos < n and data[pos] not in b" \t\r\n":
        pos += 1
    if start == pos:
        raise ValueError("unexpected end of PBM/PGM data")
    return data[start:pos].decode("ascii"), pos


def read_pbm_or_pgm(path: Path, threshold: int = 128, invert: bool = False) -> tuple[int, int, bytes]:
    data = path.read_bytes()
    magic, pos = read_token(data, 0)
    if magic not in {"P1", "P2", "P4", "P5"}:
        raise ValueError("only PBM/PGM P1/P2/P4/P5 files are supported without Pillow")
    width_s, pos = read_token(data, pos)
    height_s, pos = read_token(data, pos)
    width = int(width_s)
    height = int(height_s)

    pixels: list[int] = []
    if magic in {"P1", "P2"}:
        maxval = 1
        if magic == "P2":
            maxval_s, pos = read_token(data, pos)
            maxval = int(maxval_s)
        for _ in range(width * height):
            value_s, pos = read_token(data, pos)
            value = int(value_s)
            black = value == 1 if magic == "P1" else value < (maxval * threshold / 255)
            pixels.append(black)
    elif magic == "P4":
        while pos < len(data) and data[pos] in b" \t\r\n":
            pos += 1
        row_bytes = (width + 7) // 8
        raw = data[pos:pos + row_bytes * height]
        if len(raw) != row_bytes * height:
            raise ValueError("truncated P4 raster")
        for y in range(height):
            row = raw[y * row_bytes:(y + 1) * row_bytes]
            for x in range(width):
                pixels.append(bool(row[x // 8] & (0x80 >> (x % 8))))
    else:
        maxval_s, pos = read_token(data, pos)
        maxval = int(maxval_s)
        if maxval > 255:
            raise ValueError("P5 maxval > 255 is not supported")
        while pos < len(data) and data[pos] in b" \t\r\n":
            pos += 1
        raw = data[pos:pos + width * height]
        if len(raw) != width * height:
            raise ValueError("truncated P5 raster")
        pixels = [value < (maxval * threshold / 255) for value in raw]

    width_bytes = (width + 7) // 8
    raster = bytearray(width_bytes * height)
    for y in range(height):
        for x in range(width):
            black = pixels[y * width + x]
            if invert:
                black = not black
            if black:
                raster[y * width_bytes + x // 8] |= 0x80 >> (x % 8)
    return width_bytes, height, bytes(raster)


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate TSPL test payloads for MUNBYN ITPP130B.")
    parser.add_argument("--width-mm", type=float, default=100.0)
    parser.add_argument("--height-mm", type=float, default=150.0)
    parser.add_argument("--gap-mm", type=float, default=3.0)
    parser.add_argument("--density", type=int, default=8)
    parser.add_argument("--speed", type=int, default=4)
    sub = parser.add_subparsers(dest="cmd", required=True)

    text = sub.add_parser("text")
    text.add_argument("--text", default="ITPP130B TSPL")
    text.add_argument("--output", required=True)

    rect = sub.add_parser("black-rect")
    rect.add_argument("--rect-w-dots", type=int, default=160)
    rect.add_argument("--rect-h-dots", type=int, default=80)
    rect.add_argument("--output", required=True)

    image = sub.add_parser("image")
    image.add_argument("input", help="PBM/PGM image. Use ImageMagick or similar to convert PNG/PDF first.")
    image.add_argument("--x", type=int, default=0)
    image.add_argument("--y", type=int, default=0)
    image.add_argument("--threshold", type=int, default=128)
    image.add_argument("--invert", action="store_true")
    image.add_argument("--output", required=True)

    args = parser.parse_args()
    if args.cmd == "text":
        payload = text_label(args.text, args.width_mm, args.height_mm, args.gap_mm, args.density, args.speed)
    elif args.cmd == "black-rect":
        payload = black_rect(
            args.width_mm,
            args.height_mm,
            args.gap_mm,
            args.density,
            args.speed,
            args.rect_w_dots,
            args.rect_h_dots,
        )
    else:
        width_bytes, height_dots, raster = read_pbm_or_pgm(Path(args.input), args.threshold, args.invert)
        payload = bitmap_label(
            args.width_mm,
            args.height_mm,
            args.gap_mm,
            args.density,
            args.speed,
            args.x,
            args.y,
            width_bytes,
            height_dots,
            raster,
        )

    out = Path(args.output)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_bytes(payload)
    print(f"wrote {out} ({len(payload)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
