# HUMACH Research: Bootstrap Research Atlas redesign

## Intent

Replace the current living-collage placement with a distinctive, modern
editorial layout that makes HUMACH feel like an active interdisciplinary
research publication. Use the Bootstrap assets already bundled with the site
for responsive layout structure, while retaining the JSON-driven renderer,
local illustrations, routes, interactions, and light/dark themes.

## Approaches

1. **Research Atlas (selected):** editorial hero, chapter-like section labels,
   varied Bootstrap grid compositions, and annotated illustration plates. It
   gives the research content a recognizable visual language without looking
   like a generic SaaS dashboard.
2. **Bootstrap Bento:** many varied-size tiles and prominent card visuals. It
   is highly scannable but can make a research group feel like a software
   product landing page.
3. **Journal Column:** narrow reading column, restrained artwork, and strong
   typography. It is elegant but underuses the original illustrations and
   provides less energy for large directories.

## Goals

- Build layout with Bootstrap's existing `.container`, `.row`, column, and
  gutter utilities; do not add a dependency or build step.
- Give the homepage an editorial 7/5 hero: large left-aligned title and
  actions, with a framed local illustration plate and small annotation on the
  right.
- Vary section placement: use chapter-number/eyebrow rails, alternating
  feature rows, and uneven Bootstrap columns for selected research, project,
  and publication highlights.
- Keep page directories readable and filterable, with a clear grid and
  icon-led headings rather than turning every item into an oversized tile.
- Keep both existing light/dark themes, all copy in JSON, and all public routes.
- Preserve accessible names, visible keyboard focus, reduced-motion behavior,
  and narrow-screen stacking.

## Non-goals

- Do not change JSON content, route names, forms, filters, or navigation
  behavior.
- Do not add third-party images, generic stock photos, or fake member portraits.
- Do not replace the local Bootstrap bundle or introduce another UI framework.
- Do not turn every section into a card or add continuous animation.

## Visual direction

- **Character:** “research fieldnotes meets modern atlas”—precise, calm, and
  curious, with visible editorial structure rather than decorative collage.
- **Palette:** retain existing Clear Signal light and Pulse Studio dark theme
  tokens. Use theme accents for chapter markers, rules, illustration labels,
  and interactive states.
- **Typography:** retain the current DM Sans / Manrope pairing and large
  headline scale; use compact uppercase/numbered labels to signal hierarchy.
- **Artwork:** keep original local SVGs, but place them in a consistent plate
  treatment with a quiet border, paper-like surface, and short nonessential
  annotations. No essential meaning depends on the artwork.
- **Cards:** reserve bordered surfaces for actual content records. Use spacing,
  typography, rules, and Bootstrap columns to create variety instead of adding
  card chrome everywhere.
- **Motion:** preserve short reveals and restrained hover feedback. Honor
  `prefers-reduced-motion`.

## Constraints and calls left to implementation

- Existing page shells include the local Bootstrap CSS bundle. Use Bootstrap
  grid and utility classes as the layout foundation; keep the current custom
  CSS for theme tokens, typography, visual treatment, and accessibility.
- Existing renderer-generated markup and JSON remain the source of truth.
- Apply the layout consistently to homepage, collection pages, team/contact,
  and the not-found page where appropriate.
- Verify desktop and narrow layouts, both themes, all routes, and existing
  interactions.
