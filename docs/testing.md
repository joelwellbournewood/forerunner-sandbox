# Testing

## Commands

Run `node --test` from the project root. It runs `kite/tests/*.test.js` and the older `kite/*.test.mjs`. Tests use only node:test and node:assert, no dependencies.

Swap site: run `python3 -m unittest discover -s swap` from the project root. Python standard library only; builds into a temporary folder and never writes into swap/.

## Layers

Test files in `kite/tests/` are named after what they check, and each starts with a `// Checks:` line.

- `season-data.test.js`: season-2027.txt against the nine expected lines; events.js (loaded in a vm sandbox with a fake window) against the txt; events.js is not a module and not JSON.
- `season-calendar.test.js`: the nine .ics files against the checklist in docs/calendar-research.md; times and UIDs against the events; eight VEVENTs in the season file; unique UIDs.
- `season-page.test.js`: Next club day and month filter logic with a fixed clock (today is 2027-03-01, no reading of the real clock; winter-time and summer-time cases, after the last day); static checks of season.html (plain script tags, nothing external, no style attribute, house footer and head); calendar links point to existing files.
- `index-links.test.js`: links from index.html and events.html to season.html; README.md mentions the season page.

Swap (`swap/`):

- `test_build.py`: books.html built from books.csv (in a temp folder) equals the committed file; HTML escaping.
- `test_site.py`: books.csv columns (title, author, shelf), at least 12 rows, the 12 brief books present and first; no page or the stylesheet loads anything from the internet; every relative href/src and stylesheet resolves to an existing file; sitemap.xml lists index.html, books.html, how.html; every list on a page is followed by the line "Take one, leave one.".

Note: `kite/events-js.test.mjs` and `kite/build-calendar.test.mjs` build events.js and the .ics files into a temporary folder and compare them with the committed files; they no longer write into kite/.

Tests never change source files.
