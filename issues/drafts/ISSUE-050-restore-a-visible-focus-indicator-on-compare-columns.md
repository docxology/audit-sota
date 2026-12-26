---
id: ISSUE-050
title: "Restore a visible focus indicator on compare columns"
severity: minor
priority: P3
category: site
labels: ["accessibility", "site"]
confidence: high
submit_ready: true
affected: ["https://sotaresearch.org/catalogue.html#result=g1-absolute-stability-interval&compare=kalman-discrete-period-three", "sources/site/assets/compare.css:41", "sources/site/assets/compare.js:78-82", "sources/site/assets/site.css:22 (global :focus-visible)"]
source_finding_ids: []
source_candidate_ids: ["FRESH-SITE-FRONTEND-08"]
---

## Summary

The Compare view's Jump to paper A/B buttons call `column.focus()`, but CSS explicitly removes the outline on `.cmp-column:focus`. Keyboard users who jump to a column see no focus indicator, violating WCAG 2.4.7.

## Impact

Keyboard and low-vision users using the Compare view cannot see where focus moved after activating Jump to paper A/B, making the comparison control disorienting and failing visible-focus expectations.

## Evidence

- `https://sotaresearch.org/assets/compare.js` lines 78-82 (sha256 48da3cc2abfd30f8c8c64ca9a06c308e2ca20ff05e3938020df33c0f08102b92) — jump(index) scrolls then calls `column.focus({preventScroll:true})` on the `.cmp-column` section.
- `https://sotaresearch.org/assets/compare.css` line 41 (sha256 90e16ac182e9640c781908855eb261aff8422b7b49ae6be96d024a2db6fbad95) — `.cmp-column:focus { outline: none }` overrides the global `:focus-visible { outline: 2px solid var(--accent); outline-offset: 5px }` at site.css line 22.
- `Live asset check (2026-12-25)` — live compare.js and compare.css hashes equal the values above.

## Reproduction

Open the affected catalogue comparison URL; press Tab to the 'Jump to paper A' button and Enter. Focus moves to column A but no focus ring is visible; computed outline is none.

## Expected vs actual

| | |
|---|---|
| **Expected** | The focused column has a visible focus indicator, or focus moves to a focusable heading/link inside it. |
| **Actual** | Outline is removed by `.cmp-column:focus { outline: none }`. |

## Proposed fix

Remove `.cmp-column:focus { outline: none }` or replace it with a visible :focus-visible outline on the column. If programmatic focus on a noninteractive region should not show a ring, focus the column heading (cmp-paper-0/1) instead and style it.

## Acceptance criteria

- [ ] Jump to paper A/B leaves a visible focus ring on the resolved column or heading.
- [ ] No regression to the comparison layout or scroll behavior.

## Notes / uncertainty

Minor; affects the comparison dialog only. Live compare.css/js match the hashes above. Related accessibility issues (link cues and heading hierarchy) are tracked separately.
