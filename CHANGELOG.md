# Changelog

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
