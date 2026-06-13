# Contributing

Contributions are welcome, especially:

- Linux validation on additional MUNBYN ITPP130B units
- TSPL fixture improvements
- documentation fixes
- transport diagnostics
- packaging improvements

Please do not submit:

- proprietary MUNBYN driver binaries
- USB captures containing real labels, addresses, barcodes, or host identifiers
- photos with private background details
- unrelated web app, CUPS, or PDF workflow changes in printer-layer pull requests

Run tests before opening a pull request:

```bash
PYTHONPATH=src python -m unittest discover -s tests
```
