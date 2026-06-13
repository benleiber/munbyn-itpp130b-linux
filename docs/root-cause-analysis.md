# Root-Cause Analysis

Date: 2026-06-13

## Current Priority

Protocol development is suspended until the physical printer is in a known-good operational state.

The earlier key fact was:

```text
ATTEMPT-009
Physical feed button
Result: no feed, no print
```

That bypassed TSPL, Windows drivers, Linux, Proxmox, USB, CUPS, and raw transport. A later power-cycle changed the physical state:

```text
ATTEMPT-010
Power off/on, then FEED
Result: blue light, medium beep then short beep at power-on, normal FEED press worked
```

This means the printer is not currently in a total hardware/feed failure state. Root-cause priority moves to USB ownership and transport.

The ownership/transport hypothesis was confirmed by later work: after the Windows Proxmox VM was shut down and the printer was removed from that VM's USB devices, Debian configured the printer, created `/dev/usb/lp0`, and successfully printed an existing TSPL text payload.

## Evidence Summary

Observed device:

```text
USB VID:PID: 5958:0130
USB strings: YXWL ITPP130B
USB class: Printer class 7, subclass 1, protocol 2
Bulk OUT: 0x02
Bulk IN: 0x81
```

Linux VM issue:

```text
Earlier: usb 9-1: can't set config #1, error -32
Earlier: /dev/usb/lp0 was not created
After Windows VM shutdown/removal and power-cycle: /dev/usb/lp0 exists and usblp binds
```

Windows shared queue issue:

```text
Remote host: 192.168.68.67
Printer: Munbyn ITPP130
Port: USB001
Port monitor: Dynamic Print Monitor
Jobs accepted/cleared but no physical output
```

Ownership update:

```text
The Windows Proxmox VM that previously ran the printer was still on.
It has now been shut down and the printer is being removed from that VM as a USB device.
Only the Linux research VM should have USB passthrough now.
```

Most important physical update:

```text
Feed button works after power-cycle
```

## MUNBYN ITPP130B Feed/Calibration Behavior

Public MUNBYN support and manual sources describe these expected hardware behaviors:

- A normal feeder-button press should skip/feed a blank label.
- Automatic label identification/calibration: load at least 4 consecutive labels, then press and hold the feeder button until one beep; the printer should run labels back and forth to calibrate.
- Self-test: press and hold the feeder button until two short beeps.
- Reset: press and hold the FEED button until five consecutive beeps, then a long beep indicates reset.
- Red light blinking is associated with label/media recognition problems, paper jams, or needing reset/calibration.
- For red-light/media problems, MUNBYN recommends removing/reloading labels, adjusting the guides, closing the cover, powering on, then calibrating.

Implication: no response from the feed button is not expected for a healthy ready printer.

Sources:

