# Testing

## Commands

Run `node --test` from the project root. It runs `kite/tests/*.test.js` and the older `kite/*.test.mjs`. Tests use only node:test and node:assert, no dependencies.

Run `python3 -m unittest discover -s swap` from the project root for the book swap site. It runs `swap/test_build.py` with the Python standard library only, no dependencies.

## Layers

Test files in `kite/tests/` are named after what they check, and each starts with a `// Checks:` line.

- `season-data.test.js`: season-2027.txt against the nine expected lines; events.js (loaded in a vm sandbox with a fake window) against the txt; events.js is not a module and not JSON.
- `season-calendar.test.js`: the nine .ics files against the checklist in docs/calendar-research.md; times and UIDs against the events; eight VEVENTs in the season file; unique UIDs.
- `season-page.test.js`: Next club day and month filter logic with a fixed clock (today is 2027-03-01, no reading of the real clock; winter-time and summer-time cases, after the last day); static checks of season.html (plain script tags, nothing external, no style attribute, house footer and head); calendar links point to existing files.
- `index-links.test.js`: links from index.html and events.html to season.html; README.md mentions the season page.

Note: `kite/events-js.test.mjs` and `kite/build-calendar.test.mjs` build events.js and the .ics files into a temporary folder and compare them with the committed files; they no longer write into kite/.

The book swap test is in `swap/`:

- `test_build.py`: builds books.html from books.csv into a temporary folder and compares it byte for byte with the committed swap/books.html; HTML escaping of titles and authors; twelve books in books.csv and no http://, https:// or // URLs in books.html; the page starts with `<!doctype html>` and `<html lang="en">`, the list ends with "Take one, leave one." and the page ends with the house footer.

Tests never change source files.
