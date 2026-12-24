# HUMACH Research: image-rich collage redesign

## Intent
Make HUMACH Research feel more visually engaging and memorable through a denser visual language—original research illustrations, a richer icon system, and purposeful component animation—without relying on generic stock photos or changing the site's content model.

The selected direction is **Living collage**, refined as a photo-free, original-illustration system. The site should feel like an active interdisciplinary research studio, not a static directory or a generic SaaS template.

## Goals
- Increase visual density in high-value places: the homepage hero, section transitions, research area cards, projects, team and opportunity pathways.
- Create original visual assets that represent human-centered AI, health, computing, collaboration, and research-to-impact.
- Give data and content components consistent, meaningful icons.
- Add component-level motion that reinforces discovery, connection, and interaction.
- Keep the two existing light/dark theme directions and make every new visual readable in both.
- Preserve current URLs, JSON content, component meaning, filters, forms, and other interactions.
- Maintain the static HTML/CSS/vanilla-JavaScript stack with no new dependencies.

## Non-goals
- Do not add generic stock photos or imply that existing template portraits represent HUMACH members.
- Do not rewrite research claims, publication status, or member information.
- Do not add a build system or animation library.
- Do not animate every element continuously or hide essential content until animation runs.

## Approaches
1. **Custom research illustrations (selected):** compose original SVG scenes and visual panels for the major research areas, and pair them with a cohesive icon system. Use a few simplified diagrams within the artwork to show relationships. This delivers more image presence without relying on unavailable generated images or misleading photography.
2. **Diagram-first:** make animated signal maps and workflow diagrams the primary art direction. This communicates process clearly but offers less variety and collage character.
3. **Icon-led:** rely on large icons and color blocks, with few detailed illustrations. This is light and consistent but does not provide enough visual depth for the requested image-heavy feel.

## Visual system
- **Composition:** asymmetric, editorial collage; large illustrated hero; staggered image panels; overlapping but controlled visual blocks; varied image-to-copy ratios. Keep copy left-aligned and readable.
- **Illustrations:** bespoke SVG art using layered shapes, paths, grids, human/technology motifs, and data signals. Create reusable assets for at least four subject areas; avoid generic decorative gradients as a substitute for imagery.
- **Icons:** use the installed Bootstrap Icons consistently for research domains, actions, filters, pathways, publications, and contact methods. Pair icons with text and accessible names; icons never carry essential meaning alone.
- **Color:** retain the current Clear Signal light and Pulse Studio dark themes, including semantic contrast tokens. Artwork may have localized accent colors, but foreground/background contrast remains deliberate.
- **Typography:** retain the current two-family system and hierarchy unless implementation review identifies a specific readability issue.
- **Cards:** vary component composition by content; avoid making every card the same rounded rectangle. Give research and project cards a visual asset or meaningful icon-led title region.

## Motion and interaction
- Use existing IntersectionObserver behavior for short, one-time staged reveals.
- Add purposeful component animation: SVG path draws, small icon movement on hover/focus, image-panel drift or scale on hover, and controlled stagger on card entry.
- Keep large motion limited to the hero or a few illustrated accents; no perpetual parallax or scroll-jacking.
- Honor `prefers-reduced-motion` by showing the final static state, disabling decorative loops, and keeping all content available.
- Preserve keyboard focus, touch interaction, and non-hover access to every action.

## Constraints and calls left to the builder
- Current image generation is unavailable due to account credits. New illustrations must be authored as local SVG assets; no external image service or stock-photo source is assumed.
- The existing shared JSON renderer and route shells remain the source of truth. Add visual fields only if they can be optional and do not invalidate current content.
- Keep SVGs local, optimized, decorative when appropriate, and accessible when they convey unique information.
- Limit continuous animation to one or two low-cost accents; prefer transition-based motion for components.
- The builder chooses the exact illustration count and distribution after inspecting the current cards and asset bundle.

## Validation
- Run the Python site contract tests and JavaScript syntax checks.
- Inspect all active routes in both themes and at desktop and narrow widths.
- Verify every SVG loads, has appropriate accessible treatment, and does not create horizontal overflow.
- Test theme persistence, filters, menu, form, keyboard focus, and reduced-motion behavior.
- Confirm no console errors and no fake imagery presented as actual HUMACH people or projects.
