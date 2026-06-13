#!/usr/bin/env python3
import argparse
from pathlib import Path


def main() -> int:
    parser = argparse.ArgumentParser(description="Send a raw payload to a printer device node.")
    parser.add_argument("payload", help="File containing raw printer bytes.")
    parser.add_argument("--device", default="/dev/usb/lp0", help="Printer device node.")
    parser.add_argument("--chunk-size", type=int, default=4096)
    args = parser.parse_args()

    payload = Path(args.payload).read_bytes()
    total = 0
    with open(args.device, "wb", buffering=0) as dev:
        for offset in range(0, len(payload), args.chunk_size):
            chunk = payload[offset : offset + args.chunk_size]
            dev.write(chunk)
            total += len(chunk)
    print(f"sent {total} bytes to {args.device}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
