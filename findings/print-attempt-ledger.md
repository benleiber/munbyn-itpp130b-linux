# Print Attempt Ledger

Rule: run exactly one attempt at a time. Do not start the next attempt until the current result is recorded.

Physical label orientation:

```text
4 inches wide x 6 inches tall
101.6 mm wide x 152.4 mm tall
portrait orientation
```

Result values:

- `pending`
- `printed`
- `fed blank label`
- `flashed/error`
- `did nothing`
- `inconclusive`

## Attempt Template

```text
ID:
Status:
What is being tested:
Payload:
Transport path:
Single human action:
Observed physical result:
Artifacts:
Notes:
```

## ATTEMPT-001

```text
ID: ATTEMPT-001
Status: did nothing
What is being tested: Official Windows MUNBYN driver can produce physical output.
Payload: Normal Windows 4x6 document with large text "WINDOWS DRIVER TEST".
Transport path: Windows print dialog -> official Munbyn ITPP130 driver -> USB printer.
Single human action: Print one 4x6 label with large text "WINDOWS DRIVER TEST" through the installed MUNBYN printer/driver.
Observed physical result: no print / did nothing
Artifacts: docs/usbpcap-known-good-print-plan.md
Notes: Do not use USBPcap, raw copy, Linux, CUPS, or TSPL replay for this attempt.
```

## ATTEMPT-002

```text
ID: ATTEMPT-002
Status: did nothing
What is being tested: Windows printer properties/test-page path can produce physical output through the official MUNBYN driver.
Payload: Windows printer test page or driver-maintenance test page, whichever the installed printer properties expose.
Transport path: Windows printer properties -> official Munbyn ITPP130 driver -> USB printer.
Single human action: Use Windows printer properties for the MUNBYN printer and click Print Test Page, or the closest built-in driver test/maintenance print action.
Observed physical result: manual test print did not print
Artifacts: pending
Notes: Still do not use USBPcap, raw copy, Linux, CUPS, or TSPL replay for this attempt.
```

## ATTEMPT-003

```text
ID: ATTEMPT-003
Status: did nothing
What is being tested: Programmatic Windows official-driver test page can produce physical output.
Payload: Windows driver test page invoked with PrintUIEntry /k.
Transport path: Windows PrintUIEntry -> official Munbyn ITPP130 driver -> USB printer.
Single human action: Observe the physical printer only.
Observed physical result: no print / did nothing
Artifacts: artifacts/raw/62-attempt-003-printui-status.txt
Notes: This attempt was initiated by Codex. Windows created a Test Page job, then the local queue later reported JobCount 0. This is not success without physical output.
```

## ATTEMPT-004

```text
ID: ATTEMPT-004
Status: did nothing
What is being tested: Programmatic Windows GDI/application rendering through the official MUNBYN driver can produce physical output.
Payload: One 4x6 rendered label containing large text "ATTEMPT 004 GDI TEST" and a border.
Transport path: Windows GDI rendering -> official Munbyn ITPP130 driver -> USB printer.
Single human action: Observe the physical printer only.
Observed physical result: no print / did nothing
Artifacts: artifacts/raw/63-attempt-004-gdi-print-script.ps1, artifacts/raw/64-attempt-004-gdi-status.txt, artifacts/raw/65-attempt-004-gdi-followup-status.txt
Notes: This is not raw TSPL. Codex initiated this attempt through the Windows printer driver. Windows created job ID 5, then the queue cleared. This is not success without physical output.
```

## ATTEMPT-005

```text
ID: ATTEMPT-005
Status: inconclusive
What is being tested: Remote Windows print host can print from its local Munbyn ITPP130 queue, bypassing this machine's shared-printer connection.
Payload: Windows driver test page invoked on remote host Windows print host.
Transport path: PrintUIEntry remote host command -> Munbyn ITPP130 local queue on Windows print host -> USB001 -> printer.
Single human action: Observe the physical printer only.
Observed physical result: no physical result requested; command hung before creating a remote print job
Artifacts: artifacts/raw/67-attempt-005-remote-printui-status.txt
Notes: Codex initiated remote PrintUIEntry. The command hung locally, no remote job appeared, and the local rundll32 process was terminated. Do not count this as a print attempt success or failure at the printer.
```

## ATTEMPT-006

