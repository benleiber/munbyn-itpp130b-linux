# Legal Notes

This is an unofficial community project for the MUNBYN ITPP130B thermal label printer.

## Affiliation

This project is not affiliated with, endorsed by, sponsored by, or supported by MUNBYN.

MUNBYN and ITPP130B are trademarks of their respective owners. Product names are used only to identify hardware compatibility.

## License

The project source code is released under the MIT License. See `LICENSE`.

## Warranty

The software is provided as-is, without warranty. Use at your own risk.

Thermal printers can waste labels, feed unexpectedly, or print unintended output while testing. Confirm payloads with non-critical media before using the toolkit in a workflow that matters.

## Vendor Files

This repository does not redistribute MUNBYN proprietary driver binaries, installers, DLLs, DDD files, INF/CAT files, or extracted Windows spooler files.

If you want to reproduce the Windows-driver analysis, download official driver files from MUNBYN yourself and keep them local. See `drivers/README.md`.

## Dependencies

The core package uses the Python standard library.

Pillow is an optional dependency for PNG and other image inputs. Pillow is distributed under the open-source HPND License, which is compatible with this MIT-licensed project.
