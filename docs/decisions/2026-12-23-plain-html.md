# Plain HTML files, opened locally

Decision: Build the site as two hand-written static HTML files in `reading-club/`, with no framework, build step or hosting, opened directly in a browser.

## Why

The brief asks for two plain HTML pages. Static files need no tooling, work offline and are easy to host later anywhere.

## Details

- The pages link to each other with relative links (`books.html`, `index.html`), so they work from a folder or any host.
- The months map to the books in the order given: January Emma, February Dracula, March Middlemarch.
- No styling beyond browser defaults; the brief asks for none.

<!-- forerunner:decision-record -->
