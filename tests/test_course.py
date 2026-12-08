"""The first course: every lesson has text, a worked example, an exercise and grading; every rubric level is
described; the course page is complete."""

import contextlib
import io
import os
import tempfile
import unittest

from internet_business_school.__main__ import main
from internet_business_school.core import CURRICULUM, RUBRICS
from internet_business_school.course import LESSONS, LEVELS, course_html, lesson_text


class CourseTests(unittest.TestCase):
    def test_every_lesson_has_content_that_matches_its_grading(self):
        self.assertEqual(set(LESSONS), {l.key for l in CURRICULUM})
        for l in CURRICULUM:
            c = LESSONS[l.key]
            self.assertTrue(c["goal"] and c["exercise"] and len(c["text"]) >= 3, l.key)
            self.assertTrue(c["example"].startswith("Worked example (invented numbers)"), l.key)
            for metric, minimum in (l.proof or {}).items():
                self.assertIn(f"{metric} of at least {minimum}", c["grading"], l.key)
            if l.rubric:
                self.assertIn(f"rubric: {l.rubric}", c["grading"].lower(), l.key)
            if l.case:
                self.assertTrue(l.case.startswith("Worked example"), l.key)  # no unsourced success stories

    def test_every_rubric_criterion_has_five_levels(self):
        self.assertEqual(set(LEVELS), set(RUBRICS))
        for key, r in RUBRICS.items():
            self.assertEqual(set(LEVELS[key]), set(r.criteria))
            for crit, levels in LEVELS[key].items():
                self.assertEqual(len(levels), 5, f"{key}.{crit}")

    def test_page_and_cli(self):
        page = course_html(CURRICULUM, RUBRICS)
        for l in CURRICULUM:
            self.assertIn(f'id="{l.key}"', page)
        self.assertIn("Rubric: analysis", page)
        self.assertIn("Goal: Set a price", lesson_text("pricing", "Pricing a SaaS"))
        with tempfile.TemporaryDirectory() as tmp:
            out_file = os.path.join(tmp, "course.html")
            out = io.StringIO()
            with contextlib.redirect_stdout(out), contextlib.redirect_stderr(io.StringIO()):
                self.assertEqual(main(["course", "--out", out_file]), 0)
                self.assertEqual(main(["lesson", "capstone"]), 0)
                self.assertEqual(main(["rubric", "ops"]), 0)
                self.assertEqual(main(["lesson", "nope"]), 2)
            self.assertIn("9 lessons and 2 rubrics", out.getvalue())
            self.assertIn("revenue_usd of at least 1", out.getvalue())
            self.assertTrue(os.path.getsize(out_file) > 10_000)


if __name__ == "__main__":
    unittest.main()
