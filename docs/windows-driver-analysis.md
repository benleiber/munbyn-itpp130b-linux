# Windows Driver Analysis

Capture date: 2026-06-13

## Installed Printer

The original research system had a Windows printer connection:

```text
Name: \\Windows print host\Munbyn ITPP130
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

Copied driver files are not redistributed in this public repository. Use `drivers/README.md` if you want to place your own local copies for analysis.

## Vendor Installer

The official shortlink `https://munbyn.biz/130Bwind` currently resolves through pCloud to:

```text
Munbyn-Win-Driver-Latest-v1.2.7.exe
```

The installer was downloaded locally during research, but it is not redistributed in this repository:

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

Summary output was produced locally; raw artifacts are excluded from the public repository.

## Protocol Evidence

The model data file `Munbyn_ITPP130.DDD`, when analyzed locally from the vendor driver package, contains the UTF-16 strings:

```text
Munbyn ITPP130
TSPL
```

The render DLL `MunbynWinLatestRender_64.dll`, when analyzed locally from the vendor driver package, contains TSPL command templates:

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

This finding was later confirmed by physical Linux prints using raw TSPL over `/dev/usb/lp0`.
