# HUMACH Bootstrap Research Atlas Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Recompose HUMACH Research as a distinctive editorial atlas using the locally bundled Bootstrap grid, while preserving all content, routes, themes, and behavior.

**Architecture:** Keep the existing static HTML shells, JSON data, renderer, and Bootstrap bundle. Change renderer markup to use Bootstrap containers, rows, and responsive columns; keep custom CSS for visual identity, themes, artwork plates, and accessible interactions.

**Tech Stack:** Bootstrap 5 local CSS, Bootstrap Icons, HTML, CSS, vanilla JavaScript, Python `unittest`.

**Spec:** `docs/superpowers/specs/2026-12-23-humach-bootstrap-research-atlas-design.md`

## Global Constraints
- Do not change JSON content, route names, forms, filters, or navigation behavior.
- Do not add third-party images, generic stock photos, or fake member portraits.
- Do not replace the local Bootstrap bundle or introduce another UI framework.
- Retain both existing light/dark themes, local SVG art, visible focus, reduced-motion support, and narrow-screen stacking.

## Review Focus
- Bootstrap breakpoint transition: content must stack without horizontal overflow below `lg`; test the emitted column classes and narrow viewport layout rules.
- Existing filter wiring: Bootstrap wrappers must not break the filter's next-sibling card lookup; test filtered and reset states in browser.
- JSON field variation: cards with missing icons or optional summaries must retain readable headings and use the safe icon fallback; assert in renderer contract tests.
- Long directory content and title wrapping: Bootstrap columns must not cause overflow in project/publication/team cards; inspect all collection routes at narrow widths.
- Theme contrast in illustration labels, rules, and plate surfaces: review both theme token states and representative browser routes.

---

### Task 1: Move shared renderer layouts onto Bootstrap grid

**Files:**
- Modify: `assets/js/humach-site.js`
- Test: `tests/test_site_contract.py`

**Interfaces:**
- Keep `hero(data, home)`, `sectionHead(eyebrow, title, lead, art)`, `cardGrid(items, className, render)`, and `itemCard(item, index, detail)` signatures unchanged.
- `cardGrid` keeps its current `"two"`, `"three"`, and `"four"` layout arguments, returning a Bootstrap `.row` with responsive Bootstrap `.col-*` wrappers around each item.
- `hero` keeps the current data contract and adds Bootstrap `container-xl`, `row`, and `col-lg-*` classes.

- [ ] **Step 1: Add renderer contract assertions** for Bootstrap hero rows/columns, card grid responsive columns, section header structure, and preserved data-filter adjacent sibling relationship.
- [ ] **Step 2: Run targeted tests** with `py -3 -m unittest discover -s tests -p test_site_contract.py -v`; expect failures for the missing Bootstrap renderer classes.
- [ ] **Step 3: Change shared hero and card grid markup** to Bootstrap `container-xl`, `row`, and responsive column classes. Preserve each article's data attributes, links, filterability, and JSON-derived content.
- [ ] **Step 4: Change section heading and home feature/about wrappers** to Bootstrap rows and columns, retaining current local illustrations and meaningful content order.
- [ ] **Step 5: Run targeted tests** and confirm all assertions pass.

### Task 2: Apply Research Atlas visual language

**Files:**
- Modify: `assets/css/humach-design.css`
- Modify: `404.html`
- Test: `tests/test_site_contract.py`

**Interfaces:**
- Preserve existing CSS theme token names and `.wrap` compatibility; use Bootstrap layout classes emitted in Task 1.
- Keep `404.html` static and standalone, adding the existing local Bootstrap stylesheet only for its grid layout.

- [ ] **Step 1: Add visual contract assertions** for the atlas plate, editorial section rules, Bootstrap grid use on the 404 page, light/dark token reuse, and reduced-motion preservation.
- [ ] **Step 2: Run the targeted suite** and expect failures for the new atlas selectors and 404 Bootstrap classes.
- [ ] **Step 3: Restyle hero/artwork plates, section heads, content cards, publication lists, and feature blocks** as research fieldnotes: sentence-case chapter labels, restrained rules, theme-aware plate surfaces, and intentionally varied but readable content emphasis.
- [ ] **Step 4: Use the Bootstrap grid in the 404 layout** and retain its current copy, controls, illustration, theme toggle, and static SEO content.
- [ ] **Step 5: Verify responsive stacking and reduced-motion CSS**; add or adjust only the minimal overrides required for this layout.
- [ ] **Step 6: Run the full Python suite and JavaScript syntax checks**; expect all tests and both `node --check` commands to pass.

### Task 3: Verify routes and interactions

**Files:**
- Test/inspect: all active HTML routes, `404.html`, six local SVGs

**Interfaces:**
- Use the existing local preview and browser; no new browser or build dependency.

- [ ] **Step 1: Inspect all active routes and `404.html`** for loaded art, legible layout, console errors, and theme consistency.
- [ ] **Step 2: Verify filter behavior, theme persistence, keyboard focus, contact-form validation, and reduced-motion state** without submitting real contact messages.
- [ ] **Step 3: Inspect representative desktop and narrow layouts** for sensible Bootstrap stacking and horizontal overflow; report any unavailable browser emulation honestly.
- [ ] **Step 4: Run `py -3 -m unittest discover -s tests -v` and `node --check assets/js/humach-site.js; node --check assets/js/humach-theme.js`; expect all checks to pass.**
