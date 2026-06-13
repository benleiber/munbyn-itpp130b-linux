from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class BitmapRaster:
    width_dots: int
    height_dots: int
    data: bytes

    @property
    def width_bytes(self) -> int:
        return (self.width_dots + 7) // 8

    def validate(self) -> None:
        expected = self.width_bytes * self.height_dots
        if len(self.data) != expected:
            raise ValueError(f"raster length {len(self.data)} does not match expected {expected}")
