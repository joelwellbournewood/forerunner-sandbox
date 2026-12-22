import csv
import re
import unittest
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlparse

HERE = Path(__file__).resolve().parent
PAGES = ["index.html", "books.html", "how.html"]

BRIEF_BOOKS = [
    ("Pride and Prejudice", "Jane Austen", "A"),
    ("Emma", "Jane Austen", "A"),
    ("Moby-Dick", "Herman Melville", "A"),
    ("Little Women", "Louisa May Alcott", "A"),
    ("Dracula", "Bram Stoker", "B"),
    ("Frankenstein", "Mary Shelley", "B"),
    ("The Time Machine", "H. G. Wells", "B"),
    ("Around the World in Eighty Days", "Jules Verne", "B"),
    ("Treasure Island", "Robert Louis Stevenson", "C"),
    ("Heidi", "Johanna Spyri", "C"),
    ("The Secret Garden", "Frances Hodgson Burnett", "C"),
    ("The Wind in the Willows", "Kenneth Grahame", "C"),
]


def read_rows():
    with open(HERE / "books.csv", newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        return reader.fieldnames, list(reader)


class Refs(HTMLParser):
    """Collects every URL-bearing attribute and the order of lists and notes."""

    def __init__(self):
        super().__init__()
        self.refs = []
        self.events = []
        self.depth = 0
        self.in_note = False
        self.note_text = ""

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        for k in ("href", "src", "poster", "action", "data"):
            if a.get(k) is not None:
                self.refs.append((tag, k, a[k]))
        if "srcset" in a:
            self.refs.append((tag, "srcset", a["srcset"]))
        if tag in ("ul", "ol"):
            self.events.append("list")
        if tag == "p" and "note" in (a.get("class") or "").split():
            self.in_note = True
            self.note_text = ""
        if tag in ("script", "iframe", "embed", "object"):
            self.refs.append((tag, "tag", ""))

    def handle_endtag(self, tag):
        if tag == "p" and self.in_note:
            self.in_note = False
            self.events.append("note:" + self.note_text.strip())

    def handle_data(self, data):
        if self.in_note:
            self.note_text += data


def parse(page):
    p = Refs()
    p.feed((HERE / page).read_text(encoding="utf-8"))
    return p


class DataTest(unittest.TestCase):
    def test_columns_and_minimum_rows(self):
        fields, rows = read_rows()
        self.assertEqual(fields, ["title", "author", "shelf"])
        self.assertGreaterEqual(len(rows), 12)

    def test_no_empty_cells(self):
        _, rows = read_rows()
        for r in rows:
            for k, v in r.items():
                self.assertTrue(v and v.strip(), (k, r))

    def test_brief_books_present(self):
        _, rows = read_rows()
        have = {(r["title"], r["author"], r["shelf"]) for r in rows}
        for book in BRIEF_BOOKS:
            self.assertIn(book, have)

    def test_brief_books_come_first_in_order(self):
        _, rows = read_rows()
        first = [(r["title"], r["author"], r["shelf"]) for r in rows[:12]]
        self.assertEqual(first, BRIEF_BOOKS)


class SiteTest(unittest.TestCase):
    def test_pages_exist(self):
        for p in PAGES + ["style.css"]:
            self.assertTrue((HERE / p).is_file(), p)

    def test_nothing_from_internet(self):
        for page in PAGES:
            text = (HERE / page).read_text(encoding="utf-8")
            self.assertIsNone(re.search(r"(?i)https?://|\"//|'//|url\(\s*[\"']?(https?:)?//", text), page)
            for tag, attr, val in parse(page).refs:
                self.assertNotEqual(attr, "tag", (page, tag))
                self.assertEqual(urlparse(val).scheme, "", (page, val))
                self.assertFalse(val.startswith("//"), (page, val))
        css = (HERE / "style.css").read_text(encoding="utf-8")
        self.assertIsNone(re.search(r"(?i)https?://|@import|//[a-z]", css))

    def test_relative_links_resolve(self):
        for page in PAGES:
            refs = parse(page).refs
            self.assertTrue(refs, page)
            for tag, attr, val in refs:
                target = val.split("#")[0].split("?")[0]
                if not target:
                    continue
                self.assertTrue((HERE / target).is_file(), (page, val))

    def test_every_page_links_stylesheet(self):
        for page in PAGES:
            self.assertIn(("link", "href", "style.css"), parse(page).refs, page)

    def test_css_urls_resolve(self):
        css = (HERE / "style.css").read_text(encoding="utf-8")
        for m in re.findall(r"url\(\s*[\"']?([^)\"']+)", css):
            if not m.startswith("data:"):
                self.assertTrue((HERE / m).is_file(), m)

    def test_every_list_followed_by_take_one_leave_one(self):
        for page in PAGES:
            ev = parse(page).events
            self.assertIn("list", ev, page)
            for i, e in enumerate(ev):
                if e == "list":
                    self.assertLess(i + 1, len(ev), page)
                    self.assertEqual(ev[i + 1], "note:Take one, leave one.", page)

    def test_sitemap_lists_every_page(self):
        root = ET.parse(HERE / "sitemap.xml").getroot()
        ns = {"s": "http://www.sitemaps.org/schemas/sitemap/0.9"}
        locs = [e.text.strip() for e in root.findall("s:url/s:loc", ns)]
        for page in PAGES:
            self.assertTrue(any(l == page or l.endswith("/" + page) for l in locs), page)
        self.assertEqual(len(locs), len(set(locs)))
        for l in locs:
            self.assertTrue((HERE / l.rsplit("/", 1)[-1]).is_file(), l)


if __name__ == "__main__":
    unittest.main()
