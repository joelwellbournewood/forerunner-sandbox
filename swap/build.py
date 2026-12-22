#!/usr/bin/env python3
"""Build books.html from books.csv (standard library only)."""
import csv
import html
from pathlib import Path

HERE = Path(__file__).resolve().parent

HEAD = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Books on the shelf</title>
<link rel="stylesheet" href="style.css">
</head>
<body>
<nav><a href="index.html">Home</a> <a href="books.html">Books</a> <a href="how.html">How it works</a></nav>
<main>
<h1>Books on the shelf</h1>
<ul class="books">
"""

TAIL = """</ul>
<p class="note">Take one, leave one.</p>
</main>
<footer>Book swap · run by neighbours</footer>
</body>
</html>
"""


def read_books(path=None):
    path = Path(path) if path else HERE / "books.csv"
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def render(books):
    e = html.escape
    items = "".join(
        "<li><span class=\"title\">%s</span> by <span class=\"author\">%s</span>"
        " <span class=\"shelf\">Shelf %s</span></li>\n"
        % (e(b["title"]), e(b["author"]), e(b["shelf"]))
        for b in books
    )
    return HEAD + items + TAIL


def build(csv_path=None, out_path=None):
    out = Path(out_path) if out_path else HERE / "books.html"
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(render(read_books(csv_path)))
    return out


if __name__ == "__main__":
    build()
