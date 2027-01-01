import time
import unittest
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path

spec = spec_from_file_location(
    "digital_clock",
    Path(__file__).resolve().parents[1] / "002_dijital_saat.py",
)
module = module_from_spec(spec)
spec.loader.exec_module(module)


class ClockFormattingTests(unittest.TestCase):
    def test_formats_a_known_time(self):
        value = time.struct_time((2026, 1, 2, 9, 5, 3, 4, 2, -1))
        self.assertEqual(module.format_clock(value), "09:05:03")

    def test_uses_a_zero_padded_clock_format(self):
        value = time.struct_time((2026, 1, 2, 1, 2, 3, 4, 2, -1))
        self.assertEqual(module.format_clock(value), "01:02:03")


if __name__ == "__main__":
    unittest.main()
