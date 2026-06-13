# Proxmox USB Passthrough Investigation

The Debian VM currently sees the MUNBYN descriptors but cannot configure the device:

```text
usb 9-1: can't set config #1, error -32
```

This should be investigated separately from protocol work.

## Working Theory

The printer is being passed through far enough for descriptor reads, but SET_CONFIGURATION fails. Likely causes include:

- Unstable physical USB connection or power state.
- Passthrough through an emulated controller mode the device dislikes.
- Host kernel holding or resetting the device.
- USB autosuspend/power-management interactions.
- Device firmware state after Windows/VM handoff.

## Proxmox Checks

On the Proxmox host:

```bash
lsusb -d 5958:0130 -v
dmesg -w
qm config <vmid>
```

Check whether passthrough is by device ID, port, or host bus/device.

## Remediation Experiments

Run these one at a time and record results:

1. Power-cycle the printer, then boot the VM.
2. Move the printer to another physical USB port.
3. Pass through the whole USB controller if practical.
4. Try a different VM USB controller model.
5. Disable autosuspend for this device on the host.
6. Ensure the printer is not simultaneously attached to another VM or host process.
7. Try USB 2.0 path if currently attached through an xHCI path.

## Success Signal

Inside Debian:

```bash
sudo modprobe usblp
ls -l /dev/usb/lp0
lpinfo -v
```

Expected:

```text
/dev/usb/lp0
direct usb://...
```