```text
ID: ATTEMPT-006
Status: inconclusive
What is being tested: Remote Windows print host can print from its local Munbyn ITPP130 queue through Win32_Printer.PrintTestPage.
Payload: Windows printer test page generated on remote host Windows print host.
Transport path: WMI/CIM Win32_Printer.PrintTestPage on remote host -> Munbyn ITPP130 local queue -> USB001 -> printer.
Single human action: Observe the physical printer only.
Observed physical result: no physical result requested; CIM/WinRM failed before invoking the print method
Artifacts: artifacts/raw/68-attempt-006-remote-wmi-testpage-status.txt
Notes: Get-CimInstance failed because WinRM TrustedHosts/HTTPS is not configured for Windows print host.
```

## ATTEMPT-007

```text
ID: ATTEMPT-007
Status: inconclusive
What is being tested: Remote Windows print host can print from its local Munbyn ITPP130 queue through DCOM WMI Win32_Printer.PrintTestPage.
Payload: Windows printer test page generated on remote host Windows print host.
Transport path: DCOM WMI Get-WmiObject/PrintTestPage on remote host -> Munbyn ITPP130 local queue -> USB001 -> printer.
Single human action: Observe the physical printer only.
Observed physical result: no physical result requested; DCOM WMI access was denied before invoking the print method
Artifacts: artifacts/raw/69-attempt-007-remote-dcom-wmi-testpage-status.txt
Notes: Get-WmiObject failed with Access is denied. This did not create a remote print job.
```

## ATTEMPT-008

```text
ID: ATTEMPT-008
Status: did nothing
What is being tested: Windows spooler RAW WritePrinter path to the shared Munbyn queue can produce physical output.
Payload: Existing experiments/dimension-test-4x6.tspl payload, unchanged from ATTEMPT dimension test.
Transport path: Win32 OpenPrinter/WritePrinter RAW -> \\Windows print host\Munbyn ITPP130 shared queue -> remote USB001 -> printer.
Single human action: Observe the physical printer only.
Observed physical result: no print / did nothing
Artifacts: artifacts/raw/70-attempt-008-writeprinter-raw-script.ps1, artifacts/raw/71-attempt-008-writeprinter-raw-status.txt, artifacts/raw/72-attempt-008-writeprinter-followup-status.txt
Notes: This is not a new generated variant. WritePrinter reported writing all 3453 bytes. A local connection job appeared and later cleared. This is not success without physical output.
```

## ATTEMPT-009

```text
ID: ATTEMPT-009
Status: did nothing
What is being tested: Physical printer hardware can feed a label without any host/software path.
Payload: None; hardware feed button only.
Transport path: Physical printer feed button -> printer mechanism.
Single human action: Press the physical feed button once.
Observed physical result: no print or feed / did nothing
Artifacts: user observation
Notes: This bypasses Windows, Linux, USB, CUPS, TSPL, and all host transport. Failure here suggests a printer hardware/power/media/state issue, a disabled/unresponsive feed button, or that the printer is not in a ready state.
```

## ATTEMPT-010

```text
ID: ATTEMPT-010
Status: fed blank label
What is being tested: Printer physical readiness after USB isolation, power-cycle, media reload, calibration, and self-test sequence.
Payload: None for feed/calibration; built-in printer self-test if two-beep hold works.
Transport path: Physical printer controls only; no Windows, Linux, USB host, CUPS, or TSPL.
Single human action: Follow docs/root-cause-analysis.md recommended physical test exactly and report LED state, beep count, feed movement, self-test output, or no response.
Observed physical result: After power off/on, printer lit blue, beeped once medium-length and once short at power-on, then a normal FEED press worked.
Artifacts: docs/root-cause-analysis.md
Notes: Physical feed path is working after power-cycle. This rules against a total printer hardware/feed mechanism failure and moves priority to USB ownership/transport.
```

## ATTEMPT-011

```text
ID: ATTEMPT-011
Status: configured
What is being tested: Linux research VM USB ownership/configuration after Windows Proxmox VM shutdown and USB removal.
Payload: None; diagnostic only.
Transport path: Proxmox USB passthrough -> Debian research VM -> lsusb/usblp/sysfs.
Single human action: None; Codex runs read-only diagnostics.
Observed physical result: not applicable
Artifacts: artifacts/raw/74-attempt-011-linux-ownership-after-windows-removal.txt, artifacts/raw/75-attempt-011-linux-ownership-clean.txt
Notes: Linux now sees Bus 009 Device 003, bConfigurationValue=1, Driver=usblp, and /dev/usb/lp0 exists. The previous `can't set config #1, error -32` appears resolved after Windows VM shutdown/USB removal and printer power-cycle.
```

## ATTEMPT-012

```text
ID: ATTEMPT-012
Status: printed
What is being tested: Linux raw usblp transport can produce physical output using an existing TSPL payload.
Payload: Existing experiments/tspl-text.prn payload; no new protocol generation.
Transport path: Debian research VM -> /dev/usb/lp0 -> printer.
Single human action: Observe the physical printer only.
Observed physical result: printed text "ITPP130B TSPL"
Artifacts: artifacts/raw/76-attempt-012-linux-usblp-print.txt
Notes: This is the first Linux print attempt after /dev/usb/lp0 appeared. It uses an existing small TSPL text payload. The VM wrote 124 bytes to /dev/usb/lp0 successfully with no observed kernel error.
```

## TEST-001

```text
ID: TEST-001
Status: pass
What is being tested: v0.1.0 CLI can identify the attached MUNBYN ITPP130B on the Debian research VM.
Exact command: munbyn-itpp130b identify
Software output:
  Bus 009 Device 003: ID 5958:0130 YXWL ITPP130B
