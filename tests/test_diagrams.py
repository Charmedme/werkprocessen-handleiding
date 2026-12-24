"""Tests of the diagram builder. Run: python3 -m unittest discover -s tests (from the repository root)."""
import json
import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

from diagrams import build, check, text  # noqa: E402
from diagrams.canvas import Canvas  # noqa: E402


class WrapTests(unittest.TestCase):
    def test_never_cuts_a_word_or_adds_an_ellipsis(self):
        s = "Releasebeheerder geeft Go voor productie na de controle"
        for w in (60, 90, 140, 400):
            lines = text.wrap(s, w, 16)
            self.assertEqual(" ".join(lines).replace("- ", "-"), s)
            self.assertNotIn("\u2026", "".join(lines))

    def test_soft_hyphen_breaks_with_a_dash(self):
        self.assertEqual(text.wrap("Release\u00adbeheerder", 90, 16), ["Release-", "beheerder"])

    def test_whole_word_moves_to_next_line(self):
        self.assertEqual(text.wrap("Nieuwe e-mailtekst", 110, 15, 600), ["Nieuwe", "e-mailtekst"])


class CheckTests(unittest.TestCase):
    def test_finds_overlapping_shapes(self):
        cv = Canvas()
        cv.rect(10, 10, 100, 50, "step")
        cv.rect(50, 30, 100, 50, "step")
        self.assertTrue(any("overlap" in p for p in check.run(cv, 300, 200)))

    def test_finds_text_outside_its_shape(self):
        cv = Canvas()
        sid = cv.rect(10, 10, 40, 30, "step")
        cv.text(["Een lange tekst"], 14, 14, 16, parent=sid)
        self.assertTrue(any("not inside" in p for p in check.run(cv, 300, 200)))

    def test_finds_a_line_through_a_shape(self):
        cv = Canvas()
        cv.rect(100, 0, 50, 50, "step")
        cv.conn([(0, 25), (300, 25)])
        self.assertTrue(any("crosses" in p for p in check.run(cv, 300, 200)))


class SpecTests(unittest.TestCase):
    def test_each_spec_of_the_manual_renders_clean(self):
        specs = sorted((ROOT / "nl" / "specs").glob("*.json"))
        self.assertGreater(len(specs), 0)
        for p in specs:
            svg, probs, _ = build.render(json.loads(p.read_text()))
            self.assertEqual(probs, [], p.name)
            self.assertIn("<title", svg)
            self.assertIn("<desc", svg)
            self.assertIn("prefers-color-scheme: dark", svg)


if __name__ == "__main__":
    unittest.main()
