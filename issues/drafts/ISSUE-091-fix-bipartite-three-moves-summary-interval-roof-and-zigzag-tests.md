---
id: ISSUE-091
title: "Fix the bipartite-three-moves summary: interval, roof and zigzag tests, not a greatest-feasible-set test"
severity: minor
priority: P3
category: statement-fidelity
labels: ["documentation", "statement-fidelity"]
confidence: high
submit_ready: true
affected: ["README.md:300", "problems/bipartite-three-moves/README.md:3,11-17", "https://sotaresearch.org/assets/results.js (bipartite-three-moves summary)", "commit d4a06d49ec8641a3e308f8447216cdc5d2685bb2"]
source_finding_ids: []
source_candidate_ids: ["FRESH-SUM-W2-04"]
---

## Summary

The root summary says "interval and greatest-feasible-set tests decide" whether two vertices of the independent-set polytope are at most three moves apart. The record's criterion consists of interval tests plus four roof tests and two zigzag tests; greatest-feasible-set deletion is the procedure used to evaluate roof and zigzag-feasible sets, not a test that replaces them.

## Impact

The catalogue summary names the evaluation procedure as a test and omits the roof and zigzag tests that form the actual criterion. The underlying theorem is not questioned.

## Evidence

- `README.md:300` — "For finite bipartite graphs, interval and greatest-feasible-set tests decide whether two vertices of the independent-set polytope are at most three moves apart."
- `problems/bipartite-three-moves/README.md:3` — "an exact criterion ... made of an interval test and two kinds of tests that inspect one set for each pair of vertices."
- `problems/bipartite-three-moves/README.md:11-15` — defines the interval, roof and zigzag tests; Theorem 1 uses `Int(P,Q)`, `Int(Q,P)`, four `Roof` tests and two `Zig` tests.
- `problems/bipartite-three-moves/README.md:17` — Theorem 2 states that `|V|` deletion rounds produce the greatest roof-feasible set, and the same holds for zigzag.

## Reproduction

git clone https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results.git
cd continuable-intelligence-mathematical-results
git checkout d4a06d49ec8641a3e308f8447216cdc5d2685bb2
nl -ba README.md | sed -n '300p'
nl -ba problems/bipartite-three-moves/README.md | sed -n '3p;11,17p'

## Expected vs actual

| | |
|---|---|
| **Expected** | The summary states that interval, roof and zigzag tests (evaluated by greatest-feasible-set deletion) decide the distance-three question. |
| **Actual** | The summary replaces roof and zigzag with a "greatest-feasible-set test". |

## Proposed fix

In `README.md:300` (and regenerate the site summary), replace the first sentence with: "For finite bipartite graphs, interval, roof and zigzag tests, evaluated by greatest-feasible-set deletion, decide whether two vertices of the independent-set polytope are at most three moves apart."

## Acceptance criteria

- [ ] Root README and public site summary name the interval, roof and zigzag tests.
- [ ] Greatest-feasible-set deletion is described as evaluation of the roof/zigzag feasible sets, not as a replacement test.
- [ ] The record README and Lean files are unchanged.

## Notes / uncertainty

Found by a root-summary versus record-README audit of all 202 records and confirmed against Theorems 1 and 2 of the record.
