from __future__ import annotations

import subprocess
from dataclasses import dataclass
from pathlib import Path

from .detect import identify


@dataclass(frozen=True)
class TransportStatus:
    device: str
    device_exists: bool
    identity_found: bool
    driver_bound: bool
    detail: str

    @property
    def ready(self) -> bool:
        return self.device_exists and self.identity_found and self.driver_bound

    def human_summary(self) -> str:
        state = "ready" if self.ready else "not ready"
        return f"{self.device}: {state}. {self.detail}"


def status(device: str = "/dev/usb/lp0") -> TransportStatus:
    node = Path(device)
    identity = identify()
    driver_bound = _usblp_bound()
    details: list[str] = []
    if identity.raw and not identity.found:
        details.append(identity.raw)
    elif identity.found:
        details.append(identity.human_summary())
    if node.exists():
        details.append("raw usblp device node exists")
    else:
        details.append("raw usblp device node not found")
    details.append("usblp driver bound" if driver_bound else "usblp driver not detected")
    return TransportStatus(
        device=device,
        device_exists=node.exists(),
        identity_found=identity.found,
        driver_bound=driver_bound,
        detail="; ".join(details),
    )


def _usblp_bound() -> bool:
    try:
        result = subprocess.run(["lsusb", "-t"], check=False, capture_output=True, text=True)
    except FileNotFoundError:
        return False
    return "Driver=usblp" in result.stdout
