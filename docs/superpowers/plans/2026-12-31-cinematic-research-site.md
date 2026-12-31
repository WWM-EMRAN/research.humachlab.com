# HUMACH Cinematic Research Site Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Redesign HUMACH Research as an original, image-rich, New Era-inspired static site while preserving JSON-driven content and all existing routes and interactions.

**Architecture:** Keep the existing static HTML shells, local JSON data, and shared renderer. Replace third-party layout/icon/font dependencies with native CSS, inline SVG, local generated artwork, and small vanilla-JavaScript enhancements; deploy directly from the repository with GitHub Pages.

**Tech Stack:** HTML, CSS, vanilla JavaScript, JSON, authored local SVG artwork, Python `unittest` for site contracts. No new packages, CDN dependencies, or build system.

**Spec:** `docs/superpowers/specs/2026-12-31-cinematic-research-site-design.md`

## Global Constraints

- The site is served as static files from GitHub Pages; no backend or separate server is required.
- No external runtime requests, third-party runtime libraries, remote fonts, or remote visual assets.
- Existing JSON remains the source for site copy, navigation, and records; new optional visual metadata also lives in JSON.
- Preserve routes, light/dark mode, filters, email contact flow, profile printing, and existing content.
- Honor `prefers-reduced-motion`, keyboard use, responsive layouts, and readable contrast.
- Use relative URLs for JSON and image assets.

## Review Focus

- Missing/failed JSON must still show the current loading error state rather than a blank page; pin with a renderer contract test.
- Missing optional image data must not produce broken image markup; pin with a JSON/renderer contract test.
- Reduced-motion preference must suppress nonessential scene/reveal animation; pin with a CSS contract test.
- Narrow layouts must keep hero text, navigation, and actions usable; pin with responsive CSS assertions and browser verification.
- Light and dark scenes must preserve text contrast over artwork; pin with theme-token assertions and browser contrast inspection.

---

### Task 1: Create original local cinematic artwork

**Files:**
- Create: `assets/img/cinematic/humach-signal-galaxy.svg`
- Create: `assets/img/cinematic/research-intelligence.svg`
- Create: `assets/img/cinematic/health-signals.svg`
- Create: `assets/img/cinematic/software-systems.svg`
- Create: `assets/img/cinematic/people-and-learning.svg`
- Modify: `tests/test_site_contract.py`

**Interfaces:**
- Consumes: palette and imagery direction from the design spec.
- Produces: five locally hosted original vector-art files; no visual is treated as factual lab photography or a real research result.

- [x] **Step 1: Add a failing asset contract test** named `test_cinematic_assets_exist_and_are_safe_svg`, asserting that each exact path above exists, parses as SVG, and contains no scripts or external references.
- [x] **Step 2: Run the targeted test**. Expected: FAIL because the cinematic assets do not exist yet.
- [x] **Step 3: Author the five SVGs** as original abstract science artwork. The hero is a wide signal-to-spiral particle field in orange, electric blue, and midnight navy; the four supporting images represent AI/data, biomedical signals, software systems, and people/learning without depicting specific people or claims.
- [x] **Step 4: Run the targeted asset test**. Expected: PASS for all five files.

### Task 2: Replace external styling/icon dependencies with native site primitives

**Files:**
- Modify: `index.html`
- Modify: `research.html`
- Modify: `development.html`
- Modify: `projects.html`
- Modify: `opportunities.html`
- Modify: `publications.html`
- Modify: `team.html`
- Modify: `news.html`
- Modify: `contact.html`
- Modify: `member-details.html`
- Modify: `404.html`
- Modify: `assets/css/humach-design.css`
- Modify: `assets/js/humach-site.js`
- Modify: `tests/test_site_contract.py`

**Interfaces:**
- Consumes: the current active-page list `PAGES` and shared renderer.
- Produces: dependency-free active page shells, native responsive layout styles, and an inline SVG icon renderer that accepts the existing `bi bi-*` JSON icon strings.

