# Book swap shelf website

A small website for our stairwell book swap shelf. The pages open by double-click and load nothing from the internet.

## Files

- [index.html](index.html): home page with the opening times
- [books.html](books.html): the books on the shelf (made by `build.py`)
- [how.html](how.html): how swapping works
- [hosting.md](hosting.md): three free places to put the site online
- [books.csv](books.csv): the book list (columns title, author, shelf)
- [sitemap.xml](sitemap.xml): the list of pages

Take one, leave one.

## Rebuild books.html

Edit `books.csv`, then run from the repository root:

`python3 swap/build.py`

This rewrites `books.html` from `books.csv`.

## Run the tests

`python3 -m unittest discover -s swap`

One test builds `books.html` from `books.csv` and compares it with the committed file.

## Sitemap

The addresses in `sitemap.xml` are relative file names for now. Once a host is chosen (see [hosting.md](hosting.md)), replace them with the real site address, for example `https://example.org/books.html`.
