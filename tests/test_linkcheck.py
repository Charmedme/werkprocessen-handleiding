"""Tests for tools/linkcheck.py (standard library only).

Run: python3 -m unittest discover -s tests
"""
import contextlib
import io
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))
import linkcheck  # noqa: E402


class SiteCase(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name)

    def tearDown(self):
        self._tmp.cleanup()

    def page(self, rel, body):
        p = self.root / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text("<!doctype html><html><body>%s</body></html>" % body, encoding="utf-8")
        return p

    def problems(self):
        return linkcheck.check_site(self.root)


class GoodLinks(SiteCase):
    def test_relative_links_to_existing_files_pass(self):
        self.page("a.html", '<a href="b.html">b</a><link rel="stylesheet" href="style.css"><img src="img/x.png" alt="">')
        self.page("b.html", "")
        (self.root / "style.css").write_text("")
        (self.root / "img").mkdir()
        (self.root / "img" / "x.png").write_bytes(b"")
        self.assertEqual(self.problems(), [])

    def test_link_from_sub_folder_with_dot_dot_passes(self):
        self.page("index.html", "")
        self.page("rollen/po.html", '<a href="../index.html">start</a>')
        self.assertEqual(self.problems(), [])

    def test_anchor_on_id_and_on_a_name_passes(self):
        self.page("a.html", '<a href="b.html#kop">x</a><a href="b.html#oud">y</a><a href="#hier">z</a><h2 id="hier">h</h2>')
        self.page("b.html", '<h2 id="kop">k</h2><a name="oud"></a>')
        self.assertEqual(self.problems(), [])

    def test_folder_link_uses_index_html(self):
        self.page("a.html", '<a href="git/">git</a>')
        self.page("git/index.html", "")
        self.assertEqual(self.problems(), [])

    def test_query_and_percent_encoding_are_handled(self):
        self.page("a.html", '<a href="b%20c.html?x=1#k">x</a>')
        self.page("b c.html", '<p id="k"></p>')
        self.assertEqual(self.problems(), [])

    def test_external_links_are_not_checked(self):
        self.page("a.html", '<a href="https://example.org/x">x</a><a href="mailto:a@example.org">m</a>'
                            '<a href="//cdn.example.org/y.js">c</a><img src="data:image/png;base64,AA" alt="">')
        self.assertEqual(self.problems(), [])

    def test_meta_refresh_target_is_checked(self):
        self.page("index.html", '<meta http-equiv="refresh" content="0; url=00-start.html">')
        self.page("00-start.html", "")
        self.assertEqual(self.problems(), [])


class BrokenLinks(SiteCase):
    def test_missing_file_is_reported(self):
        self.page("a.html", '<a href="nope.html">x</a>')
        out = self.problems()
        self.assertEqual(len(out), 1)
        self.assertIn("missing file: nope.html", out[0])
        self.assertTrue(out[0].startswith("a.html:"))

    def test_missing_image_is_reported(self):
        self.page("a.html", '<img src="img/none.png" alt="">')
        self.assertIn("missing file", self.problems()[0])

    def test_missing_anchor_in_other_page_is_reported(self):
        self.page("a.html", '<a href="b.html#weg">x</a>')
        self.page("b.html", '<h2 id="kop">k</h2>')
        self.assertIn("missing anchor: b.html#weg", self.problems()[0])

    def test_missing_anchor_in_same_page_is_reported(self):
        self.page("a.html", '<a href="#weg">x</a>')
        self.assertIn("missing anchor: #weg", self.problems()[0])

    def test_absolute_link_is_reported_for_sub_path(self):
        self.page("a.html", '<a href="/b.html">x</a>')
        self.page("b.html", "")
        self.assertIn("absolute link", self.problems()[0])

    def test_link_outside_the_site_is_reported(self):
        self.page("a.html", '<a href="../buiten.html">x</a>')
        self.assertIn("outside the site", self.problems()[0])

    def test_broken_meta_refresh_is_reported(self):
        self.page("index.html", '<meta http-equiv="refresh" content="0; url=weg.html">')
        self.assertIn("missing file: weg.html", self.problems()[0])


class Main(SiteCase):
    def run_main(self, args):
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf), contextlib.redirect_stderr(io.StringIO()):
            code = linkcheck.main(args)
        return code, buf.getvalue()

    def test_exit_0_when_all_links_are_good(self):
        self.page("a.html", '<a href="a.html">x</a>')
        code, out = self.run_main([str(self.root)])
        self.assertEqual(code, 0)
        self.assertIn("1 pages, 0 broken links", out)

    def test_exit_1_when_a_link_is_broken(self):
        self.page("a.html", '<a href="b.html">x</a>')
        self.assertEqual(self.run_main([str(self.root)])[0], 1)

    def test_exit_2_when_the_folder_does_not_exist(self):
        self.assertEqual(self.run_main([str(self.root / "geen")])[0], 2)


if __name__ == "__main__":
    unittest.main()
