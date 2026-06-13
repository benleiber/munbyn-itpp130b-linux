# Package Architecture

This repo is the reusable printer layer for the MUNBYN ITPP130B. It is not the phone upload web app.

## Boundaries

In scope:

- TSPL protocol generation.
- Image-to-raster conversion suitable for 4x6 shipping labels.
- Raw transport abstraction.
- CLI entry point.
- Python library API.
- CUPS/raw queue documentation.
- Fixtures and capture-comparison tools.

Out of scope:

- Browser upload UI.
- User accounts.
- Job history UI.
- Etsy/eBay integrations.
- General document-management workflow.

The future web app should call this package as a library or shell out to the CLI.

## Modules

```text
src/munbyn_itpp130b/
  __init__.py       Public package exports.
  label.py          Physical label defaults and sizing.
  generator/
    tspl.py         TSPL payload generation.
    image.py        Image/PBM/PGM/optional Pillow input.
    bitmap.py       Packed 1-bit raster model.
  transport/
    usblp.py        Output transport for /dev/usb/lp0.
    detect.py       USB printer discovery.
    status.py       Ownership/readiness checks.
  protocol.py       Compatibility shim for older imports.
  image.py          Compatibility shim for older imports.
  discovery.py      Compatibility shim for older imports.
  cli.py            munbyn-itpp130b command line interface.
```

## Public API Target

```python
from munbyn_itpp130b import Label, TSPLGenerator, USBTransport

label = Label.shipping_4x6()
tspl = TSPLGenerator(label).from_image("label.pbm")
USBTransport("/dev/usb/lp0").send(tspl)
```

## CLI Target

```bash
munbyn-itpp130b generate label.pbm --out label.tspl
munbyn-itpp130b print label.pbm --device /dev/usb/lp0
munbyn-itpp130b send label.tspl --device /dev/usb/lp0
munbyn-itpp130b identify
munbyn-itpp130b status
```

## Separation Of Concerns

Protocol generation:

- Owns TSPL commands.
- Does not know about USB, CUPS, or web apps.

Image processing:

- Produces packed monochrome raster bytes.
- Starts with PBM/PGM support to avoid dependency churn.
- Can add optional PNG/PDF adapters later.

Transport:

- Owns writing bytes to a target.
- Current implementation supports Linux `usblp` device nodes.
- Future implementation can add libusb bulk OUT and CUPS backends.

CLI:

- Thin wrapper around the public API.
- Suitable for shell workflows and future package install.

CUPS integration:

- Starts with documented raw queue.
- Can mature into a CUPS raster filter after generator behavior is confirmed.
