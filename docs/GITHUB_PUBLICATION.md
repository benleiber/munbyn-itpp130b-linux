# GitHub Publication Checklist

Recommended repository description:

```text
Unofficial Linux TSPL toolkit for the MUNBYN ITPP130B thermal label printer
```

Recommended topics:

```text
munbyn, itpp130b, tspl, linux, thermal-printer, label-printer, cups, python
```

Before first push:

- Confirm `git status` is clean.
- Confirm no proprietary driver binaries are tracked.
- Confirm no raw captures or private photos are tracked.
- Run the privacy checks listed in `docs/PRIVACY_AND_ARTIFACTS.md`.
- Run tests:
  ```bash
  PYTHONPATH=src python -m unittest discover -s tests
  ```
- Build package:
  ```bash
  python -m build
  ```
- Review `docs/PRIVACY_AND_ARTIFACTS.md`.
- Push tags `v0.1.0` and `v0.2.0` only if history has been reviewed.
