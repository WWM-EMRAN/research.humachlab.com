# HUMACH Cinematic Research Site Design

## Intent

Refresh the complete HUMACH Research site with an original, image-rich visual identity inspired by the abstract particle-to-galaxy motion of GetLayers’ “New Era.” The site should make HUMACH’s research, development, healthcare, people, training, and outputs feel connected while keeping the existing information useful and easy to navigate.

## Goals

- Use original, locally stored visual assets with a cinematic space/particle motif.
- Keep the existing JSON files as the source of all site copy, navigation, and records; add optional image metadata to JSON where needed.
- Preserve all current routes and interactions, including filters, contact-by-email, profile printing, and light/dark mode.
- Serve as a static site from GitHub Pages, without a backend, separate server, build step, external runtime request, or third-party runtime library.
- Keep the site usable on mobile, with keyboard navigation, readable contrast, and a meaningful reduced-motion mode.

## Non-goals

- Copying GetLayers’ artwork, code, page composition, or exact motion sequence.
- Adding WebGL, a video background, scroll hijacking, autoplay audio, remote fonts, or remote image hosting.
- Rewriting research copy or inventing lab outcomes, people, or project details.

## Approved approach

Use original SVG artwork stored in the repository, with lightweight CSS motion. The connected image-generation service is currently unavailable for lack of account credits; authored vector artwork is the local, no-dependency substitute. Native JavaScript may coordinate existing reveal behavior, but animation must remain progressive enhancement and stop or substantially reduce under `prefers-reduced-motion`. Replace Bootstrap and Bootstrap Icons dependencies with native CSS layout and inline SVG icons to satisfy the no-external-library constraint. Use local/system font stacks instead of Google Fonts.

### Approaches considered

1. **Local SVG artwork + CSS/inline SVG motion (selected):** provides the particle/galaxy atmosphere, remains static-host friendly, and avoids heavy runtime rendering; vector art is less organic than the originally intended generated raster images.
2. **Procedural canvas/WebGL scene:** more interactive depth, but increases implementation, device-performance, and reduced-motion risks without improving the site’s primary research-discovery task.
3. **Autoplaying video background:** cinematic, but adds a large media download and weaker reduced-motion/data-saving behavior.

## Visual direction

- Deep midnight/navy surfaces with warm orange and electric-blue points of light; a warm, high-contrast light theme remains available.
- A wide hero artwork that evolves visually from a concentrated signal into a connected field/spiral.
- Supporting original abstract research visuals for major subject areas and selected JSON-driven records. Avoid fabricated lab photography.
- Clear editorial hierarchy and section pacing: hero, research focus, research-to-impact pathway, selected projects/outputs, people/opportunities, and collaboration CTA, all using existing JSON content.

## Constraints and implementation calls

- Existing JSON loading uses relative `fetch("data/…")` requests; GitHub Pages can serve those files directly. Direct `file://` use is not a supported runtime.
- Use relative asset paths so the site also works when hosted under a GitHub Pages project subpath.
- Original SVG visuals are repository assets; no external image URL is allowed in the redesigned UI.
- Keep all existing route shells and page-specific content. Shared renderer and styles should carry the visual refresh.
- Do not add packages, CDN scripts/styles, remote fonts, or a server-side component.

## Verification

- Run `py -3 -m unittest discover -s tests -v`.
- Inspect representative home, collection, and profile pages at desktop and narrow widths.
- Verify light/dark mode, keyboard-visible focus, reduced-motion behavior, filters, navigation, print profile, and contact email flow.
- Check active HTML/CSS/JS for third-party network dependencies and verify all newly referenced image paths resolve locally.
