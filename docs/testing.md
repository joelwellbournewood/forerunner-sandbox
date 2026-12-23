# Testing

## Commands

Run `node --test` from the project root. It runs `kite/tests/*.test.js`, the older `kite/*.test.mjs`, and the reading club tests `reading-club/check.test.mjs` and `reading-club/next-date.test.mjs`. Tests use only node:test and node:assert, no dependencies.

Reading club: `node reading-club/check.mjs` prints PASS/FAIL lines and exits 1 on any problem (such as a broken link). Its tests: `node --test reading-club/check.test.mjs`.

Next meeting date: `node reading-club/next-date.mjs 2026-12-23` prints the first Thursday strictly after the given date (`2027-01-07`). Its tests: `node --test reading-club/next-date.test.mjs`.

## Layers

Test files in `kite/tests/` are named after what they check, and each starts with a `// Checks:` line.

- `season-data.test.js`: season-2027.txt against the nine expected lines; events.js (loaded in a vm sandbox with a fake window) against the txt; events.js is not a module and not JSON.
- `season-calendar.test.js`: the nine .ics files against the checklist in docs/calendar-research.md; times and UIDs against the events; eight VEVENTs in the season file; unique UIDs.
- `season-page.test.js`: Next club day and month filter logic with a fixed clock (today is 2027-03-01, no reading of the real clock; winter-time and summer-time cases, after the last day); static checks of season.html (plain script tags, nothing external, no style attribute, house footer and head); calendar links point to existing files.
- `index-links.test.js`: links from index.html and events.html to season.html; README.md mentions the season page.
- `reading-club/check.test.mjs`: the check script passes on the real pages (both files exist, links resolve both ways, required text present) and fails on temporary copies with a broken link, a missing file or missing text.
- `reading-club/next-date.test.mjs`: first Thursday before, on and after the date, year end, months starting or ending on a Thursday, leap day, bad input, and the command line (output, exit codes 0, 1, 2).

Note: `kite/events-js.test.mjs` and `kite/build-calendar.test.mjs` rewrite events.js and the .ics files while other files run in parallel, so the new tests retry a read until the file is complete.

Tests never change source files.