- [MUNBYN ITPP130 red-light troubleshooting](https://support.munbyn.com/hc/en-us/articles/30804637803283-ITPP130-Why-is-the-red-light-blinking-on-the-printer)
- [MUNBYN ITPP130 stuck/half-printed label troubleshooting](https://support.munbyn.com/hc/en-us/articles/30725409901971-ITPP130-Why-the-label-is-getting-stuck-or-half-printed)
- [MUNBYN ITPP130B user manual mirror](https://device.report/manual/12688166)
- [MUNBYN thermal label paper manual mirror](https://device.report/manual/17103033)
- [FCC-hosted MUNBYN ITPP130B manual PDF](https://fcc.report/FCC-ID/2A8JV-ITPP-130B/6992765.pdf)

## Can Feed-Button Failure Be Expected?

Likely or plausible causes:

- Printer is not powered or power adapter is not delivering enough power.
- Cover is open or not latched.
- Labels are not loaded under the guides or sensor cannot see the gap.
- Paper jam or mechanical obstruction.
- Media sensor is badly miscalibrated.
- Printer firmware/controller is hung and needs power-cycle/reset.
- Printer is in an error state, often indicated by red light or beeping.
- Button press was too short for calibration/self-test modes.

Less likely as a complete explanation:

- Host USB ownership. A host can block software printing, but it should not normally prevent the printer's physical feed button from feeding when the printer is powered and ready.
- TSPL/protocol. Protocol is irrelevant to a hardware feed-button test.
- Windows queue/spooler. Also irrelevant to feed-button behavior.

## USB Ownership Model

Current inferred topology:

```mermaid
flowchart LR
  P["Physical MUNBYN ITPP130B USB printer"]
  H["Proxmox host / physical USB controller"]
  D["Debian VM 192.168.68.82"]
  W["Windows print VM/host 192.168.68.67 (shut down / USB removed)"]
  C["Codex workstation"]

  P --> H
  H -->|"USB passthrough target"| D
  W -.->|"previous/stale USB001 queue"| P
  C -->|"SMB shared printer connection"| W
```

Important update: Windows was still powered on earlier, so host ownership was ambiguous. After removing the printer from the Windows VM and leaving only the Linux research VM with passthrough, the next diagnostic is whether Debian can now set configuration and bind `usblp`.

## Can A Stale Windows Queue Accept Jobs?

Yes. Windows can keep a configured printer object and shared queue even when the physical USB device is not currently available. Jobs may be accepted by the local/shared spooler and then clear, error, disappear, or be swallowed by a vendor monitor without proving that bytes reached the printer.

This repo observed:

- shared queue reachable
- jobs created
- queue later cleared
- no physical output
- remote port monitor is `Dynamic Print Monitor`

Conclusion: Windows queue acceptance is not a valid proof of printer ownership or physical output.

## Linux Error Interpretation

Observed:

```text
usb 9-1: can't set config #1, error -32
```

Interpretation:

- Debian can enumerate descriptors, so the VM sees some USB-level identity.
- SET_CONFIGURATION fails, so the device never reaches a usable interface state.
- `usblp` cannot create `/dev/usb/lp0`.
- libusb can open the device but cannot set configuration or claim interface.

Likely categories:

- Proxmox passthrough mode/controller issue.
- Physical USB power/state issue.
- Device firmware hung after host handoff.
- Host/guest ownership conflict.
- USB autosuspend/reset issue.
- Cable/port/hub instability.

Do not interpret this as a TSPL or CUPS problem.

## Decision Tree

```mermaid
flowchart TD
  A["Start: no physical output"] --> B{"Does physical feed button feed one blank label?"}
  B -->|"No"| C["Investigate printer physical state: power, cover, labels, jam, LEDs, reset/calibration"]
  B -->|"Yes"| D{"Can self-test print/feed from button combo?"}
  C --> E{"After reload/power-cycle/calibration, feed works?"}
  E -->|"No"| F["Hardware/state likely. Stop software printing and inspect printer/power/media."]
  E -->|"Yes"| D
  D -->|"No"| G["Printer responds but self-test fails. Investigate calibration/error LEDs/manual reset."]
  D -->|"Yes"| H{"Which host exclusively owns USB now?"}
  H -->|"Debian VM"| I["Continue Linux transport: fix SET_CONFIGURATION, usblp/libusb"]
  H -->|"Windows host"| J["Run official driver known-good print and USBPcap capture"]
  H -->|"Proxmox host"| K["Test host-level lsusb/reset or reassign passthrough"]
  H -->|"Unclear/multiple"| L["Remove ambiguity: attach to exactly one host"]
  I --> M{"Does /dev/usb/lp0 or libusb bulk OUT work?"}
  M -->|"Yes"| N["Replay captured known-good payload or one minimal known payload"]
  M -->|"No"| O["Transport issue remains; debug Proxmox/Linux USB"]
  J --> P{"Known-good Windows print works?"}
  P -->|"Yes"| Q["Capture USBPcap, extract bulk OUT, replay captured payload"]
  P -->|"No"| R["Windows/driver/ownership issue; do not continue protocol work"]
```

## Recommended Next Physical Test

`ATTEMPT-010`: physical readiness and calibration/self-test sequence.

What is being tested:

- Whether the printer can respond to front-panel controls after a clean physical reset/reload.

Payload:

- None for normal feed/calibration.
- Built-in self-test for self-test step.

Transport path:

- Physical printer controls only.

Single human action:

1. Disconnect USB from the printer or ensure it is not assigned to any host.
2. Power the printer off for 30 seconds.
3. Confirm labels are loaded in portrait 4x6 orientation, guides snug, cover fully latched, no jam.
4. Power on and note LED color/pattern and any beep.
5. Press FEED once.
6. If no feed, press and hold FEED until one beep, then release for calibration.
7. If calibration feeds, press and hold FEED until two short beeps for self-test.
8. Report:
   - LED state before and after
   - beep count
   - whether it fed blank labels
   - whether it printed a self-test
   - whether it flashed/error
   - whether it did nothing

Do not send software print jobs during this test.

## Current Classification

Most likely current blocker:

```text
Next-stage label generation correctness, after Linux usblp transport and TSPL text print were confirmed
```

Secondary likely blocker:

```text
4x6 raster/layout correctness
```

Temporarily deprioritized:

```text
Protocol
```
