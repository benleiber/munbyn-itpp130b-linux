# Linux USB Configuration Blocker

## Summary

The Debian VM can read the MUNBYN ITPP130B device descriptor, but the kernel cannot configure the USB device:

```text
usb 9-1: can't set config #1, error -32
```

As a result, the printer interface does not bind to `usblp`, and `/dev/usb/lp0` is not created.

## Evidence

Device appears in `lsusb`:

```text
Bus 009 Device 002: ID 5958:0130 YXWL ITPP130B
```

Descriptors show a standard printer interface:

```text
bInterfaceClass         7 Printer
bInterfaceSubClass      1 Printer
bInterfaceProtocol      2 Bidirectional
```

But `dmesg` reports:

```text
usb 9-1: can't set config #1, error -32
```

After `sudo modprobe usblp`, no `/dev/usb/lp0` exists.

## Attempted Recovery

The script attempted to toggle `/sys/bus/usb/devices/9-1/authorized`:

```text
printf 0 > /sys/bus/usb/devices/9-1/authorized
printf 1 > /sys/bus/usb/devices/9-1/authorized
```

Re-authorizing failed with an I/O error, and the same config error remained.

## Impact

No Linux raw-print or CUPS test can reach the printer until configuration succeeds.

## Next Actions

1. Power-cycle the physical printer and reconnect USB passthrough to the Debian VM.
2. Re-run `scripts/collect-linux.ps1`.
3. If the error remains, try a different USB controller mode or passthrough path.
4. Once `/dev/usb/lp0` appears, run the TSPL smoke tests from `experiments/`.
