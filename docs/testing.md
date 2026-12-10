# Testing

Run `node --test` from the project root. Tests are in kite/tests/*.test.js and use only node:test and node:assert.

They cover: the txt against the expected nine lines; events.js against the txt; the nine .ics files against the checklist in docs/calendar-research.md; the Next club day and month filter logic with a given clock (before the season, between days, summer-time case, after the last day); static checks of season.html (plain script tags, nothing external, no style attribute, house footer); links from index.html and events.html.

Tests never change source files.
