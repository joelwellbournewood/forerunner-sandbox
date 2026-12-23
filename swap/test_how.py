import re
import unittest
from html.parser import HTMLParser
from pathlib import Path

HERE = Path(__file__).resolve().parent
HOW = HERE / "how.html"


class _Collector(HTMLParser):
    VOID = {"meta", "link", "br", "img", "hr", "input"}

    def __init__(self):
        super().__init__()
        self.stack = []
        self.errors = []
        self.counts = {}
        self.hrefs = []
        self.title = ""
        self._in_title = False

    def handle_starttag(self, tag, attrs):
        self.counts[tag] = self.counts.get(tag, 0) + 1
        attrs = dict(attrs)
        if "href" in attrs:
            self.hrefs.append(attrs["href"])
        if tag == "title":
            self._in_title = True
        if tag not in self.VOID:
            self.stack.append(tag)

    def handle_endtag(self, tag):
        if tag == "title":
            self._in_title = False
        if not self.stack or self.stack[-1] != tag:
            self.errors.append(f"unexpected </{tag}>, open: {self.stack}")
        else:
            self.stack.pop()

    def handle_data(self, data):
        if self._in_title:
            self.title += data


class HowPageTest(unittest.TestCase):
    def setUp(self):
        self.text = HOW.read_text(encoding="utf-8")
        self.page = _Collector()
        self.page.feed(self.text)
        self.page.close()

    def test_states_the_rule(self):
        self.assertIn("take one book, leave one book", self.text.lower())

    def test_style_and_links_are_relative(self):
        self.assertIn('<link rel="stylesheet" href="style.css">', self.text)
        self.assertIn("index.html", self.page.hrefs)
        self.assertIn("books.html", self.page.hrefs)

    def test_no_remote_references(self):
        for bad in ("http://", "https://", '"//', "'//"):
            self.assertNotIn(bad, self.text)

    def test_valid_structure_title_lang_single_h1(self):
        self.assertEqual(self.page.errors, [])
        self.assertEqual(self.page.stack, [])
        self.assertEqual(self.page.counts.get("h1"), 1)
        self.assertEqual(self.page.counts.get("title"), 1)
        self.assertTrue(self.page.title.strip())

    def test_page_language_and_footer(self):
        self.assertTrue(self.text.startswith('<!doctype html>\n<html lang="en">\n'))
        self.assertTrue(self.text.rstrip().endswith(
            "<footer>Book swap · run by neighbours</footer>\n</body>\n</html>"))
        self.assertEqual(self.text.count("<footer>"), 1)

    def test_every_list_ends_with_take_one_leave_one(self):
        for m in re.finditer(r"</(ol|ul)>\n", self.text):
            self.assertTrue(
                self.text[m.end():].startswith('<p class="note">Take one, leave one.</p>'),
                f"list ending at {m.start()} is not followed by the note")


if __name__ == "__main__":
    unittest.main()