Physical result: not applicable; identify is software-only.
Artifacts: artifacts/raw/80-test-001-identify.txt
Notes: Command was run inside the validation venv at /tmp/munbyn-v0.1.0-validation/.venv using source archive from commit 5f53284.
```

## TEST-002

```text
ID: TEST-002
Status: fail
What is being tested: v0.1.0 CLI can report raw transport readiness on the Debian research VM.
Exact command: munbyn-itpp130b status
Software output:
  /dev/usb/lp0: not ready. Bus 009 Device 003: ID 5958:0130 YXWL ITPP130B; raw usblp device node exists; raw usblp device node is not writable; check permissions or use sudo; usblp driver bound
Physical result: not applicable; status is software-only.
Artifacts: artifacts/raw/81-test-002-status.txt, artifacts/raw/82-test-002-permission-diagnostics.txt
Notes: The printer is attached and bound to usblp, but /dev/usb/lp0 is root:lp mode 0660 and the printer user is not in group lp. This is an environment permission issue, not a protocol or transport ownership failure.
```

## TEST-002-R1

```text
ID: TEST-002-R1
Status: pass
What is being tested: v0.1.0 CLI can report raw transport readiness after fixing the Debian user permission issue.
Environment fix before retest: sudo usermod -aG lp user; fresh SSH login.
Exact command: munbyn-itpp130b status
Software output:
  /dev/usb/lp0: ready. Bus 009 Device 003: ID 5958:0130 YXWL ITPP130B; raw usblp device node exists; raw usblp device node is writable; usblp driver bound
Physical result: not applicable; status is software-only.
Artifacts: artifacts/raw/83-test-002-permission-fix.txt, artifacts/raw/84-test-002-status-after-lp-group.txt
Notes: the printer user is now a member of group lp in new sessions. This confirms TEST-002 passes once normal Linux device permissions are configured.
```

## TEST-003

```text
ID: TEST-003
Status: pass
What is being tested: v0.1.0 CLI can send the known-good TSPL payload through Linux usblp.
Exact command: munbyn-itpp130b send experiments/tspl-text.prn --device /dev/usb/lp0
Software output:
  sent 124 bytes to /dev/usb/lp0
Physical result: printed
Artifacts: artifacts/raw/85-test-003-send-known-good.txt
Notes: This used the same known-good TSPL text payload previously printed by ATTEMPT-012. User confirmed physical printed output.
```

## TEST-004

```text
ID: TEST-004
Status: fail
What is being tested: v0.1.0 CLI can generate a text TSPL payload to /tmp/itpp130b-cli-test.tspl for inspection.
Exact command attempted: munbyn-itpp130b text --text "ITPP130B TSPL" --out /tmp/itpp130b-cli-test.tspl
Software output:
  usage: munbyn-itpp130b [-h] {generate,print,send,text,black-rect,identify,status} ...
  munbyn-itpp130b: error: unrecognized arguments: TSPL
Physical result: not applicable; text --out is software-only.
Artifacts: artifacts/raw/86-test-004-text-out-analysis.txt
Notes: Failure was caused by the SSH validation wrapper dropping quotes around the text argument. This is a test harness quoting failure, not a v0.1.0 feature failure. Retest required.
```

## TEST-004-R1

```text
ID: TEST-004-R1
Status: pass
What is being tested: v0.1.0 CLI can generate a text TSPL payload to /tmp/itpp130b-cli-test.tspl for inspection.
Exact command: munbyn-itpp130b text --text "ITPP130B TSPL" --out /tmp/itpp130b-cli-test.tspl
Software output:
  wrote /tmp/itpp130b-cli-test.tspl (124 bytes)
  sha256: 76ee8a838d96e1f7edf2425a499907d450a4f76d5fdff712b536d779461751f5
  commands: SIZE, GAP, DENSITY, SPEED, SET TEAR ON, CLS, TEXT, PRINT 1
