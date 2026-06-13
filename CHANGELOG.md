# Changelog

## v0.2.0 - 2026-06-13

- Confirmed TSPL `BITMAP` printing on the physical ITPP130B.
- Confirmed 4x6 bitmap dimensions using a border/dimension physical test.
- Confirmed PNG input conversion through optional Pillow dependency.
- Confirmed PNG-derived bitmap print after adding a default 24-dot safe image margin.
- Documented observed bitmap polarity: for the tested ITPP130B TSPL path, zero bits printed black and one bits printed white.
- Added deterministic bitmap fixture generation and tests for:
  - raster byte packing
  - TSPL `BITMAP` command dimensions
  - PNG fixture conversion
  - default safe margin and explicit offset overrides
- Added physical validation artifacts for:
  - `TEST-006-R1` 4x6 border/dimension label
  - `TEST-007` solid black rectangle
  - `TEST-008` PNG-derived pattern
  - `TEST-009` printable-area calibration
  - `TEST-010` PNG-derived pattern with safe margin

## v0.1.0 - 2026-06-13

- Confirmed physical Linux printing through `/dev/usb/lp0`.
- Confirmed TSPL by physical print of `ITPP130B TSPL` from Linux.
- Identified previous Linux `SET_CONFIGURATION` failure as a USB ownership conflict with the Windows Proxmox VM.
- Validated v0.1.0 commands on the Debian research VM:
  - `munbyn-itpp130b identify`
  - `munbyn-itpp130b status`
  - `munbyn-itpp130b send experiments/tspl-text.prn --device /dev/usb/lp0`
  - `munbyn-itpp130b text --text "ITPP130B TSPL" --out /tmp/itpp130b-cli-test.tspl`
  - `munbyn-itpp130b text --text "ITPP130B TSPL" --device /dev/usb/lp0`
- Validated clean editable install from source in a fresh Debian virtual environment.
- Documented Debian prerequisites and `/dev/usb/lp0` group-permission requirement.
- Refactored package toward reusable toolkit architecture:
  - `munbyn_itpp130b.transport.usblp`
  - `munbyn_itpp130b.transport.detect`
  - `munbyn_itpp130b.transport.status`
  - `munbyn_itpp130b.generator.tspl`
  - `munbyn_itpp130b.generator.image`
  - `munbyn_itpp130b.generator.bitmap`
- Added structured identify/status objects for CLI and library use.
- Added optional Pillow-based image loading path for PNG and other common image formats when Pillow is installed.
