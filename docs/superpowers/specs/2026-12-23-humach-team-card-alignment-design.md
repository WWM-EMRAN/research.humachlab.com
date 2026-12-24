# HUMACH Team Card Alignment Design

## Intent
Align the team directory so portraits and member identity begin consistently across cards, making the grid easier to scan.

## Design
Use a team-specific card header at the top of each card: a consistently sized portrait followed by the member name and role/group. Keep status, summary, interests, details, and profile/CV link below in the existing card style. On narrow screens, preserve a clean stacked layout without horizontal overflow.

## Approaches
- **Compact top row:** portrait beside identity; compact, but long names and roles can make card headers uneven.
- **Aligned profile header (chosen):** consistent portrait slot and identity block; gives clearer alignment and accommodates varying names and roles.

## SEO and constraints
Keep existing page title/description and canonical route behavior. Preserve semantic headings, descriptive image alt text, crawlable profile links, and all existing JSON content. Do not add dependencies, stock imagery, or alter filters.

## Scope
Team-directory cards only; no changes to other collection cards or profile-page content.
