# Windows Output Comparison Plan

Goal: prove whether this project's generated TSPL matches the known-good Windows driver output.

## Fixed Inputs

Use simple deterministic source labels:

1. Text-only label: `ITPP130B TSPL`.
2. Black rectangle at `20,20`, `160x80` dots.
3. Full 4x6 raster test pattern with border, horizontal bars, and QR-like blocks.

The repo already includes generated payloads:

- `experiments/tspl-text.prn`
- `experiments/tspl-black-rect.prn`

## Windows Capture

Capture one Windows print per fixed input with USBPcap and store:

```text
captures/windows/text/text.pcapng
captures/windows/text/bulk-out.bin
captures/windows/black-rect/black-rect.pcapng
captures/windows/black-rect/bulk-out.bin
```

Use `docs/windows-traffic-capture.md` for the capture procedure.

## Extraction

If `tshark` is installed:

```powershell
python .\tools\extract_usbpcap_bulk.py captures\windows\black-rect\black-rect.pcapng --out captures\windows\black-rect\bulk-out.bin --endpoint 0x02
```

If multiple USB devices are present, add `--bus-id` and `--device-address` after identifying them in Wireshark.

## Analysis

Summarize generated output:

```powershell
python .\tools\analyze_tspl.py experiments\tspl-black-rect.prn
```

Summarize captured output:

```powershell
python .\tools\analyze_tspl.py captures\windows\black-rect\bulk-out.bin
```

Compare:

- Command order.
- `SIZE` and `GAP` values.
- `DENSITY`, `SPEED`, `SET TEAR`.
- `BITMAP` x/y, width bytes, height dots, mode.
- Raster byte count.
- Raster SHA-256 for identical images.
- Polarity: black pixels should map to set bits if the source and Windows output match this generator.

## Expected Differences

The Windows driver may include:

- Initialization commands before `SIZE`.
- `PRINT 1,<copies>` instead of `PRINT 1`.
- Driver-specific feed or tear settings.
- Page offsets from driver margins.

These should be documented as compatibility deltas, not immediate failures.
