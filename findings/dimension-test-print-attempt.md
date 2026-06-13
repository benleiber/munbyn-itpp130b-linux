# 4x6 Dimension Test Print Attempt

Date: 2026-06-13

## Test Payload

Generated:

```text
experiments/dimension-test-4x6.tspl
```

Payload summary:

- 4x6 label size: `SIZE 101.6 mm,152.4 mm`
- full outer border
- inner border
- 100-dot tick marks on all edges
- large `TEST` made from repeated small `test` text blocks
- bottom text describing the full-dimension test

Analysis artifact:

```text
artifacts/raw/58-dimension-test-analysis.txt
```

## Linux VM Attempt

Copied payload to:

```text
user@debian-research-vm:/tmp/dimension-test-4x6.tspl
```

Attempted transports:

1. `/dev/usb/lp0` raw write
2. direct libusb set-configuration and bulk OUT write to endpoint `0x02`
3. USB device reset followed by `usblp` retry

Result:

```text
/dev/usb/lp0 did not exist
libusb open True
set_configuration -99
claim_interface -5
no /dev/usb/lp0 after reset
```

Conclusion: Linux still cannot configure the USB device, so the target Linux print path remains blocked below the TSPL/protocol layer.

Artifacts:

```text
artifacts/raw/59-dimension-test-print-attempt.txt
artifacts/raw/60-dimension-test-usb-reset-attempt.txt
```

## Windows Share Fallback Attempt

Sent the same raw TSPL payload to the existing Windows share:

```text
\\Windows print host\Munbyn
```

Command result:

```text
1 file(s) copied.
```

Observed physical result:

```text
Nothing printed.
```

Follow-up queue check:

```text
PrinterStatus: Normal
JobCount: 0
No visible stuck print jobs.
```

Artifact:

```text
artifacts/raw/61-dimension-test-windows-share-attempt.txt
```

Interpretation: the Windows share/spooler accepted the raw payload, but that is not evidence that the physical printer received or understood it. This fallback did not produce output and should not be counted as a successful print.