Physical result: not applicable; text --out is software-only.
Artifacts: artifacts/raw/87-test-004-r1-text-out-analysis.txt
Notes: Generated payload matches the known-good 124-byte text TSPL payload used by TEST-003.
```

## TEST-005

```text
ID: TEST-005
Status: pass
What is being tested: v0.1.0 CLI can generate a text TSPL payload and send it directly to the Linux usblp device.
Exact command: munbyn-itpp130b text --text "ITPP130B TSPL" --device /dev/usb/lp0
Software output:
  sent 124 bytes to /dev/usb/lp0
Physical result: printed
Artifacts: artifacts/raw/88-test-005-text-device.txt
Notes: User confirmed physical printed output. This validates the v0.1.0 text-to-device CLI path end to end.
```

## CLEAN-INSTALL-001

```text
ID: CLEAN-INSTALL-001
Status: pass
What is being tested: v0.1.0 can be installed from source into a fresh Debian virtual environment and run the required non-printing smoke commands.
Exact commands:
  python3 -m venv .venv
  . .venv/bin/activate
  python -m pip install -e .
  munbyn-itpp130b --help
  munbyn-itpp130b identify
  munbyn-itpp130b status
  munbyn-itpp130b text --text "ITPP130B TSPL" --out /tmp/itpp130b-clean-install-test.tspl
Software output:
  Successfully installed munbyn-itpp130b-0.1.0
  identify found Bus 009 Device 003: ID 5958:0130 YXWL ITPP130B
  status reported /dev/usb/lp0: ready
  text generation wrote 124 bytes with sha256 76ee8a838d96e1f7edf2425a499907d450a4f76d5fdff712b536d779461751f5
Physical result: not applicable; clean install validation did not send a print job.
Artifacts: artifacts/raw/90-v0.1.0-clean-install-validation.txt, findings/v0.1.0-clean-install-validation.md
Notes: Debian needed python3.11-venv installed. the printer user needed membership in group lp for non-sudo access to /dev/usb/lp0.
```

## TEST-006

```text
ID: TEST-006
Status: fail
What is being tested: v0.2.0 4x6 TSPL BITMAP border/dimension payload can print with correct orientation, dimensions, and polarity.
Payload: experiments/test-006-border-4x6.tspl
Payload analysis:
  bytes: 124346
  sha256: 0d3ded3f9259201335ff0defbf0cb7318c46f7c6bf250a3f10b8e559f1f5baef
  BITMAP 0,0,102,1218,1
Exact command: munbyn-itpp130b send /tmp/test-006-border-4x6.tspl --device /dev/usb/lp0
Software output:
  sent 124346 bytes to /dev/usb/lp0
Physical result: printed, but bitmap polarity is inverted. The label shows a dark filled background with light/white border, center cross, and tick marks instead of black border/cross/ticks on a white background.
Artifacts: artifacts/raw/91-test-006-border-4x6-analysis.txt, artifacts/raw/92-test-006-border-4x6-send.txt, artifacts/photos/test-006-border-4x6-inverted-output.jpg
Notes: USB transport and TSPL BITMAP transmission work. TEST-006 does not pass because the printer renders the current packed bitmap polarity opposite of the intended fixture. Retest with inverted raster is required before proceeding to TEST-007 or TEST-008.
```

## TEST-006-R1

```text
ID: TEST-006-R1
Status: pass
What is being tested: v0.2.0 4x6 TSPL BITMAP border/dimension payload with inverted raster polarity can print with correct orientation, dimensions, and polarity.
Payload: experiments/test-006-r1-border-4x6-inverted.tspl
Payload analysis:
  bytes: 124346
  sha256: 029579f9b2dfa3f2f296305e22815ca098b99b6f6f125e46e35ea10ee8878401
  BITMAP 0,0,102,1218,1
Exact command: munbyn-itpp130b send /tmp/test-006-r1-border-4x6-inverted.tspl --device /dev/usb/lp0
Software output:
  sent 124346 bytes to /dev/usb/lp0
Physical result: printed a mostly white 4x6 label with black border, center cross, corner blocks, and measurement ticks. Orientation and dimensions appear correct.
Artifacts: artifacts/raw/93-test-006-r1-border-4x6-inverted-analysis.txt, artifacts/raw/94-test-006-r1-border-4x6-inverted-send.txt, artifacts/photos/test-006-r1-border-4x6-pass.jpg
Notes: TEST-006 passes with inverted raster data. This confirms TSPL BITMAP transport, 4x6 dimensions, and observed printer bitmap polarity for this fixture.
```

## TEST-007

```text
ID: TEST-007
Status: pass
What is being tested: v0.2.0 TSPL BITMAP can print a solid black rectangle using the observed physical black polarity.
Payload: experiments/test-007-black-rect.tspl
Payload analysis:
  bytes: 3710
  sha256: 05fc2eca9db13359f5b930b595604d1f2dc6244a10fe87800e259e64e2e39684
  BITMAP 20,20,30,120,1
