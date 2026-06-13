# Print Attempt Manager Summary

Date: 2026-06-13

## Executive Summary

No verified physical output has been achieved.

The most important new fact is `ATTEMPT-009`: pressing the physical feed button produced no label feed and no print. That bypasses all protocol, Windows, Linux, USB, CUPS, and spooler paths. Before further protocol or replay work, the printer's physical ready state, power, media, button behavior, and current USB ownership should be reviewed.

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

## Technical Evidence

Known USB/device facts:

- Device: `5958:0130 YXWL ITPP130B`
- USB class: Printer class 7, subclass 1, bidirectional protocol 2
- Endpoints: bulk OUT `0x02`, bulk IN `0x81`

Linux VM issue:

```text
usb 9-1: can't set config #1, error -32
```

Consequences:

- `/dev/usb/lp0` is not created.
- `usblp` cannot bind.
- direct libusb can open the device but cannot set configuration or claim interface.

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

Protocol evidence remains strong but unverified by physical print:

- `Munbyn_ITPP130.DDD` contains `TSPL`.
- Render DLL contains TSPL command templates: `SIZE`, `GAP`, `BITMAP`, `PRINT`, `DENSITY`, `SPEED`, `SET TEAR ON`.
- No attempt has proven that TSPL bytes reached the physical printer.

## Current Hypotheses

1. The printer may not be physically ready: power, media, cover, calibration, or hardware state.
2. USB ownership may be confused between Proxmox/Debian passthrough and the Windows host queue.
3. The Windows print queue may be stale: it accepts jobs but is not connected to the physical printer.
4. The Linux VM transport is blocked at USB configuration, independently of protocol.
5. The protocol is likely TSPL, but protocol work should remain paused until one physical feed/print is achieved.

## External Review Questions

1. Why would a MUNBYN ITPP130B fail to feed from its physical feed button?
2. Does this model require a long-press, cover-close calibration, label detection reset, or specific power/media state before feed works?
3. Can Proxmox USB passthrough leave the printer visible to Debian but unable to set configuration with `error -32`?
4. Can Windows show a stale USB001 printer with `Dynamic Print Monitor` while the device is attached to a VM?
5. What is the safest way to reassign the USB printer exclusively to one host for testing?
6. Should the next host-level test be performed on the Proxmox host directly, Windows host directly, or Debian VM after changing passthrough mode?

## Recommended Next Steps

1. Verify physical printer state first: power LED, error LED, cover closed, labels loaded, feed-button behavior, and any calibration sequence.
2. Ensure the printer is assigned to exactly one host. Avoid simultaneous Windows queue plus Debian passthrough ambiguity.
3. If hardware feed works after reset/calibration, rerun exactly one software attempt.
4. If hardware feed still does nothing, pause software work and troubleshoot printer hardware/state.
5. Once a known-good physical print/feed exists, capture it with USBPcap or equivalent before replay/comparison work.
