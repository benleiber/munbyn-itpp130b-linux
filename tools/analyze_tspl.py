#!/usr/bin/env python3
import argparse
import hashlib
import json
import re
from pathlib import Path


BITMAP_RE = re.compile(rb"BITMAP\s+(\d+),(\d+),(\d+),(\d+),(\d+),", re.IGNORECASE)


def scan_payload(data: bytes) -> dict:
    commands = []
    bitmaps = []
    pos = 0
    while pos < len(data):
        match = BITMAP_RE.search(data, pos)
        line_end = data.find(b"\n", pos)
        if line_end == -1:
            line_end = len(data)

        if match and match.start() < line_end:
            x, y, width_bytes, height, mode = map(int, match.groups())
            raster_start = match.end()
            raster_len = width_bytes * height
            raster_end = raster_start + raster_len
            raster = data[raster_start:raster_end]
            bitmaps.append(
                {
                    "x": x,
                    "y": y,
                    "width_bytes": width_bytes,
                    "height_dots": height,
                    "mode": mode,
                    "raster_offset": raster_start,
                    "raster_length": len(raster),
                    "expected_raster_length": raster_len,
                    "raster_sha256": hashlib.sha256(raster).hexdigest(),
                    "black_bits": sum(byte.bit_count() for byte in raster),
                }
            )
            commands.append(data[pos:match.end()].decode("latin1", "replace"))
            pos = raster_end
            while pos < len(data) and data[pos] in b"\r\n":
                pos += 1
            continue

        raw = data[pos:line_end].strip(b"\r")
        if raw:
            commands.append(raw.decode("latin1", "replace"))
        pos = line_end + 1

    return {
        "bytes": len(data),
        "sha256": hashlib.sha256(data).hexdigest(),
        "commands": commands,
        "bitmaps": bitmaps,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Summarize or compare TSPL payload files.")
    parser.add_argument("payload", nargs="+")
    parser.add_argument("--json", action="store_true", help="Emit JSON.")
    args = parser.parse_args()

    reports = []
    for item in args.payload:
        path = Path(item)
        report = scan_payload(path.read_bytes())
        report["file"] = str(path)
        reports.append(report)

    if args.json:
        print(json.dumps(reports, indent=2))
    else:
        for report in reports:
            print(f"### {report['file']}")
            print(f"bytes: {report['bytes']}")
            print(f"sha256: {report['sha256']}")
            print("commands:")
            for command in report["commands"]:
                print(f"  {command}")
            if report["bitmaps"]:
                print("bitmaps:")
                for bitmap in report["bitmaps"]:
                    print(
                        "  "
                        f"{bitmap['width_bytes']} bytes x {bitmap['height_dots']} dots, "
                        f"mode {bitmap['mode']}, black_bits {bitmap['black_bits']}, "
                        f"sha256 {bitmap['raster_sha256']}"
                    )
            print()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
