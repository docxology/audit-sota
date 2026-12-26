---
id: ISSUE-075
title: "Restore Theorem 2's scaled-projection condition in the chebyshev-center-regularization summary"
severity: medium
priority: P2
category: statement-fidelity
labels: ["documentation", "statement-fidelity", "verification"]
confidence: high
submit_ready: true
affected: ["README.md:153", "https://sotaresearch.org/assets/results.js (chebyshev-center-regularization summary)", "problems/chebyshev-center-regularization/README.md:13-17", "commit d4a06d49ec8641a3e308f8447216cdc5d2685bb2"]
source_finding_ids: []
source_candidate_ids: ["DEEP-SUM-01"]
---

## Summary

The root/site summary states Theorem 1 correctly but renders Theorem 2 as 'the same holds for a fixed observation map and all orthogonal projections'. README Theorem 2 instead says that for a fixed linear observation map Lambda, regularization recovers the center for every orthogonal projection P with ker P intersect ker Lambda = {0} if and only if Lambda is a scaled projection. The summary drops the scaled-projection requirement on Lambda; read with the preceding sentence, the only displayed condition is on P and is automatic for orthogonal projections, so the second clause either asserts recovery for an arbitrary fixed observation map or states no condition at all.

## Impact

Readers relying on the catalogue summary may think regularization recovers the center for an arbitrary fixed observation map and all orthogonal projections; Theorem 2 actually requires Lambda to be a scaled projection.

## Evidence

- `README.md:153` — 'Regularization recovers the Chebyshev center of every nonempty feasible set, for all observation maps with orthonormal rows and no common kernel with the model map P, exactly when P*P is a multiple of an orthogonal projection; the same holds for a fixed observation map and all orthogonal projections.'
- `problems/chebyshev-center-regularization/README.md:13-17` — Line 13 defines scaled projection; Theorem 1 (line 15) gives the P criterion; Theorem 2 (line 17) says for fixed linear Lambda, recovery for every orthogonal projection P with ker P intersect ker Lambda = {0} holds if and only if Lambda is a scaled projection.
- `https://sotaresearch.org/assets/results.js` — The live public summary contains the identical clause 'the same holds for a fixed observation map and all orthogonal projections'.

## Reproduction

RAW=https://raw.githubusercontent.com/continuable-intelligence/continuable-intelligence-mathematical-results/d4a06d49ec8641a3e308f8447216cdc5d2685bb2; curl -sL "$RAW/README.md" | nl -ba | sed -n '153p'; curl -sL "$RAW/problems/chebyshev-center-regularization/README.md" | nl -ba | sed -n '13,17p'; curl -sL https://sotaresearch.org/assets/results.js | grep -o 'the same holds for a fixed observation map and all orthogonal projections' | head -1

## Expected vs actual

| | |
|---|---|
| **Expected** | The second clause of the summary should state Theorem 2's condition: for a fixed linear observation map Lambda and all orthogonal projections P with ker P intersect ker Lambda = {0}, recovery holds exactly when Lambda is a scaled projection. |
| **Actual** | The summary says only 'the same holds for a fixed observation map and all orthogonal projections', omitting the necessary and sufficient condition that Lambda itself be a scaled projection. |

## Proposed fix

Rewrite the second clause of README.md:153 and the generated site summary to: 'For a fixed linear observation map Lambda, regularization recovers the center for every orthogonal projection P with ker P intersect ker Lambda = {0} exactly when Lambda is a scaled projection.' Ask maintainers to regenerate the public site summary/PDF. No Lean changes are needed.

## Acceptance criteria

- [ ] Root README and public site summary for chebyshev-center-regularization state Theorem 2's scaled-projection condition on Lambda.
- [ ] No summary clause implies recovery for an arbitrary fixed observation map with all orthogonal projections.
- [ ] The corrected summary is synchronized across README.md and the public site.