- [x] **Step 1: Add/update tests** named `test_active_pages_have_no_remote_runtime_dependencies`, `test_shared_renderer_uses_inline_svg_icons`, `test_native_layout_has_narrow_viewport_rules`, and `test_json_loader_keeps_error_state`; update `test_shared_renderer_uses_bootstrap_atlas_layout` and `test_not_found_page_uses_bootstrap_atlas_grid` to assert the new native layout classes. Assert route shells/CSS have no remote runtime references, renderer emits inline SVG, native layout has a narrow breakpoint, and JSON failure keeps its visible retry state.
- [x] **Step 2: Run those tests** and confirm dependency/icon/layout assertions fail against the current implementation while the JSON error-state assertion passes.
- [x] **Step 3: Replace active Bootstrap stylesheet references** with the project stylesheet, remove the Google Fonts import, and use local system font stacks.
- [x] **Step 4: Replace renderer Bootstrap grid utilities** (`container-xl`, `row`, `col-*`, gutter helpers) with named native layout classes and corresponding CSS grid/flex rules. Keep semantic structure and responsive behavior.
- [x] **Step 5: Replace Bootstrap Icons** with a small inline SVG icon map in `humach-site.js`; unknown legacy icon names render the same safe default SVG. Do not add an icon package or external sprite.
- [x] **Step 6: Replace 404 page Bootstrap layout/icon dependencies** with native classes and local inline SVG.
- [x] **Step 7: Run targeted dependency/layout tests**. Expected: PASS with no external runtime dependency in active routes.

### Task 3: Wire JSON-driven imagery into shared page rendering

**Files:**
- Modify: `data/site.json`
- Modify: `data/research.json`
- Modify: `data/development.json`
- Modify: `data/projects.json`
- Modify: `data/opportunities.json`
- Modify: `data/publications.json`
- Modify: `data/team.json`
- Modify: `data/news.json`
- Modify: `assets/js/humach-site.js`
- Modify: `assets/css/humach-design.css`
- Modify: `tests/test_site_contract.py`

**Interfaces:**
- Consumes: Task 1’s exact local asset paths and Task 2’s native renderer/layout classes.
- Produces: optional JSON `image` and `imageAlt` fields for hero/record visuals; shared renderer uses local values and omits the image element when no image is configured.

- [x] **Step 1: Add failing tests** named `test_json_visual_assets_resolve_to_local_files` and `test_optional_card_images_have_alt_text_and_local_urls`. Assert that every configured visual path is local and each rendered content image uses its JSON `imageAlt`.
- [x] **Step 2: Run the targeted tests**. Expected: FAIL until image metadata and renderer support are added.
- [x] **Step 3: Add JSON visual metadata**: assign the hero artwork in `site.json`; set optional `hero.image`/`hero.imageAlt` on collection JSON files using the matching local subject artwork; assign supporting subject images to representative research, development, opportunity, publication, team, and news records. Preserve all current copy and record data.
- [x] **Step 4: Update `hero(data, home)` and record-card rendering** to render optional local image fields with escaped URLs, meaningful alt text when informative, and empty alt for decorative backgrounds. Never emit an `<img>` for missing/empty paths.
- [x] **Step 5: Add image-forward CSS compositions**: large hero scene, editorial image cards, layered image crops, and clear text overlays with contrast-safe scrims. Keep text and calls to action in normal document flow.
- [x] **Step 6: Run JSON path and markup tests**. Expected: PASS; every configured image resolves under the site root.

### Task 4: Add cinematic theme motion and verify accessibility behavior

**Files:**
- Modify: `assets/css/humach-design.css`
- Modify: `assets/js/humach-site.js`
- Modify: `assets/js/humach-theme.js`
- Modify: `tests/test_site_contract.py`

