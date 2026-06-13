from __future__ import annotations

import re
import subprocess
from dataclasses import dataclass


VID = "5958"
PID = "0130"


@dataclass(frozen=True)
class PrinterIdentity:
    found: bool
    vid: str = VID
    pid: str = PID
    bus: str | None = None
    device: str | None = None
    description: str | None = None
    raw: str = ""

    def human_summary(self) -> str:
        if not self.found:
            if self.raw:
                return f"MUNBYN ITPP130B USB device {self.vid}:{self.pid} not found. {self.raw}"
            return f"MUNBYN ITPP130B USB device {self.vid}:{self.pid} not found."
        location = f"Bus {self.bus} Device {self.device}" if self.bus and self.device else "USB"
        return f"{location}: ID {self.vid}:{self.pid} {self.description or ''}".strip()


def identify() -> PrinterIdentity:
    try:
        result = subprocess.run(["lsusb", "-d", f"{VID}:{PID}"], check=False, capture_output=True, text=True)
    except FileNotFoundError:
        return PrinterIdentity(found=False, raw="lsusb not found; install usbutils to identify the printer.")

    raw = result.stdout.strip()
    if not raw:
        return PrinterIdentity(found=False, raw=raw)

    match = re.search(r"Bus\s+(\d+)\s+Device\s+(\d+):\s+ID\s+([0-9a-fA-F]+):([0-9a-fA-F]+)\s*(.*)", raw)
    if not match:
        return PrinterIdentity(found=True, raw=raw, description=raw)

    bus, device, vid, pid, description = match.groups()
    return PrinterIdentity(
        found=True,
        vid=vid.lower(),
        pid=pid.lower(),
        bus=bus,
        device=device,
        description=description.strip(),
        raw=raw,
    )
