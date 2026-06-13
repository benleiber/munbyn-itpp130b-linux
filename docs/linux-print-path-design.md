# Linux Print Path Design

This design proceeds independently from current USB passthrough availability.

## Layer 1: TSPL Generator

`src/munbyn_itpp130b/protocol.py` generates raw TSPL payloads through `TSPLGenerator`.

`tools/tspl.py` is now a compatibility wrapper around the package CLI.

- `text`
- `black-rect`
- `image` from PBM/PGM

The image pipeline:

```text
input image -> 1-bit raster -> TSPL BITMAP -> raw .prn payload
```

For now, PBM/PGM keeps the core tool dependency-free. PNG/PDF support can be added later through Pillow, ImageMagick, Poppler, or a wrapper script.

## Layer 2: Raw Sender

`tools/send_raw.py` writes a payload to a device node:

```bash
sudo python3 tools/send_raw.py --device /dev/usb/lp0 label.prn
```

Alternative send paths to support later:

- CUPS raw queue.
- libusb bulk OUT directly to endpoint `0x02`.
- Network/IPP raw backend if the printer is attached to another Linux host.

## Layer 3: CLI

Target command:

```bash
print-label input.pbm
```

Planned behavior:

1. Convert input to 1-bit raster at 203 DPI.
2. Generate TSPL `BITMAP` payload.
3. Send to configured backend.
4. Log payload metadata and printer response if available.

## Layer 4: CUPS

Two viable CUPS paths:

Option A: raw queue

```text
application/vnd.cups-raw -> TSPL bytes -> usb://...
```

Option B: raster filter

```text
CUPS raster -> TSPL BITMAP -> backend
```

Option A is simpler once a reliable CLI generator exists. Option B is more native for desktop print dialogs.

## Current Gating Item

USB access must eventually be restored for final validation, but generator and capture-comparison work can proceed without it.
