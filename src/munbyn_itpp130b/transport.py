from __future__ import annotations

from pathlib import Path


class FileTransport:
    """Transport that writes payload bytes to a file for testing or handoff."""

    def __init__(self, path: str | Path) -> None:
        self.path = Path(path)

    def send(self, payload: bytes) -> int:
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.path.write_bytes(payload)
        return len(payload)


class USBTransport:
    """Raw Linux USB printer-node transport.

    This uses the kernel `usblp` device node when available. A future libusb
    implementation can share the same `send(payload)` interface.
    """

    def __init__(self, device: str | Path = "/dev/usb/lp0", chunk_size: int = 4096) -> None:
        self.device = Path(device)
        self.chunk_size = chunk_size

    def send(self, payload: bytes) -> int:
        total = 0
        with self.device.open("wb", buffering=0) as handle:
            for offset in range(0, len(payload), self.chunk_size):
                chunk = payload[offset:offset + self.chunk_size]
                handle.write(chunk)
                total += len(chunk)
        return total
