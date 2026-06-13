#!/usr/bin/env python3
from pathlib import Path


WIDTH_DOTS = 812
HEIGHT_DOTS = 1218


LETTER_PATTERNS = {
    "T": [
        "11111",
        "00100",
        "00100",
        "00100",
        "00100",
        "00100",
        "00100",
    ],
    "E": [
        "11111",
        "10000",
        "10000",
        "11110",
        "10000",
        "10000",
        "11111",
    ],
    "S": [
        "11111",
        "10000",
        "10000",
        "11111",
        "00001",
        "00001",
        "11111",
    ],
}


def line(*items: str) -> bytes:
    return ("\r\n".join(items) + "\r\n").encode("ascii")


def add_text(commands: list[str], x: int, y: int, text: str, xmul: int = 1, ymul: int = 1) -> None:
    commands.append(f'TEXT {x},{y},"0",0,{xmul},{ymul},"{text}"')


def add_rect(commands: list[str], x: int, y: int, w: int, h: int, thickness: int = 2) -> None:
    commands.append(f"BOX {x},{y},{x + w},{y + h},{thickness}")


def add_big_letter(commands: list[str], letter: str, x: int, y: int, cell_w: int = 28, cell_h: int = 36) -> None:
    pattern = LETTER_PATTERNS[letter]
    for row, bits in enumerate(pattern):
        for col, bit in enumerate(bits):
            if bit == "1":
                add_text(commands, x + col * cell_w, y + row * cell_h, "test", 1, 1)


def build_payload() -> bytes:
    commands: list[str] = [
        "SIZE 101.6 mm,152.4 mm",
        "GAP 3 mm,0 mm",
        "DENSITY 8",
        "SPEED 4",
        "SET TEAR ON",
        "CLS",
    ]

    # Full printable-area frame and measurement guides for a 4x6 label at 203 DPI.
    add_rect(commands, 8, 8, WIDTH_DOTS - 16, HEIGHT_DOTS - 16, 3)
    add_rect(commands, 28, 28, WIDTH_DOTS - 56, HEIGHT_DOTS - 56, 1)
    add_text(commands, 38, 38, "4 x 6 in / 101.6 x 152.4 mm / 203 DPI", 1, 1)
    add_text(commands, 38, HEIGHT_DOTS - 72, "bottom edge - full dimension test", 1, 1)
    add_text(commands, WIDTH_DOTS - 210, 38, "right edge", 1, 1)

    for x in range(100, WIDTH_DOTS - 20, 100):
        commands.append(f"BAR {x},8,2,34")
        commands.append(f"BAR {x},{HEIGHT_DOTS - 42},2,34")
        add_text(commands, x - 12, HEIGHT_DOTS - 34, str(x), 1, 1)
    for y in range(100, HEIGHT_DOTS - 20, 100):
        commands.append(f"BAR 8,{y},34,2")
        commands.append(f"BAR {WIDTH_DOTS - 42},{y},34,2")
        add_text(commands, 44, y - 8, str(y), 1, 1)

    # Big TEST made from repeated small "test" strings.
    start_x = 74
    start_y = 390
    spacing = 182
    for i, letter in enumerate("TEST"):
        add_big_letter(commands, letter, start_x + i * spacing, start_y)

    add_text(commands, 136, 720, "Large TEST is built from repeated small 'test' text blocks", 1, 1)
    add_text(commands, 190, 765, "If all borders and ticks print, the 4x6 layout is mapped correctly.", 1, 1)
    commands.append("PRINT 1")
    return line(*commands)


def main() -> int:
    out = Path("experiments/dimension-test-4x6.tspl")
    out.parent.mkdir(parents=True, exist_ok=True)
    payload = build_payload()
    out.write_bytes(payload)
    print(f"wrote {out} ({len(payload)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
