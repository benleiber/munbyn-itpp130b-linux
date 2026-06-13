# Troubleshooting

## Printer Not Found

Check USB identity:

```bash
lsusb -d 5958:0130
munbyn-itpp130b identify
```

Expected device:

```text
ID 5958:0130 YXWL ITPP130B
```

## `/dev/usb/lp0` Missing

Check whether the kernel bound the printer to `usblp`:

```bash
lsusb -t
ls -l /dev/usb/lp0
```

If the printer is attached to a VM, make sure no other host or VM owns the USB device at the same time.

## Permission Denied

The device often appears as:

```text
crw-rw---- 1 root lp ... /dev/usb/lp0
```

Add your user to `lp`, then start a fresh login session:

```bash
sudo usermod -aG lp "$USER"
```

## USB Ownership Conflict

The printer must be owned by one system at a time. Do not attach it to a Windows VM, another guest VM, CUPS on another host, or another USB passthrough target while Linux is printing.

Symptoms can include:

- `can't set config #1, error -32`
- no `/dev/usb/lp0`
- jobs accepted by software but no physical output

Power-cycle the printer after changing USB ownership.

## Bitmap Looks Inverted

For the validated ITPP130B TSPL path:

- `0` bits print black
- `1` bits print white

Use `--invert` for normal black-on-white image artwork:

```bash
munbyn-itpp130b generate label.png --invert --out label.tspl
```

## Bitmap Clips At The Edge

v0.2.0 defaults image placement to a 24-dot safe margin:

```text
BITMAP 24,24,...
```

Use explicit offsets only for calibration or known-safe workflows:

```bash
munbyn-itpp130b generate label.png --invert --x 0 --y 0 --out edge-test.tspl
```
