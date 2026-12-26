---
id: ISSUE-086
title: "Restore 'positive' in the sectorial-product-eigenvalues summary: no upper constant and no positive lower constant"
severity: minor
priority: P3
category: statement-fidelity
labels: ["documentation", "statement-fidelity"]
confidence: high
submit_ready: true
affected: ["README.md:51", "https://sotaresearch.org/assets/results.js (sectorial-product-eigenvalues summary)", "problems/sectorial-product-eigenvalues/README.md:3,7,16", "commit d4a06d49ec8641a3e308f8447216cdc5d2685bb2"]
source_finding_ids: []
source_candidate_ids: ["DEEP-SUM-02"]
---

## Summary

The root/site summary says products of the k largest singular values, 1 <= k < n, 'admit no constant in either direction once one angle is positive.' The record's Theorem (vi) at README.md:16 states precisely: if alpha > 0 or beta > 0, then Q_k has no upper constant and no positive lower constant. The summary drops 'positive' on the lower constant, asserting a stronger and literally false claim: because Q_k(AB) and Q_k(Re A Re B) are nonnegative, c=0 (and every negative c) is always an admissible lower constant under the real-constant definition at README.md:7.

## Impact

Careful readers see a trivially false lower-constant statement; the summary should match the precise theorem and the intended 'not comparable up to positive constants' meaning.

## Evidence

- `README.md:51` — 'Products of the k largest singular values, 1 <= k < n, admit no constant in either direction once one angle is positive.'
- `problems/sectorial-product-eigenvalues/README.md:7,16` — Line 7 defines upper and lower constants over real c; Theorem (vi) says if alpha > 0 or beta > 0, Q_k has no upper constant and no positive lower constant.
- `https://sotaresearch.org/assets/results.js` — The live public summary contains the identical wording 'admit no constant in either direction once one angle is positive'.

## Reproduction

RAW=https://raw.githubusercontent.com/continuable-intelligence/continuable-intelligence-mathematical-results/d4a06d49ec8641a3e308f8447216cdc5d2685bb2; curl -sL "$RAW/README.md" | nl -ba | sed -n '51p'; curl -sL "$RAW/problems/sectorial-product-eigenvalues/README.md" | nl -ba | sed -n '3p;7p;16p'; curl -sL https://sotaresearch.org/assets/results.js | grep -o 'admit no constant in either direction once one angle is positive' | head -1

## Expected vs actual

| | |
|---|---|
| **Expected** | Root README and public site summary should state: Q_k has no upper constant and no positive lower constant once one angle is positive (equivalently no positive constant in either direction). |
| **Actual** | The summary says Q_k admits no constant in either direction, dropping 'positive' and thus claiming no lower constant at all even though c=0 is always valid. |

## Proposed fix

Replace the final sentence in README.md:51 and the generated site summary with 'Products of the k largest singular values, 1 <= k < n, admit no upper constant and no positive lower constant once one angle is positive.' Optionally align the informal line 3 shorthand; ask maintainers to regenerate the public site summary/PDF. No Lean changes needed.

## Acceptance criteria

- [ ] Root README and public site summary for sectorial-product-eigenvalues use 'no upper constant and no positive lower constant' (or 'no positive constant in either direction').
- [ ] No summary asserts that a zero or non-positive lower constant fails to exist for Q_k.
- [ ] Wording is synchronized across README.md and the public site.
