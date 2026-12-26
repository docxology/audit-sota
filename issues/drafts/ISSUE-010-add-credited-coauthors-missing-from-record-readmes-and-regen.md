---
id: ISSUE-010
title: "Add credited coauthors missing from record READMEs and regenerate the 169-name author index"
severity: medium
priority: P2
category: attribution
labels: ["attribution", "documentation", "metadata", "bug"]
confidence: high
submit_ready: true
affected: ["README.md:154-155,163-164,481", "sources/site/assets/papers.js", "sources/site/assets/results.js", "sources/site/invitation.html", "orthonormal-bases-sharpness", "pair-mortality-rational-parameters", "switched-minimal-realization", "tree-slides-not-quadratic", "exact-detours", "two-moves-on-bipartite-polytopes", "alternating-projections-quadratic", "barycenter-support-three", "borcea-one-variance-degree-four", "dominated-competitive-spectral-radius", "e8-classical-bound", "lieb-thirring-sum-three", "qubit-ppt-no-symmetric-extension", "qutrit-superactivation-certificate", "rational-plateau-gap", "root-lines-grothendieck", "spider-path-covers", "tree-path-covers", "zames-falb-discrete-no-multiplier", "zames-falb-two-frequencies"]
source_finding_ids: ["CI-04", "SE-09"]
source_candidate_ids: ["FRESH-CATALOGUE-DOCS-11", "FRESH-CITATIONS-01"]
---

## Summary

The author/evidence map credits names that are missing from the corresponding record READMEs or omits coauthors of the evidence papers. Twelve (record, author) assignments across six records name authors (e.g. T. Zhang, M. Branicky, O. Bournez, M. Engelaar, A. Suzuki, and coauthors of Cardinal et al.) who do not appear anywhere in the record README; separately, 20 (record, author) pairs across 14 records credit an author who is named in the README or is an author of a linked evidence paper but is absent from that record's author list in the site's 169-name index. In lieb-thirring-sum-three the evidence URL arXiv:2203.06051v1 (Lukas Schimmer, sole author) is keyed under E. H. Lieb.

## Impact

Attribution is incomplete and inconsistent between the author index, the note PDFs and the record READMEs. Credited question-posers or earlier-result authors are omitted, and one evidence paper is keyed to the wrong author, misleading readers who use the index to trace provenance.

## Evidence

- `https://sotaresearch.org/assets/papers.js (paperData.evidence) vs record README word-boundary check` — 12 (record, author) assignments with a credited evidence author absent from the record README: orthonormal-bases-sharpness: G. Ge, T. Zhang; pair-mortality-rational-parameters: M. Branicky, O. Bournez; switched-minimal-realization: M. Engelaar; tree-slides-not-quadratic: A. Suzuki; exact-detours: A. Suzuki; two-moves-on-bipartite-polytopes: A. Suzuki, K. Mann, T. Suzuki, X. Zhou, Y. Tamura. (D. A. Hoang appears in exact-detours README.md:11 and is not in this list.)
- `pdftotext problems/pair-mortality-rational-parameters/pair-mortality-rational-parameters.pdf vs README.md:3-11` — PDF mentions 'Bournez and Branicky [1, Section 1.1]' and 'Problem 14'; current README never names them.
- `pdftotext problems/orthonormal-bases-sharpness/orthonormal-bases-sharpness.pdf vs README.md:3` — PDF: 'Zhang and Ge ask [6, Problem 1]' and cites arXiv:2401.15571; README mentions only Gribonval and Nielsen and does not link 2401.15571.
- `problems/two-moves-on-bipartite-polytopes/*.pdf vs README.md:3` — Reference [1] lists J. Cardinal, K. Mann, A. Suzuki, T. Suzuki, Y. Tamura, X. Zhou; README says 'Cardinal and coauthors'.
- `https://sotaresearch.org/assets/results.js authors map and https://sotaresearch.org/invitation.html` — 169 author keys and 368 record assignments; missing names include Ethan Anderes, Jacob Miller, Jonathan M. Borwein, Sebastian Pokutta, Lukas Schimmer, Jon Yard, Maris Ozols and Tsuyoshi Yagita; 17 missing names appear nowhere in the index.
- `arXiv metadata for evidence papers (1507.07218, 1006.2117v2, 2409.03739v4, 2203.06051v1, 2505.22468, 1010.5167v2, 1305.0848v2, 0807.4935v2, 1911.03026v2)` — Evidence-paper author lists include coauthors missing from the record's author list; 2203.06051v1 is sole-authored by Lukas Schimmer.
- `catalogueData.authors vs record README arXiv citations` — 70/202 records have no credited author; 55 of those cite arXiv (52 via an arXiv URL in README, including 49 /abs/ and 3 /html/, plus 3 text-only arXiv IDs).

