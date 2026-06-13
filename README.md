# MUNBYN ITPP130B Linux Driver Project

Research and implementation workspace for printing to the MUNBYN ITPP130B from Linux without a Windows print host.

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

## Repository Layout

- `docs/` - investigation notes and operating procedures.
- `drivers/` - copied Windows driver files and downloaded vendor installer.
- `captures/linux/` - raw Linux device captures.
- `captures/windows/` - reserved for USB traffic captures from known-good Windows prints.
- `scripts/` - repeatable collection and setup scripts.
- `tools/` - raw USB and TSPL utilities.
- `experiments/` - generated test payloads and protocol experiments.
- `findings/` - concise conclusions and next-action notes.

## Quick Commands

Collect Linux descriptors from the Debian VM:

```powershell
.\scripts\collect-linux.ps1 -HostName 192.168.68.82 -User ben
```

Generate TSPL smoke-test payloads:

```powershell
python .\tools\tspl.py text --output experiments\tspl-text.prn --text "ITPP130B TSPL"
python .\tools\tspl.py black-rect --output experiments\tspl-black-rect.prn
python .\tools\tspl.py image experiments\fixtures\black-rect.pbm --output experiments\tspl-fixture-image.prn
```

Analyze generated or captured TSPL:

```powershell
python .\tools\analyze_tspl.py experiments\tspl-black-rect.prn
```

Send a raw payload from the VM once the USB device is configured and `/dev/usb/lp0` exists:

```bash
sudo python3 tools/send_raw.py --device /dev/usb/lp0 experiments/tspl-text.prn
```

## Immediate Blocker

Linux can read descriptors, but the VM/kernel cannot set USB configuration 1:

```text
usb 9-1: can't set config #1, error -32
```

Until that is fixed, print-language tests cannot reach the printer from Linux. See `findings/linux-usb-configuration-blocker.md`.

This does not block Windows-capture comparison, TSPL generator work, CUPS print-path design, or printer-lineage research. See `findings/parallel-development-plan.md`.
