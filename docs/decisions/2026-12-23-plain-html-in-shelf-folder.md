# Plain HTML and CSS in shelf/

Decision: Build the book shelf site as hand-written static HTML and one CSS file in a new shelf/ folder of joelwellbournewood/forerunner-sandbox, with no libraries, scripts or build step.

## Why

The brief asks for plain HTML and CSS, and for everything to live in shelf/ with every other folder left alone. Static files can be opened straight from disk or hosted anywhere, so no hosting choice is needed now.

## Details

- The books table in books.html is written statically from shelf/books.json. A script that fetches the JSON would fail when a page is opened from disk, and the brief rules out libraries.
- The footer year is written as 2026 in the HTML, because it needs no script.
- Tasks run one after another because each one appends a line to shelf/CHANGES.md.
- The final link check is a small Python standard-library script kept in shelf/, so it can be run again.
- The ten books are made up, as the brief asks. Opening hours (every day, 8:00 to 20:00) and the house community as caretaker come from the brief. No address or contact details are invented.
- Specialists change files only inside shelf/. The project docs in docs/ are maintained by Forerunner, not by the tasks.

<!-- forerunner:decision-record -->
