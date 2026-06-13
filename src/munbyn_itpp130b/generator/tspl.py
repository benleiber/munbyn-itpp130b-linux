from __future__ import annotations

from pathlib import Path

from ..label import Label
from .bitmap import BitmapRaster

DEFAULT_SAFE_MARGIN_DOTS = 24


def _lines(*items: str) -> bytes:
    return ("\r\n".join(items) + "\r\n").encode("ascii")


class TSPLGenerator:
    """Generate TSPL payloads for MUNBYN ITPP130B-compatible printers."""

    def __init__(self, label: Label | None = None) -> None:
        self.label = label or Label.shipping_4x6()

    def header(self) -> bytes:
        label = self.label
        return _lines(
            f"SIZE {label.width_mm:g} mm,{label.height_mm:g} mm",
            f"GAP {label.gap_mm:g} mm,0 mm",
            f"DENSITY {label.density}",
            f"SPEED {label.speed}",
            "SET TEAR ON",
            "CLS",
        )

    def text(self, text: str, x: int = 20, y: int = 20, font: str = "0") -> bytes:
        return self.header() + _lines(f'TEXT {x},{y},"{font}",0,1,1,"{_escape_tspl_text(text)}"', "PRINT 1")

    def text_label(self, text: str, x: int = 20, y: int = 20, font: str = "0") -> bytes:
        return self.text(text=text, x=x, y=y, font=font)

    def bitmap(self, raster: BitmapRaster, x: int = 0, y: int = 0, mode: int = 1) -> bytes:
        raster.validate()
        command = f"BITMAP {x},{y},{raster.width_bytes},{raster.height_dots},{mode},".encode("ascii")
        return self.header() + command + raster.data + b"\r\n" + _lines("PRINT 1")

    def black_rect(self, width_dots: int = 160, height_dots: int = 80, x: int = 20, y: int = 20) -> bytes:
        width_bytes = (width_dots + 7) // 8
        raster = BitmapRaster(
            width_dots=width_dots,
            height_dots=height_dots,
            data=bytes([0x00]) * width_bytes * height_dots,
        )
        return self.bitmap(raster, x=x, y=y)

    def from_image(
        self,
        path: str | Path,
        threshold: int = 128,
        invert: bool = False,
        x: int | None = None,
        y: int | None = None,
    ) -> bytes:
        from .image import raster_from_image

        raster = raster_from_image(path, threshold=threshold, invert=invert)
        return self.bitmap(
            raster,
            x=DEFAULT_SAFE_MARGIN_DOTS if x is None else x,
            y=DEFAULT_SAFE_MARGIN_DOTS if y is None else y,
        )


def _escape_tspl_text(value: str) -> str:
    return value.replace("\\", "\\\\").replace('"', '\\"')
