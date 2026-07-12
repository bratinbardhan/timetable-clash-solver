import unittest
from solver.models import Section, TimeSlot
from solver.scoring import PROFILES, explain_score, score_schedule


class ScoringTests(unittest.TestCase):
    def test_compact_schedule_beats_gappy_schedule(self):
        compact = (
            Section("C1", "A", "T", (TimeSlot("Mon", 10 * 60, 11 * 60),)),
            Section("C2", "A", "T", (TimeSlot("Mon", 11 * 60, 12 * 60),)),
        )
        gappy = (
            Section("C1", "A", "T", (TimeSlot("Mon", 9 * 60, 10 * 60),)),
            Section("C2", "A", "T", (TimeSlot("Mon", 15 * 60, 16 * 60),)),
        )
        self.assertGreater(
            score_schedule(compact, PROFILES["compact"]),
            score_schedule(gappy, PROFILES["compact"]),
        )
        info = explain_score(gappy, PROFILES["compact"])
        self.assertEqual(info["idle_gap_hours"], 5.0)


if __name__ == "__main__":
    unittest.main()
