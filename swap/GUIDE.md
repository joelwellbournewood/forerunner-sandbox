# Guide to the book swap site

This guide explains the stairwell book swap site in the folder `swap/`. It is written for neighbours who look after the shelf and the site. Some files described here are planned in the project brief and may not be in the folder yet. Each section says which is which.

## Contents

1. [What this site is](#1-what-this-site-is)
2. [Opening the site](#2-opening-the-site)
3. [The pages](#3-the-pages)
4. [The book list](#4-the-book-list)
5. [build.py](#5-buildpy)
6. [Styles](#6-styles)
7. [Tests](#7-tests)
8. [Adding a book](#8-adding-a-book)
9. [Changing the opening times](#9-changing-the-opening-times)
10. [Help](#10-help)

## 1. What this site is

This is a small website for the book swap shelf in our stairwell. The shelf is simple: neighbours take a book they want to read and leave a book they have finished. The website exists so that anyone can check what is on the shelf, when the shelf is open, and how swapping works, without having to walk downstairs first.

The site is deliberately tiny. It is a handful of plain HTML pages, one spreadsheet-style list of books, and one Python script that turns that list into a page. There is no database, no login, no tracking and no server program to keep running. Nothing is loaded from the internet, so every page works even when you have no connection at all.

The project brief names these parts. The home page, `index.html`, shows the opening times. The books page, `books.html`, shows the books on the shelf. The how page, `how.html`, explains the rule "take one, leave one". The list of books lives in `books.csv`, with three columns: title, author and shelf. The script `build.py` makes `books.html` from that list. A `sitemap.xml` lists every page, and `README.md` links each page and says how to run the script.

Next to those you will find some notes written along the way. `hosting.md` compares three free places to publish the site and gives the date each was checked. `ics-notes.md` collects what a calendar file needs, in case we ever offer the opening times as a calendar. `rules.html` lists four shelf rules. `CHANGES.md` records every change in one dated line.

The site is meant to stay easy to look after. Anyone who can edit a text file should be able to add a book. Anyone who can run one command should be able to rebuild the page. You do not need to know how to program, and you do not need to install anything beyond Python 3, which most computers already have.

Everything is run by neighbours, and the footer on every page says so: "Book swap · run by neighbours". If something here is unclear or out of date, fix it in the same spirit: small, plain and honest. Section 10 says where to ask for help, and sections 8 and 9 cover the two jobs you are most likely to do.
## 2. Opening the site

The site is built to open by double-click. There is nothing to install and no server to start. Find the folder `swap/` on your computer, then double-click `index.html`. Your web browser opens it straight from the disk, and the address bar will show a path beginning with `file://`. That is normal.

This works because every page is self-contained. No page loads a script, a font, an image or a style sheet from the internet. Where a page needs styling, the styling comes from files inside the same folder or from the page itself. If you copy the whole folder to a USB stick or send it to a neighbour as a zip file, it will still open in exactly the same way.

From the home page, use the links to move to the other pages. The links are plain relative links, such as `books.html` and `how.html`, so they keep working wherever the folder sits. If you open a single page on its own, for example `books.html`, you can still read it; only the links to pages missing from that folder would fail.

If double-clicking opens the file in a text editor instead of a browser, right-click the file and choose a browser from the Open with menu. On some systems you can also drag the file onto an open browser window.

If you would like to see the site the way visitors will once it is online, you can start a small local server instead. Open a terminal in the folder `swap/` and run `python3 -m http.server 8000`, then visit `http://localhost:8000/` in your browser. Stop it with Control and C. This is optional and never needed for everyday checking.

Note that at the time of writing, only some of the pages exist in the folder. Section 3 lists the pages the brief asks for, and the README, once present, links each of them. If a page you expect is missing, ask whoever looks after the site, as described in section 10, or check `CHANGES.md` for what was added most recently.

If a page looks plain, with no colours or spacing, that is also fine. The pages are written so that the words come first and the looks come second. Section 6 explains how the styling is meant to work.

## 3. The pages

The brief asks for three main pages, and the folder holds a few extra files. Some pages may not exist yet when you read this, so check the folder.

**index.html** is the home page. It carries the heading, the opening times of the shelf and links to the other pages. The opening times are plain text in the HTML, so you can change them with any text editor. Section 9 explains how. The project asked for the days to be confirmed with the person who runs the shelf before the home page is written.

**books.html** shows the books on the shelf as a list or table, grouped by the shelf letters A, B and C. You should never edit this file by hand. It is generated from `books.csv` by `build.py`, and a test compares the committed file with a fresh build. A hand edit would be overwritten, and the test would fail.

**how.html** explains how swapping works in a few short lines. The rule is simple: take one, leave one. Bring a book you have finished, and take one that you want to read.

**rules.html** is an extra page that lists four shelf rules: take one, leave one; no textbooks or magazines; keep the books clean and dry; and bring a book back if you change your mind.

Every page follows the same house habits. Each starts with `<!doctype html>` and `<html lang="en">`, so browsers and screen readers know the page is English. Each has a `<title>` and a single `<h1>` heading. Each ends with exactly this footer: `<footer>Book swap · run by neighbours</footer>`. Keep these when you add a page.

Besides pages there are other files. `sitemap.xml` lists every page, so when you add a page, add a line there as well. `README.md` links each page and says how to run the script. `hosting.md` and `ics-notes.md` are notes, not pages, and visitors never need them.

When you make or change a page, add one dated line to `CHANGES.md` saying what changed. That file is the memory of the site, and it is how the next person finds out what happened and when.

## 4. The book list

The list of books lives in one file, `books.csv`. CSV means comma-separated values: a plain text file where each line is one row and commas separate the columns. You can open it in any text editor, and also in a spreadsheet program such as LibreOffice Calc, Excel or Numbers.

The first line is the header and names the three columns: `title`, `author` and `shelf`. Every other line is one book. The title is the name of the book, the author is the writer, and the shelf is a single letter that says where on the shelf the book stands.

The list starts with twelve books. Shelf A holds Pride and Prejudice and Emma by Jane Austen, Moby-Dick by Herman Melville, and Little Women by Louisa May Alcott. Shelf B holds Dracula by Bram Stoker, Frankenstein by Mary Shelley, The Time Machine by H. G. Wells, and Around the World in Eighty Days by Jules Verne. Shelf C holds Treasure Island by Robert Louis Stevenson, Heidi by Johanna Spyri, The Secret Garden by Frances Hodgson Burnett, and The Wind in the Willows by Kenneth Grahame.

A few rules keep the file healthy. Keep the header line exactly as it is. Write one book per line, with no blank lines in the middle. If a title or author contains a comma, put the whole value inside double quotes, so the comma is not read as a column break. Save the file as plain UTF-8 text, with no fancy formatting. If you use a spreadsheet, export it again as CSV rather than saving it in the spreadsheet format.

The CSV file is the single source of truth for the books. Nothing else needs to be edited when the shelf changes, apart from running the build script afterwards. That script reads this file and writes `books.html`, so the page and the list can never drift apart for long. Section 5 describes the script, and section 8 walks through adding a book step by step.

If a book leaves the shelf for good, delete its line and rebuild. If a book moves from one shelf to another, change the letter in the third column and rebuild. Order in the file decides the order on the page, so keep the books in the sequence you want people to read them.

## 5. build.py

The script `build.py` is the only program in the project. It is a short Python 3 script that reads `books.csv` and writes `books.html`. It uses only what comes with Python, so there is nothing to install and nothing is fetched from the internet.

To run it, open a terminal in the repository and type `python3 swap/build.py`. If you are already inside the folder `swap/`, type `python3 build.py`. The script should finish quietly, or with one short line, and `books.html` is then replaced by a fresh copy. Open the page in your browser to check it.

The work happens in three steps. First, the script reads the CSV file with Python's `csv` module, which handles quotes and commas properly. Second, it turns every row into a piece of HTML, escaping special characters such as the ampersand and angle brackets so that a strange title cannot break the page. Third, it wraps the rows in the page frame: the doctype, the `<html lang="en">` line, the heading, and the house footer, then writes the result to disk.

Because the script writes the whole page every time, the result depends only on the CSV file. The same list always gives the same page, byte for byte. That is what makes the test in section 7 possible: the test builds the page again and compares it with the committed `books.html`.

Never edit `books.html` by hand. If you want the page to look or read differently, change `build.py`, run it, and commit both the script and the new page. If you only change the list of books, change `books.csv`, run the script, and commit the file and the page together.

The script should be kept small and readable. Prefer plain functions with clear names, and avoid cleverness. Anyone who has done a little Python should be able to read the whole file in a few minutes. If it grows large, ask whether the new feature is really needed for a shelf of a few dozen books.

At the time of writing, the script may not be in the folder yet. It is part of the project brief, and the README will say how to run it once it arrives.

## 6. Styles

The look of the site is kept deliberately modest. The pages must open by double-click with nothing loaded from the internet, so there are no web fonts, no icon libraries and no style frameworks pulled from a distant server. Whatever styling exists is written by us and stored in the folder.

There are two ways to carry styles. The first is a small `<style>` block inside each page's `<head>`. The second is a single shared file, for example `style.css`, linked with `<link rel="stylesheet" href="style.css">`. A relative link like that works from a double-click, because the browser finds the file next to the page. If the site grows beyond two or three pages, the shared file is easier, since one change reaches every page.

At the time of writing the pages may carry little or no styling. That is acceptable, because plain HTML is readable on every device. If you add styles, keep to a few simple choices: a readable system font such as `sans-serif`, a comfortable line length, enough space around the text, and colours with strong contrast between text and background.

Because `books.html` is generated, any styling for it must come from `build.py` or from the shared style file. If you put a `<style>` block into the generated page by hand, the next build will erase it. Change the template in the script instead, rebuild, and check that the test still passes.

The footer is the one piece every page shares: `<footer>Book swap · run by neighbours</footer>`. If you style it, style the element, not the words. Do not change the wording, because the house style asks for exactly this text on every page.

A few habits help. Test your change at a narrow width, as many neighbours will read the site on a phone. Zoom the page to a larger text size and check that nothing overlaps. Avoid relying on colour alone to carry meaning. Keep the number of rules small, so that the next person can read the whole file in a minute.

Whenever you change styles, add a dated line to `CHANGES.md`, for example saying that the footer got more space or that the heading colour changed.

## 7. Tests

The project has tests so that a mistake shows up before neighbours see it. They use `unittest`, which comes with Python, so there is nothing to install. To run them all, open a terminal in the repository and type `python3 -m unittest discover -s swap`. Each test prints a dot when it passes. At the end you should see a line with `OK`. If something fails, you will see `FAIL` or `ERROR`, the name of the test and a message that says what differed.

The most important test builds `books.html` from `books.csv` and compares the result with the committed `swap/books.html`. If the two differ, the test fails. This catches two common slips: someone edited the CSV and forgot to run the script, or someone edited the HTML by hand. The fix is almost always the same. Run `python3 swap/build.py`, look at the new page, and commit it with the CSV.

The test must never write into the project. It builds the page in a temporary folder and only compares the text with the committed file. So running the tests is always safe, and it leaves your folder exactly as it was.

The command says `discover -s swap`, which means: look for test files inside the folder `swap/`. Test files have names that start with `test`, such as `test_build.py`. Because that folder is put on the import path, a test can import `build` by its bare name.

Other tests may check the house habits: that each page starts with `<!doctype html>` and `<html lang="en">`, and that each page ends with the house footer. These are cheap to write and they keep every page consistent as the site grows.

When you add behaviour to `build.py`, add a test that runs it. Write the test first when you are fixing a bug, watch it fail, then make the change and watch it pass. A test that has never failed has not proved anything.

At the time of writing, the test files may not be in the folder yet. If the command says that it ran zero tests, the tests have not been added.

## 8. Adding a book

Adding a book takes five small steps, and you can do them in a few minutes. You need a text editor and a terminal.

Step one: open `swap/books.csv` in a text editor or a spreadsheet program. Step two: add a new line at the end with the title, the author and the shelf letter, separated by commas. For example, to add Persuasion by Jane Austen on shelf A, write `Persuasion,Jane Austen,A`. If the title or the author holds a comma, wrap that value in double quotes, like `"Hello, World",Someone,B`.

Step three: run the script with `python3 swap/build.py`. This rewrites `swap/books.html` from the list. Step four: double-click `swap/books.html` and check that your book appears under the right shelf, with the title and author spelled correctly. Step five: run the tests with `python3 -m unittest discover -s swap`. You should see `OK` at the end.

Then add one dated line to `swap/CHANGES.md`, in the form of the date, a colon and what changed. For example: `2026-12-22: Added Persuasion by Jane Austen to shelf A.` Keep it to one line.

A few cautions. Use the same spelling of the shelf letter as the others, a capital A, B or C. If you need a new shelf, tell the person who looks after the site, because the page may need a new heading. Do not edit `books.html` by hand. Do not leave out the header line. Do not add a book that is not on the shelf; the page should show what a neighbour will actually find when they walk downstairs.

If the test fails after you add a book, the usual reason is that you forgot step three, so the committed page is out of date. Run the script again and then the tests. If the failure mentions a missing column, look for a line with too few commas.

If a book is taken and not replaced, you may leave its line in the file for a few days or delete it right away. Either is fine, as long as the page and the real shelf do not disagree for long.

## 9. Changing the opening times

The opening times are shown on the home page, `index.html`. They are ordinary text in the HTML, not data in a database, so changing them means editing that one file. The brief asked that the days the shelf is open be confirmed with the person who runs the shelf before the home page was written, so always check with them before you change anything.

Here is the routine. Open `swap/index.html` in a text editor, such as Notepad, TextEdit in plain text mode, or any code editor. Do not use a word processor, because it may add formatting that breaks the page. Look for the part of the page that lists the days and hours. It is usually a heading such as Opening times, followed by a short list or a sentence.

Change only the words and numbers that need to change. Leave the tags, the angle-bracket parts, as they are. For example, if the shelf now opens on Saturdays, add a new list item in the same form as the others. Write times in a clear way, such as 10:00 to 12:00, and name the days in full, so that nobody has to guess.

Save the file, then double-click `index.html` to look at it in your browser. Check the spelling of the days, check that the times are right, and check that the footer is still the last thing on the page. If something looks broken, undo your edit and try again with smaller steps.

If the times also appear elsewhere, for example in `how.html`, the README or a sign at the shelf, change them there too, so the information agrees. A search for the old time in the folder will find every place. Also remember that the shelf in the stairwell has its own notice; update it at the same moment.

Finally add one dated line to `CHANGES.md`, such as `2026-12-22: Opening times changed to Saturdays 10:00 to 12:00.` Use the real date and the real times. The notes in `ics-notes.md` describe what a calendar file would need if we ever publish the times that way; if we do, the calendar must be changed too.

## 10. Help

If something goes wrong, do not worry: the site is only text files, and nearly every problem can be undone. This section lists the common troubles and where to turn.

A page opens as a wall of code or as text in an editor. Right-click the file and open it with a web browser. A page looks unstyled. That is often fine; see section 6. A link leads to an error page. Check that the file it points to is in the same folder and that the name is spelled exactly the same, including capital letters.

The command `python3` is not found. On some Windows computers the command is `python` or `py` instead. Try `python --version` or `py --version`. If Python is missing, install Python 3 from the official site, then try again. The tests say `FAIL` after you changed the book list. Run `python3 swap/build.py` and then the tests again. If it still fails, read the message: it shows the first difference between the fresh page and the committed one.

If you are unsure about a change, make a copy of the `swap/` folder first and work on the copy. If you use Git, you can see what changed with `git status` and `git diff`, and you can put a file back to its last saved state. Ask someone who knows Git before you try anything you do not understand.

For questions about the shelf itself, such as the days it is open or whether a book may be left, ask the neighbour who runs the shelf, or read `rules.html` and the how page. For questions about the files, read `README.md` and `CHANGES.md` first. `CHANGES.md` shows what changed and when, which often explains a surprise. For questions about putting the site online, read `hosting.md`, which compares three free places and gives the date each was checked.

When you ask for help, say what you did, what you expected, and what happened instead. Copy the exact error message, and say which computer and browser you use. A small, clear question gets a quick answer.

Finally, remember the purpose: a friendly shelf where neighbours take one and leave one. The site should always stay simple enough that any neighbour can look after it.
