# MUNBYN ITPP130B Linux Driver Toolkit

Reusable Linux-oriented TSPL toolkit for printing to the MUNBYN ITPP130B without a Windows print host.

The goal is a distributable printer layer that other Linux users, CUPS queues, scripts, or future web apps can call. This repo intentionally does not contain the phone upload web app.

## Current Status

- Device identity confirmed: `5958:0130`, manufacturer `YXWL`, product `ITPP130B`.
- USB descriptors identify a standard USB Printer Class interface:
  - class `7` Printer
  - subclass `1` Printer
  - protocol `2` Bidirectional
  - bulk IN endpoint `0x81`
  - bulk OUT endpoint `0x02`
- Windows driver analysis strongly indicates TSPL:
  - `drivers/Munbyn_ITPP130.DDD` contains `TSPL`.
  - `drivers/MunbynWinLatestRender_64.dll` contains TSPL templates including `SIZE`, `GAP`, `BITMAP`, `PRINT`, `DENSITY`, and `SPEED`.
- Linux USB passthrough currently blocks live printing: the kernel logs `can't set config #1, error -32`, and `/dev/usb/lp0` is not created.
- Protocol and generator work continue independently from USB access.
- Current image input support is PBM/PGM. PNG/PDF support is planned as an optional layer so the core package stays reusable.

## Repository Layout

- `src/munbyn_itpp130b/` - importable Python package.
- `docs/` - investigation notes and operating procedures.
- `drivers/` - copied Windows driver files and downloaded vendor installer.
- `captures/linux/` - raw Linux device captures.
- `captures/windows/` - reserved for USB traffic captures from known-good Windows prints.
- `scripts/` - repeatable collection and setup scripts.
- `tools/` - compatibility/helper scripts that call the package or analyze captures.
- `experiments/` - generated test payloads and protocol experiments.
- `findings/` - concise conclusions and next-action notes.
- `examples/` - library usage examples.
- `tests/` - package tests.

See [docs/package-architecture.md](docs/package-architecture.md) and [docs/roadmap.md](docs/roadmap.md).

## Intended Interfaces

CLI:

```bash
munbyn-itpp130b generate label.pbm --out label.tspl
munbyn-itpp130b print label.pbm --device /dev/usb/lp0
munbyn-itpp130b send label.tspl --device /dev/usb/lp0
munbyn-itpp130b identify
munbyn-itpp130b status
```

Python:

```python
from munbyn_itpp130b import Label, TSPLGenerator, USBTransport

tspl = TSPLGenerator(Label.shipping_4x6()).from_image("label.pbm")
USBTransport("/dev/usb/lp0").send(tspl)
```

## Quick Commands

Collect Linux descriptors from the Debian VM:

```powershell
.\scripts\collect-linux.ps1 -HostName 192.168.68.82 -User ben
```

Generate TSPL smoke-test payloads:

```powershell
python .\tools\tspl.py text --out experiments\tspl-text.prn --text "ITPP130B TSPL"
python .\tools\tspl.py black-rect --out experiments\tspl-black-rect.prn
python .\tools\tspl.py generate experiments\fixtures\black-rect.pbm --out experiments\tspl-fixture-image.prn
```

Analyze generated or captured TSPL:

```powershell
python .\tools\analyze_tspl.py experiments\tspl-black-rect.prn
```

Send a raw payload from the VM once the USB device is configured and `/dev/usb/lp0` exists:

```bash
sudo python3 tools/send_raw.py --device /dev/usb/lp0 experiments/tspl-text.prn
```

Run package tests:

```powershell
$env:PYTHONPATH='src'; python -m unittest discover -s tests
```

## Immediate Blocker

Linux can read descriptors, but the VM/kernel cannot set USB configuration 1:

```text
usb 9-1: can't set config #1, error -32
```

Until that is fixed, print-language tests cannot reach the printer from Linux. See `findings/linux-usb-configuration-blocker.md`.

This does not block Windows-capture comparison, TSPL generator work, CUPS print-path design, or printer-lineage research. See `findings/parallel-development-plan.md`.
