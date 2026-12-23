#!/usr/bin/env python3
"""Report every href or src in shelf/*.html that points to a missing local file.

Run: python3 shelf/check_links.py [folder]
Exits 1 when any broken link is found, else 0.
"""
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlparse

HERE = Path(__file__).resolve().parent

class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.found = []

    def handle_starttag(self, tag, attrs):
        for name, value in attrs:
            if name in ("href", "src") and value:
                self.found.append((self.getpos()[0], name, value))

def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    root = Path(argv[0]).resolve() if argv else HERE
    broken = 0
    for page in sorted(root.glob("*.html")):
        parser = Links()
        parser.feed(page.read_text(encoding="utf-8"))
        local = 0
        for line, name, value in parser.found:
            u = urlparse(value)
            if u.scheme or u.netloc or not u.path:
                continue
            local += 1
            target = (page.parent / unquote(u.path)).resolve()
            if not target.is_file():
                broken += 1
                print(f"{page.name}:{line}: {name}=\"{value}\" -> missing file")
        print(f"checked {page.name}: {local} local link(s)")
    print(f"{broken} broken link(s)")
    return 1 if broken else 0

if __name__ == "__main__":
    sys.exit(main())
