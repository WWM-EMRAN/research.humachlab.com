# HUMACH QuantumLab-Inspired Sitewide Redesign Plan

> **For implementation:** follow the existing JSON renderer; do not duplicate page content in HTML. Verify each task before moving on.

**Goal:** Implement the approved V5 monochrome geometric theme across all active HUMACH pages while preserving existing data, routes, and interactions.

**Architecture:** Retain `assets/js/humach-site.js` and `data/*.json` as the page/content contract. Rework shared tokens and component styles in `assets/css/humach-design.css`; add only the small shared JS needed for matrix-dot decoration and reveal setup. Keep current persisted light/dark theme behavior, with the clean white V5 direction as the intended light presentation and a coordinated neutral dark presentation.

**Validation:** Extend `tests/test_site_contract.py` first for V5 style invariants, local-only decoration, and reduced-motion-safe shared renderer behavior. Run the targeted test to confirm it fails, implement, then run the entire test suite. Use the browser to inspect the home and representative directory, team, contact, member-details, and 404 pages at desktop/mobile widths; exercise hover, filters, theme toggle, forms, and reduced-motion mode.

### Task 1: Record and test the V5 design contract

**Files:** `tests/test_site_contract.py`

1. Add tests for the monochrome tokens, square controls, V5 matrix treatment, grayscale image hover, and responsive/reduced-motion rules.
2. Add tests that the renderer emits matrix hooks on suitable components without embedding content outside JSON.
3. Run the focused tests and confirm failures are specifically due to missing V5 behavior.

### Task 2: Implement the shared visual system

**Files:** `assets/css/humach-design.css`

1. Replace obsolete Flowstate palette/glass styling with V5 neutral light and dark tokens; set angular control/card geometry and template-like black CTA treatment.
2. Restyle shared nav, hero, section headers, snapshot, cards, filters, records, forms, publications, footer, CV, and 404 elements.
3. Add consistent hover/focus states and grayscale-to-color artwork treatment.
4. Keep current responsive layout rules and add any minimal adjustments needed for the new shapes and navigation.
5. Add short entrance/reveal and matrix-dot animations with a complete reduced-motion fallback.

### Task 3: Add data-preserving shared matrix decoration

**Files:** `assets/js/humach-site.js`

1. Add an escaped, deterministic matrix-dot renderer for decorative elements only.
2. Attach decorative matrix hooks to hero art, cards, and selected section art while leaving all text and records data-driven.
3. Mark only suitable elements for reveal/dot-arrival animations through the existing small interaction initializer.
4. Keep animation optional: content remains visible when reduced motion is requested or `IntersectionObserver` is unavailable.
5. Confirm existing filters, menu, theme state, mailto form, and member CV rendering remain unchanged.

### Task 4: Verify active pages and regressions

**Files:** `tests/test_site_contract.py` (only if assertions need alignment with the approved direction)

1. Run the full Python test suite.
2. Open representative active routes in a browser at desktop and mobile widths, and inspect for overflow, missing local imagery, and console errors.
3. Exercise the shared theme toggle, filter buttons, navigation, contact form submission behavior, member-details print control, and reduced-motion behavior.
4. Check that all active pages use local runtime assets only.

## Not included

- Rewriting or inventing JSON copy, research claims, bios, publication records, or project facts.
- Rebuilding archived brand-concept/gallery or standalone template pages.
- Adding third-party libraries, remote fonts, or a build pipeline.
