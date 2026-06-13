# Experiments

Generate current TSPL smoke-test payloads with:

```powershell
python .\tools\tspl.py text --output experiments\tspl-text.prn --text "ITPP130B TSPL"
python .\tools\tspl.py black-rect --output experiments\tspl-black-rect.prn
```

Do not send these until Linux has a configured printer node such as `/dev/usb/lp0`.

Expected sender command on the VM:

```bash
sudo python3 tools/send_raw.py --device /dev/usb/lp0 experiments/tspl-text.prn
```
