# Flowstate-Inspired HUMACH Sitewide Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Apply a Flowstate-inspired dark/glass visual system across HUMACH's primary public pages while preserving content, routes, controls, and both theme modes.

**Architecture:** Keep the existing static HTML shells, JSON-driven renderer, and shared CSS. Add one local decorative SVG and use the existing CSS tokens and hero/component selectors for progressive-enhancement styling; do not add a canvas, library, build step, or remote dependency.

**Tech Stack:** HTML, CSS, local SVG, vanilla JavaScript already in the project, Python `unittest`, OpenCode browser preview.

**Spec:** `docs/superpowers/specs/2026-12-31-flowstate-inspired-sitewide-design.md`

## Global Constraints

- Preserve existing copy, data, routes, navigation, forms, links, filters, detail disclosures, metadata, and search/indexing behavior.
- Keep the selected Learning Chip logo and the existing persisted light/dark theme toggle.
- Use locally stored SVG artwork and lightweight CSS motion; do not add WebGL, a remote canvas library, or other runtime dependencies.
- Use the approved local/system font stack; add no remote fonts, CDN assets, or external runtime requests.
- Keep the primary pages in scope: `index.html`, `research.html`, `development.html`, `projects.html`, `opportunities.html`, `publications.html`, `team.html`, `news.html`, `contact.html`, `member-details.html`, and `404.html`.
- Exclude `starter-page.html`, `service-details.html`, `portfolio-details.html`, and archived logo concept/gallery pages.
- Respect `prefers-reduced-motion`, keyboard focus, mobile layouts, readable contrast, and print behavior.

## Review Focus

- **Light-theme glass/scrim contrast:** add assertions in Task 1 that both theme token blocks and text-facing surface tokens remain present; inspect both themes in Task 4.
- **Reduced-motion still exposes all content:** add a contract assertion in Task 1 for the reduced-motion override; verify in Task 4 with browser emulation or CSS evaluation.
- **Mobile glass navigation and controls remain operable:** preserve existing responsive selectors and add route/selector checks in Task 1; inspect narrow widths in Task 4.
- **Data-driven content remains unchanged by styling work:** retain existing renderer/data contract suite; run it after each implementation task.
- **Local decorative SVG cannot create network/script dependencies:** add a parser test in Task 1 for valid SVG, no script, and no external resource URL; verify the file in Task 2.

---

### Task 1: Add sitewide visual and asset contract tests

**Files:**
- Modify: `tests/test_site_contract.py`
- Test: `tests/test_site_contract.py`

**Interfaces:**
- Consumes: Existing `ROOT`, `PAGES`, and `DATA` test constants.
- Produces: Contract checks that pin the approved palette, local decorative artwork, active-page coverage, theme toggle, reduced-motion behavior, and absence of remote runtime dependencies.

- [ ] **Step 1: Write failing tests**

Add tests that:
- Require the Flowstate/HUMACH tokens in both `html[data-theme="light"]` and `html[data-theme="dark"]`, including canvas, foreground, cyan/magenta accent, surface, and glass/scrim values.
- Require `assets/img/cinematic/flowstate-ink-field.svg` to exist, parse as SVG, contain no `<script>`, and contain no external `href`/`src`.
- Require the new visual treatment to be reachable from the shared active-page stylesheet on every page in `PAGES` and `404.html`.
- Require reduced-motion styles to disable decorative motion while leaving revealed content visible.
- Keep existing theme-toggle, no-remote-runtime, navigation, and JSON-renderer contracts unchanged.

- [ ] **Step 2: Run focused tests and confirm the new assertions fail**

Run: `py -3 -m unittest tests.test_site_contract.SiteContractTests.test_flowstate_theme_tokens_are_available_in_both_themes tests.test_site_contract.SiteContractTests.test_flowstate_ink_art_is_local_and_safe tests.test_site_contract.SiteContractTests.test_primary_pages_share_the_new_visual_system -v`

Expected: FAIL because the new tokens/artwork and route-level visual assertions have not yet been implemented.

---

### Task 2: Add the local flow-field artwork

**Files:**
- Create: `assets/img/cinematic/flowstate-ink-field.svg`
- Test: `tests/test_site_contract.py`

**Interfaces:**
- Consumes: The local-art contract from Task 1.
- Produces: A decorative, text-free SVG usable as a CSS background in the shared hero treatment; no scripts, external resources, or semantic content.

- [ ] **Step 1: Create the original SVG artwork**

Use an original abstract ink field with dark negative space and blurred cyan-to-blue-to-violet/magenta ribbons. Include a valid `viewBox`; do not include external references, embedded fonts, scripts, or meaningful visible text.

- [ ] **Step 2: Run the local SVG safety test**

Run: `py -3 -m unittest tests.test_site_contract.SiteContractTests.test_flowstate_ink_art_is_local_and_safe -v`

Expected: PASS with the SVG valid and local-only.

---

### Task 3: Implement shared Flowstate/HUMACH tokens and surfaces

