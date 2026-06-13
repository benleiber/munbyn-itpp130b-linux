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
