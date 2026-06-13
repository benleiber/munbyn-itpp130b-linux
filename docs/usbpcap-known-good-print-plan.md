# USBPcap Known-Good Official-Driver Print Plan

Purpose: capture one verified physical print made through the official Windows MUNBYN driver.

This phase is not testing generated TSPL. It is only proving and capturing the known-good Windows print path.

## Success Definition

Success means the printer physically does one of these:

- prints visible content
- feeds a label

Spooler acceptance, a copied file, or an empty queue is not success.

## Attempt 1: Official Windows Driver Print

What we are testing:

- The installed Windows official-driver print path still produces physical output.

Payload:

- One simple 4x6 test label printed from a normal Windows application through the installed `Munbyn ITPP130` driver.
- Use visible content: large text such as `WINDOWS DRIVER TEST`.
- Do not use raw copy, TSPL replay, Linux, CUPS, or the Debian VM for this attempt.

Transport path:

- Official Windows print dialog -> `Munbyn ITPP130` driver -> USB printer.

Human action:

1. On the Windows print host, open any simple document/editor that can print.
2. Create a plain 4x6 page with large text: `WINDOWS DRIVER TEST`.
3. Select the installed MUNBYN printer using the official `Munbyn ITPP130` driver.
4. Set paper/label size to 4x6 if the dialog exposes it.
5. Print exactly one copy.
6. Tell me the physical result:
   - printed
   - fed blank label
   - flashed/error
   - did nothing

Do not start USBPcap yet if you are not sure the official-driver print path works.

## Attempt 2: USBPcap Capture Of Known-Good Print

Only do this after Attempt 1 physically prints or feeds.

What we are testing:

- Whether USBPcap can capture the exact USB traffic for the official-driver print.

Payload:

- The same `WINDOWS DRIVER TEST` 4x6 label.

Transport path:

- Official Windows print dialog -> `Munbyn ITPP130` driver -> USB printer, while USBPcap records.

Human action:

1. Launch USBPcapCMD or Wireshark with USBPcap support.
2. Identify the USB controller containing the MUNBYN printer.
3. Start capture on that controller.
4. Print exactly one copy of the same `WINDOWS DRIVER TEST` label through the official driver.
5. Wait until the printer physically finishes or clearly fails.
6. Stop capture.
7. Save the capture as:

```text
captures/windows/official-driver-test/windows-driver-test.pcapng
```

8. Tell me the physical result:
   - printed
   - fed blank label
   - flashed/error
   - did nothing

## Data To Record

For each attempt, record:

- date/time
- printer selected in Windows
- driver name shown by Windows
- label size
- copies
- physical result
- whether a `.pcapng` was captured

## Next Step After Capture

After a known-good `.pcapng` exists:

1. Extract USB bulk OUT payload.
2. Save it under `captures/windows/official-driver-test/`.
3. Replay the captured payload through the simplest available path.
4. Only then compare the captured payload to generated TSPL.
