---
id: ISSUE-012
title: "Retain the 'precise form / stated by us' hedge in 68 catalogue summaries"
severity: medium
priority: P2
category: attribution
labels: ["documentation", "attribution"]
confidence: high
submit_ready: true
affected: ["data/statement_faithfulness.json precise_form_records (76 records; 68 summaries drop the hedge)", "README.md catalogue summaries", "data/catalogue.json summaries", "sources/site/assets/results.js summaries", "almost-periodic-cesaro", "bipyramid-fuglede", "block-jacobi-lieb-thirring", "commuting-dilation-lower-bound", "five-point-fuglede", "foguel-hankel-car-bound", "four-point-fuglede", "quantum-reset-speed-limit", "sector-three-by-three-excess", "sectorial-product-eigenvalues", "tetrablock-parrott-four-by-four", "varopoulos-quadratic-constant", "weyl-divisible-not-generated", "cone-filtrations-general", "matrix-moments-crossed-lines", "matrix-moments-least-rank", "barycenter-support-three", "gaussian-ridge-approximation", "hyperplane-cells-circumradius", "polyak-target-misspecification", "sinkhorn-uniform-contraction", "toeplitz-splitting-explicit", "two-column-equality", "adversarial-estimation-radius", "barrier-degree-margin", "drift-p-minimum-time", "g1-absolute-stability-interval", "laplacian-signed-forts", "pointwise-noise-multipliers", "rational-plateau-gap", "real-complex-output-feedback", "switched-lyapunov-pieces", "switched-lyapunov-ratio", "switched-minimal-generic", "switched-minimal-realization", "zames-falb-discrete-no-multiplier", "zames-falb-two-frequencies", "bcmp-k1-h1", "bcmp-k10-reset-uniformisation", "bcmp-k11-landing-ambiguity", "bcmp-k12-segment-coherence", "bcmp-k14-public-bound", "bcmp-k2-gs-memory", "bcmp-k3-theorem-r", "bcmp-k4-compressed-gs", "bcmp-k5-binary-simulation", "bcmp-k6-profile-tower", "bcmp-k7-hs-memory", "bcmp-k8-residual-index", "partition-polytope-diameter", "divisible-cptp-intrinsic-time", "isoholonomic-mixed-tightness", "kochen-specker-measure", "pauli-layer-t-count", "qubit-ppt-no-symmetric-extension", "stabilizer-rank-galois", "b3-liminf-limsup-block-law", "balanced-nyman-positive-gain", "harmonic-interval-region", "harmonic-interval-second-floor", "harmonic-interval-unit-fraction", "harmonic-interval-value-two", "lattice-irreducible-transference", "zaremba-two-seven-family", "lipsdp-exactness", "nuclear-bias-dimension", "nuclear-bias-pairs", "odd-coefficient-lehmer-constant"]
source_finding_ids: ["CR-12", "SF-04"]
source_candidate_ids: ["FRESH-CATALOGUE-DOCS-08"]
---

## Summary

Seventy-six records explicitly qualify their result as a 'precise form' or 'stated by us' in the README (76 contain 'precise form', 66 contain 'stated by us'). Only 8 catalogue summaries retain the qualification; the other 68 summaries in the root README and site present the statement as a flat result.

## Impact

Readers of the catalogue and root README cannot see which formulations are the authors' own restatements of source questions, creating a mismatch between the record README and the public summary layer.

## Evidence

- `grep scan of all 202 record READMEs` — 76 records contain 'precise form'; 66 contain 'stated by us'; 10 contain 'precise form that we state' with no overlap with 'stated by us'.
- `root README and site summary comparison` — Summaries retaining 'stated by us'/'precise form': kuramoto-four-cluster-saddle, qutrit-superactivation-certificate, aliquot-smooth-totients, b3-lower-limit, chowla-cosine-doubling, harmonic-interval-comparable, harmonic-interval-connected, totient-pair-omega (8). The remaining 68 are listed in affected.
- `problems/almost-periodic-cesaro/README.md:3 vs README.md summary` — README: 'We prove a precise form, stated by us, of the question...'; summary states the result without the hedge.
- `problems/adversarial-estimation-radius/README.md:3 vs README.md:213-214` — README: 'We prove a precise form, stated by us...'; summary states the exact Chebyshev radius without the hedge.

## Reproduction

```sh
git clone https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results.git
cd continuable-intelligence-mathematical-results
grep -rl 'stated by us' problems/*/README.md | wc -l
grep -rl 'precise form' problems/*/README.md | wc -l
grep -rl 'precise form that we state' problems/*/README.md | wc -l
# compare each record's line-3 hedge with its summary in README.md and the site's results.js:
grep -nE 'precise form|stated by us' README.md | head
curl -sSL https://sotaresearch.org/assets/results.js | grep -oE 'precise form|stated by us' | sort | uniq -c
```

## Expected vs actual

| | |
|---|---|
| **Expected** | Where a README says a statement is a precise form stated by the authors, the public summary retains a short attribution phrase (for example 'in a form stated by us') or the site displays a shared provenance note. |
| **Actual** | 68/76 summaries omit the hedge entirely; the summary layer flattens a self-stated reformulation into an unqualified theorem. |

## Proposed fix

Add a concise hedge to the 68 summaries (for example 'in a form stated by us') or include the qualification in the catalogue record/site metadata, using the 8 already-qualified summaries as templates. Add a consistency check between README hedge phrases and generated summaries.

## Acceptance criteria

- [ ] Each of the 68 summaries either includes the hedge or links to an explicit provenance note.
- [ ] The README, catalogue and site summaries agree on the qualification.
- [ ] A consistency check compares README hedge phrases with generated summaries.

## Notes / uncertainty

This is the summary-surface counterpart of the dropped-caveat issue in seven re-published records; the two are separate root causes and fixes. Not every summary needs a verbatim phrase, but the unexplained 8-kept/68-dropped split is the defect.
