# Roadmap

This roadmap keeps the reusable printer layer separate from future applications that may call it.

## Milestone 1: Package Foundation

- Python package under `src/munbyn_itpp130b`.
- CLI entry point: `munbyn-itpp130b`.
- TSPL text and bitmap generation.
- PBM/PGM image input without third-party dependencies.
- Raw `/dev/usb/lp0` transport.
- Payload analysis and USBPcap extraction helpers.

Status: in progress. First package split into `transport/` and `generator/` modules is complete.

## Milestone 2: Protocol Confirmation

- Capture Windows USBPcap output for text, black rectangle, and shipping-label fixtures.
- Extract bulk OUT bytes.
- Compare against generated TSPL.
- Document any driver preamble, offsets, polarity, or copy-count differences.

Status: pending capture.

## Milestone 3: Common Shipping Label Inputs

- Add optional PNG support.
- Add optional PDF rasterization workflow.
- Normalize/crop/rotate common 4x6 labels.
- Preserve a clean API so callers can choose their own preprocessing pipeline.

Status: started for PNG and other Pillow-readable image formats through optional Pillow support.

## Milestone 4: Linux Transports

- Restore VM/host USB access.
- Validate `/dev/usb/lp0` raw transport.
- Add libusb bulk OUT transport if `usblp` is unreliable.
- Add status query support if the printer responds over bulk IN.

Status: blocked on USB configuration for live validation.

## Milestone 5: CUPS Integration

- Document raw queue setup.
- Validate `lp -o raw` with generated TSPL.
- Evaluate CUPS raster filter once generator behavior is confirmed.

Status: designed, not validated.

## Milestone 6: Public Release Prep

- Fill out installation docs.
- Add examples.
- Add fixture-driven tests.
- Decide package name/version policy.
- Publish with MIT license.

Status: started.
