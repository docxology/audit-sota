---
id: ISSUE-052
title: "Use a logical heading hierarchy on static research pages"
severity: minor
priority: P3
category: site
labels: ["accessibility", "site"]
confidence: high
submit_ready: true
affected: ["all 202 /research/<id>/ pages", "https://sotaresearch.org/research/token-sliding-distances/ (1 h1, 8 h3, 0 h2)", "sources/site/assets/publication.js:99", "sources/site/catalogue.html:132 (reader dialog has h2#paperTitle -> h3 sections)"]
source_finding_ids: []
source_candidate_ids: ["FRESH-SITE-FRONTEND-11"]
---

## Summary

Static research pages jump from the page `<h1>` directly to section `<h3>` headings with no `<h2>`. Publication.panel emits `<section><h3>...`; this is correct under the reader dialog's `<h2 id="paperTitle">`, but standalone research pages have no h2, so screen-reader navigation skips from level 1 to level 3.

## Impact

Screen-reader users navigating by heading hear an h1 followed by h3 sections with no level-2 landmark; document outline/semantics are inconsistent between the reader dialog and standalone research pages.

## Evidence

- `https://sotaresearch.org/research/token-sliding-distances/` — Heading tags present: 1 `<h1>`, 8 `<h3>`, 0 `<h2>`.
- `https://sotaresearch.org/assets/publication.js` line 99 (sha256 a18f2be7142b7cea44c2f90a7f9067484fc6efec36af64b3a001f71479fbc927) — `const section=(title,body,ref='')=>`<section><h3>${esc(title)}${ref}</h3>${body}</section>`;` emits h3 unconditionally.
- `https://sotaresearch.org/catalogue.html` line 132 — Reader dialog contains `<h2 id="paperTitle"></h2>`; in that context h3 section headings are logical.
- `Live asset check (2026-12-25)` — live publication.js hash equals the value above.

## Reproduction

Fetch any `/research/<id>/` page and list heading tags: h1 is followed by h3 with zero h2. Compare with the reader dialog, which has an h2 title before h3 sections.

## Expected vs actual

| | |
|---|---|
| **Expected** | Standalone research pages have h1 -> h2 -> h3 hierarchy (or an explicit hidden h2 for paper sections); the reader dialog keeps its h2 title -> h3 sections. |
| **Actual** | Static research pages jump from h1 to h3. |

## Proposed fix

Pass a heading-level option to Publication.panel (h2 for static pages, h3 for reader) or add a visually hidden `<h2>`/section headings at h2 in the static template. Ensure CSS matches both levels.

## Acceptance criteria

- [ ] Static /research/<id>/ pages contain an h2 before their h3 sections without visual regression.
- [ ] Reader dialog remains h2 title -> h3 sections.

## Notes / uncertainty

Minor semantic issue; main reading content remains accessible via sections and links. Live research page and publication.js rechecked 2026-12-25. Related accessibility issues (link cues and focus indicator) are tracked separately.
