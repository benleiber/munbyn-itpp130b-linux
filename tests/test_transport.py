from pathlib import Path
import tempfile
import unittest

from munbyn_itpp130b.transport.usblp import FileTransport, USBTransport


class TransportTests(unittest.TestCase):
    def test_file_transport_writes_payload(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "payload.tspl"
            payload = b"PRINT 1\r\n"
            self.assertEqual(FileTransport(path).send(payload), len(payload))
            self.assertEqual(path.read_bytes(), payload)

    def test_usb_transport_can_target_regular_file_for_tests(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "fake-lp0"
            payload = b"PRINT 1\r\n"
            self.assertEqual(USBTransport(path).send(payload), len(payload))
            self.assertEqual(path.read_bytes(), payload)


if __name__ == "__main__":
    unittest.main()
