# HUMACH Signal Atlas Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Redesign HUMACH's active pages with a distinctive editorial research identity, replace the public email everywhere in this site folder, and improve static SEO.

**Architecture:** Keep the static HTML shells, Bootstrap 5, JSON data files, and shared renderer. Update shared CSS/rendering and page-shell metadata; add standard static sitemap and robots files.

**Tech Stack:** HTML, CSS, vanilla JavaScript, JSON, Python unittest, Bootstrap 5.

**Spec:** `docs/superpowers/specs/2026-12-22-humach-signal-atlas-design.md`

## Global Constraints
- Do not alter sibling sites.
- Do not add a build step, framework, or dependency.
- JSON remains the source of page content; preserve static hosting and existing routes.
- Use `humachresearch@gmail.com` throughout the research-site folder.
- Use canonical base `https://research.humachlab.com`; do not invent unverified organizational claims.
- Preserve keyboard focus, reduced-motion support, mobile navigation, and directory filters.

## Review Focus
- JavaScript-disabled crawler sees useful per-page SEO metadata: assert titles, descriptions, canonical, and social fields in each shell.
- Local and external link values remain safe and navigable: validate JSON link targets and inspect browser links after rendering.
- Member profile SEO does not claim unsupported facts or imply nonexistent member-specific URLs: assert valid JSON-LD and canonical page URL.
- Narrow viewport and keyboard use retain navigation/filter reachability: browser-test mobile nav/Escape and filters at narrow widths.
- Sitemap excludes legacy templates and references only active public routes: assert sitemap route set in contract tests.

---

### Task 1: Contact address and SEO contracts

**Files:**
- Modify: `tests/test_site_contract.py`
- Modify: `data/site.json`
- Modify: `data/contact.json`
- Modify: `data/*.json` where contact links occur
- Modify: `*.html` where legacy contact links occur

**Interfaces:**
- Produces: the single public address `humachresearch@gmail.com`; contract tests for contact consistency and complete static metadata.

- [ ] **Step 1: Add failing contract tests** for old-address absence across HTML/JSON/Markdown files and for static title, 50+ character description, canonical, Open Graph, and Twitter-card metadata on every active page.
- [ ] **Step 2: Run** `python -m unittest discover -s tests -v`; confirm the new tests fail.
- [ ] **Step 3: Replace** all instances of `humachresearch@gmail.com` with `humachresearch@gmail.com`, including three archived templates. Set active page metadata in the HTML shells, using page-specific titles/descriptions, canonical URLs, `og:title`, `og:description`, `og:url`, `og:type`, `og:site_name`, `og:image`, and `twitter:card`.
- [ ] **Step 4: Run** `python -m unittest discover -s tests -v`; confirm tests pass.

### Task 2: Signal Atlas shared visual redesign

**Files:**
- Modify: `assets/css/humach-research.css`
- Modify: `assets/js/humach-site.js`
- Modify: `data/site.json` (only design-related text/asset references if needed)

**Interfaces:**
- Consumes: current shared JSON page schema and Bootstrap 5 shell.
- Produces: visually differentiated responsive shared chrome and page layouts, retaining current routes and interactions.

- [ ] **Step 1: Add/adjust contract assertions** for page section and navigation landmarks as needed; keep existing content and link contracts.
- [ ] **Step 2: Run** `python -m unittest discover -s tests -v`; confirm any new assertions fail against missing behavior.
- [ ] **Step 3: Implement Signal Atlas styling**: warm paper/ink, cobalt and chartreuse accents, geometric sans typography, asymmetric editorial grid, restrained data/signal details, responsive layouts, visible focus, and reduced-motion behavior. Remove dependency on old navy/serif token styling. Update shared renderer only where needed to support hierarchy.
- [ ] **Step 4: Run** `node --check assets/js/humach-site.js` and the Python contract suite.

### Task 3: Structured data, sitemap, and robots

**Files:**
- Modify: `assets/js/humach-site.js`
- Create: `sitemap.xml`
- Create: `robots.txt`
- Modify: `tests/test_site_contract.py`

**Interfaces:**
- Produces: static sitemap/robots coverage and JSON-LD for site/page identity using verified content only.

- [ ] **Step 1: Add failing tests** asserting sitemap entries cover the nine non-profile public routes, robots references the sitemap, and shells contain parseable JSON-LD.
- [ ] **Step 2: Run** `python -m unittest discover -s tests -v`; confirm failures.
- [ ] **Step 3: Add** JSON-LD `WebSite`/`Organization` identity and appropriate page-level types without inventing physical address or affiliation. Ensure dynamically rendered member title/description are updated after profile resolution. Add sitemap entries for `index.html`, research, development, projects, opportunities, publications, team, news, and contact. Add `robots.txt` with sitemap URL and normal crawl allowance.
- [ ] **Step 4: Run** `python -m unittest discover -s tests -v` and `node --check assets/js/humach-site.js`.

### Task 4: Browser verification

**Files:**
- Modify only files required to fix verified defects.

- [ ] **Step 1: Load all ten active routes** and check headings, metadata, records, and zero console errors.
- [ ] **Step 2: Test** filters, contact mailto draft, mobile navigation and Escape, member profile/print affordance, and no horizontal overflow at 375px and desktop.
- [ ] **Step 3: Fix only reproducible issues**, then rerun contract tests and JavaScript syntax check.
