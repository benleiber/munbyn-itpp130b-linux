# Linux Device Characterization

Capture date: 2026-06-13

Host: `linux-research` at `192.168.68.82`

## Device Identity

`lsusb` reports:

```text
Bus 009 Device 002: ID 5958:0130 YXWL ITPP130B
```

Descriptor summary from `captures/linux/12-lsusb-verbose.txt`:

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

The kernel currently fails while configuring the device:

```text
usb 9-1: can't set config #1, error -32
```

Because configuration fails, `usblp` loads but does not bind a printer node:

```text
ls: cannot access '/dev/usb': No such file or directory
ls: cannot access '/dev/usb/lp0': No such file or directory
```

This blocks raw writes through `/dev/usb/lp0` and also prevents CUPS from discovering a usable local USB printer.

## CUPS

CUPS is installed and running, but no destinations are configured:

```text
lpstat: No destinations added.
no system default destination
```

## Captures

Primary capture files:

- `captures/linux/10-lsusb.txt`
- `captures/linux/11-lsusb-tree.txt`
- `captures/linux/12-lsusb-verbose.txt`
- `captures/linux/13-usb-devices.txt`
- `captures/linux/14-sysfs-printer.txt`
- `captures/linux/20-dmesg-usb.txt`
- `captures/linux/30-cups-status.txt`
- `captures/linux/60-reset-reauthorize.txt`
- `captures/linux/61-after-reauthorize-status.txt`
