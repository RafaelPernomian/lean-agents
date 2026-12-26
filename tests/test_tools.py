import os
import struct
import sys
import tempfile
import unittest
import zlib

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "tools"))
import check_assets  # noqa: E402
import triage  # noqa: E402


def png_bytes(width, height, color_type):
    def chunk(kind, data):
        body = kind + data
        return struct.pack(">I", len(data)) + body + struct.pack(">I", zlib.crc32(body))
    ihdr = struct.pack(">IIBBBBB", width, height, 8, color_type, 0, 0, 0)
    return b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", ihdr) + chunk(b"IDAT", zlib.compress(b"\x00")) + chunk(b"IEND", b"")


class TriageTest(unittest.TestCase):
    def test_unknown_scores_midpoint_and_is_flagged(self):
        items = [{"item": "a", "scores": {"x": None}},
                 {"item": "b", "scores": {"x": 0.0}}]
        ranked = triage.rank(items, {"x": 1.0})
        self.assertEqual(ranked[0]["item"], "a")
        self.assertEqual(ranked[0]["total"], 50.0)
        self.assertEqual(ranked[0]["unknown"], ["x"])

    def test_total_scales_to_100(self):
        self.assertEqual(triage.total({"x": 10.0, "y": 10.0}, {"x": 3, "y": 1}), 100.0)

    def test_load_rejects_out_of_range(self):
        with tempfile.TemporaryDirectory() as root:
            path = os.path.join(root, "in.csv")
            with open(path, "w", encoding="utf-8") as handle:
                handle.write("item,x\na,11\n")
            with self.assertRaises(ValueError):
                triage.load(path)


class CheckAssetsTest(unittest.TestCase):
    def write_png(self, root, name, width, height, color_type):
        path = os.path.join(root, name)
        with open(path, "wb") as handle:
            handle.write(png_bytes(width, height, color_type))
        return path

    def test_good_rgba_sprite_passes(self):
        with tempfile.TemporaryDirectory() as root:
            path = self.write_png(root, "hero-idle.png", 128, 32, 6)
            self.assertEqual(check_assets.check_file(path, 32, 32, False), [])

    def test_bad_size_and_no_alpha_fail(self):
        with tempfile.TemporaryDirectory() as root:
            path = self.write_png(root, "hero-idle.png", 100, 32, 2)
            problems = check_assets.check_file(path, 32, 32, False)
            self.assertEqual(len(problems), 2)

    def test_bad_name_fails(self):
        with tempfile.TemporaryDirectory() as root:
            path = self.write_png(root, "Hero Idle.png", 32, 32, 6)
            problems = check_assets.check_file(path, 32, 32, False)
            self.assertTrue(any("kebab" in p for p in problems))

class TriageHardeningTest(unittest.TestCase):
    def write_csv(self, root, text):
        path = os.path.join(root, "in.csv")
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(text)
        return path

    def test_no_criteria_fails_cleanly(self):
        with tempfile.TemporaryDirectory() as root:
            with self.assertRaises(ValueError):
                triage.load(self.write_csv(root, "item\na\n"))

    def test_ragged_row_fails_cleanly(self):
        with tempfile.TemporaryDirectory() as root:
            with self.assertRaises(ValueError):
                triage.load(self.write_csv(root, "item,x\na,1,EXTRA\n"))

    def test_duplicate_column_fails(self):
        with tempfile.TemporaryDirectory() as root:
            with self.assertRaises(ValueError):
                triage.load(self.write_csv(root, "item,x,x\na,1,9\n"))

    def test_duplicate_item_fails(self):
        with tempfile.TemporaryDirectory() as root:
            with self.assertRaises(ValueError):
                triage.load(self.write_csv(root, "item,x\na,1\na,2\n"))

    def test_semicolon_and_decimal_comma(self):
        with tempfile.TemporaryDirectory() as root:
            path = self.write_csv(root, "item;x\na;7,5\n")
            _criteria, items = triage.load(path, delimiter=";")
            self.assertEqual(items[0]["scores"]["x"], 7.5)

    def test_nan_weight_rejected_by_cli(self):
        with tempfile.TemporaryDirectory() as root:
            path = self.write_csv(root, "item,x\na,1\n")
            self.assertEqual(triage.main([path, "--weights", "x=nan"]), 1)
            self.assertEqual(triage.main([path, "--weights", "x=0"]), 1)