**Files:**
- Modify: `assets/css/humach-design.css`
- Modify: `index.html`, `research.html`, `development.html`, `projects.html`, `opportunities.html`, `publications.html`, `team.html`, `news.html`, `contact.html`, `member-details.html`, `404.html` only if their initial theme-color metadata is inconsistent with the new default
- Test: `tests/test_site_contract.py`

**Interfaces:**
- Consumes: `flowstate-ink-field.svg` from Task 2 and the existing `html[data-theme]` token contract.
- Produces: A coherent sitewide two-theme palette and shared component surfaces, without changing rendered content or behavior.

- [ ] **Step 1: Run the palette and route contract tests**

Run: `py -3 -m unittest tests.test_site_contract.SiteContractTests.test_flowstate_theme_tokens_are_available_in_both_themes tests.test_site_contract.SiteContractTests.test_primary_pages_share_the_new_visual_system -v`

Expected: FAIL on the old palette/theme metadata before styling changes.

- [ ] **Step 2: Update token blocks and shared styles**

In `assets/css/humach-design.css`, set the dark canvas near `#04050C`; use `#0A1026` / `#111A3A` for raised surfaces; use `#EEF0F6` and readable cool-muted text; use `#39E7FF` and `#FF4FB6` as the primary brand lights and reserve `#FFB35C` for small attention/data cues. Define translucent glass fill/border and theme-appropriate scrims. Keep the light theme readable and coordinated. Apply the tokens to the shared header, nav/dropdown, controls, buttons, cards, filters, forms, CTA band, and footer, using glass selectively rather than on every content panel.

- [ ] **Step 3: Align initial browser theme-color metadata**

Set active page theme-color metadata to the new default dark canvas; preserve the existing persisted light/dark behavior and do not add JavaScript solely for browser-chrome synchronization.

- [ ] **Step 4: Run palette, route, and existing site contracts**

Run: `py -3 -m unittest tests.test_site_contract.SiteContractTests.test_flowstate_theme_tokens_are_available_in_both_themes tests.test_site_contract.SiteContractTests.test_primary_pages_share_the_new_visual_system tests.test_site_contract.SiteContractTests.test_selected_theme_uses_deep_space_blue_and_orange_tokens`

Expected: New tests PASS; update the old palette-specific expectation to the approved palette rather than removing theme assertions.

---

### Task 4: Apply the fluid hero treatment, responsive polish, and reduced-motion behavior

**Files:**
- Modify: `assets/css/humach-design.css`
- Test: `tests/test_site_contract.py`

**Interfaces:**
- Consumes: The artwork and tokens from Tasks 2–3; existing `.hero`, `.home-hero`, `.page-hero`, `.hero-art`, and reveal selectors.
- Produces: A cinematic homepage and consistently themed inner-page heroes, with a static/reduced-motion fallback and unchanged content hierarchy.

- [ ] **Step 1: Write or finish failing motion contract assertions**

Require the local flow-field artwork to be referenced by the shared hero styling, ensure decorative layers do not intercept pointer input, and verify reduced-motion CSS disables animation and makes `[data-reveal]` content visible.

- [ ] **Step 2: Add hero atmosphere and restrained entrance motion**

Use the local SVG plus a small number of CSS gradients/scrims in the shared hero treatment. Give the homepage the most immersive version; keep inner-page hero effects quieter. Animate only the existing short entrance/ambient treatment; do not add perpetual motion, canvas scripts, scroll hijacking, or changes to content or DOM interactions.

- [ ] **Step 3: Preserve responsive, focus, and print rules**

Adjust narrow-width layout and glass controls only as needed; keep existing menu behavior, visible focus, hit areas, print styles, and all relevant content surfaces usable in both themes.

- [ ] **Step 4: Run motion and existing contract tests**

Run: `py -3 -m unittest tests.test_site_contract.SiteContractTests.test_cinematic_motion_has_reduced_motion_fallback tests.test_site_contract.SiteContractTests.test_flowstate_theme_tokens_are_available_in_both_themes tests.test_site_contract.SiteContractTests.test_primary_pages_share_the_new_visual_system -v`

Expected: PASS, with the reduced-motion assertion confirming no decorative animation and visible reveal content.

---

### Task 5: Verify primary pages and finish

**Files:**
- No code changes unless verification finds a defect.
- Test: `tests/test_site_contract.py`

**Interfaces:**
- Consumes: The complete implementation from Tasks 1–4.
- Produces: Evidence that routes, modes, responsive layouts, controls, assets, and reduced-motion behavior still work.

- [ ] **Step 1: Run the full test suite**

Run: `py -3 -m unittest discover -s tests -v`

Expected: All tests PASS.

- [ ] **Step 2: Inspect representative pages and states in the browser**

Inspect home, research/collection, contact/form, and member-details/profile pages at desktop and narrow viewport sizes. Check light and dark modes, open mobile nav, filters/details controls, keyboard focus, reduced motion, and browser console errors.

- [ ] **Step 3: Verify the local-only asset boundary**

Run: `git diff --check` only if a Git repository is present. Otherwise, use the Python SVG/resource contract and inspect changed HTML/CSS references to confirm no external runtime request or remote font was added.

Expected: No newly introduced remote dependency, missing local asset, whitespace error, or content/route regression.
