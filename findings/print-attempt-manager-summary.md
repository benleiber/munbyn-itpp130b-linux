# Print Attempt Manager Summary

Date: 2026-06-13

## Executive Summary

Verified Linux software-driven print has now been achieved.

Earlier, `ATTEMPT-009` showed the feed button did nothing. After a power-cycle, `ATTEMPT-010` showed the printer lit blue, beeped once medium-length and once short at power-on, and a normal FEED press worked. The printer is therefore not in a total hardware/feed failure state. Priority should move to USB ownership and transport.

After the Windows Proxmox VM was shut down and the printer was removed from that VM's USB devices, the Linux research VM configured the printer successfully. `ATTEMPT-012` wrote the existing TSPL text payload to `/dev/usb/lp0`, and the physical printer printed:

```text
ITPP130B TSPL
```

## Serialized Attempt Table

| Attempt | Test | Payload | Transport | Physical Result | Software Result |
| --- | --- | --- | --- | --- | --- |
| ATTEMPT-001 | Manual official Windows driver print | 4x6 `WINDOWS DRIVER TEST` | Windows app -> official MUNBYN driver -> shared printer | did nothing | not captured |
| ATTEMPT-002 | Manual Windows printer test page | Windows/driver test page | Windows printer properties -> official driver | did nothing | not captured |
| ATTEMPT-003 | Codex-initiated Windows test page | PrintUIEntry test page | local shared-printer connection -> remote Windows queue | did nothing | job created and queue cleared |
| ATTEMPT-004 | Codex-initiated Windows GDI print | 4x6 `ATTEMPT 004 GDI TEST` with border | .NET PrintDocument/GDI -> official driver -> shared queue | did nothing | job created and queue cleared |
| ATTEMPT-005 | Remote host PrintUIEntry | remote Windows test page | PrintUIEntry targeting `Windows print host` local queue | inconclusive | command hung before remote job |
| ATTEMPT-006 | Remote CIM/WMI test page | remote Windows test page | WinRM/CIM `Win32_Printer.PrintTestPage` | inconclusive | blocked by WinRM TrustedHosts/HTTPS |
| ATTEMPT-007 | Remote DCOM WMI test page | remote Windows test page | DCOM WMI `PrintTestPage` | inconclusive | access denied before job |
| ATTEMPT-008 | Win32 RAW spooler write | existing `dimension-test-4x6.tspl` | OpenPrinter/WritePrinter RAW -> shared queue | did nothing | wrote 3453 bytes, job created and queue cleared |
| ATTEMPT-009 | Hardware feed button | none | physical feed button | did nothing | no software involved |
| ATTEMPT-010 | Hardware feed after power-cycle | none | physical feed button | fed blank label | blue LED, medium beep then short beep at power-on |
| ATTEMPT-011 | Linux USB ownership check | none | Proxmox passthrough -> Debian VM -> usblp | not applicable | `/dev/usb/lp0` appeared |
| ATTEMPT-012 | Linux raw usblp TSPL print | existing `tspl-text.prn` | Debian VM -> `/dev/usb/lp0` -> printer | printed | wrote 124 bytes; printed `ITPP130B TSPL` |

## Technical Evidence

Known USB/device facts:

- Device: `5958:0130 YXWL ITPP130B`
- USB class: Printer class 7, subclass 1, bidirectional protocol 2
- Endpoints: bulk OUT `0x02`, bulk IN `0x81`

Linux VM issue:

```text
Earlier: usb 9-1: can't set config #1, error -32
After Windows VM shutdown/removal: usblp binds and /dev/usb/lp0 exists
```

Consequences:

- Earlier, `/dev/usb/lp0` was not created and `usblp` could not bind.
- After ownership cleanup, Debian reports `Driver=usblp` and `/dev/usb/lp0`.

Windows shared-printer observations:

- Remote host `Windows print host` is reachable.
- Share exists: `\\Windows print host\Munbyn`
- Remote queue reports:

```text
Name: Munbyn ITPP130
PortName: USB001
Description: Printer ITPP130
PortMonitor: Dynamic Print Monitor
DriverName: Munbyn ITPP130
Datatype: RAW
PrintProcessor: winprint
```

Important interpretation:

- Jobs can be accepted and cleared by Windows without physical output.
- The vendor `Dynamic Print Monitor` means the shared queue is not a transparent raw USB pipe.
- If Debian currently sees the USB device, Windows may not actually own the physical printer despite having a configured USB001 queue.
- Later discovery: the Windows Proxmox VM that previously ran the printer was still on. It has now been shut down and the printer is being removed from that VM as a USB device; only the Linux research VM should have passthrough now.

Protocol evidence remains strong but unverified by physical print:

- `Munbyn_ITPP130.DDD` contains `TSPL`.
- Render DLL contains TSPL command templates: `SIZE`, `GAP`, `BITMAP`, `PRINT`, `DENSITY`, `SPEED`, `SET TEAR ON`.
- No attempt has proven that TSPL bytes reached the physical printer.

## Current Conclusions

1. The earlier Linux `can't set config #1, error -32` was most likely USB ownership/passthrough conflict with the Windows Proxmox VM.
2. The printer hardware/feed path works after power-cycle.
3. Linux raw `usblp` transport works when the Linux research VM exclusively owns the USB device.
4. TSPL is physically confirmed for at least a small text payload.
5. The Windows shared queue was not a reliable proof of physical printer ownership; it accepted/cleared jobs without output.

## External Review Questions

1. Why would a MUNBYN ITPP130B fail to feed from its physical feed button?
2. Does this model require a long-press, cover-close calibration, label detection reset, or specific power/media state before feed works?
3. Can Proxmox USB passthrough leave the printer visible to Debian but unable to set configuration with `error -32`?
4. Can Windows show a stale USB001 printer with `Dynamic Print Monitor` while the device is attached to a VM?
5. What is the safest way to reassign the USB printer exclusively to one host for testing?
6. Should the next host-level test be performed on the Proxmox host directly, Windows host directly, or Debian VM after changing passthrough mode?

## Recommended Next Steps

1. Keep the printer assigned exclusively to the Linux research VM for now.
2. Run the next serialized Linux print attempt with the existing 4x6 dimension payload.
3. If the dimension payload prints correctly, continue toward image/raster 4x6 shipping-label pipeline.
4. Document the ownership fix clearly for future users.
5. Windows USBPcap capture is no longer required for first proof, but can still be useful for comparing Windows defaults later.
