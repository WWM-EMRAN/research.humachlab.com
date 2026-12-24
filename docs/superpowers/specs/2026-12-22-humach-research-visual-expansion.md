# HUMACH Research visual redesign

## Intent
Give HUMACH Research a complete new visual design, layout, and theme while preserving its JSON-driven content, route URLs, and page behaviors.

## Goals
- Use the selected Clear Signal light and Pulse Studio dark visual directions.
- Add a manual theme switch, with the current light theme as the default and the visitor's choice remembered locally.
- Use local imagery selectively and create lightweight original signal artwork where it adds clarity.
- Replace the current visual system across shared page patterns without deleting or rewriting factual content.
- Add concise, accessible transitions and reveal motion; honor `prefers-reduced-motion`.
- Apply the shared redesign consistently to all active routes and the custom not-found page.
- Keep the current static HTML, CSS, JavaScript, and JSON-driven architecture; add no dependency and do not initialize Git.

## Non-goals
- Do not rewrite research claims, publication status, or member information.
- Do not add animation libraries, a build step, or third-party runtime dependencies.
- Do not apply this work to sibling websites or archived template pages.
- Do not add decorative imagery to every content card.

## Approaches
1. **Selective editorial imagery (chosen):** generate a compact asset set, place it at high-value hero/about/feature locations, and use existing content cards for scanability. This gives the text breathing room without turning the site into a gallery.
2. **Diagram-led visuals:** create mostly SVG research diagrams. This stays lightweight and explanatory but offers less human presence.
3. **Image-heavy pages:** add large images throughout directories. This reduces text density but competes with research content and increases asset/performance cost.

## Implementation direction
The active site uses a shared renderer in `assets/js/humach-site.js` and JSON data. Keep these interfaces. Use the new `assets/css/humach-design.css` system centrally. Implement the theme toggle in `assets/js/humach-theme.js` and apply its saved state before the page is painted where feasible. Use existing local photography and inline signal SVG artwork; generated image jobs were unavailable because the image account has no credits. Use descriptive alt text for meaningful imagery and empty alt text for decorative imagery. Reuse `IntersectionObserver` for modest section reveals; content remains visible if scripting is unavailable or reduced motion is enabled. Ensure all theme surface/foreground pairs remain readable, especially Opportunities.

## Validation
Run Python contract tests and JavaScript syntax checks. Check both themes, all active routes, narrow layout, theme persistence, keyboard use, reduced-motion behavior, and browser console errors. Verify local image paths and confirm no horizontal overflow.
