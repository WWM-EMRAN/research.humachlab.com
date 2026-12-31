# Branded Loading Screen Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Replace the plain “Loading content?” placeholder on every public page with a consistent, accessible loading screen that fits the HUMACH visual theme.

**Architecture:** Keep page loading unchanged. Replace the duplicated static placeholder in each page with shared loading-screen markup and define its layout, indicator, theme states, and reduced-motion fallback in the shared stylesheet.

**Tech Stack:** Existing HTML, CSS, JavaScript renderer, and Python unittest suite; no new dependencies.

**Spec:** User-approved direction in conversation: use a similar site theme and a nice loading indicator.

## Global Constraints

- Preserve the current JSON-driven loading flow and failure state.
- Keep the loading experience visually consistent with both light and dark themes.
- Respect `prefers-reduced-motion`.
- Add no dependency.

## Review Focus

- All active pages use the same loading state; test representative and full-page coverage.
- The loading status is announced accessibly; test status semantics and label.
- Reduced-motion users do not receive continuous animation; test the CSS fallback.

---

### Task 1: Shared branded loading state

**Files:**
- Modify: `index.html`, `research.html`, `development.html`, `projects.html`, `opportunities.html`, `publications.html`, `team.html`, `news.html`, `contact.html`, `member-details.html`
- Modify: `assets/css/humach-design.css`
- Test: `tests/test_site_contract.py`

**Interfaces:**
- Keep the existing `#app` target and `aria-live` behavior.
- Keep the existing JavaScript fetch/render flow unchanged.

- [ ] **Step 1: Add a failing contract test** asserting every active page contains the shared loading markup and that the shared CSS provides the animated indicator plus a reduced-motion fallback.
- [ ] **Step 2: Run the focused test and confirm it fails** because the pages still have the plain placeholder.
- [ ] **Step 3: Replace each placeholder with the accessible shared loading markup** and add themed indicator/skeleton styling with reduced-motion behavior.
- [ ] **Step 4: Run all tests and JavaScript syntax validation**; confirm `git diff --check` is clean.
