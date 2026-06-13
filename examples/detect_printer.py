from __future__ import annotations

from munbyn_itpp130b.transport import identify


def main() -> int:
    identity = identify()
    print(identity.human_summary())
    return 0 if identity.found else 1


if __name__ == "__main__":
    raise SystemExit(main())
