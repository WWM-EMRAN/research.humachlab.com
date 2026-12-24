# HUMACH Research content

The static site renders its public content from the JSON files in this directory. Edit JSON rather than adding copy or repeated content to an HTML page.

## Files

- `site.json` — brand details, SEO defaults, utility bar, navigation, homepage hero and sections, global CTA, and footer.
- `research.json` — research areas, topics, philosophy, pathway, and page copy.
- `development.json` — development directions, tools, lifecycle, and page copy.
- `projects.json` — project records, workflow, and page copy.
- `opportunities.json` — opportunity records, application process, skill groups, and page copy.
- `publications.json` — output records, output types, workflow, and page copy.
- `team.json` — member/contributor profiles, groups, and page copy.
- `news.json` — news records, channels, workflow, and page copy.
- `contact.json` — inquiry routes, contact methods, checklist, form labels, and page copy.
- `member-cv.json` — printable member CV sections and links to project/publication records.

## Content shape

Each collection page file has:

- `section`: directory title, subtitle, description, and optional link.
- `hero`: eyebrow, title, lead, and actions.
- `intro`: eyebrow, title, body, and explanatory cards.
- Page-specific data such as `items`, `groups`, `workflow`, `channels`, or `process`.
- `cta`: eyebrow, title, text, and actions.

The matching page is identified by `data-humach-page` in its HTML shell. `assets/js/humach-site.js` loads `site.json` and the page data, then renders the shared header/footer and page content. HTML files should contain only semantic shell elements and empty render roots. Do not add static content as a failed-fetch fallback.

## Editing and preview

Keep JSON valid, use unique `id` values within each collection, and use Bootstrap Icons class names (for example `bi bi-cpu`). Member `projectIds` and `publicationIds` must match record IDs in `projects.json` and `publications.json`.

Serve the site locally so the browser can fetch JSON:

```bash
python -m http.server 8000
```

Open `http://localhost:8000`. The site does not send the contact form automatically; it prepares a mail draft using the address in `site.json`.

Member profiles use `member-details.html#<slug>`, where the slug is stored in `team.json` and matched by `member-cv.json`.
