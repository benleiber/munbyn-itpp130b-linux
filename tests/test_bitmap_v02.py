from pathlib import Path
import unittest

from munbyn_itpp130b import Label, TSPLGenerator
from munbyn_itpp130b.generator import DEFAULT_SAFE_MARGIN_DOTS
from munbyn_itpp130b.generator.image import raster_from_image, raster_from_pbm_or_pgm, raster_from_pillow


FIXTURES = Path("experiments/fixtures")


class BitmapV02Tests(unittest.TestCase):
    def test_raster_packing_for_deterministic_17x3_fixture(self) -> None:
        raster = raster_from_pbm_or_pgm(FIXTURES / "bitmap-pattern-17x3.pbm")
        self.assertEqual(raster.width_dots, 17)
        self.assertEqual(raster.height_dots, 3)
        self.assertEqual(raster.width_bytes, 3)
        self.assertEqual(raster.data, bytes.fromhex("aa aa 80 55 55 00 ff 00 00"))

    def test_tspl_bitmap_payload_contains_dimensions_and_raster_bytes(self) -> None:
        raster = raster_from_pbm_or_pgm(FIXTURES / "bitmap-pattern-17x3.pbm")
        payload = TSPLGenerator(Label.shipping_4x6()).bitmap(raster, x=12, y=34)
        self.assertIn(b"SIZE 101.6 mm,152.4 mm\r\n", payload)
        self.assertIn(b"BITMAP 12,34,3,3,1,", payload)
        self.assertIn(bytes.fromhex("aa aa 80 55 55 00 ff 00 00"), payload)
        self.assertTrue(payload.endswith(b"\r\nPRINT 1\r\n"))

    def test_black_rect_uses_observed_physical_black_polarity(self) -> None:
        payload = TSPLGenerator(Label.shipping_4x6()).black_rect(width_dots=16, height_dots=2)
        self.assertIn(b"BITMAP 20,20,2,2,1,\x00\x00\x00\x00\r\nPRINT 1\r\n", payload)

    def test_4x6_border_fixture_dimensions_match_203dpi_label(self) -> None:
        label = Label.shipping_4x6()
        raster = raster_from_pbm_or_pgm(FIXTURES / "border-4x6-203dpi.pbm")
        self.assertEqual(raster.width_dots, round(label.width_mm * label.dots_per_mm))
        self.assertEqual(raster.height_dots, round(label.height_mm * label.dots_per_mm))
        self.assertEqual((raster.width_dots, raster.height_dots), (812, 1218))
        self.assertEqual(raster.width_bytes, 102)

    def test_printable_area_calibration_fixture_dimensions(self) -> None:
        raster = raster_from_pbm_or_pgm(FIXTURES / "printable-area-calibration-4x6.pbm")
        self.assertEqual((raster.width_dots, raster.height_dots), (812, 1218))
        self.assertEqual(raster.width_bytes, 102)
        self.assertGreater(sum(byte.bit_count() for byte in raster.data), 0)

    def test_png_fixture_conversion_through_optional_pillow(self) -> None:
        try:
            import PIL  # noqa: F401
        except ModuleNotFoundError:
            self.skipTest("Pillow optional dependency is not installed")
        raster = raster_from_pillow(FIXTURES / "bitmap-pattern-16x8.png")
        self.assertEqual(raster.width_dots, 16)
        self.assertEqual(raster.height_dots, 8)
        self.assertEqual(raster.width_bytes, 2)
        self.assertEqual(raster, raster_from_image(FIXTURES / "bitmap-pattern-16x8.png"))

    def test_visible_png_fixture_dimensions_for_physical_test(self) -> None:
        try:
            import PIL  # noqa: F401
        except ModuleNotFoundError:
            self.skipTest("Pillow optional dependency is not installed")
        raster = raster_from_image(FIXTURES / "test-008-visible-pattern-240x160.png")
        self.assertEqual(raster.width_dots, 240)
        self.assertEqual(raster.height_dots, 160)
        self.assertEqual(raster.width_bytes, 30)

    def test_image_generation_uses_default_safe_margin(self) -> None:
        payload = TSPLGenerator(Label.shipping_4x6()).from_image(
            FIXTURES / "bitmap-pattern-17x3.pbm",
            invert=True,
        )
        expected = f"BITMAP {DEFAULT_SAFE_MARGIN_DOTS},{DEFAULT_SAFE_MARGIN_DOTS},3,3,1,".encode("ascii")
        self.assertIn(expected, payload)

    def test_image_generation_allows_explicit_offset_override(self) -> None:
        payload = TSPLGenerator(Label.shipping_4x6()).from_image(
            FIXTURES / "bitmap-pattern-17x3.pbm",
            invert=True,
            x=0,
            y=0,
        )
        self.assertIn(b"BITMAP 0,0,3,3,1,", payload)


if __name__ == "__main__":
    unittest.main()
