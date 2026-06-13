# Print Attempt Manager Summary

Date: 2026-06-13

## Executive Summary

Verified physical feed has now been achieved.

Earlier, `ATTEMPT-009` showed the feed button did nothing. After a power-cycle, `ATTEMPT-010` showed the printer lit blue, beeped once medium-length and once short at power-on, and a normal FEED press worked. The printer is therefore not in a total hardware/feed failure state. Priority should move to USB ownership and transport.

## Serialized Attempt Table

| Attempt | Test | Payload | Transport | Physical Result | Software Result |
| --- | --- | --- | --- | --- | --- |
| ATTEMPT-001 | Manual official Windows driver print | 4x6 `WINDOWS DRIVER TEST` | Windows app -> official MUNBYN driver -> shared printer | did nothing | not captured |
| ATTEMPT-002 | Manual Windows printer test page | Windows/driver test page | Windows printer properties -> official driver | did nothing | not captured |
| ATTEMPT-003 | Codex-initiated Windows test page | PrintUIEntry test page | local shared-printer connection -> remote Windows queue | did nothing | job created and queue cleared |
| ATTEMPT-004 | Codex-initiated Windows GDI print | 4x6 `ATTEMPT 004 GDI TEST` with border | .NET PrintDocument/GDI -> official driver -> shared queue | did nothing | job created and queue cleared |
| ATTEMPT-005 | Remote host PrintUIEntry | remote Windows test page | PrintUIEntry targeting `192.168.68.67` local queue | inconclusive | command hung before remote job |
| ATTEMPT-006 | Remote CIM/WMI test page | remote Windows test page | WinRM/CIM `Win32_Printer.PrintTestPage` | inconclusive | blocked by WinRM TrustedHosts/HTTPS |
| ATTEMPT-007 | Remote DCOM WMI test page | remote Windows test page | DCOM WMI `PrintTestPage` | inconclusive | access denied before job |
| ATTEMPT-008 | Win32 RAW spooler write | existing `dimension-test-4x6.tspl` | OpenPrinter/WritePrinter RAW -> shared queue | did nothing | wrote 3453 bytes, job created and queue cleared |
| ATTEMPT-009 | Hardware feed button | none | physical feed button | did nothing | no software involved |
| ATTEMPT-010 | Hardware feed after power-cycle | none | physical feed button | fed blank label | blue LED, medium beep then short beep at power-on |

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

- Remote host `192.168.68.67` is reachable.
- Share exists: `\\192.168.68.67\Munbyn`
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

## Current Hypotheses

1. USB ownership may be confused between Proxmox/Debian passthrough and the Windows host queue.
2. The Windows print queue may be stale: it accepts jobs but is not connected to the physical printer.
3. The Linux VM transport is blocked at USB configuration, independently of protocol.
4. The printer may have been in a hung state before power-cycle, but the physical feed path now works.
5. The protocol is likely TSPL, but physical software-driven print is still not verified.

## External Review Questions

1. Why would a MUNBYN ITPP130B fail to feed from its physical feed button?
2. Does this model require a long-press, cover-close calibration, label detection reset, or specific power/media state before feed works?
3. Can Proxmox USB passthrough leave the printer visible to Debian but unable to set configuration with `error -32`?
4. Can Windows show a stale USB001 printer with `Dynamic Print Monitor` while the device is attached to a VM?
5. What is the safest way to reassign the USB printer exclusively to one host for testing?
6. Should the next host-level test be performed on the Proxmox host directly, Windows host directly, or Debian VM after changing passthrough mode?

## Recommended Next Steps

1. Confirm the printer is assigned to exactly one host: the Linux research VM.
2. Check whether Debian still sees `5958:0130` and whether `/dev/usb/lp0` appears after Windows VM shutdown/USB removal.
3. If Debian owns the USB device and configures successfully, run exactly one Linux transport attempt.
4. If Windows owns the device, run exactly one official-driver print and capture with USBPcap if it physically prints.
5. If USB configuration still fails in Debian, focus on Proxmox passthrough/ownership before protocol work.
