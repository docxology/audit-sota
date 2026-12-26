---
id: ISSUE-046
title: "Fix cross-paper links in the Compare view so they open site pages, not GitHub"
severity: minor
priority: P3
category: site
labels: ["bug", "site"]
confidence: high
submit_ready: true
affected: ["https://sotaresearch.org/catalogue.html#result=g1-absolute-stability-interval&compare=kalman-discrete-period-three", "sources/site/assets/compare.js:55-62 (live hash 48da3cc2abfd30f8c8c64ca9a06c308e2ca20ff05e3938020df33c0f08102b92)", "sources/site/assets/publication.js:22-24", "sources/site/assets/papers.js (4 relative crossrefs: 2 rendered in Compare from g1-absolute-stability-interval result; 2 in g1-stability-and-zames-falb contribution not rendered by Compare)"]
source_finding_ids: []
source_candidate_ids: ["FRESH-SITE-FRONTEND-01"]
---

## Summary

In the Compare view, relative cross-paper links such as `[a paper](../other-result/)` are pre-rewritten to GitHub tree URLs before Publication.prose can convert them into internal research pages. Two current cross-references (both in g1-absolute-stability-interval's result field) therefore open GitHub instead of the corresponding site research pages; the same links work in the Result tab and on static research pages. Two further stored crossrefs in g1-stability-and-zames-falb's contribution field are not currently rendered by Compare.

## Impact

Readers comparing papers who click a cross-reference leave the site for a GitHub directory instead of the site's research page, breaking the reading path; the defect affects all current and future `../<id>/` crossrefs in Compare.

## Evidence

- `https://sotaresearch.org/assets/compare.js` lines 55-62 (sha256 48da3cc2abfd30f8c8c64ca9a06c308e2ca20ff05e3938020df33c0f08102b92) — render() replaces every markdown link target not starting with http(s) using new URL(path, source('problems/' + id + '/README.md')), converts trailing-slash blob URLs to GitHub tree URLs, then calls prose().
- `https://sotaresearch.org/assets/publication.js` lines 22-24 (sha256 a18f2be7142b7cea44c2f90a7f9067484fc6efec36af64b3a001f71479fbc927) — prose() has dedicated crossref handling for `^\.\.\/([\w-]+)\/$` producing `<a class="crossref" data-follow="<id>" href="research/<id>/index.html">`; bypassed when compare.js pre-rewrites the target.
- `https://sotaresearch.org/assets/papers.js` (sha256 5df0a7bb3971de6ac339763729663767eb1119a76671d36a77ad839f184c402d) — Four relative crossrefs: g1-stability-and-zames-falb -> g1-absolute-stability-interval and kalman-discrete-period-three; g1-absolute-stability-interval -> kalman-discrete-period-three and zames-falb-discrete-no-multiplier.
- `Live asset check (2026-12-25)` — live compare.js and publication.js hashes equal the values above.

## Reproduction

Open https://sotaresearch.org/catalogue.html#result=g1-absolute-stability-interval&compare=kalman-discrete-period-three; in the Compare columns (Results or Full statement) the two `../<id>/` links point to github.com/.../tree/fa9259a13ae1a2f902e2bbe50e4909ff180f4154/problems/<id>/ rather than sotaresearch.org/research/<id>/. Compare with the same links in the Result tab or static research pages, where they resolve internally.

## Expected vs actual

| | |
|---|---|
| **Expected** | Cross-paper references in Compare resolve to site research pages (or internal follow links), consistent with the Result tab and static research pages. |
| **Actual** | Cross-paper references are rewritten to external GitHub tree URLs and open a new tab. |

## Proposed fix

In compare.js render(), skip the GitHub rewrite for targets matching `^\.\./[\w-]+/$` and let Publication.prose handle them (or explicitly rewrite them to `research/<id>/index.html`). Preserve local links such as `lean/README.md` pointing to the pinned GitHub commit.

## Acceptance criteria

- [ ] All cross-paper references rendered in the Compare view resolve to https://sotaresearch.org/research/<id>/.
- [ ] Existing local PDF/README links in Compare still resolve to the pinned GitHub commit.
- [ ] No conflicting link rewriting between compare.js and publication.js.

## Notes / uncertainty

Low-frequency edge (4 current crossrefs) but a reproducible code defect. Live compare.js and publication.js hashes (2026-12-25) match the values recorded above.
