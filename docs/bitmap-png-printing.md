# Bitmap And PNG Printing

This document records the v0.2.0 bitmap findings for the MUNBYN ITPP130B.

## TSPL BITMAP

The package generates TSPL `BITMAP` commands:

```text
BITMAP x,y,width_bytes,height_dots,1,<packed raster bytes>
```

For a 4x6 label at 203 DPI, the validated full-label raster size is:

```text
812 x 1218 dots
102 bytes x 1218 rows
```

## Bitmap Polarity

Physical validation showed that the tested ITPP130B renders packed bitmap bits opposite of the first assumption:

- `0` bits print black.
- `1` bits print white.

For image input, use `--invert` when converting normal black-on-white artwork:

```bash
munbyn-itpp130b generate label.png --invert --out label.tspl
```

## Printable Area

`TEST-009` printed nested borders at nominal edge and 2, 4, 8, 16, and 24 dot insets. The edge-touching borders printed, but content close to the label edge is sensitive to physical media placement and can creep or clip.

Default v0.2.0 image placement uses a conservative safe margin:

```text
x = 24 dots
y = 24 dots
```

Generated image payloads therefore default to:

```text
BITMAP 24,24,...
```

Override the placement explicitly for calibration or edge tests:

```bash
munbyn-itpp130b generate label.png --invert --x 0 --y 0 --out edge-test.tspl
```

## PNG Requirements

PNG support uses Pillow and is optional:

```bash
python -m pip install ".[image]"
```

PBM and PGM input remain dependency-free.

## Validated Physical Tests

- `TEST-006-R1`: 4x6 border/dimension bitmap printed correctly with inverted raster data.
- `TEST-007`: solid black rectangle printed using the observed black polarity.
- `TEST-008`: PNG-derived pattern printed, but edge placement was too close.
- `TEST-009`: printable-area calibration established the 24-dot safe margin.
- `TEST-010`: PNG-derived pattern printed fully inside the label using the default safe margin.
