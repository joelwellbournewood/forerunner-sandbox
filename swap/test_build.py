import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import build  # noqa: E402

class BuildTest(unittest.TestCase):
    def test_matches_committed_file(self):
        with tempfile.TemporaryDirectory() as d:
            out = build.build(out_path=Path(d) / "books.html")
            self.assertEqual(out.read_bytes(), (HERE / "books.html").read_bytes())

    def test_escapes_html(self):
        s = build.render([{"title": "<b>&", "author": "A\"B", "shelf": "A"}])
        self.assertIn("&lt;b&gt;&amp;", s)
        self.assertNotIn("<b>", s)

    def test_twelve_books_and_no_remote_urls(self):
        self.assertEqual(len(build.read_books()), 12)
        s = (HERE / "books.html").read_text(encoding="utf-8")
        for bad in ("http://", "https://", '"//'):
            self.assertNotIn(bad, s)

    def test_page_language_and_footer(self):
        s = build.render(build.read_books())
        self.assertTrue(s.startswith('<!doctype html>\n<html lang="en">\n'))
        self.assertTrue(s.rstrip().endswith(
            "<footer>Book swap · run by neighbours</footer>\n</body>\n</html>"))
        self.assertIn('</ul>\n<p class="note">Take one, leave one.</p>', s)

if __name__ == "__main__":
    unittest.main()
