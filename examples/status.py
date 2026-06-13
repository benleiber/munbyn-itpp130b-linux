from __future__ import annotations

import argparse

from munbyn_itpp130b.transport import status


def main() -> int:
    parser = argparse.ArgumentParser(description="Report MUNBYN ITPP130B raw transport readiness.")
    parser.add_argument("--device", default="/dev/usb/lp0")
    args = parser.parse_args()

    result = status(args.device)
    print(result.human_summary())
    return 0 if result.ready else 1


if __name__ == "__main__":
    raise SystemExit(main())
