#!/usr/bin/env python3
import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from munbyn_itpp130b.transport import USBTransport


def main() -> int:
    parser = argparse.ArgumentParser(description="Send a raw payload to a printer device node.")
    parser.add_argument("payload", help="File containing raw printer bytes.")
    parser.add_argument("--device", default="/dev/usb/lp0", help="Printer device node.")
    parser.add_argument("--chunk-size", type=int, default=4096)
    args = parser.parse_args()

    payload = Path(args.payload).read_bytes()
    total = USBTransport(args.device, chunk_size=args.chunk_size).send(payload)
    print(f"sent {total} bytes to {args.device}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
