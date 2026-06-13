from __future__ import annotations

from pathlib import Path

from munbyn_itpp130b import Label, TSPLGenerator


def main() -> int:
    output = Path("/tmp/itpp130b-hello-world.tspl")
    payload = TSPLGenerator(Label.shipping_4x6()).text_label("Hello from Linux")
    output.write_bytes(payload)
    print(f"wrote {output} ({len(payload)} bytes)")
    print("send it with: munbyn-itpp130b send /tmp/itpp130b-hello-world.tspl --device /dev/usb/lp0")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