Exact command: munbyn-itpp130b send /tmp/test-007-black-rect.tspl --device /dev/usb/lp0
Software output:
  sent 3710 bytes to /dev/usb/lp0
Physical result: printed a solid black rectangle. In the user photo, the rectangle appears near the lower-right edge of the photographed label orientation.
Artifacts: artifacts/raw/95-test-007-black-rect-analysis.txt, artifacts/raw/96-test-007-black-rect-send.txt, artifacts/photos/test-007-black-rect-pass.jpg
Notes: This confirms a compact TSPL BITMAP rectangle prints physically with the corrected zero-bit black polarity.
```

## TEST-008

```text
ID: TEST-008
Status: pass
What is being tested: v0.2.0 PNG input can be converted through the optional Pillow path into TSPL BITMAP and printed physically.
Payload: experiments/test-008-png-visible-pattern.tspl
Source image: experiments/fixtures/test-008-visible-pattern-240x160.png
Payload analysis:
  bytes: 4908
  sha256: c51a2331568f2589e611fd20fc8c24f714cef97918c02b7cb2dc558ad202fb4a
  BITMAP 0,0,30,160,1
Exact command: munbyn-itpp130b send /tmp/test-008-png-visible-pattern.tspl --device /dev/usb/lp0
Software output:
  sent 4908 bytes to /dev/usb/lp0
Physical result: printed the visible PNG-derived pattern with border, diagonals, bars, and block.
Artifacts: artifacts/raw/97-test-008-png-visible-pattern-analysis.txt, artifacts/raw/98-test-008-png-visible-pattern-send.txt, artifacts/photos/test-008-png-visible-pattern-edge-note.jpg
Notes: User observed that the printed pattern is creeping off the label edge slightly. PNG conversion and BITMAP printing are validated, but v0.2.0 should account for printable-area margin/offset before using edge-touching real labels.
```

## TEST-009

```text
ID: TEST-009
Status: pass
What is being tested: v0.2.0 printable-area calibration for 4x6 TSPL BITMAP output.
Payload: experiments/test-009-printable-area-calibration.tspl
Payload analysis:
  bytes: 124346
  sha256: a3b1e8aee52026a908a96b48b423c7cedb85d321853f30a287fe054a4120f668
  BITMAP 0,0,102,1218,1
Exact command: munbyn-itpp130b send /tmp/test-009-printable-area-calibration.tspl --device /dev/usb/lp0
Software output:
  sent 124346 bytes to /dev/usb/lp0
Physical result: printed calibration label. Nominal edge and inset borders at 2, 4, 8, 16, and 24 dots are visible in the photo, but edge-touching content is very close to the label boundary. The pattern does not show a severe transport or raster dimension error.
Artifacts: artifacts/raw/99-test-009-printable-area-calibration-analysis.txt, artifacts/raw/100-test-009-printable-area-calibration-send.txt, artifacts/photos/test-009-printable-area-calibration.jpg
Notes: Adopt a conservative 24-dot default safe inset for generated image/bitmap print placement. Keep CLI/API x/y overrides for calibration and advanced users.
```

## TEST-010

```text
ID: TEST-010
Status: pass
What is being tested: v0.2.0 PNG-derived TSPL BITMAP print using the default 24-dot safe margin.
Payload: experiments/test-010-png-safe-margin.tspl
Payload analysis:
  bytes: 4910
  sha256: 7fe39abd7c0ef8f478b803245f0617f178d11bdaa2c85d2686978e0484c7fed9
  BITMAP 24,24,30,160,1
Exact command: munbyn-itpp130b send /tmp/test-010-png-safe-margin.tspl --device /dev/usb/lp0
Software output:
  sent 4910 bytes to /dev/usb/lp0
Physical result: printed the PNG-derived pattern fully inside the label edge with the 24-dot safe margin.
Artifacts: artifacts/raw/101-test-010-png-safe-margin-analysis.txt, artifacts/raw/102-test-010-png-safe-margin-send.txt, artifacts/photos/test-010-png-safe-margin-pass.jpg
Notes: This resolves the TEST-008 edge creep/clipping observation for the PNG fixture. The default image placement is now safer while explicit x/y overrides remain available.
```
