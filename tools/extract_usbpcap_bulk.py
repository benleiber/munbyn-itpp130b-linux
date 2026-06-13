#!/usr/bin/env python3
import argparse
import subprocess
from pathlib import Path


def main() -> int:
    parser = argparse.ArgumentParser(description="Extract USBPcap bulk OUT payloads with tshark.")
    parser.add_argument("pcapng")
    parser.add_argument("--out", required=True, help="Output binary payload stream.")
    parser.add_argument("--bus-id", help="Optional Wireshark usb.bus_id filter value.")
    parser.add_argument("--device-address", help="Optional Wireshark usb.device_address filter value.")
    parser.add_argument("--endpoint", default="0x02", help="Bulk OUT endpoint, default 0x02.")
    args = parser.parse_args()

    display = [f"usb.endpoint_address == {args.endpoint}", "usb.capdata"]
    if args.bus_id:
        display.append(f"usb.bus_id == {args.bus_id}")
    if args.device_address:
        display.append(f"usb.device_address == {args.device_address}")
    display_filter = " && ".join(display)

    cmd = [
        "tshark",
        "-r",
        args.pcapng,
        "-Y",
        display_filter,
        "-T",
        "fields",
        "-e",
        "usb.capdata",
    ]
    result = subprocess.run(cmd, check=True, capture_output=True, text=True)
    out = bytearray()
    for line in result.stdout.splitlines():
        hextext = line.strip().replace(":", "")
        if hextext:
            out.extend(bytes.fromhex(hextext))

    path = Path(args.out)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(out)
    print(f"wrote {path} ({len(out)} bytes) using filter: {display_filter}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
