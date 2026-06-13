# Privacy And Artifacts

This repository is prepared for public publication without local private artifacts.

## Excluded From Git

The following are intentionally excluded:

- proprietary MUNBYN driver binaries and installers
- extracted Windows driver files
- raw Linux and Windows diagnostic captures
- USBPcap capture files
- local command transcripts
- source archives and build outputs
- physical print photos
- personal scratch notes

These files can contain hostnames, usernames, private IP addresses, local filesystem paths, USB bus topology, labels, barcodes, addresses, reflections, or other private details.

## Public Documentation Policy

Public docs should keep:

- USB VID/PID and descriptor conclusions
- TSPL protocol findings
- reproducible commands
- sanitized physical test outcomes
- fixture payloads that do not contain private data

Public docs should not include:

- local IP addresses
- usernames
- personal paths
- screenshots or photos with private background details
- proprietary driver binaries
- raw captures from real print jobs

## Local Reproduction

Use placeholder directories for local-only files:

- `drivers/`
- `captures/linux/`
- `captures/windows/`
- `artifacts/raw/`
- `artifacts/photos/`
- `artifacts/windows-driver/`

Each contains a README explaining what can be placed there locally.
