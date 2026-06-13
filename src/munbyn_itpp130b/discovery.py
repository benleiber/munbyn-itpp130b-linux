from __future__ import annotations

import subprocess


VID = "5958"
PID = "0130"


def identify() -> str:
    """Return best-effort Linux USB identity information."""

    try:
        result = subprocess.run(["lsusb", "-d", f"{VID}:{PID}"], check=False, capture_output=True, text=True)
    except FileNotFoundError:
        return "lsusb not found; install usbutils to identify the printer."
    output = result.stdout.strip()
    if output:
        return output
    return f"MUNBYN ITPP130B USB device {VID}:{PID} not found."


def status(device: str = "/dev/usb/lp0") -> str:
    """Return a minimal transport status summary."""

    from pathlib import Path

    node = Path(device)
    if node.exists():
        return f"{device} exists; raw usblp transport should be available."
    return f"{device} not found; check usblp, CUPS discovery, or USB passthrough."
