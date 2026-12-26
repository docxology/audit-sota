---
id: ISSUE-089
title: "Restore the nonnegativity and iff condition in the cone-filtrations-general summary"
severity: minor
priority: P3
category: statement-fidelity
labels: ["documentation", "statement-fidelity"]
confidence: high
submit_ready: true
affected: ["README.md:92", "problems/cone-filtrations-general/README.md:3,19", "https://sotaresearch.org/assets/results.js (cone-filtrations-general summary)", "commit d4a06d49ec8641a3e308f8447216cdc5d2685bb2"]
source_finding_ids: []
source_candidate_ids: ["FRESH-SUM-W2-02"]
---

## Summary

The root summary says a Gram form nonnegative on the real monomial variety "decomposes into a sum of squares and a Gram form supported on the retained monomials". Record Theorem 1(3) requires the residual symmetric matrix `B` to be supported on `M` and to satisfy `Q_B >= 0` on `W(M)(R)`, and states an iff characterization. The summary drops both the nonnegativity condition and the converse, so it no longer describes the cone characterization actually proved.

## Impact

The catalogue summary is a weaker one-way statement than the record's Theorem 1(3) and omits the nonnegativity requirement on the retained Gram form. It does not claim arbitrary `B` works, but it loses the proved iff criterion.

## Evidence

- `README.md:92` — "A Gram form nonnegative on the real monomial variety decomposes into a sum of squares and a Gram form supported on the retained monomials."
- `problems/cone-filtrations-general/README.md:3` — "a form has a Gram matrix nonnegative on the real points of the variety $W(M)$ if and only if it is a sum of squares of forms of degree $d$ plus the Gram form of a symmetric matrix supported on $M$ and nonnegative on those points."
- `problems/cone-filtrations-general/README.md:19` — Theorem 1(3): "$f\in C(M)$ if and only if $f=\sum_kh_k^2+\mathop{\mathrm{gram}}\nolimits B$ with forms $h_k$ of degree $d$ and $B$ symmetric, supported on $M$ and with $Q_B\ge0$ on $W(M)(\mathbb R)$."

## Reproduction

git clone https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results.git
cd continuable-intelligence-mathematical-results
git checkout d4a06d49ec8641a3e308f8447216cdc5d2685bb2
nl -ba README.md | sed -n '92p'
nl -ba problems/cone-filtrations-general/README.md | sed -n '3p;19p'

## Expected vs actual

| | |
|---|---|
| **Expected** | The summary states the iff characterization, including that the residual Gram form is supported on the retained monomials and nonnegative on the real points. |
| **Actual** | The summary mentions only a sum of squares plus a supported Gram form, omitting residual nonnegativity and the converse. |

## Proposed fix

Replace the first sentence of `README.md:92` (and regenerate the site summary) with: "A form has a Gram matrix nonnegative on the real monomial variety if and only if it is a sum of squares of forms of the same degree plus the Gram form of a symmetric matrix supported on the retained monomials and nonnegative on those points."

## Acceptance criteria

- [ ] Root README and public site summary state the iff characterization from Theorem 1(3).
- [ ] The residual Gram form is explicitly required to be nonnegative on the same real points.
- [ ] The record README and Lean files are unchanged.

## Notes / uncertainty

The existing root sentence is a true weaker consequence; the finding is the omitted residual condition and converse, not a false theorem.
