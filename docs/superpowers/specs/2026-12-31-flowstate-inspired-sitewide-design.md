# Flowstate-Inspired HUMACH Sitewide Design

## Intent

Adapt the GetLayers Flowstate visual direction to HUMACH Research across the primary public site. The goal is a more immersive, contemporary research identity without turning HUMACH into a focus-app landing page or losing the information architecture that visitors use to find research, projects, people, publications, opportunities, and contact details.

## Goals

- Establish a consistent dark, cinematic visual system on all primary HUMACH routes.
- Bring Flowstate's near-black canvas, luminous fluid color, restrained glass surfaces, and intentional entrance motion into HUMACH's existing layouts.
- Keep the selected Learning Chip logo and use its cyan/magenta palette as the local brand accent.
- Preserve existing copy, data, routes, navigation, forms, links, filters, detail disclosures, metadata, and search/indexing behavior.
- Keep long-form and data-dense content readable, responsive, keyboard-accessible, and usable with reduced motion.

## Non-goals and anti-goals

- Do not recreate Flowstate's one-screen waitlist page, product claims, exact layout, logo, or copy.
- Do not remove existing HUMACH pages or collapse them into a single HTML file.
- Do not reproduce the reference pixel-for-pixel; it is visual direction, not HUMACH content or identity.
- Do not make every content panel translucent or place a continuously animated fluid canvas behind every paragraph and record.
- Do not require WebGL, Lenis, or a third-party animation framework for core content or navigation.
- Do not change research claims, dates, bios, project details, or other content as part of the visual redesign.

## Approaches considered

1. **Homepage-only Flowstate treatment.** It would minimize risk and give the home page a cinematic hero, but would not satisfy the selected site-wide direction.
2. **Site-wide visual system with restrained hero effects (chosen).** Use one shared dark palette, glass treatment, typography, controls, and motion rules across the primary pages; use the fluid scene as a hero/section-level accent with a static fallback. This preserves the existing multi-page information design and keeps content pages legible.
3. **Exact one-page Flowstate recreation.** This conflicts with HUMACH's routes and research content and is rejected.

## Design direction

### Visual tokens

- **Canvas:** `#04050C` as the deepest background; raised surfaces use `#0A1026` and `#111A3A`.
- **Text:** bright fog-white `#EEF0F6`, with a clearly readable cool-muted secondary text.
- **Brand light:** electric cyan `#39E7FF` and neon magenta `#FF4FB6`, grounded by the Learning Chip mark; warm orange `#FFB35C` is reserved for small data/attention cues.
- **Glass:** translucent white fill around 8%, subtle white border around 16%, and blur only where it separates controls from imagery.
- **Type:** Keep the approved local/system font stack; use consistent regular and medium weights, a clear type scale, and comfortable line lengths for research copy.
- **Shape:** pill-shaped utility controls where useful; cards and reading surfaces use quieter, varied radii rather than applying one glass-card treatment everywhere.
- **Motion:** one coordinated, short entrance sequence for the page shell and hero. Avoid perpetual motion; disable or simplify animation for `prefers-reduced-motion`.

### Layout and page behavior

- Keep the shared HUMACH header, current navigation labels and destinations, join CTA, and footer. Restyle them in the Flowstate language rather than substituting Flowstate's fictitious nav.
- Give the home hero the strongest treatment: dark full-bleed fluid-like color behind existing HUMACH headline, actions, and research visual. Preserve the existing content below the hero.
- On interior routes, keep existing section order and information density. Use a dark page canvas, distinct content surfaces, restrained cyan/magenta edge light, and page-level hero imagery or ambient motion only where it does not compete with reading.
- Treat cards, filters, forms, details/summary disclosures, tables/lists, and links according to their jobs. Maintain visible focus, text contrast, touch targets, and clear active/pressed states.
- Keep the existing light/dark preference control and persisted preference. The Flowstate-inspired dark palette is the primary direction; maintain a coordinated light theme as well.
- Create fluid atmosphere with locally stored SVG artwork and lightweight CSS motion, not WebGL or a remote canvas library. Keep a static version when reduced motion is requested; content and primary interactions must not depend on animation.

## Scope and constraints

- Primary pages: `index.html`, `research.html`, `development.html`, `projects.html`, `opportunities.html`, `publications.html`, `team.html`, `news.html`, `contact.html`, `member-details.html`, and `404.html`. The user chose to exclude standalone legacy/template pages (`starter-page.html`, `service-details.html`, and `portfolio-details.html`) from this redesign.
- Preserve the existing data-driven renderer in `assets/js/humach-site.js` and JSON content in `data/`.
- Prefer shared tokens and styles over page-by-page markup duplication. Inspect the separate legacy template pages before deciding whether they belong to the live sitewide shell; archived logo concept/gallery pages are not part of this redesign.
- Keep the site usable without a build step and avoid adding a runtime dependency unless the implementation demonstrates a clear need.
- Follow the existing approved static-site constraint: no external runtime requests, third-party runtime libraries, or remote fonts. Use the existing local/system font stack rather than Flowstate's Google Font or Lenis.
- Validate all existing tests and manually inspect desktop/mobile layouts, interactive controls, browser console, and reduced-motion behavior.

## Implementation choices left to the builder

- Integrate the fluid atmosphere as local SVG artwork plus CSS motion in existing hero markup; avoid introducing a shared canvas module.
- Select exact surface opacities, backdrop behavior, and per-page motion after screenshot review, while keeping the token direction above.
- Update palette-specific tests to the approved new palette while preserving the two-theme and persisted-toggle contract.
