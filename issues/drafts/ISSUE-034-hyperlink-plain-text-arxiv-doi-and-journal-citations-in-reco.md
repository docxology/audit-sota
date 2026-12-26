---
id: ISSUE-034
title: "Hyperlink plain-text arXiv, DOI and journal citations in record READMEs"
severity: minor
priority: P3
category: citations
labels: ["documentation", "citations"]
confidence: high
submit_ready: true
affected: ["binary-rota-basis-ranks-four-five (zero http links)", "hadwiger-matching-reduction-plane-seven (zero http links)", "hamiltonian-cayley-p-times-two (zero http links)", "39 records with bare arXiv/DOI/journal references (full list in FRESH-CITATIONS-03 affected): affine-recovery-gap, atomic-dual-ternary-sextics, b3-liminf-limsup-block-law, bcmp-k10-reset-uniformisation, bcmp-k11-landing-ambiguity, bcmp-k8-residual-index, binary-tree-minors-in-bipartite-doubles, cell-gramian-output-control, chebyshev-center-regularization, chowla-cosine-doubling, depolarizing-threshold-bracket, dominated-competitive-spectral-radius, e8-classical-bound, exact-mass-closure, exact-query-all-gaps, frozen-semigroup-products, graph-complement-nu, harmonic-interval-value-two-count, inexact-gradient-worst-case, lieb-thirring-sum-three, low-rank-kalman-bucy, metzler-reachable-reduction, mub-ten-six-parity-classes, odd-coefficient-lehmer-constant, oja-subspace-tracking, passive-projection-products, positive-realization-order, sector-three-by-three-excess, sector-two-by-two-constant, sectorial-product-eigenvalues, thrackle-pattern-laws-even-eight, tree-cover-degeneracy, tridisc-tetrablock-least-size-three, witte-pgroup-hamiltonian, zaremba-bound-five-powers-of-seven, zaremba-two-seven-family, plus the three zero-link records above"]
source_finding_ids: ["CP-06"]
source_candidate_ids: ["FRESH-CITATIONS-03"]
---

## Summary

Three READMEs contain no http(s) links at all: their references are bare arXiv IDs, bare DOIs or journal strings, so readers cannot resolve them without copying identifiers by hand. Across the corpus the same pattern appears in 42 bare arXiv-ID mentions (23 records), 12 bare DOI mentions (5 records) and 29 journal/volume/year references without an identifier (18 records), plus unlinked secondary references such as 'a later report' in orthonormal-bases-sharpness:3.

## Impact

Readers must manually resolve identifiers to check sources; links are missing in three records and plain-text citations remain across 39 records.

## Evidence

- `grep -c 'http' problems/{binary-rota-basis-ranks-four-five,hadwiger-matching-reduction-plane-seven,hamiltonian-cayley-p-times-two}/README.md` — 0, 0, 0 (line counts 81, 172, 146).
- `problems/binary-rota-basis-ranks-four-five/README.md:3,20,48,69` — Cites 'E. Ercan (arXiv:2612.11136v1)', 'Zenodo 10.5281/zenodo.24865975', '10.5281/zenodo.25128724', 'M. Kuehn, arXiv:2612.13854v1', 'R. Rado, Quart. J. Math. Oxford 13 (1942)' as plain text; no URL in file.
- `problems/hadwiger-matching-reduction-plane-seven/README.md:8,158-160` — Bare 'arXiv:1804.02385' and journal references with years but no links; zero http URLs.
- `problems/hamiltonian-cayley-p-times-two/README.md:7,29-30,130-135` — Bare arXiv IDs 1111.6216, 1009.5795, 2611.13415, 2607.14440 and credits list with no hyperlinks.
- `regex scan across all 202 READMEs (strip markdown links and code first)` — 42 bare arXiv:ID mentions in 23 records; 12 bare DOI mentions in 5 records (binary-rota-basis-ranks-four-five, depolarizing-threshold-bracket, exact-query-all-gaps, inexact-gradient-worst-case, zaremba-bound-five-powers-of-seven); 29 journal/volume/year strings in 18 records; union 39 records; 3 zero-link records.
- `problems/orthonormal-bases-sharpness/README.md:3` — Quotes 'it is not known in general when the estimate is sharp' attributed only to 'a later report' with no title/link.

## Reproduction

```sh
git clone https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results.git
cd continuable-intelligence-mathematical-results
grep -c 'http' problems/{binary-rota-basis-ranks-four-five,hadwiger-matching-reduction-plane-seven,hamiltonian-cayley-p-times-two}/README.md
# strip markdown links and code fences, then scan all problems/*/README.md for bare arXiv:ID, DOI, and journal-year strings
```

## Expected vs actual

| | |
|---|---|
| **Expected** | Every cited arXiv ID, DOI and journal reference is a markdown link or has a DOI/URL identifier; quoted secondary sources identify the report/paper quoted. |
| **Actual** | Three READMEs have no links at all; 42 bare arXiv IDs in 23 records, 12 bare DOIs in 5 records and 29 unlinked journal references in 18 records remain plain text. |

## Proposed fix

Convert bare arXiv IDs and DOIs to https://arxiv.org/abs/<id> and https://doi.org/<doi> links; add DOI/URLs to journal references where available; identify the Gribonval-Nielsen report DOI in orthonormal-bases-sharpness:3. Start with the three zero-link READMEs.

## Acceptance criteria

- [ ] The three zero-link READMEs contain hyperlinks for their cited sources.
- [ ] Corpus scan finds no bare arXiv:ID or DOI outside markdown links, or remaining plain-text references are explicitly justified.
- [ ] The unnamed 'later report' quotation is identified with a DOI/URL.

## Notes / uncertainty

Overlaps an earlier finding on text-only journal references; this scan also finds three zero-link records and bare arXiv/DOI identifiers. Journal-ref regex is conservative; counts may grow with a broader parser. Underlying source identifiers are unaffected.
