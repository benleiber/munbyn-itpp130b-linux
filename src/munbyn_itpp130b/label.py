from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Label:
    """Physical label and print defaults."""

    width_mm: float = 100.0
    height_mm: float = 150.0
    gap_mm: float = 3.0
    density: int = 8
    speed: int = 4
    dpi: int = 203

    @classmethod
    def shipping_4x6(cls) -> "Label":
        return cls(width_mm=101.6, height_mm=152.4, gap_mm=3.0, density=8, speed=4, dpi=203)

    @property
    def dots_per_mm(self) -> float:
        return self.dpi / 25.4
