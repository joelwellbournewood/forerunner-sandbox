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