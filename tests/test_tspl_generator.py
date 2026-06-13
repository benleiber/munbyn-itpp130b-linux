from pathlib import Path
import unittest

from munbyn_itpp130b import Label, TSPLGenerator
from munbyn_itpp130b.generator import DEFAULT_SAFE_MARGIN_DOTS, BitmapRaster
from munbyn_itpp130b.transport.status import TransportStatus


class TSPLGeneratorTests(unittest.TestCase):
    def test_text_payload_contains_core_tspl_commands(self) -> None:
        payload = TSPLGenerator(Label.shipping_4x6()).text("ITPP130B TSPL")
        self.assertIn(b"SIZE 101.6 mm,152.4 mm\r\n", payload)
        self.assertIn(b"GAP 3 mm,0 mm\r\n", payload)
        self.assertIn(b"SET TEAR ON\r\n", payload)
        self.assertIn(b'TEXT 20,20,"0",0,1,1,"ITPP130B TSPL"\r\n', payload)
        self.assertTrue(payload.endswith(b"PRINT 1\r\n"))

    def test_text_label_alias_matches_public_api_spec(self) -> None:
        generator = TSPLGenerator(Label.shipping_4x6())
        self.assertEqual(generator.text_label("ITPP130B TSPL"), generator.text("ITPP130B TSPL"))

    def test_pbm_fixture_generates_bitmap_payload(self) -> None:
        fixture = Path("experiments/fixtures/black-rect.pbm")
        payload = TSPLGenerator().from_image(fixture)
        expected = f"BITMAP {DEFAULT_SAFE_MARGIN_DOTS},{DEFAULT_SAFE_MARGIN_DOTS},4,16,1,".encode("ascii")
        self.assertIn(expected, payload)
        self.assertTrue(payload.endswith(b"\r\nPRINT 1\r\n"))

    def test_new_generator_module_exports_bitmap_raster(self) -> None:
        raster = BitmapRaster(width_dots=8, height_dots=1, data=b"\xff")
        raster.validate()
        self.assertEqual(raster.width_bytes, 1)

    def test_transport_status_summary(self) -> None:
        status = TransportStatus(
            device="/dev/usb/lp0",
            device_exists=True,
            device_writable=True,
            identity_found=True,
            driver_bound=True,
            detail="ok",
        )
        self.assertTrue(status.ready)
        self.assertIn("ready", status.human_summary())


if __name__ == "__main__":
    unittest.main()
