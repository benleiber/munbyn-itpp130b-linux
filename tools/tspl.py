#!/usr/bin/env python3
import argparse
from pathlib import Path


def lines(*items: str) -> bytes:
    return ("\r\n".join(items) + "\r\n").encode("ascii")


def text_label(text: str, width_mm: int, height_mm: int) -> bytes:
    return lines(
        f"SIZE {width_mm} mm,{height_mm} mm",
        "GAP 3 mm,0 mm",
        "DENSITY 8",
        "SPEED 4",
        "CLS",
        f'TEXT 20,20,"0",0,1,1,"{text}"',
        "PRINT 1",
    )


def black_rect(width_mm: int, height_mm: int, rect_w_dots: int, rect_h_dots: int) -> bytes:
    width_bytes = (rect_w_dots + 7) // 8
    row = bytes([0xFF]) * width_bytes
    raster = row * rect_h_dots
    header = lines(
        f"SIZE {width_mm} mm,{height_mm} mm",
        "GAP 3 mm,0 mm",
        "DENSITY 8",
        "SPEED 4",
        "CLS",
    )
    bitmap = f"BITMAP 20,20,{width_bytes},{rect_h_dots},1,".encode("ascii") + raster + b"\r\n"
    return header + bitmap + lines("PRINT 1")


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate TSPL test payloads for MUNBYN ITPP130B.")
    sub = parser.add_subparsers(dest="cmd", required=True)

    text = sub.add_parser("text")
    text.add_argument("--text", default="ITPP130B TSPL")
    text.add_argument("--width-mm", type=int, default=100)
    text.add_argument("--height-mm", type=int, default=150)
    text.add_argument("--output", required=True)

    rect = sub.add_parser("black-rect")
    rect.add_argument("--width-mm", type=int, default=100)
    rect.add_argument("--height-mm", type=int, default=150)
    rect.add_argument("--rect-w-dots", type=int, default=160)
    rect.add_argument("--rect-h-dots", type=int, default=80)
    rect.add_argument("--output", required=True)

    args = parser.parse_args()
    if args.cmd == "text":
        payload = text_label(args.text, args.width_mm, args.height_mm)
    else:
        payload = black_rect(args.width_mm, args.height_mm, args.rect_w_dots, args.rect_h_dots)

    out = Path(args.output)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_bytes(payload)
    print(f"wrote {out} ({len(payload)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
