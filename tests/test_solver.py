import os
import unittest
from solver.backtrack import solve_timetables
from solver.conflicts import find_impossible_pairs, sections_conflict
from solver.io_loader import load_json_catalog
from solver.models import Course, Section, TimeSlot


class SolverTests(unittest.TestCase):
    def test_sample_catalog_yields_clash_free_schedules(self):
        path = os.path.join(os.path.dirname(__file__), "..", "data", "cse_sem3.json")
        courses = load_json_catalog(path)
        ranked = solve_timetables(courses)
        self.assertGreater(len(ranked), 0)
        for _, sched in ranked:
            self.assertEqual(len(sched), len(courses))
            for i in range(len(sched)):
                for j in range(i + 1, len(sched)):
                    self.assertFalse(sections_conflict(sched[i], sched[j]))

    def test_impossible_pair_returns_empty(self):
        c1 = Course("C1", "One", 3, (Section("C1", "A", "T", (TimeSlot("Mon", 600, 660),)),))
        c2 = Course("C2", "Two", 3, (Section("C2", "A", "T", (TimeSlot("Mon", 630, 690),)),))
        self.assertEqual(find_impossible_pairs([c1, c2]), [("C1", "C2")])
        self.assertEqual(solve_timetables([c1, c2]), [])


if __name__ == "__main__":
    unittest.main()
