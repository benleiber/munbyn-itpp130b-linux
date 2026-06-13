from __future__ import annotations

from pathlib import Path

from .bitmap import BitmapRaster


def _read_token(data: bytes, pos: int) -> tuple[str, int]:
    n = len(data)
    while pos < n and data[pos] in b" \t\r\n":
        pos += 1
    if pos < n and data[pos:pos + 1] == b"#":
        while pos < n and data[pos] not in b"\r\n":
            pos += 1
        return _read_token(data, pos)
    start = pos
    while pos < n and data[pos] not in b" \t\r\n":
        pos += 1
    if start == pos:
        raise ValueError("unexpected end of PBM/PGM data")
    return data[start:pos].decode("ascii"), pos


def raster_from_image(path: str | Path, threshold: int = 128, invert: bool = False) -> BitmapRaster:
    """Load a supported image file and return a packed monochrome raster.

    PBM/PGM are supported without dependencies. PNG and other Pillow-readable
    formats are supported when Pillow is installed.
    """

    source = Path(path)
    if source.suffix.lower() in {".pbm", ".pgm"}:
        return raster_from_pbm_or_pgm(source, threshold=threshold, invert=invert)
    try:
        return raster_from_pillow(source, threshold=threshold, invert=invert)
    except ModuleNotFoundError as exc:
        raise ValueError(
            f"{source.suffix or 'this image format'} requires Pillow. "
            "Install with `python -m pip install Pillow` or convert to PBM/PGM first."
        ) from exc


def raster_from_pillow(path: str | Path, threshold: int = 128, invert: bool = False) -> BitmapRaster:
    from PIL import Image

    image = Image.open(path).convert("L")
    width, height = image.size
    pixels = list(image.getdata())
    width_bytes = (width + 7) // 8
    raster = bytearray(width_bytes * height)
    for y in range(height):
        for x in range(width):
            black = pixels[y * width + x] < threshold
            if invert:
                black = not black
            if black:
                raster[y * width_bytes + x // 8] |= 0x80 >> (x % 8)
    return BitmapRaster(width_dots=width, height_dots=height, data=bytes(raster))


def raster_from_pbm_or_pgm(path: str | Path, threshold: int = 128, invert: bool = False) -> BitmapRaster:
    source = Path(path)
    data = source.read_bytes()
    magic, pos = _read_token(data, 0)
    if magic not in {"P1", "P2", "P4", "P5"}:
        raise ValueError("only PBM/PGM P1/P2/P4/P5 files are supported without optional image dependencies")

    width_s, pos = _read_token(data, pos)
    height_s, pos = _read_token(data, pos)
    width = int(width_s)
    height = int(height_s)
    pixels: list[bool] = []

    if magic in {"P1", "P2"}:
        maxval = 1
        if magic == "P2":
            maxval_s, pos = _read_token(data, pos)
            maxval = int(maxval_s)
        for _ in range(width * height):
            value_s, pos = _read_token(data, pos)
            value = int(value_s)
            black = value == 1 if magic == "P1" else value < (maxval * threshold / 255)
            pixels.append(black)
    elif magic == "P4":
        while pos < len(data) and data[pos] in b" \t\r\n":
            pos += 1
        row_bytes = (width + 7) // 8
        raw = data[pos:pos + row_bytes * height]
        if len(raw) != row_bytes * height:
            raise ValueError("truncated P4 raster")
        for y in range(height):
            row = raw[y * row_bytes:(y + 1) * row_bytes]
            for x in range(width):
                pixels.append(bool(row[x // 8] & (0x80 >> (x % 8))))
    else:
        maxval_s, pos = _read_token(data, pos)
        maxval = int(maxval_s)
        if maxval > 255:
            raise ValueError("P5 maxval > 255 is not supported")
        while pos < len(data) and data[pos] in b" \t\r\n":
            pos += 1
        raw = data[pos:pos + width * height]
        if len(raw) != width * height:
            raise ValueError("truncated P5 raster")
        pixels = [value < (maxval * threshold / 255) for value in raw]

    width_bytes = (width + 7) // 8
    raster = bytearray(width_bytes * height)
    for y in range(height):
        for x in range(width):
            black = pixels[y * width + x]
            if invert:
                black = not black
            if black:
                raster[y * width_bytes + x // 8] |= 0x80 >> (x % 8)

    return BitmapRaster(width_dots=width, height_dots=height, data=bytes(raster))
