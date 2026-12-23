"""Tests for check_links.py. Run: python3 -m unittest discover -s shelf"""
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parent / "check_links.py"


def run(folder):
    return subprocess.run([sys.executable, str(SCRIPT), str(folder)],
                          capture_output=True, text=True)


class CheckLinks(unittest.TestCase):
    def test_missing_link_fails_and_is_named(self):
        with tempfile.TemporaryDirectory() as d:
            (Path(d) / "a.html").write_text(
                '<a href="gone.html">x</a><a href="b.html">y</a>', encoding="utf-8")
            (Path(d) / "b.html").write_text("<p>ok</p>", encoding="utf-8")
            r = run(d)
        self.assertEqual(r.returncode, 1)
        self.assertIn("gone.html", r.stdout)
        self.assertNotIn('"b.html"', r.stdout)

    def test_valid_links_pass(self):
        with tempfile.TemporaryDirectory() as d:
            (Path(d) / "a.html").write_text(
                '<a href="b.html#top">y</a><a href="https://example.com/">e</a>',
                encoding="utf-8")
            (Path(d) / "b.html").write_text('<a href="a.html">a</a>', encoding="utf-8")
            r = run(d)
        self.assertEqual(r.returncode, 0)
        self.assertIn("0 broken", r.stdout)


if __name__ == "__main__":
    unittest.main()
