# Windows Driver Analysis

Capture date: 2026-06-13

## Installed Printer

Windows has a shared printer connection:

```text
Name: \\192.168.68.67\Munbyn ITPP130
DriverName: Munbyn ITPP130
PortName: USB001
Shared: True
ShareName: Munbyn
```

Driver metadata:

```text
Name: Munbyn ITPP130
Manufacturer: Munbyn
Provider: Munbyn Printer Driver
MajorVersion: 3
IsPackageAware: False
HardwareID: usbprint\printer_itpp130a244
Path: C:\WINDOWS\system32\spool\DRIVERS\x64\3\MunbynWinLatestRender_64.dll
ConfigFile: C:\WINDOWS\system32\spool\DRIVERS\x64\3\MunbynWinLatestRenderUI_64.dll
DataFile: C:\WINDOWS\system32\spool\DRIVERS\x64\3\Munbyn_ITPP130.DDD
```

Copied files are stored in `drivers/`.

## Vendor Installer

The official shortlink `https://munbyn.biz/130Bwind` currently resolves through pCloud to:

```text
Munbyn-Win-Driver-Latest-v1.2.7.exe
```

The downloaded installer is stored at:

```text
drivers/vendor/Munbyn-Win-Driver-Latest-v1.2.7.exe
```

MUNBYN's support page currently lists `ITPP130B/ITPP130(U)` as Windows and Mac supported, with Linux listed as `Non`.

Sources:

- [MUNBYN driver download page](https://support.munbyn.com/hc/en-us/articles/6092502480787-Printer-Drivers-SDK-Download)
- [MUNBYN ITPP130 first setup page](https://support.munbyn.com/hc/en-us/articles/20299513675411-Set-up-Munbyn-ITPP130-for-First-Use)

## Search Terms

The driver files were searched for:

```text
TSPL, TSC, ZPL, EPL, CPCL, ESC/POS, Beeprt, Raster, Label, Thermal,
BITMAP, DENSITY, SPEED, SIZE, GAP, CLS, TEXT, BARCODE
```

Summary output is in `artifacts/raw/54-driver-term-summary.txt`.

## Protocol Evidence

The model data file `drivers/Munbyn_ITPP130.DDD` contains the UTF-16 strings:

```text
Munbyn ITPP130
TSPL
```

The render DLL `drivers/MunbynWinLatestRender_64.dll` contains TSPL command templates:

```text
BITMAP 0,0,%d,%d,1,
PRINT 1,%d
SIZE %d mm,%d mm
GAP %.1f mm,%.1f mm
GAP 0 mm,0 mm
BLINE %.1f mm,%.1f mm
DENSITY %lu
SPEED %lu
SPEED %lu,%lu
SET TEAR ON
```

## Conclusion

The Windows driver strongly indicates that the MUNBYN ITPP130B print path is TSPL-compatible, using TSPL `BITMAP` raster output rather than ZPL, EPL, CPCL, or ESC/POS as the primary language.

The next useful proof is a Linux raw write of a simple TSPL payload, but that currently depends on resolving the USB configuration failure documented in `findings/linux-usb-configuration-blocker.md`.
