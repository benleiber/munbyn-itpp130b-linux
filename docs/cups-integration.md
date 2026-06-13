# CUPS Integration

The first distributable Linux path should favor a raw TSPL queue before building a full CUPS raster filter.

## Phase 1: Raw Queue

The toolkit generates TSPL:

```bash
munbyn-itpp130b generate label.pbm --out label.tspl
```

CUPS sends the raw bytes:

```bash
lp -d munbyn-itpp130b -o raw label.tspl
```

Benefits:

- Minimal moving parts.
- Easy to debug with captured `.tspl` files.
- Keeps protocol generator independent from CUPS.

## Phase 2: CLI Wrapper Backend

A shell or Python backend can call:

```bash
munbyn-itpp130b print input.pbm
```

This is useful for automation but still avoids CUPS raster complexity.

## Phase 3: Raster Filter

After Windows capture comparison confirms raster polarity and command defaults:

```text
CUPS raster -> munbyn_itpp130b image/raster layer -> TSPL -> backend
```

Open questions:

- Which PPD/filter metadata is needed for 4x6 labels?
- Whether CUPS should own PDF rasterization or this package should.
- How to expose density, speed, gap, and tear settings as print options.
