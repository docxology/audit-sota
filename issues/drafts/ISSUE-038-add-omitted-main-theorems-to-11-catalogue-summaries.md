---
id: ISSUE-038
title: "Add omitted main theorems to 11 catalogue summaries"
severity: minor
priority: P3
category: docs
labels: ["documentation"]
confidence: high
submit_ready: true
affected: ["lieb-thirring-sum-three", "barrier-degree-margin", "depolarizing-threshold-bracket", "exact-query-all-gaps", "harmonic-interval-value-two-count", "harmonic-interval-value-two", "borcea-one-variance-degree-four", "gaussian-ridge-approximation", "hadwiger-matching-reduction-plane-seven", "mub-ten-six-parity-classes", "harmonic-interval-second-floor"]
source_finding_ids: []
source_candidate_ids: ["FRESH-CATALOGUE-DOCS-10"]
---

## Summary

For 11 records the catalogue/root summary states only part of the main result in the record README Result section. Examples: lieb-thirring-sum-three omits Theorem 1 (KI(N) for every N implies Σ(V) ≤ L∫V^{5/2}); barrier-degree-margin omits Theorems 2 and 3; depolarizing-threshold-bracket omits Theorem 1 and the title bracket 8/100 ≤ p_th ≤ 1/4; hadwiger-matching-reduction-plane-seven omits most plane/graph results; mub-ten-six-parity-classes omits the N(d) ≥ 3 construction and parity laws.

## Impact

Readers relying on the catalogue summary may miss a central quantitative claim or theorem. Selection is editorial, so impact is moderate and some summaries may intentionally be highlights.

## Evidence

- Comparison of all 202 root README summaries (mirrored in the site catalogue) against the record README Result sections: the summaries are editorial excerpts, and for each of the 11 listed records at least one numbered theorem in the record Result section is absent. Records with no `## Result` section use a condensed result paragraph instead.
- `README.md:324-325 vs problems/depolarizing-threshold-bracket/README.md:19` — Summary gives the kappa/Bloch noise conditions and the Proposition 10 no-recovery result for p<1/4, but omits Theorem 1: capacity of D_p is positive for p∈[0,8/100] and zero for p∈[1/4,1]. The record title names the bracket 8/100 ≤ p_th ≤ 1/4.
- `README.md:28-29 vs problems/lieb-thirring-sum-three/README.md:19` — Summary gives two consequences but omits Theorem 1 about KI(N) for every N implying Σ(V) ≤ L∫V^{5/2}.
- `README.md:173-174 vs problems/barrier-degree-margin/README.md:15,21,23` — Summary gives only Theorem 1 quantitative bounds; omits Theorem 2 (finite-dimensional spaces cannot separate) and Theorem 3 (λ irrational iff no polynomial separates for all small δ).
- `README.md:263-264 vs problems/hadwiger-matching-reduction-plane-seven/README.md:38-82` — Summary covers only the connected-matching and palette-transport endpoints, omitting most of the graph and plane theorems in the Result list.
- `README.md:328-329 vs problems/mub-ten-six-parity-classes/README.md:24-34` — Summary gives the three-basis field exclusions but omits the Theorem 1 construction with N(d) ≥ 3 in dimensions six and ten and the parity laws.

## Reproduction

```sh
git clone --quiet https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results.git
cd continuable-intelligence-mathematical-results
git checkout --quiet d4a06d49ec8641a3e308f8447216cdc5d2685bb2
for id in lieb-thirring-sum-three barrier-degree-margin depolarizing-threshold-bracket exact-query-all-gaps harmonic-interval-value-two-count harmonic-interval-value-two borcea-one-variance-degree-four gaussian-ridge-approximation hadwiger-matching-reduction-plane-seven mub-ten-six-parity-classes harmonic-interval-second-floor; do
  echo "=== $id"
  grep -n -A2 "problems/$id/)" README.md | head -3
  grep -nE '^(\*\*|[0-9]+\. \*\*)(Theorem|Corollary|Proposition)' problems/$id/README.md | head -12
done
```

The site catalogue `catalogueData.records` at https://sotaresearch.org/assets/results.js carries the same summaries as the root README.

## Expected vs actual

| | |
|---|---|
| **Expected** | Each catalogue summary covers the principal theorem(s) of the record, or explicitly says it is a selection; no central quantitative claim appears only in the full note. |
| **Actual** | 11 summaries omit one or more main theorems, including a theorem named in the record's title (depolarizing threshold bracket). |

## Proposed fix

Revise the 11 summaries (and regenerate root README/results.js) to include the omitted main theorem(s), or add a 'highlights' marker if selection is intentional. Add a review checklist comparing summaries against bold Theorem/Corollary headers.

## Acceptance criteria

- [ ] Each affected summary states the main theorem(s) or explicitly notes that it is a selection.
- [ ] Root README and results.js summaries are regenerated consistently.
- [ ] No summary contradicts the record README Result.

## Notes / uncertainty

Editorial selection; severity minor. The 11 are those where a theorem central to the record or title is absent. The 36 records with no `## Result` section use a condensed result paragraph instead; no numeric drift was found in the earlier catalogue check.
