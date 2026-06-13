from __future__ import annotations

import argparse
from pathlib import Path

from .discovery import identify as identify_device
from .discovery import status as transport_status
from .label import Label
from .protocol import TSPLGenerator
from .transport import USBTransport


def _label_from_args(args: argparse.Namespace) -> Label:
    return Label(
        width_mm=args.width_mm,
        height_mm=args.height_mm,
        gap_mm=args.gap_mm,
        density=args.density,
        speed=args.speed,
        dpi=args.dpi,
    )


def _generator(args: argparse.Namespace) -> TSPLGenerator:
    return TSPLGenerator(_label_from_args(args))


def add_label_options(parser: argparse.ArgumentParser) -> None:
    parser.add_argument("--width-mm", type=float, default=101.6)
    parser.add_argument("--height-mm", type=float, default=152.4)
    parser.add_argument("--gap-mm", type=float, default=3.0)
    parser.add_argument("--density", type=int, default=8)
    parser.add_argument("--speed", type=int, default=4)
    parser.add_argument("--dpi", type=int, default=203)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="munbyn-itpp130b", description="MUNBYN ITPP130B Linux TSPL toolkit")
    sub = parser.add_subparsers(dest="command", required=True)

    generate = sub.add_parser("generate", help="Generate TSPL without printing.")
    add_label_options(generate)
    generate.add_argument("input", help="Input PBM/PGM image or .prn/.tspl payload.")
    generate.add_argument("--out", required=True, help="Output TSPL file.")
    generate.add_argument("--threshold", type=int, default=128)
    generate.add_argument("--invert", action="store_true")
    generate.add_argument("--x", type=int, default=None, help="BITMAP x offset in dots. Defaults to safe image margin.")
    generate.add_argument("--y", type=int, default=None, help="BITMAP y offset in dots. Defaults to safe image margin.")

    print_cmd = sub.add_parser("print", help="Generate TSPL from an image and send it.")
    add_label_options(print_cmd)
    print_cmd.add_argument("input", help="Input PBM/PGM image.")
    print_cmd.add_argument("--device", default="/dev/usb/lp0")
    print_cmd.add_argument("--threshold", type=int, default=128)
    print_cmd.add_argument("--invert", action="store_true")
    print_cmd.add_argument("--x", type=int, default=None, help="BITMAP x offset in dots. Defaults to safe image margin.")
    print_cmd.add_argument("--y", type=int, default=None, help="BITMAP y offset in dots. Defaults to safe image margin.")

    send = sub.add_parser("send", help="Send raw TSPL/PRN bytes to the printer.")
    send.add_argument("payload")
    send.add_argument("--device", default="/dev/usb/lp0")

    text = sub.add_parser("text", help="Generate a simple TSPL text smoke label.")
    add_label_options(text)
    text.add_argument("--text", default="ITPP130B TSPL")
    text.add_argument("--out")
    text.add_argument("--device")

    rect = sub.add_parser("black-rect", help="Generate a black rectangle TSPL test label.")
    add_label_options(rect)
    rect.add_argument("--rect-w-dots", type=int, default=160)
    rect.add_argument("--rect-h-dots", type=int, default=80)
    rect.add_argument("--out", required=True)

    sub.add_parser("identify", help="Identify the printer via lsusb.")

    status = sub.add_parser("status", help="Report raw transport status.")
    status.add_argument("--device", default="/dev/usb/lp0")

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.command == "identify":
        print(identify_device().human_summary())
        return 0
    if args.command == "status":
        print(transport_status(args.device).human_summary())
        return 0
    if args.command == "send":
        payload = Path(args.payload).read_bytes()
        sent = USBTransport(args.device).send(payload)
        print(f"sent {sent} bytes to {args.device}")
        return 0

    gen = _generator(args)
    if args.command == "generate":
        source = Path(args.input)
        if source.suffix.lower() in {".prn", ".tspl"}:
            payload = source.read_bytes()
        else:
            payload = gen.from_image(source, threshold=args.threshold, invert=args.invert, x=args.x, y=args.y)
        Path(args.out).parent.mkdir(parents=True, exist_ok=True)
        Path(args.out).write_bytes(payload)
        print(f"wrote {args.out} ({len(payload)} bytes)")
        return 0
    if args.command == "print":
        payload = gen.from_image(args.input, threshold=args.threshold, invert=args.invert, x=args.x, y=args.y)
        sent = USBTransport(args.device).send(payload)
        print(f"sent {sent} bytes to {args.device}")
        return 0
    if args.command == "text":
        payload = gen.text_label(args.text)
    elif args.command == "black-rect":
        payload = gen.black_rect(width_dots=args.rect_w_dots, height_dots=args.rect_h_dots)
    else:
        parser.error(f"unknown command {args.command}")

    if args.command == "text" and not args.out and not args.device:
        parser.error("text requires --out, --device, or both")

    if args.out:
        Path(args.out).parent.mkdir(parents=True, exist_ok=True)
        Path(args.out).write_bytes(payload)
        print(f"wrote {args.out} ({len(payload)} bytes)")
    if getattr(args, "device", None):
        sent = USBTransport(args.device).send(payload)
        print(f"sent {sent} bytes to {args.device}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
