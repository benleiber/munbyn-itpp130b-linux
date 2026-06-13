# Protocol Identification

## Leading Protocol: TSPL

Evidence points to TSPL:

- The installed Windows model data file for `Munbyn ITPP130` contains `TSPL`.
- The Windows render DLL contains TSPL templates for page size, gap, density, speed, bitmap raster, and print count.
- Similar MUNBYN label models in the same driver package also use `TSPL`.

## Candidate Test Payload

A minimal TSPL text payload:

```text
SIZE 100 mm,150 mm
GAP 3 mm,0 mm
DENSITY 8
SPEED 4
CLS
TEXT 20,20,"0",0,1,1,"ITPP130B TSPL"
PRINT 1
```

A raster payload should use:

```text
BITMAP x,y,width_bytes,height,mode,<binary raster>
PRINT 1
```

The Windows driver's command template uses:

```text
BITMAP 0,0,%d,%d,1,
```

where the first `%d` is expected to be width in bytes and the second is height in dots.

## Open Questions

- Does the printer accept plain TSPL text commands over USB once the Linux USB configuration issue is fixed?
- Does it require CRLF line endings? The test generator currently emits CRLF, which is common for TSPL.
- Does it require a status query or initialization sequence before the first print?
- What exact raster polarity does the device expect for `BITMAP` mode `1`?

## Research Notes

MUNBYN currently lists no Linux driver for `ITPP130B/ITPP130(U)`, but the Windows driver evidence suggests an open TSPL generator may be enough.

Sources:

- [MUNBYN driver download page](https://support.munbyn.com/hc/en-us/articles/6092502480787-Printer-Drivers-SDK-Download)
- [MUNBYN ITPP130 first setup page](https://support.munbyn.com/hc/en-us/articles/20299513675411-Set-up-Munbyn-ITPP130-for-First-Use)
