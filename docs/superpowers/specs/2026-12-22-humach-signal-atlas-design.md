# HUMACH Signal Atlas redesign

## Intent
Give HUMACH Research a visibly modern identity that communicates interdisciplinary research and makes the site's research, projects, people, publications, and opportunities easy to explore. Improve search and social previews, including for crawlers that do not execute JavaScript.

## Goals
- Replace the current navy/serif visual treatment with Signal Atlas: warm paper and ink, cobalt/chartreuse accents, geometric sans typography, asymmetric editorial layouts, and restrained scientific signal/data motifs.
- Keep Bootstrap 5, static hosting, JSON-driven content, existing routes, and responsive/accessibility behavior.
- Replace the old contact email throughout the research-site folder with `humachresearch@gmail.com`.
- Give all ten active pages useful static titles, descriptions, canonical URLs, Open Graph/Twitter metadata, and suitable structured data; provide sitemap and robots files.

## Non-goals
- Do not alter sibling sites.
- Do not add a build step, framework, or dependency.
- Do not restructure content or remove archived template pages.

## Approaches considered
1. **Signal Atlas editorial system (chosen):** asymmetric research-led layouts and geometric typography, with scientific visual cues. Best response to the request for a design that is materially different.
2. Clinical Modern: softer teal/blue health-sector presentation. Less distinctive for HUMACH's computing and development work.
3. Dark Lab: dark technical interface. Strong visual contrast but less suited to reading-heavy institute content and broad audiences.

## Design and implementation
- Retain the current shared JSON renderer and static page shells; JSON remains the source of page content. Add static SEO metadata directly to page shells so it is present before scripts execute.
- Rework shared CSS and page rendering for the Signal Atlas visual hierarchy while retaining keyboard focus, reduced-motion support, mobile navigation, and usable directory filters.
- Replace public contact details in JSON, active pages, and archived templates.
- Add or validate sitemap and robots files. Canonical domain is `https://research.humachlab.com`; member-detail URLs should use the existing page route and avoid inventing per-member URLs unless already supported.
- Structured data should reflect only verifiable site identity and page type; avoid inventing affiliations, addresses, or credentials.

## Validation
Run the Python contract tests and JavaScript syntax check. In the browser, check all ten active pages, metadata, core interactions, console errors, and narrow responsive widths. Report any testing limits honestly.
