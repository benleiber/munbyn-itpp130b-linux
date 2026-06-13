# Parallel Development Plan

The USB configuration issue is not the sole blocker. Work proceeds on four tracks.

## Track A: Protocol Confirmation

- Compare generated TSPL payloads with Windows USBPcap bulk OUT captures.
- Validate command forms against public TSPL references.
- Record compatibility deltas in `docs/windows-output-comparison.md`.

## Track B: TSPL Generator

- Expand `tools/tspl.py` into a complete label generator.
- Keep the core dependency-free where practical.
- Add optional adapters for PNG/PDF conversion later.
- Use `tools/analyze_tspl.py` to inspect output deterministically.

## Track C: Capture Workflow

- Capture known-good Windows prints.
- Extract bulk OUT streams with `tools/extract_usbpcap_bulk.py`.
- Compare command/raster structure against generated `.prn` files.

## Track D: Linux Transport

- Continue Proxmox USB passthrough diagnosis separately.
- Design both `/dev/usb/lp0` and libusb send paths.
- Plan CUPS raw queue first, then a CUPS raster filter if needed.

## Updated Success Criteria

- Protocol confirmed.
- TSPL generator implemented.
- Linux print path designed.
- USB access restored.
