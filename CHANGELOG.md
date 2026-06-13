# Changelog

## Unreleased

- Confirmed first physical Linux print through `/dev/usb/lp0`: `ITPP130B TSPL`.
- Identified previous Linux `SET_CONFIGURATION` failure as likely USB ownership conflict with the Windows Proxmox VM.
- Refactored package toward reusable toolkit architecture:
  - `munbyn_itpp130b.transport.usblp`
  - `munbyn_itpp130b.transport.detect`
  - `munbyn_itpp130b.transport.status`
  - `munbyn_itpp130b.generator.tspl`
  - `munbyn_itpp130b.generator.image`
  - `munbyn_itpp130b.generator.bitmap`
- Added structured identify/status objects for CLI and library use.
- Added optional Pillow-based image loading path for PNG and other common image formats when Pillow is installed.
