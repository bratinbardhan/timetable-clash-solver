import unittest
from solver.models import TimeSlot, fmt_time, parse_time


class ModelTests(unittest.TestCase):
    def test_parse_and_format_time(self):
        self.assertEqual(parse_time("09:30"), 570)
        self.assertEqual(fmt_time(570), "09:30")
        with self.assertRaises(ValueError):
            parse_time("25:00")

    def test_overlap_respects_day_and_touching_boundaries(self):
        a = TimeSlot("Mon", 540, 600)
        b = TimeSlot("Tue", 540, 600)
        c = TimeSlot("Mon", 600, 660)
        d = TimeSlot("Mon", 570, 630)
        self.assertFalse(a.overlaps(b))
        self.assertFalse(a.overlaps(c))
        self.assertTrue(a.overlaps(d))

    def test_invalid_range_raises(self):
        with self.assertRaises(ValueError):
            TimeSlot("Mon", 600, 540)


if __name__ == "__main__":
    unittest.main()
