import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "skills/stitch-lab-visualizer/scripts"))
from repeats import cycles


class RepeatTests(unittest.TestCase):
    def test_partial(self):
        self.assertEqual(cycles(24, 18, 10, 6), {"across": 2.4, "along": 3})

    def test_quarter_turn(self):
        self.assertEqual(cycles(24, 18, 10, 6, True), {"across": 4, "along": 1.8})

    def test_stripes(self):
        self.assertEqual(cycles(width=60, horizontal=4), {"across": 15})

    def test_rotated_single_axis(self):
        self.assertEqual(cycles(height=30, horizontal=5, rotate=True), {"along": 6})

    def test_missing_pair(self):
        with self.assertRaises(ValueError):
            cycles(width=36, vertical=6)

    def test_invalid(self):
        for value in (0, -1, float("inf"), float("nan")):
            with self.assertRaises(ValueError):
                cycles(width=24, horizontal=value)