class CheckAssetsHardeningTest(unittest.TestCase):
    def test_truncated_png_fails_cleanly(self):
        with tempfile.TemporaryDirectory() as root:
            path = os.path.join(root, "broken.png")
            with open(path, "wb") as handle:
                handle.write(b"\x89PNG\r\n\x1a\n\x00\x00")
            problems = check_assets.check_file(path, 32, 32, False)
            self.assertTrue(problems)

    def test_zero_dimension_fails(self):
        with tempfile.TemporaryDirectory() as root:
            path = os.path.join(root, "zero.png")
            with open(path, "wb") as handle:
                handle.write(png_bytes(0, 32, 6))
            problems = check_assets.check_file(path, 32, 32, False)
            self.assertTrue(any("dimensions" in p for p in problems))

    def test_parallax_profile_checks_width_only(self):
        with tempfile.TemporaryDirectory() as root:
            path = os.path.join(root, "skyline-far.png")
            with open(path, "wb") as handle:
                handle.write(png_bytes(256, 70, 6))
            self.assertEqual(
                check_assets.check_file(path, 32, 32, False, "parallax"), [])
            self.assertTrue(
                check_assets.check_file(path, 32, 32, False, "sprite"))

    def test_frame_zero_rejected_by_cli(self):
        self.assertEqual(check_assets.main([".", "--frame", "0x32"]), 1)


if __name__ == "__main__":
    unittest.main()


class RegressionRound3Test(unittest.TestCase):
    def test_huge_weights_do_not_overflow(self):
        total = triage.total({"x": 10.0, "y": 0.0}, {"x": 1e308, "y": 1e308})
        self.assertEqual(total, 50.0)

    def test_bad_delimiter_and_capacity_rejected(self):
        with tempfile.TemporaryDirectory() as root:
            path = os.path.join(root, "in.csv")
            with open(path, "w", encoding="utf-8") as handle:
                handle.write("item,x\na,1\n")
            self.assertEqual(triage.main([path, "--delimiter", ";;"]), 1)
            self.assertEqual(triage.main([path, "--capacity", "-2"]), 1)

    def test_header_only_csv_rejected(self):
        with tempfile.TemporaryDirectory() as root:
            path = os.path.join(root, "in.csv")
            with open(path, "w", encoding="utf-8") as handle:
                handle.write("item,x\n")
            with self.assertRaises(ValueError):
                triage.load(path)

    def test_png_without_idat_rejected(self):
        with tempfile.TemporaryDirectory() as root:
            path = os.path.join(root, "no-idat.png")
            def chunk(kind, data):
                body = kind + data
                return struct.pack(">I", len(data)) + body + struct.pack(">I", zlib.crc32(body))
            ihdr = struct.pack(">IIBBBBB", 32, 32, 8, 6, 0, 0, 0)
            with open(path, "wb") as handle:
                handle.write(b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", ihdr) + chunk(b"IEND", b""))
            problems = check_assets.check_file(path, 32, 32, False)
            self.assertTrue(any("IDAT" in p for p in problems))

    def test_golden_triage_output(self):
        import contextlib
        import io
        example = os.path.join(os.path.dirname(__file__), "..", "examples", "triage-input.csv")
        buffer = io.StringIO()
        with contextlib.redirect_stdout(buffer):
            code = triage.main([example, "--weights", "deadline=3,value=3,blocker=2,visibility=1", "--capacity", "3"])
        self.assertEqual(code, 0)
        self.assertIn("94.4", buffer.getvalue())
        self.assertIn("capacity cut", buffer.getvalue())


class ExactTotalTest(unittest.TestCase):
    def test_ranking_uses_exact_total(self):
        items = [
            {"item": "Aardvark", "scores": {"x": 5.0}, "unknown": []},
            {"item": "Zebra", "scores": {"x": 5.004}, "unknown": []},
        ]
        ranked = triage.rank(items, {"x": 1.0})
        self.assertEqual(ranked[0]["item"], "Zebra")

    def test_sensitivity_uses_exact_total(self):
        items = [
            {"item": "Aardvark", "scores": {"a": 5.001, "b": 5.0}, "unknown": []},
            {"item": "Zebra", "scores": {"a": 5.0, "b": 5.001}, "unknown": []},
        ]
        flips = triage.sensitivity(items, {"a": 1.0, "b": 1.0})
        self.assertTrue(flips)
