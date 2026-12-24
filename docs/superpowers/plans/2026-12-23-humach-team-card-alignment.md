# HUMACH Team Card Alignment Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Make member portraits and identities align consistently at the top of team-directory cards while preserving content and SEO.

**Architecture:** Add a team-specific rendering path to the existing shared renderer and scoped CSS for the team card header. Keep generic collection cards, JSON data, routes, filters, and existing static SEO metadata unchanged.

**Tech Stack:** Vanilla JavaScript, HTML, CSS, Python `unittest`, Bootstrap already bundled with the site.

**Spec:** `docs/superpowers/specs/2026-12-23-humach-team-card-alignment-design.md`

## Global Constraints

- Modify team-directory cards only; do not change other collection cards or profile-page content.
- Preserve existing page title/description and canonical route behavior.
- Preserve semantic headings, descriptive image alt text, crawlable profile links, and all existing JSON content.
- Do not add dependencies or stock imagery.

## Review Focus

- A team item with a missing portrait still needs a stable identity header and accessible text; test image omission behavior.
- Different name/role lengths must not make portraits or identity blocks drift; test that header markup and CSS establish a shared top layout.
- Existing filtering and profile navigation must remain intact; assert filterable item cards and profile links remain in the renderer contract.
- Static team-page metadata must remain present; retain the SEO metadata contract test.

---

### Task 1: Align team-directory card headers

**Files:**
- Modify: `assets/js/humach-site.js`
- Modify: `assets/css/humach-design.css`
- Test: `tests/test_site_contract.py`

**Interfaces:**
- Consumes the existing `data.team.items` objects and `itemCard(item, index, detail)` rendering path.
- Produces a team-specific card header with member portrait (when present), semantic member name and role/group; retains the existing summary, interests, details, links, and profile/CV link.

- [x] **Step 1: Add failing renderer/CSS contract assertions**

  Add assertions that the team branch renders team-specific card markup with an image before its summary, includes a role label, and that the stylesheet contains scoped team-card header/portrait rules. Add an assertion that a missing image does not suppress the name/role.

- [x] **Step 2: Run the targeted tests and confirm they fail**

  Run: `py -3 -m unittest test_site_contract.SiteContractTests.test_team_cards_align_profile_headers -v`
  
  Expected: FAIL because the team-specific header and scoped styles are not yet implemented.

- [x] **Step 3: Implement the team-specific card renderer and styles**

  In `humach-site.js`, leave generic item cards unchanged and use a team-only rendering path to put the profile image, member name, and role/group before the summary. Preserve the current filter attributes, details, interests, outbound links, and profile/CV link.

  In `humach-design.css`, use a consistent portrait box with `object-fit: cover` and a stable aspect ratio, align the name/role block across cards, and scope these rules to team-directory cards. Keep the layout responsive and theme-token based.

- [x] **Step 4: Run the targeted and full contract tests**

  Run:
  - `py -3 -m unittest test_site_contract.SiteContractTests.test_team_cards_align_profile_headers -v`
  - `py -3 -m unittest discover -s tests -v`

  Expected: both commands pass.

- [x] **Step 5: Verify syntax and browser behavior**

  Run: `node --check assets/js/humach-site.js`

  In the browser, verify the team page in light and dark themes, check the team filter and profile/CV links, and confirm portrait loading and no horizontal overflow.

