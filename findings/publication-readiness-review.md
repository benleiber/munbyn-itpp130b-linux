# Publication Readiness Review

Date: 2026-06-13

## Summary

Current working tree status: public-facing cleanup completed.

Final recommendation: not ready to push the existing full git history or existing tags to a public GitHub repository until history is rewritten or a fresh public branch/repository is created from the cleaned tree.

Reason: prior commits and tags include proprietary MUNBYN driver binaries, raw local artifacts, local captures, photos, private host details, and source archives. The current tree removes those files, but normal `git push --all` or `git push --tags` would still publish them from history.

## Removed Or Excluded From The Public Tree

Removed from tracking:

- `drivers/` proprietary vendor driver copies and installer files.
- `artifacts/windows-driver/` extracted Windows driver files.
- `artifacts/raw/` local command transcripts, raw diagnostics, extracted strings, source archives, and build artifacts.
- `artifacts/photos/` physical print photos with private background details.
- `captures/linux/` local Linux captures containing host-specific details.

Added placeholder README files:

- `drivers/README.md`
- `artifacts/raw/README.md`
- `artifacts/photos/README.md`
- `artifacts/windows-driver/README.md`
- `captures/linux/README.md`
- `captures/windows/README.md`

Updated `.gitignore` to keep proprietary drivers, raw captures, photos, build output, archives, virtualenvs, caches, and local logs out of future commits.

## Anonymized

Replaced private details in public text with generic descriptions:

- private LAN IPs -> `Debian research VM` or `Windows print host`
- local hostname -> `debian-research-vm`
- local Windows repo paths -> `local repo path`
- local Linux home paths -> `/home/user`
- SSH username references -> generic user language

## Legal Risks Found And Addressed

Risk: proprietary MUNBYN files had been committed.

Action:

- removed driver binaries, installer files, DDD files, and extracted Windows driver DLLs from the current tree;
- added `drivers/README.md` explaining that users must download their own vendor files locally;
- added `docs/LEGAL.md`;
- added `NOTICE`;
- added README disclaimer language.

Risk: project could appear official.

Action:

- README and legal docs now state this is an unofficial community project;
- no claim of MUNBYN affiliation, endorsement, or support remains.

Risk: dependency attribution.

Action:

- documented MIT project license;
- documented optional Pillow dependency and license compatibility;
- no copied third-party project code was found in the current source tree.

## Files Intentionally Excluded

The public repo intentionally excludes:

- MUNBYN DLL/EXE/DDD/INF/CAT/MSI/ZIP driver files;
- USBPcap captures;
- raw diagnostic transcripts;
- physical print photos;
- source archives and wheel/sdist outputs;
- local machine captures;
- personal scratch files.

See `docs/PRIVACY_AND_ARTIFACTS.md`.

## Public Documentation Added Or Updated

- `docs/LEGAL.md`
- `docs/TROUBLESHOOTING.md`
- `docs/PRIVACY_AND_ARTIFACTS.md`
- `docs/GITHUB_PUBLICATION.md`
- `docs/releases/v0.1.0.md`
- `docs/releases/v0.2.0.md`
- `.github/ISSUE_TEMPLATE/bug_report.md`
- `.github/ISSUE_TEMPLATE/validation_report.md`
- `CONTRIBUTING.md`
- `NOTICE`

Updated:

- `README.md`
- `docs/linux-device-characterization.md`
- `docs/windows-driver-analysis.md`
- `scripts/collect-linux.ps1`

## Remaining Known Limitations

- Existing git history contains files that should not be public.
- Existing tags `v0.1.0` and `v0.2.0` point to commits before this cleanup and therefore include excluded artifacts in history.
- No PDF, CUPS, web app, shipping-label auto-crop, or auto-rotate workflow is supported yet.
- PNG support requires optional Pillow installation.
- Linux printing has been validated through `usblp` on one hardware setup.

## Recommended Next Steps Before Public Push

Choose one:

1. Create a fresh public repository from the cleaned working tree only, without old history or old tags.
2. Rewrite history locally to remove proprietary/private artifacts, then recreate public-safe release tags.

Do not push the current full local history or current `v0.1.0`/`v0.2.0` tags publicly as-is.

## Verification

The following checks were run during this pass:

- privacy grep/ripgrep checks for private IPs, personal paths, hostnames, and SSH host keys;
- tracked binary/large-file review;
- proprietary driver file audit;
- documentation/legal review.

Final test/build results are recorded in the final assistant report for this pass.
