---
id: ISSUE-033
title: "Align the site author-evidence map with README citations (32 links; 7 author pairs absent from README)"
severity: minor
priority: P3
category: attribution
labels: ["attribution", "documentation", "metadata", "bug"]
confidence: high
submit_ready: false
affected: ["sources/site/assets/papers.js", "sources/site/assets/results.js", "32 (author, record) evidence links across 23 records: b3-lower-limit, copositive-hierarchy-strictness, exact-detours, five-point-fuglede, four-point-fuglede, graph-complement-nu, hamiltonian-cayley-p-times-two, harmonic-interval-connected, kalman-discrete-period-three, orthonormal-bases-dimensions, orthonormal-bases-sharpness, orthonormal-bases-spark, pair-mortality-rational-parameters, small-maximal-sidon-sets, spider-path-covers, switched-minimal-realization, switched-observability-conjecture, tetrablock-parrott-four-by-four, totient-pair-omega, tree-cover-degeneracy, tree-path-covers, tree-slides-not-quadratic, zames-falb-discrete-no-multiplier", "7 author-record pairs absent from both README and linked papers: pair-mortality-rational-parameters (O. Bournez, M. Branicky), switched-minimal-realization (M. Engelaar), orthonormal-bases-sharpness (G. Ge, T. Zhang), tree-slides-not-quadratic and exact-detours (A. Suzuki)"]
source_finding_ids: []
source_candidate_ids: ["FRESH-CITATIONS-02"]
---

## Summary

The site's author→record evidence map includes 32 (author, record) evidence links across 23 records whose URL does not occur anywhere in the corresponding README's links. Seven of these credits also name an author who is absent from the README and from any paper linked there: O. Bournez and M. Branicky (pair-mortality-rational-parameters), M. Engelaar (switched-minimal-realization), G. Ge and T. Zhang (orthonormal-bases-sharpness), and A. Suzuki (tree-slides-not-quadratic and exact-detours).

## Impact

The site author index credits authors and evidence URLs that a reader cannot find from the record README, and some authors are absent from the README entirely. This creates two inconsistent provenance surfaces.

## Evidence

- `sources/site/assets/papers.js paperData.evidence vs markdown links in problems/<id>/README.md` — 32 (author, record) entries whose evidence URL is not linked in that README across 23 records.
- `problems/pair-mortality-rational-parameters/README.md:1-93` — No link to the Bournez-Branicky chapter and grep -ci 'Bournez|Branicky|Problem 14' returns 0; the README links only Cassaigne et al. (arXiv:1404.0644v3) and Quartz et al. (arXiv:2611.06562v1) at line 11. Extra site evidence URL: https://www.lix.polytechnique.fr/~bournez/load/Chapitre-Mortality.pdf.
- `problems/switched-minimal-realization/README.md:3` — Only the Hossain-Trenn DOI; the site evidence cites Engelaar's thesis https://fse.studenttheses.ub.rug.nl/25519/.
- `problems/orthonormal-bases-sharpness/README.md:3` — Only HAL and 2109.07782 links; site evidence cites https://arxiv.org/abs/2401.15571 and names Ge/Zhang; grep for surnames returns 0.
- `problems/tree-slides-not-quadratic/README.md:3 and problems/exact-detours/README.md:11` — Only 2610.31261 links; site evidence cites arXiv:1911.03026v2 (A. Suzuki) absent from the READMEs.

## Reproduction

Load paperData.evidence from sources/site/assets/papers.js and markdown link URLs from problems/<id>/README.md; report evidence URLs absent from README; then check whether the author surname appears in README text.

## Expected vs actual

| | |
|---|---|
| **Expected** | Author-index evidence links either appear in the corresponding README as citations, or the site evidence map distinguishes external/upstream evidence from README citations and the author index does not attribute authors absent from the README. |
| **Actual** | 32 evidence links across 23 records are absent from READMEs; in 7 pairs across 5 records the credited author is not named in the README at all. |

## Proposed fix

Decide the intended contract for evidence: if it should mirror README citations, rebuild it from README links and remove/re-source uncited entries; if upstream evidence is intentional, add the source citations/named authors to the READMEs (Bournez-Branicky chapter; Engelaar thesis; Zhang-Ge arXiv:2401.15571; Hoang-Suzuki-Yagita arXiv:1911.03026v2) and document that the site evidence is broader than the READMEs.

## Acceptance criteria

- [ ] Every author/evidence entry in papers.js is either linked in that record's README or clearly documented as an upstream source.
- [ ] The 7 author-record pairs absent from both README and linked papers are resolved (citation added or author entry removed).

## Notes / uncertainty

Needs maintainer confirmation of the evidence-vs-README contract; submit_ready=false. Some absent evidence URLs are legitimate upstream sources not repeated in the README (forum comments, author-hosted slides/PDF, internal page). The 7 pairs absent from READMEs are the clearest items. Related to ISSUE-010 (missing author names/index generation) but distinct: ISSUE-010 is missing coauthors from credited papers, while this issue is the source-link contract between site evidence and README citations.
