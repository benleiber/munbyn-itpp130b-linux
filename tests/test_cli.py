from pathlib import Path
import tempfile
import unittest

from munbyn_itpp130b.cli import main


class CLITests(unittest.TestCase):
    def test_text_writes_payload_to_file(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            output = Path(tmp) / "text.tspl"
            rc = main(["text", "--text", "ITPP130B TSPL", "--out", str(output)])
            self.assertEqual(rc, 0)
            payload = output.read_bytes()
            self.assertIn(b'ITPP130B TSPL', payload)
            self.assertTrue(payload.endswith(b"PRINT 1\r\n"))

    def test_text_can_send_to_file_transport_path(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            device = Path(tmp) / "fake-lp0"
            rc = main(["text", "--text", "ITPP130B TSPL", "--device", str(device)])
            self.assertEqual(rc, 0)
            self.assertIn(b'ITPP130B TSPL', device.read_bytes())

    def test_send_writes_raw_payload_unchanged_to_file_transport_path(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            source = Path(tmp) / "source.tspl"
            device = Path(tmp) / "fake-lp0"
            payload = b"SIZE 101.6 mm,152.4 mm\r\nPRINT 1\r\n"
            source.write_bytes(payload)
            rc = main(["send", str(source), "--device", str(device)])
            self.assertEqual(rc, 0)
            self.assertEqual(device.read_bytes(), payload)

    def test_identify_and_status_smoke(self) -> None:
        self.assertEqual(main(["identify"]), 0)
        self.assertEqual(main(["status", "--device", str(Path("missing-fake-lp0"))]), 0)


if __name__ == "__main__":
    unittest.main()
