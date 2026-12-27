# Plain standalone HTML pages

Decision: Build each page as one plain HTML5 file with an inline `<style>` element, with no framework, build step, scripts or external assets, and ask the owner for the menu names and prices rather than inventing them.

## Why

The brief asks for two pages that each stand alone, with no links between them and no other files. Plain HTML with inline CSS is the simplest setup that meets this. It opens locally in any browser.

The brief gives the opening hours and the location, so the visit page can be built now. It does not give the teas, cakes or prices, so those are asked for in a person task and the menu page waits for the answers.

## Not tried out

No commands or browser can run in this setup. The pages are checked by reading the files against the acceptance criteria: structure, content, no external references, no links between pages and no fixed widths over 390 pixels. Forerunner's own browser check at 1280 and 390 pixels wide is the only rendering check.

<!-- forerunner:decision-record -->
