import os
import unittest
from datetime import date
from solver.ics_export import export_ics
from solver.io_loader import load_catalog
from solver.render import render_html, render_markdown


class IoExportTests(unittest.TestCase):
    def test_csv_loader_and_exports(self):
        base = os.path.join(os.path.dirname(__file__), "..", "data")
        courses = load_catalog(os.path.join(base, "cse_sem3.csv"))
        self.assertEqual(len(courses), 3)
        sample_sched = tuple(c.sections[0] for c in courses)
        self.assertIn("| Day | Time |", render_markdown(sample_sched))
        self.assertIn("<!DOCTYPE html>", render_html(sample_sched))
        ics = export_ics(sample_sched, date(2026, 8, 3), weeks=12)
        self.assertIn("RRULE:FREQ=WEEKLY;COUNT=12", ics)


    def test_duplicate_csv_rows_are_deduped(self):
        import tempfile
        fd, p = tempfile.mkstemp(suffix=".csv")
        os.close(fd)
        try:
            with open(p, "w", encoding="utf-8") as f:
                f.write("course_code,title,credits,section_id,instructor,kind,day,start,end,room\n")
                f.write("CS101,Intro,3,A,Prof,lecture,Mon,09:00,10:00,R1\n")
                f.write("CS101,Intro,3,A,Prof,lecture,Mon,09:00,10:00,R1\n")
            courses = load_catalog(p)
            self.assertEqual(len(courses[0].sections[0].slots), 1)
        finally:
            os.remove(p)


if __name__ == "__main__":
    unittest.main()
