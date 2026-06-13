# Linux Device Characterization

Capture date: 2026-06-13

Host: Debian research VM

## Device Identity

`lsusb` reports:

```text
Bus 009 Device 002: ID 5958:0130 YXWL ITPP130B
```

Descriptor summary from local `lsusb -v` captures:

- USB version: `2.00`
- VID: `0x5958`
- PID: `0x0130`
- manufacturer: `YXWL`
- product: `ITPP130B`
- serial: `0000000`
- speed observed by `usb-devices`: full-speed, `12M`

## Interface

The printer exposes one USB Printer Class interface:

```text
bInterfaceClass         7 Printer
bInterfaceSubClass      1 Printer
bInterfaceProtocol      2 Bidirectional
```

Endpoints:

- `0x81` bulk IN, 64 bytes
- `0x02` bulk OUT, 64 bytes

## Linux Driver State

The validated Linux path binds the USB Printer Class device to `usblp` and exposes:

```text
/dev/usb/lp0
```

Earlier testing encountered:

```text
usb 9-1: can't set config #1, error -32
```

That was later traced to USB ownership/passthrough conflict with another host. Once the printer was owned only by the Debian research VM, raw `usblp` printing worked.

## CUPS

CUPS is installed and running, but no destinations are configured:

```text
lpstat: No destinations added.
no system default destination
```

## Captures

Local capture files are excluded from the public repository because they may contain hostnames, usernames, private IP addresses, and machine-specific details. To reproduce local capture collection, see:

- `scripts/collect-linux.ps1`
- `captures/linux/README.md`
