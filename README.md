# HUMACH Research

Static, JSON-driven website for Human-centered Ubiquitous Machine intelligence for Advanced Computing and Healthcare.

## Pages

`index.html` is the homepage. Dedicated pages cover research, development, projects, opportunities, publications, team, news, contact, and printable member profiles (`member-details.html#emran-ali`).

## Content and implementation

- `data/site.json` owns shared brand, navigation, homepage, CTA, and footer copy.
- The remaining `data/*.json` files own each directory, its page copy, and its records.
- `assets/js/humach-site.js` renders the site and its interactions from JSON.
- `assets/css/humach-research.css` defines the Swiss-inspired visual system; Bootstrap 5 and Bootstrap Icons remain available.
- HTML files are page shells. Keep content edits in JSON.

Run locally from this folder:

```bash
python -m http.server 8000
```

Then open `http://localhost:8000`. Direct `file://` opening is not supported because browsers block JSON fetches. The contact form opens a prefilled email draft; it does not send or store messages.

Validate content and references with:

```bash
python -m unittest discover -s tests -v
```
