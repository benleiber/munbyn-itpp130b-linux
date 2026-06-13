# MUNBYN ITPP130B Linux Driver Toolkit

Reusable Linux-oriented TSPL toolkit for printing to the MUNBYN ITPP130B without a Windows print host.

This repo is the printer layer only. It intentionally does not contain a phone upload web app, marketplace integration, or CUPS desktop workflow.

## Disclaimer

This is an unofficial community project. It is not affiliated with, endorsed by, or supported by MUNBYN. MUNBYN and ITPP130B are trademarks of their respective owners.

Use at your own risk. Thermal printers can waste labels, feed unexpectedly, or produce unintended output during testing. This software is provided without warranty.

## v0.2.0 Status

Confirmed working in `v0.2.0`:

- Identify the printer over USB: `5958:0130 YXWL ITPP130B`.
- Report Linux raw printer readiness through `/dev/usb/lp0`.
- Send raw TSPL/PRN bytes to the printer.
- Generate a simple TSPL text label.
- Print a generated text label from Linux.
- Generate TSPL `BITMAP` payloads.
- Convert PBM/PGM images without third-party dependencies.
- Convert PNG images when Pillow is installed.
- Print 4x6 bitmap calibration and PNG-derived fixtures.
- Apply a default 24-dot safe image margin to reduce edge clipping.

Validated commands:

```bash
munbyn-itpp130b identify
munbyn-itpp130b status
munbyn-itpp130b send experiments/tspl-text.prn --device /dev/usb/lp0
munbyn-itpp130b text --text "ITPP130B TSPL" --out /tmp/itpp130b-cli-test.tspl
munbyn-itpp130b text --text "ITPP130B TSPL" --device /dev/usb/lp0
munbyn-itpp130b generate label.png --invert --out label.tspl
```

Not yet part of `v0.2.0`:

- PDF input workflow.
- 4x6 shipping-label normalization.
- CUPS filter/backend.
- libusb direct transport.
- Official MUNBYN support.

## Hardware And Protocol

- Device identity: USB VID `5958`, PID `0130`.
- Manufacturer string: `YXWL`.
- Product string: `ITPP130B`.
- USB class: Printer Class, bidirectional protocol.
- Linux transport validated through `usblp` at `/dev/usb/lp0`.
- Printer language: TSPL, confirmed by Windows driver analysis and physical Linux prints.

## Debian Prerequisites

Install Python and USB utilities:

```bash
sudo apt-get update
sudo apt-get install -y python3 python3-pip python3-venv usbutils
```

On some Debian systems the venv package is versioned:

```bash
sudo apt-get install -y python3.11-venv
```

PNG input requires Pillow:

```bash
python -m pip install ".[image]"
```

## Installation

From the repo root on Linux:

```bash
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -e .
```

Confirm the CLI is available:

```bash
munbyn-itpp130b --help
```

## USB Ownership Warning

The printer must be owned by the Linux system running the toolkit.

Do not attach the printer to a Windows VM, another Proxmox guest, CUPS queue, or other host at the same time. A previous validation failure was caused by a Windows Proxmox VM still owning the USB device while Linux was also configured for passthrough.

Expected Linux device:

```bash
lsusb -d 5958:0130
ls -l /dev/usb/lp0
```

The raw printer node commonly appears as:

```text
crw-rw---- 1 root lp ... /dev/usb/lp0
```

If `munbyn-itpp130b status` reports that `/dev/usb/lp0` is not writable, add your user to the `lp` group and start a fresh login session:

```bash
sudo usermod -aG lp "$USER"
```

For a first validation, `sudo` can also be used with the send command.

## Quick Start

Identify the printer:

```bash
munbyn-itpp130b identify
```

Check transport readiness:

```bash
munbyn-itpp130b status
```

Generate a TSPL text label without printing:

```bash
munbyn-itpp130b text --text "ITPP130B TSPL" --out /tmp/itpp130b-cli-test.tspl
```

Send an existing TSPL payload:

```bash
munbyn-itpp130b send /tmp/itpp130b-cli-test.tspl --device /dev/usb/lp0
```

Generate and print a text label in one command:

```bash
munbyn-itpp130b text --text "ITPP130B TSPL" --device /dev/usb/lp0
```

Generate a PNG-derived TSPL bitmap payload:

```bash
munbyn-itpp130b generate label.png --invert --out /tmp/label.tspl
```

Image generation defaults to a 24-dot safe margin: `BITMAP 24,24,...`. Override it when needed:

```bash
munbyn-itpp130b generate label.png --invert --x 0 --y 0 --out /tmp/edge-test.tspl
```

## Python API

```python
from munbyn_itpp130b import Label, TSPLGenerator, USBTransport

label = Label.shipping_4x6()
payload = TSPLGenerator(label).text_label("ITPP130B TSPL")
USBTransport("/dev/usb/lp0").send(payload)
```

PNG/image example:

```python
from munbyn_itpp130b import Label, TSPLGenerator

payload = TSPLGenerator(Label.shipping_4x6()).from_image("label.png", invert=True)
```

## Repository Layout

- `src/munbyn_itpp130b/` - importable Python package.
- `docs/` - investigation notes and operating procedures.
- `drivers/` - copied Windows driver files and downloaded vendor installer.
- `captures/linux/` - raw Linux device captures.
- `captures/windows/` - reserved for USB traffic captures from known-good Windows prints.
- `scripts/` - repeatable collection and setup scripts.
- `tools/` - compatibility/helper scripts that call the package or analyze captures.
- `experiments/` - generated test payloads and protocol experiments.
- `findings/` - conclusions, validation notes, and release evidence.
- `examples/` - library usage examples.
- `tests/` - package tests.

## Validation Evidence

See:

- `findings/print-attempt-ledger.md`
- `findings/v0.1.0-gap-analysis.md`
- `findings/v0.1.0-clean-install-validation.md`
- `docs/bitmap-png-printing.md`
- `docs/PRIVACY_AND_ARTIFACTS.md`

`v0.2.0` passed real-hardware validation on a Debian research VM using `/dev/usb/lp0`.

## Tests

From the repo root:

```bash
PYTHONPATH=src python -m unittest discover -s tests
```

On PowerShell:

```powershell
$env:PYTHONPATH='src'; python -m unittest discover -s tests
```
