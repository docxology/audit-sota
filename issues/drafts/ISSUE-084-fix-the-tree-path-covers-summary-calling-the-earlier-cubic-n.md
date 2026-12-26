---
id: ISSUE-084
title: "Fix the tree-path-covers summary calling the earlier cubic note 'subsequent'"
severity: minor
priority: P3
category: docs
labels: ["documentation", "metadata", "release-history"]
confidence: high
submit_ready: true
affected: ["README.md:275-276 (d4a06d4)", "https://sotaresearch.org/assets/results.js:843", "problems/tree-path-covers/README.md:15", "problems/tree-slides-not-quadratic/ (first added 99d5fe0, 2026-12-04)"]
source_finding_ids: ["XR-06", "XR-07"]
source_candidate_ids: ["W2-MATH-03"]
---

## Summary

The root README and site summary for tree-path-covers say the note links to the 'subsequent cubic bounds', but the cubic note tree-slides-not-quadratic was first added on 2026-12-04 (commit 99d5fe0), a week before tree-path-covers on 2026-12-11 (commit 13e636e). The record README itself calls it a companion note.

## Impact

The public summary reverses publication chronology, misstating which note came first to readers and citers.

## Evidence

- `README.md:276` — This note gives the canonical-cover construction and links to the subsequent cubic bounds.
- `https://sotaresearch.org/assets/results.js:843` — Same summary text: links to the subsequent cubic bounds.
- `problems/tree-path-covers/README.md:15` — A companion note of the same authors, with its own Lean project, proves the bound 18n^3 ... and cubic lower bounds ...
- `git first-added commits` — 99d5fe0 2026-12-04T17:06:13-08:00 Publish 50 new results (tree-slides-not-quadratic); 13e636e 2026-12-11T11:11:19-08:00 Prepare 89 mathematical results for publication (tree-path-covers).

## Reproduction

git clone https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results.git
cd continuable-intelligence-mathematical-results
sed -n '275,276p' README.md
git log --diff-filter=A --format='%h %cs %s' -- problems/tree-path-covers problems/tree-slides-not-quadratic
curl -s https://sotaresearch.org/assets/results.js | sed -n '843p'

## Expected vs actual

| | |
|---|---|
| **Expected** | Summary calls the cubic note a companion (or names it) without asserting it was published later. |
| **Actual** | Calls the 4 December 2026 cubic note 'subsequent' relative to the 11 December 2026 note. |

## Proposed fix

Replace 'subsequent cubic bounds' with 'companion cubic bounds' (or name tree-slides-not-quadratic) in README.md and regenerate results.js.

## Acceptance criteria

- [ ] README.md:276 and results.js no longer assert the wrong publication order.
- [ ] Record READMEs keep the companion-note reference.
