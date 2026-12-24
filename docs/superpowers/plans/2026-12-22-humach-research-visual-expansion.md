# HUMACH Research visual redesign — implementation record

**Goal:** Give the site a complete new visual design, layout, and theme while preserving routes, JSON content, and behaviors.

**Architecture:** Static HTML shells, shared vanilla-JavaScript JSON renderer, paired CSS themes, and no new dependencies or build steps.

**Spec:** `docs/superpowers/specs/2026-12-22-humach-research-visual-expansion.md`

## Constraints preserved
- Existing route URLs and JSON data remain unchanged.
- No dependency or build step was added; Git was not initialized.
- The light theme is the default; manual light/dark choice is persisted as `humach-theme`.
- Reduced-motion preference is respected, with content visible by default.
- Opportunities and other cards use explicit surface/foreground colors in both themes.

## Implemented
- [x] Replaced the visual system with shared `assets/css/humach-design.css`, including Clear Signal light and Pulse Studio dark tokens.
- [x] Added `assets/js/humach-theme.js` to set theme before render and keep the button label/state synchronized.
- [x] Redesigned shared header, navigation, hero, cards, content sections, forms, footer, and member CV layout.
- [x] Added an SVG research-signal visual and reused existing local `assets/img/about.jpg`.
- [x] Added modest section reveal and hero motion with a reduced-motion path.
- [x] Applied the shared system to all ten active routes and added a themed `404.html`.
- [x] Updated contract tests for the new theme, shared assets, motion, and not-found page.

## Verification
- [x] Python contract suite: 14 tests pass.
- [x] `node --check` passes for both shared JavaScript files.
- [x] Browser smoke check: all ten active routes plus `404.html` render without console errors.
- [x] Browser check: stored theme can be toggled and persists; no horizontal overflow at the preview width.
- [x] Existing about image loads locally.

## Known constraint
Generated image jobs could not run because the image service account has no credits. The design uses the existing local research photo and original inline SVG artwork instead; no repeated image-generation request was made.
