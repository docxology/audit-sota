---
id: ISSUE-049
title: "Give inline prose links a non-color visual cue"
severity: minor
priority: P3
category: site
labels: ["accessibility", "site"]
confidence: high
submit_ready: true
affected: ["sources/site/assets/site.css:19", "https://sotaresearch.org/assets/pages.css:4", "sources/site/assets/papers.css:85", "sources/site/about.html; sources/site/invitation.html; all 202 /research/<id>/ pages"]
source_finding_ids: []
source_candidate_ids: ["FRESH-SITE-FRONTEND-07"]
---

## Summary

Inline prose links are not underlined (`a { text-decoration: none }`) and use accent #bad5ff against surrounding text #bac4d4/#e0e4ec — contrast ratios 1.18:1 and 1.17:1. Links are effectively indistinguishable from body text at rest unless hovered, failing WCAG 1.4.1 (use of color).

## Impact

Color-vision-deficient and low-vision readers, and any reader scanning prose without hovering, cannot reliably identify inline links on about/invitation pages and research pages; keyboard users also lack a persistent visual cue.

## Evidence

- `sources/site/assets/site.css:19 (live identical)` — `a { text-decoration: none }` removes the default underline globally; site.css:7 sets --accent: #bad5ff.
- `https://sotaresearch.org/assets/pages.css:4,8` — Line 4: `.notes main a, .notes footer a:last-child, #copyBuild { color: var(--accent) }` with no text-decoration; line 8 body copy color `#bac4d4`.
- `sources/site/assets/papers.css:85-86 (live identical)` — `#paperBody :is(a,button,summary) { color: var(--accent) }`; hover turns white at line 86; only hover rules add underline (papers.css:23,97; visits.css:43).
- `WCAG contrast calculation` — #bad5ff vs #bac4d4 = 1.177:1; #bad5ff vs #e0e4ec = 1.173:1; link vs page background #030305 = 13.786:1, so the defect is link-vs-surrounding-text distinguishability, not link-on-background contrast.

## Reproduction

Open https://sotaresearch.org/about.html and inspect the inline `catalogue` link; on a research page inspect `formalization notes`/crossrefs. At rest, links have no underline and only a 1.17-1.18:1 luminance difference from surrounding text; hover changes to white/underline.

## Expected vs actual

| | |
|---|---|
| **Expected** | Inline content links have a persistent non-color cue (underline or equivalent) distinguishable without hover. |
| **Actual** | Links rely on a 1.17-1.18:1 color difference and are only underlined on hover. |

## Proposed fix

Apply underline/underline-offset to inline content links only, e.g. `.notes .copy-block a`, `#paperBody a:not(.resources a):not(.declaration)`, `.related-item .jump`, crossrefs; keep navigation/card/icon links as designed. Alternatively give inline links a high-contrast underline or border.

## Acceptance criteria

- [ ] Every inline link inside article/notes prose is visually distinguishable from adjacent text without hover.
- [ ] Keyboard focus still shows the existing focus ring (site.css:22).
- [ ] Designated navigation, card title and icon links are not unintentionally altered.

## Notes / uncertainty

Individual link colors still have good contrast against the page background; the defect is specifically link-vs-surrounding-text distinguishability. Live assets match snapshot. Candidate cited pages.css live path, confirmed at line 4. Related accessibility issues ISSUE-050 (focus indicator) and ISSUE-052 (heading hierarchy) are separate APG/WCAG defects.