**Interfaces:**
- Consumes: Task 2 native components and Task 3 image-bearing renderer.
- Produces: CSS/inline-SVG particle/halo motion, native reveal behavior, and theme-aware overlays with a static/reduced-motion fallback.

- [x] **Step 1: Add failing CSS/JS contract tests** named `test_cinematic_motion_has_reduced_motion_fallback` and `test_cinematic_theme_tokens_keep_overlay_text_legible` for a reduced-motion path, a static visual fallback, and theme-aware scene overlays.
- [x] **Step 2: Run the targeted tests** and confirm the cinematic motion contract is not yet present.
- [x] **Step 3: Implement CSS-only ambient motion** using a few controlled particle/signal layers and transform/opacity animation; avoid continuous layout-affecting properties, scroll hijacking, canvas/WebGL, and autoplay media.
- [x] **Step 4: Keep existing native `IntersectionObserver` reveals** as progressive enhancement; ensure content is visible when JavaScript or the observer is unavailable.
- [x] **Step 5: Add `prefers-reduced-motion: reduce` rules** that stop ambient loops and reveal transitions while preserving all imagery and content.
- [x] **Step 6: Tune light/dark tokens and image scrims** so hero and card copy remains readable in both themes; preserve theme persistence.
- [x] **Step 7: Run the targeted motion/theme tests**. Expected: PASS.

### Task 5: Full regression and browser verification

**Files:**
- Modify: `tests/test_site_contract.py` only if verification reveals a missing stable contract.

**Interfaces:**
- Consumes: Tasks 1–4.
- Produces: verified static site behavior across representative pages and viewport/theme/motion conditions.

- [x] **Step 1: Run** `py -3 -m unittest discover -s tests -v`. Expected: all tests PASS.
- [x] **Step 2: Serve the directory locally using the existing static HTTP server workflow** and inspect homepage, research, publications, team, contact, and member profile pages at desktop and narrow widths.
- [x] **Step 3: Verify** navigation, filters, theme switch, contact form configuration, profile print control, image loading, and no console/network dependency failures. Do not activate the external mailto client or native print dialog.
- [x] **Step 4: Verify reduced-motion mode** with the browser preference enabled and ensure all content is immediately readable without animation.
- [x] **Step 5: Report** exact tests and browser conditions checked; list anything not verified.

### Task 6: Align the visual result with the selected New Era direction

**Files:**
- Create: `assets/img/cinematic/humach-particle-vortex.svg`
- Modify: `data/site.json`
- Modify: `assets/css/humach-design.css`
- Modify: `assets/js/humach-theme.js`
- Modify: `assets/js/humach-site.js`
- Test: `tests/test_site_contract.py`

**Interfaces:**
- Consumes: the selected New Era reference, existing light/dark theme control, and Task 3's JSON-driven hero image field.
- Produces: an original locally hosted electric-blue particle vortex in an orange-lit deep-space scene; dark is the first-visit default, saved user choices remain respected, and the existing toggle continues to work.

- [x] **Step 1: Add failing tests** for the new local animated SVG, reduced-motion fallback, home hero asset selection, selected palette tokens, and dark first-visit theme.
- [x] **Step 2: Run the targeted tests** and confirm the new selected-theme contracts fail.
- [x] **Step 3: Create the original particle-vortex SVG** from deterministic authored particle placement and restrained embedded motion. Keep the asset self-contained; no external requests, scripts, or runtime generator.
- [x] **Step 4: Point the home hero JSON at the new scene and remove competing generic orbit/line overlays** from shared hero output.
- [x] **Step 5: Retune the global dark palette around deep space, electric blue, and warm orange; retain a deliberate, readable light theme and make dark the default only when no saved preference exists.**
- [x] **Step 6: Run the full test suite and inspect the rendered homepage and a collection page.** Browser render verified at 806px viewport width; automated contracts cover responsive CSS and reduced-motion fallback. A narrow-phone viewport and browser-level reduced-motion emulation were not available in this check.
