# Sitewide Polish Corrections Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Correct the reported visual, interaction, CV, and encoding issues consistently across HUMACH's active site.

**Architecture:** Preserve the shared JSON renderer and theme; change reusable markup/behavior in `humach-site.js`, visual states in `humach-design.css`, and corrupted copy in source data/HTML. Add focused contract tests before each behavior change.

**Tech Stack:** Vanilla JavaScript, CSS, JSON, Python `unittest`, Node.js renderer harness, in-app Chromium.

**Spec:** `docs/superpowers/specs/2026-12-31-sitewide-polish-corrections-design.md`

## Global Constraints

- Keep the shared JSON renderer, existing routes, content, theme preference, and interactions.
- No new dependencies or build step.
- Do not alter excluded legacy/template or archived logo-concept pages.
- Keep decorative animation brief, accessible, and disabled for reduced-motion; do not hijack scrolling.

## Review Focus

- Cards with an `image` field must still render artwork where intended, except the first item of each grid; test a grid whose first and later cards both have images.
- Dot animation must stay decorative, animate only when revealed, and remain still under reduced motion; test DOM hooks and CSS motion guards.
- Scroll-to-top must not cover content or steal focus, and must disappear near the top; test the shared renderer hook and browser behavior.
- CV entries must remain in their existing order and receive independent numbering per section; test multiple sections with multiple items.
- Team disclosure and nested buttons must remain readable in light and dark themes on hover and keyboard focus; test state selectors and inspect both themes in-browser.

---

### Task 1: Repair corrupted active-site text

**Files:**
- Modify: `data/site.json`
- Modify: `404.html`
- Test: `tests/test_site_contract.py`

**Interfaces:**
- Consumes: existing JSON copy and 404 markup.
- Produces: correctly decoded UTF-8 text with intended typographic punctuation and symbols.

- [ ] **Step 1: Add a regression test** that checks known visible strings (`Research · Development · Training · Collaboration`, `That page isn’t here.`, and `© HUMACH Research`) and scans active JSON/HTML text for mojibake markers such as `Â` and `â€™`.
- [ ] **Step 2: Run the focused test** with `python -m unittest tests.test_site_contract.SiteContractTests.test_active_copy_has_no_mojibake -v`; confirm it fails on the corrupted source strings.
- [ ] **Step 3: Repair the source text** in UTF-8 without BOM, retaining intended punctuation and symbols.
- [ ] **Step 4: Re-run the focused test** and confirm it passes.

### Task 2: Correct shared grid, row, matrix, arrow, and scroll-top behavior

**Files:**
- Modify: `assets/js/humach-site.js`
- Modify: `assets/css/humach-design.css`
- Test: `tests/test_site_contract.py`

**Interfaces:**
- Consumes: existing `cardGrid`, `filterable`, `itemCard`, `teamItemCard`, and `initInteractions` renderer functions.
- Produces: first-card image suppression within each rendered grid; full-row list interaction states; bottom-right animated matrix dots; refined shared button arrow treatment; an accessible shared scroll-to-top link with visibility controlled by scroll position.

- [ ] **Step 1: Add renderer and CSS regression tests** for first-card-only image suppression, full list-row hover/focus styling, bottom-right matrix placement and animation hooks, button arrow treatment, and the shared scroll-top control.
- [ ] **Step 2: Run the focused tests** and confirm the new assertions fail before implementation.
- [ ] **Step 3: Update the shared renderer** so the first card in each rendered grid omits only its card image, and add the scroll-top link plus a passive, requestAnimationFrame-coalesced visibility update in `initInteractions`.
- [ ] **Step 4: Update shared CSS** for full-row hover/focus backgrounds, bottom-right matrix placement and per-dot entrance animation, a more intentional arrow icon transition, and a visible, focusable scroll-top control. Keep motion in the existing reduced-motion override.
- [ ] **Step 5: Run the focused tests** and confirm they pass.
- [ ] **Step 6: In the browser, check** a representative grid with imagery, list rows, matrix entrance, scroll-top visibility/activation, keyboard focus, and reduced-motion behavior.

### Task 3: Number CV sections and improve team disclosure contrast

**Files:**
- Modify: `assets/js/humach-site.js`
- Modify: `assets/css/humach-design.css`
- Test: `tests/test_site_contract.py`

**Interfaces:**
- Consumes: existing `renderCv` section helper and team card disclosures.
- Produces: ordered lists with section-local numbering for every nonempty CV section; legible disclosure copy and nested buttons in light/dark, hover, and focus states.

- [ ] **Step 1: Add renderer tests** asserting each CV section uses an ordered list with list items while preserving its heading, content order, and section-local numbering; add CSS assertions for explicit readable disclosure and nested-button states.
- [ ] **Step 2: Run the focused tests** and confirm the new assertions fail before implementation.
- [ ] **Step 3: Update `renderCv`** to wrap each populated section's cards in an ordered list and each card in a list item.
- [ ] **Step 4: Update team disclosure and nested-button CSS** with explicit foreground/background/border colors and hover/focus-visible treatments that work in both theme token sets.
- [ ] **Step 5: Run the focused tests** and confirm they pass.
- [ ] **Step 6: In the browser, check** CV numbering across several sections and team disclosures/buttons in both themes and keyboard focus.

### Task 4: Validate the complete active-site surface

**Files:**
- Test: `tests/test_site_contract.py`
- Verify: all active HTML routes and local assets

- [ ] **Step 1: Run** `python -m unittest discover -s tests`; confirm the full suite passes.
- [ ] **Step 2: Check** all active routes for render errors, console errors, broken local image requests, horizontal overflow, and expected shared controls.
- [ ] **Step 3: Check** desktop and narrow viewport layouts, theme persistence/toggle, filters, contact form validation, team disclosure, member print control, scroll-to-top, and reduced-motion presentation.
- [ ] **Step 4: Report any remaining unverified behavior explicitly; do not claim it passed without browser evidence.**
