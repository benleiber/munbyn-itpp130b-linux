from __future__ import annotations

import argparse
from pathlib import Path

from munbyn_itpp130b import Label, TSPLGenerator, USBTransport


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate TSPL from a PNG and optionally print it.")
    parser.add_argument("input", help="PNG or other Pillow-readable image.")
    parser.add_argument("--out", default="/tmp/itpp130b-image.tspl", help="Output TSPL path.")
    parser.add_argument("--device", default="/dev/usb/lp0", help="Raw Linux usblp device.")
    parser.add_argument("--send", action="store_true", help="Send to the printer after generating TSPL.")
    parser.add_argument("--no-invert", action="store_true", help="Disable ITPP130B bitmap polarity inversion.")
    args = parser.parse_args()

    payload = TSPLGenerator(Label.shipping_4x6()).from_image(
        args.input,
        invert=not args.no_invert,
    )
    output = Path(args.out)
    output.write_bytes(payload)
    print(f"wrote {output} ({len(payload)} bytes)")

    if args.send:
        sent = USBTransport(args.device).send(payload)
        print(f"sent {sent} bytes to {args.device}")
    else:
        print(f"send it with: munbyn-itpp130b send {output} --device {args.device}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
