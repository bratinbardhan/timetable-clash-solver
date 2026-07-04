import unittest
from solver.constraints import Constraints, check_candidate, parse_blocked_spec
from solver.models import Section, TimeSlot


class ConstraintTests(unittest.TestCase):
    def test_lunch_boundary_allows_ending_at_13_00(self):
        cfg = Constraints(keep_lunch_free=True)
        sec_ok = Section("CS1", "A", "T", (TimeSlot("Mon", 12 * 60, 13 * 60),))
        sec_bad = Section("CS2", "A", "T", (TimeSlot("Mon", 12 * 60 + 30, 13 * 60 + 30),))
        self.assertTrue(check_candidate([], sec_ok, cfg))
        self.assertFalse(check_candidate([], sec_bad, cfg))

    def test_blocked_window_and_daily_cap(self):
        blk = parse_blocked_spec("Fri 14:00-17:00")
        cfg = Constraints(blocked=(blk,), max_daily_minutes=120)
        s1 = Section("CS1", "A", "T", (TimeSlot("Mon", 600, 690),))
        s2 = Section("CS2", "A", "T", (TimeSlot("Mon", 720, 780),))
        s3 = Section("CS3", "A", "T", (TimeSlot("Fri", 15 * 60, 16 * 60),))
        self.assertTrue(check_candidate([], s1, cfg))
        self.assertFalse(check_candidate([s1], s2, cfg))
        self.assertFalse(check_candidate([], s3, cfg))


if __name__ == "__main__":
    unittest.main()
