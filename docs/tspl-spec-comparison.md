# TSPL Specification Comparison

This project treats TSPL as the leading protocol and compares generated payloads against public TSPL/TSPL2 command references.

## Commands Used By The Generator

The current generator emits:

```text
SIZE <width> mm,<height> mm
GAP <gap> mm,0 mm
DENSITY <0-15>
SPEED <ips>
SET TEAR ON
CLS
TEXT ...
BITMAP x,y,width_bytes,height_dots,mode,<binary raster>
PRINT 1
```

## Spec Match

Public TSPL/TSPL2 manuals define the same command shapes:

- `SPEED n` sets print speed in inches per second.
- `DENSITY n` sets darkness, commonly `0` to `15`.
- `CLS` clears the image buffer and should be placed after media setup commands.
- `BITMAP X,Y,width,height,mode,bitmap data` draws raw bitmap data.
- `BITMAP width` is in bytes and `height` is in dots.
- `BITMAP mode` commonly supports `0` overwrite, `1` OR, and `2` XOR.
- At 200/203 DPI, public manuals use the rule of thumb `1 mm = 8 dots`.
- `SET TEAR ON/OFF` controls whether the label gap stops at the tear position.

These match the strings found inside `drivers/MunbynWinLatestRender_64.dll`:

```text
BITMAP 0,0,%d,%d,1,
PRINT 1,%d
SIZE %d mm,%d mm
GAP %.1f mm,%.1f mm
DENSITY %lu
SPEED %lu
SET TEAR ON
```

## Generator Notes

`tools/tspl.py` currently emits CRLF line endings and supports:

- Text smoke labels.
- Black rectangle raster labels.
- PBM/PGM image-to-TSPL raster conversion without third-party dependencies.

The image path writes `BITMAP` with mode `1` because the Windows driver template uses mode `1`.

## Remaining Confirmation Work

- Compare a generated raster payload against a Windows USBPcap capture of the same source image.
- Confirm whether Windows uses a preamble not visible in current DLL strings.
- Confirm raster polarity by comparing black/white source image regions to captured `BITMAP` bytes.
- Confirm whether the Windows driver uses `PRINT 1,%d` for copies while the generator uses `PRINT 1` for one copy.

## Sources

- [TSC TSPL/TSPL2 programming manual mirror](https://cleversoftsolutions.com/descargas/utilidades/Impresoras/Tsc/TSPL_TSPL2_Programming2.pdf)
- [Zebra TSPL Programming Guide](https://www.zebra.com/content/dam/support-dam/en/documentation/unrestricted/guide/software/zd100series-zd230series-zd888series-proman-en.pdf)
- [TSPL Command Set PDF](https://m.media-amazon.com/images/I/91GhRLzlgcL.pdf)
- [SET TEAR description in printer programming manual](https://vial.by/pdf/programming-manual-for-ht300.pdf)
