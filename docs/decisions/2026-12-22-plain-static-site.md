# Plain static site, built with a Python script

Decision: Plain HTML and CSS files in swap/, with books.html generated from books.csv by a standard-library Python script, so the pages open by double-click and need no server or internet.

## Why

- The brief asks for pages that open from the file system with nothing loaded from the internet, so there are no frameworks, CDNs or web fonts.
- A CSV is easy for neighbours to edit. build.py turns it into books.html and a test checks that the committed file matches.
- Tests use unittest from the standard library, run with python3 -m unittest discover -s swap.

## Changes the person asked for

- Hosting research runs first. Its budget is CHF 1.00. The system counts in USD, so the cap is set to $1.00, which is below CHF 1.00 at current rates.
- A test checks that books.csv has at least 12 books.

## Open points

- The opening times come from the person before index.html is written.
- sitemap.xml uses relative page names until a host and address are chosen. The sitemap standard wants full addresses, so they must be added then.

<!-- forerunner:decision-record -->
