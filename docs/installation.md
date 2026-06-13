# Installation

The package is currently alpha and intended for local development.

## Developer Install

From the repo root:

```bash
python3 -m pip install -e .
```

Then:

```bash
munbyn-itpp130b --help
munbyn-itpp130b text --out /tmp/text.tspl
munbyn-itpp130b generate experiments/fixtures/black-rect.pbm --out /tmp/label.tspl
```

## Linux Runtime Requirements

Core package:

- Python 3.10+
- No required third-party Python dependencies for PBM/PGM input.

Useful system tools:

- `usbutils` for `lsusb`.
- `cups` for CUPS raw queue experiments.
- `tshark` for USBPcap analysis.
- ImageMagick, Poppler, or Pillow later for PNG/PDF conversion workflows.

## Raw USB Device Path

The simplest transport expects:

```text
/dev/usb/lp0
```

That requires the printer to configure successfully and bind to `usblp`.

## CUPS Raw Queue Sketch

Once Linux USB access works, a raw queue may be enough:

```bash
sudo lpadmin -p munbyn-itpp130b -E -v usb://... -m raw
lp -d munbyn-itpp130b -o raw label.tspl
```

Exact `usb://...` URI must come from:

```bash
lpinfo -v
```
