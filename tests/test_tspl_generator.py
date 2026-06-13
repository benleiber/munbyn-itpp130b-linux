from pathlib import Path
import unittest

from munbyn_itpp130b import Label, TSPLGenerator


class TSPLGeneratorTests(unittest.TestCase):
    def test_text_payload_contains_core_tspl_commands(self) -> None:
        payload = TSPLGenerator(Label.shipping_4x6()).text("ITPP130B TSPL")
        self.assertIn(b"SIZE 101.6 mm,152.4 mm\r\n", payload)
        self.assertIn(b"GAP 3 mm,0 mm\r\n", payload)
        self.assertIn(b"SET TEAR ON\r\n", payload)
        self.assertIn(b'TEXT 20,20,"0",0,1,1,"ITPP130B TSPL"\r\n', payload)
        self.assertTrue(payload.endswith(b"PRINT 1\r\n"))

    def test_pbm_fixture_generates_bitmap_payload(self) -> None:
        fixture = Path("experiments/fixtures/black-rect.pbm")
        payload = TSPLGenerator().from_image(fixture)
        self.assertIn(b"BITMAP 0,0,4,16,1,", payload)
        self.assertTrue(payload.endswith(b"\r\nPRINT 1\r\n"))


if __name__ == "__main__":
    unittest.main()
