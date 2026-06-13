from __future__ import annotations

import subprocess
from dataclasses import dataclass
from os import access, W_OK
from pathlib import Path

from .detect import identify


@dataclass(frozen=True)
class TransportStatus:
    device: str
    device_exists: bool
    device_writable: bool
    identity_found: bool
    driver_bound: bool
    detail: str

    @property
    def ready(self) -> bool:
        return self.device_exists and self.device_writable and self.identity_found and self.driver_bound

    def human_summary(self) -> str:
        state = "ready" if self.ready else "not ready"
        return f"{self.device}: {state}. {self.detail}"


def status(device: str = "/dev/usb/lp0") -> TransportStatus:
    node = Path(device)
    identity = identify()
    driver_bound = _usblp_bound()
    device_exists = node.exists()
    device_writable = device_exists and access(node, W_OK)
    details: list[str] = []
    details.append(identity.human_summary())
    if device_exists:
        details.append("raw usblp device node exists")
        details.append("raw usblp device node is writable" if device_writable else "raw usblp device node is not writable; check permissions or use sudo")
    else:
        details.append("raw usblp device node not found")
    details.append("usblp driver bound" if driver_bound else "usblp driver not detected")
    return TransportStatus(
        device=device,
        device_exists=device_exists,
        device_writable=device_writable,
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
