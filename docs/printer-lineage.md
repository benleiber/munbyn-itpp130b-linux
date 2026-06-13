# Printer Lineage Research

## Current Assessment

The MUNBYN ITPP130B appears to be a TSPL-compatible direct thermal label printer sold under MUNBYN's RealWriter 130B branding.

Evidence:

- The installed MUNBYN Windows driver identifies the model language as `TSPL`.
- The driver includes related MUNBYN label models with the same `TSPL` model marker.
- The render DLL emits classic TSPL command templates.
- Public product pages describe generic 203 DPI direct thermal label printer behavior and USB/Bluetooth connectivity, but do not claim Linux support.

## Hardware Identity

Observed USB identity:

```text
VID: 5958
PID: 0130
Manufacturer: YXWL
Product: ITPP130B
```

`YXWL` is the USB manufacturer string exposed by the device. It is not the same as the retail brand `MUNBYN`, which supports the rebadge/private-label hypothesis.

## Related MUNBYN Models In The Driver

The installed driver package includes small `.DDD` model files for:

- `Munbyn ITPP130`
- `Munbyn ITPP249B`
- `Munbyn ITPP941`
- `Munbyn ITPP941P`
- `Munbyn P44S`
- `Munbyn RW301`
- `Munbyn RW301B`
- `Munbyn RW411`
- `Munbyn RW411B`

Most of these model files contain `TSPL`.

## Lineage Hypothesis

The device is likely not a TSC-manufactured printer, but it appears to implement enough of the TSC TSPL/TSPL2 command language for the Windows driver to render through TSPL.

The most useful compatibility family is therefore:

```text
TSC-compatible TSPL/TSPL2 203 DPI direct thermal label printer
```

rather than a specific retail model.

## Research Leads

- Search by USB ID: `5958:0130`, `VID_5958&PID_0130`.
- Search by USB manufacturer: `YXWL`.
- Search by language plus model: `ITPP130 TSPL`, `ITPP130B TSPL`, `Munbyn TSPL`.
- Compare against open-source TSPL drivers and CUPS filters for TSC-compatible label printers.

## Sources

- [MUNBYN ITPP130 product page](https://pos.munbyn.com/munbyn-itpp130-series-thermal-label-printer/)
- [MUNBYN driver download page](https://support.munbyn.com/hc/en-us/articles/6092502480787-Printer-Drivers-SDK-Download)
- [MUNBYN setup page](https://support.munbyn.com/hc/en-us/articles/20299513675411-Set-up-Munbyn-ITPP130-for-First-Use)
