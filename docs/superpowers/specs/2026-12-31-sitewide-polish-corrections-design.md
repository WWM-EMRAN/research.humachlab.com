# Sitewide Polish Corrections

## Intent

Correct the visual, interaction, and text issues found after the V5 sitewide redesign while preserving HUMACH's existing JSON-driven pages and functionality.

## Scope

- Omit imagery from the first card in each rendered grid.
- Make complete list rows respond to hover and keyboard focus with a clear background treatment.
- Position matrix dots at the bottom-right of their blocks and animate their entrance/sequence; honor reduced-motion preferences.
- Refine button arrow styling to better match the approved QuantumLab V1 reference.
- Add a shared, accessible scroll-to-top control.
- Number items within the member CV's Publications, Projects, and other section lists.
- Repair corrupted UTF-8 text in active-page content and markup.
- Improve team profile disclosure and nested-button contrast in both themes and interaction states.
- Check related active-page issues and add regression tests for the corrected behavior.

## Constraints and non-goals

- Keep the shared JSON renderer, existing routes, content, theme preference, and interactions.
- No new dependencies or build step.
- Do not alter excluded legacy/template or archived logo-concept pages.

## Approaches

- **Shared renderer and CSS fixes (selected):** make common behavior consistent across active pages and repair source text in place.
- **Page-by-page overrides:** narrowly targeted but duplicates behavior and invites inconsistent regressions.

The shared approach is selected to fix each root cause once while retaining existing page composition.

## Decisions left to implementation

Use the existing accessible controls, CSS patterns, and reduced-motion hooks. Keep any new animation brief and decorative; do not hijack scrolling.
