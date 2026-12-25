---
id: ISSUE-032
title: "Identify or qualify the unnamed 'list of open problems' cited by 50 READMEs"
severity: minor
priority: P3
category: attribution
labels: ["documentation", "attribution"]
confidence: high
submit_ready: false
affected: ["50 problems/*/README.md line 3 occurrences: aliquot-smooth-totients:3, almost-periodic-cesaro:3, arborescence-packing-distances:3, b3-lower-limit:3, barrier-degree-margin:3, bipartite-three-moves:3, bipyramid-fuglede:3, block-jacobi-lieb-thirring:3, commuting-dilation-lower-bound:3, cyclic-sign-ppt-squared-four:3, drift-p-minimum-time:3, five-point-fuglede:3, foguel-hankel-car-bound:3, four-point-fuglede:3, harmonic-interval-connected:3, harmonic-interval-region:3, harmonic-interval-second-floor:3, harmonic-interval-unit-fraction:3, isoholonomic-mixed-tightness:3, kalman-discrete-period-three:3, kochen-specker-measure:3, laplacian-signed-forts:3, lattice-irreducible-transference:3, matrix-moments-crossed-lines:3, matrix-moments-least-rank:3, path-cover-route-search:3, pauli-layer-t-count:3, pentablock-rational-dilation:3, pointwise-noise-multipliers:3, polyak-target-misspecification:3, quantum-reset-speed-limit:3, qubit-mub-blocks:3, qubit-mub-incompatibility:3, qutrit-superactivation-certificate:3, real-complex-output-feedback:3, sector-three-by-three-excess:3, sector-two-by-two-constant:3, sectorial-product-eigenvalues:3, sinkhorn-uniform-contraction:3, spider-path-covers:3, switched-lyapunov-pieces:3, switched-lyapunov-ratio:3, switched-minimal-generic:3, switched-minimal-realization:3, tree-path-covers:3, tree-slides-not-quadratic:3, varopoulos-quadratic-constant:3, weyl-divisible-not-generated:3, witsenhausen-cheap-control-rate:3, zames-falb-two-frequencies:3"]
source_finding_ids: []
source_candidate_ids: ["FRESH-CITATIONS-07"]
---

## Summary

Fifty READMEs state that the problem 'comes from a list of open problems drawn from the research literature' (one says 'a list of 100 open problems') without identifying, linking or dating that list. In many records the README names the originating paper/author for the specific question, but the selection process/provenance remains an unnamed, unlinked prior artifact; with a 300-character adjacency window 18 records have no identifier near the phrase.

## Impact

Readers cannot trace how the problem was selected or verify the claimed provenance; the specification of an external list is incomplete across 50 records.

## Evidence

- `regex 'list of (?:[\w-]+ )?open problems|open problems drawn|list of 100 open' over problems/*/README.md` — 50 matching records, all at line 3; examples almost-periodic-cesaro:3, barrier-degree-margin:3, switched-minimal-realization:3, kalman-discrete-period-three:3.
- `problems/almost-periodic-cesaro/README.md:3` — 'The problem comes from a list of open problems drawn from the research literature; we know of no source that asks for the second theorem.' Only external link is arXiv:2204.13411v1.
- `problems/kalman-discrete-period-three/README.md:3` — 'The problem comes from a list of 100 open problems drawn from the research literature...' Links only Kharitenko 2607.23599 and Seiler-Carrasco 2009.02468.
- `grep across READMEs and site sources for the list` — No definition, title, URL or owner of the list appears anywhere in the repository.

## Reproduction

grep -rn 'list of .*open problems\|open problems drawn' problems/*/README.md; inspect the sentence and all links in each record for an identifier.

## Expected vs actual

| | |
|---|---|
| **Expected** | Either the open-problem list is named and linked in each README (or the root README), or the provenance statement states that the list is internal/unpublished and does not imply an external citable source. |
| **Actual** | The list is unnamed and unlinked in all 50 READMEs; the repository contains no definition or link for it. |

## Proposed fix

Add the list's identity (owner, title, date, URL if public) to the root README and/or the records, or reword the sentence to 'selected from an internal list of open problems' if it is not public. Keep the specific source citation where already present.

## Acceptance criteria

- [ ] Every occurrence of the phrase identifies the list or explicitly states that it is internal/unpublished.
- [ ] No unnamed 'list of open problems' remains in READMEs.

## Notes / uncertainty

Needs maintainer information about what the list actually is; submit_ready=false. All 50 record:line pairs are now enumerated (previously 26 examples only); 18 have no identifier within 300 characters of the phrase under a stated window, but none link the list itself.
