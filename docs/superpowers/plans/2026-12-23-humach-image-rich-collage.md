# HUMACH Image-Rich Collage Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Make HUMACH Research more visually appealing through original research illustrations, prominent icons, and purposeful component animation.

**Architecture:** Keep the existing static HTML shells, JSON contracts, shared renderer, and current themes. Create local SVG illustration assets, reference them through a small renderer-owned route map, use existing item icon fields where available, and apply accessible animation through the existing shared CSS and IntersectionObserver.

**Tech Stack:** HTML, CSS, vanilla JavaScript, SVG, Python `unittest`; no dependencies or build step.

**Spec:** `docs/superpowers/specs/2026-12-23-humach-image-rich-collage-design.md`

## Global Constraints
- Preserve current URLs, JSON content, component meaning, filters, forms, and other interactions.
- Do not use generic stock photos or present template portraits as HUMACH members.
- Keep the static HTML/CSS/vanilla-JavaScript stack with no new dependencies.
- Retain Clear Signal light and Pulse Studio dark themes.
- Pair icons with text and accessible names; icons never carry essential meaning alone.
- Under `prefers-reduced-motion`, show static final states and disable decorative loops.
- Do not initialize Git.

## Review Focus
- Missing or unknown route illustration: render a safe existing illustration or no art without a broken image — cover in Task 2 with a fallback route assertion.
- Existing content item without an icon: use a neutral visual icon and retain its text — cover in Task 2 with icon fallback assertions.
- Malformed or unsafe SVG asset: reject scripts/external references and require a valid `viewBox` — cover in Task 1 with XML asset tests.
- Reduced-motion preference: no element remains hidden and no decorative animation loops — cover in Task 3 with CSS contract assertions and browser check.
- Dense illustration/card layout on narrow screens: keep content readable and prevent horizontal overflow — cover in Task 3 with responsive CSS and browser check.

---

### Task 1: Add and validate original SVG illustration assets

**Files:**
- Create: `assets/img/illustrations/human-systems.svg`
- Create: `assets/img/illustrations/research-mesh.svg`
- Create: `assets/img/illustrations/software-build.svg`
- Create: `assets/img/illustrations/prototype-path.svg`
- Create: `assets/img/illustrations/collaboration.svg`
- Create: `assets/img/illustrations/knowledge-flow.svg`
- Test: `tests/test_site_contract.py`

**Interfaces:**
- Produces local, self-contained SVG paths for the renderer map in Task 2.
- Each SVG uses a `viewBox`, has no script or external resource references, and uses the existing light/dark accent palette.

- [x] **Step 1: Write `test_local_research_illustrations_are_safe_and_valid`** to parse all six SVGs with Python `xml.etree.ElementTree`, assert the root is SVG, assert a non-empty `viewBox`, and reject `<script>` and external `href` values.
- [x] **Step 2: Run `py -3 -m unittest discover -s tests -p test_site_contract.py -v`** and confirm the new illustration test fails because the files do not exist yet.
- [x] **Step 3: Create the six original SVG scenes** as compact local artwork: human/technology connection, research signals, software systems, prototype progression, collaboration pathways, and knowledge flow. Use no stock-photo embedding or third-party URLs.
- [x] **Step 4: Run the targeted test** and confirm all six SVGs parse and pass the safety checks.

### Task 2: Connect illustrations and icons to existing JSON-driven components

**Files:**
- Modify: `assets/js/humach-site.js`
- Test: `tests/test_site_contract.py`

**Interfaces:**
- Keep `hero(data, home)` and `itemCard(item, index, detail)` signatures unchanged.
- Add a fixed route-to-illustration map in the renderer for `home`, `research`, `development`, `projects`, `opportunities`, `publications`, `team`, `news`, and `contact`. `member-details` may omit hero artwork.
- Use the existing `item.icon` when present; otherwise use a neutral Bootstrap icon fallback. Do not change JSON files.

- [x] **Step 1: Update `test_homepage_keeps_json_content_and_adds_visual_anchor`** so it still asserts the JSON hero and reveal hooks, but expects local SVG artwork instead of `site.about.image`. Add `test_shared_renderer_uses_local_art_and_json_icons` to assert the fixed local illustration map, use of `item.icon`, a neutral icon fallback, and no rendering of `assets/img/about.jpg` as redesign art.
- [x] **Step 2: Run the targeted test** and confirm it fails against the current renderer.
- [x] **Step 3: Render the appropriate local illustration in each supported route hero** using an empty `alt` and `aria-hidden="true"` because the surrounding heading carries the content meaning. Use a stable local fallback for unmapped routes; do not interpolate arbitrary JSON paths.
- [x] **Step 4: Render a consistent icon treatment in record cards** using the existing item icon field with a neutral fallback, preserving all current text, image fields for real member profiles, detail disclosures, and links.
- [x] **Step 5: Run the targeted test and full contract suite** with `py -3 -m unittest discover -s tests -v`.

### Task 3: Make the collage visual system image- and icon-forward, with component motion

**Files:**
- Modify: `assets/css/humach-design.css`
- Modify: `assets/js/humach-site.js`
- Test: `tests/test_site_contract.py`

**Interfaces:**
- Keep existing theme tokens and section/card markup as the foundation.
- Reuse the existing IntersectionObserver in `initInteractions`; observe individual `.record-card` and `.info-card` elements as well as page sections.
- CSS controls all transitions and reduced-motion behavior; no animation dependency is added.

- [x] **Step 1: Add contract assertions** for prominent illustration sizing, icon layout, card reveal hooks, hover/focus feedback, narrow-screen stacking, and the existing reduced-motion override.
- [x] **Step 2: Run the targeted tests** and confirm the new visual contract assertions fail before CSS/renderer changes.
- [x] **Step 3: Add image-led hero and section compositions** with varied art placement, layered collage panels, and clear spacing; remove the stock `about.jpg` panel from the homepage.
- [x] **Step 4: Style record and information icons as visible component anchors** with consistent scale, accent container, alignment, and accessible text adjacency. Vary card composition by content rather than giving every card the same treatment.
- [x] **Step 5: Add nonessential component animation**: short staggered entry, hover/focus icon motion, and restrained SVG/image-panel scale or drift. Keep continuous motion to at most two low-cost accents and disable it for reduced motion.
- [ ] **Step 6: Run contract tests and inspect the homepage plus representative directory, team, and contact routes** in both themes at desktop and narrow widths; confirm keyboard focus and no horizontal overflow. Desktop routes/themes, keyboard focus, and overflow were checked; narrow-width emulation was unavailable.

### Task 4: Verify full route coverage and behavior

**Files:**
- Test: `tests/test_site_contract.py`
- Inspect: all ten active routes, `404.html`, six SVG files

**Interfaces:**
- Use the existing preview server and browser; no test framework or build tooling is added.

- [x] **Step 1: Run `py -3 -m unittest discover -s tests -v`** and confirm every contract test passes.
- [x] **Step 2: Run `node --check assets/js/humach-site.js; node --check assets/js/humach-theme.js`** and confirm both scripts parse.
- [x] **Step 3: Inspect all active routes and `404.html`** for loaded artwork, usable icons, readable theme contrast, and browser console errors.
- [ ] **Step 4: Verify theme persistence, menu, filters, contact form, keyboard focus, and reduced-motion static behavior** in the browser. Theme persistence, filters, required form validation (without submitting), keyboard focus, and reduced-motion state were checked; menu interaction was not directly exercised.
- [x] **Step 5: Confirm all six local SVG assets render and no stock photo is shown as HUMACH-specific; report any checks unavailable rather than claiming they passed.**