## Reproduction

```sh
git clone https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results.git
cd continuable-intelligence-mathematical-results
pdftotext problems/pair-mortality-rational-parameters/pair-mortality-rational-parameters.pdf - | grep -nE 'Bournez|Branicky|Problem 14'
pdftotext problems/orthonormal-bases-sharpness/orthonormal-bases-sharpness.pdf - | grep -nE 'Zhang|Ge|2401.15571'
pdftotext problems/two-moves-on-bipartite-polytopes/two-moves-on-bipartite-polytopes.pdf - | grep -n 'Cardinal'
curl -sSL https://sotaresearch.org/assets/papers.js -o /tmp/papers.js
curl -sSL https://sotaresearch.org/assets/results.js -o /tmp/results.js
curl -sSL https://sotaresearch.org/invitation.html | grep -c 'related result'
```

Compare the six record READMEs with the author keys in `paperData.evidence` and `catalogueData.authors`; fetch arXiv metadata for `id_list=1507.07218,1006.2117,2409.03739,2203.06051,2505.22468,1010.5167,1305.0848,0807.4935,1911.03026` from `https://export.arxiv.org/api/query` and count records absent from every author assignment.

## Expected vs actual

| | |
|---|---|
| **Expected** | Every author credited in a record README or in an evidence paper is represented in the author index for that record; question-posers are distinguished from earlier-result authors; evidence URLs are keyed under authors of that paper; coverage of uncredited records is documented. |
| **Actual** | 12 credited authors are absent from six READMEs, 20 coauthor pairs across 14 records are absent from their records' author lists in the site index, one evidence paper is keyed under the wrong author, and 70 records lack credited authors (55 arXiv-citing). |

## Proposed fix

Add the missing author names/links to the six READMEs (for pair-mortality restore the Problem 14/Bournez-Branicky attribution; for orthonormal-bases-sharpness add Zhang and Ge/2401.15571; for two-moves name the full author list). Regenerate the author/evidence map from evidence-paper metadata or README credits; replace the E. H. Lieb key for 2203.06051v1 with Lukas Schimmer (or change the URL/label to Lieb's originator paper and add Schimmer); rebuild results.js and invitation.html. Document the 70 uncredited records (55 arXiv-citing) on the invitation page.

## Acceptance criteria

- [ ] All missing (record, author) pairs for the 12 README omissions and the 20 index omissions are present in the READMEs and in catalogueData.authors/invitation.html with consistent counts.
- [ ] No evidence URL is keyed under an author absent from that paper's metadata, or an originator mapping is explicitly documented.
- [ ] Pair-mortality-rational-parameters README restores the Bournez-Branicky/Problem 14 attribution and orthonormal-bases-sharpness links Zhang-Ge/arXiv:2401.15571.
- [ ] The invitation/author-index coverage caveat reflects 70 uncredited records, 55 arXiv-citing, with the counting definition stated.

## Notes / uncertainty

Combines related attribution findings. Some author-index credits are earlier-result authors rather than question posers, so maintainers may separate roles rather than only add text. The coverage figures are 55 uncredited arXiv-citing records and 70 uncredited records in total. A separate site-map question concerns which evidence entries belong in the site map, not only missing names.
