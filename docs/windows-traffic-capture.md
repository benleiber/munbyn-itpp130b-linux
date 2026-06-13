# Windows Traffic Capture Procedure

Goal: capture known-good USB traffic from Windows so the Linux implementation can reproduce the exact command stream.

## Recommended Tooling

- USBPcap on the Windows print host.
- Wireshark for decoding and exporting captured USB bulk transfers.
- A simple known-good source document for each test.

## Capture Cases

Store captures under `captures/windows/`:

- `plain-text/` - one text label.
- `black-rectangle/` - a solid rectangle.
- `shipping-label/` - a real 4x6 label.

## Procedure

1. Start USBPcap on the controller containing the MUNBYN printer.
2. Begin capture before submitting the print job.
3. Print exactly one label.
4. Stop capture after the printer finishes.
5. Save the raw `.pcapng`.
6. Export bulk OUT payload bytes as a separate `.bin` if possible.
7. Record the Windows printer settings used: label size, density, speed, orientation, copies.

## What To Identify

- Initial commands before `SIZE`.
- Page-size and gap commands.
- Raster command shape, especially `BITMAP` width bytes and height.
- Raster byte polarity.
- Final `PRINT` command.
- Any bulk IN status reads.

## Notes

The driver already exposes TSPL templates, so the capture is mainly needed to confirm exact defaults and raster polarity, not to discover the language from scratch.
