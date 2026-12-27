---
id: ISSUE-165
title: "nuclear-bias-dimension Lean README lists size-three matrix completion as a next question although same-release nuclear-bias-pairs answers the universal question negatively"
severity: minor
priority: P3
category: attribution
labels: ["attribution", "literature"]
confidence: high
submit_ready: true
affected:
  - "problems/nuclear-bias-dimension/lean/README.md:68-69"
  - "problems/nuclear-bias-dimension/README.md:3"
  - "problems/nuclear-bias-pairs/README.md:3,19,28,37"
  - "problems/nuclear-bias-pairs/lean/README.md:67"
  - "commit d4a06d49ec8641a3e308f8447216cdc5d2685bb2"
source_finding_ids: []
source_candidate_ids: []
---

## Summary

`problems/nuclear-bias-dimension/lean/README.md:68-69` lists “Matrix completion problems of size three” among the open next questions. The same-release companion `nuclear-bias-pairs` proves in Theorem 3 that the matrix completion conjecture is true for all matrix completion problems of size `n` if and only if `n≤2`, and Proposition 5 gives an explicit size-three counterexample (`X_{12}=3`, `X_{13}=3`, `X_{23}=1`). Thus the universal size-three question is already settled negatively; what remains in `nuclear-bias-pairs` is the finer classification of which masks satisfy the conjecture (including size-three masks with four entries). The two records were both first added on 2026-12-11.

## Impact

Readers of `nuclear-bias-dimension` are told that the universal size-three matrix-completion question is open, without the same-release companion's negative theorem or counterexample. This is a cross-record state-of-question/attribution defect; the record's Lean theorems and proofs are unaffected.

## Evidence

- `problems/nuclear-bias-dimension/lean/README.md:68-69` — “Matrix completion problems of size three and nonsymmetric factorisations are the next questions, stated in "Further questions".”
- `problems/nuclear-bias-pairs/README.md:19` — “**Theorem 3.** In a matrix completion problem … The conjecture is true for all matrix completion problems of size `n` if and only if `n≤2`.”
- `problems/nuclear-bias-pairs/README.md:28` — “**Matrix completion in size three (Proposition 5).** With `X_{12}=3`, `X_{13}=3`, `X_{23}=1` observed, exchanging the second and third coordinates is a symmetry…”
- `problems/nuclear-bias-pairs/README.md:31` — “In Proposition 5, `zz^T` has diagonal `9,1,1` and trace `11`, while the completion with diagonal `6,2,2` is positive semidefinite … and has trace `10`: the flow from small `α I` selects the completion of rank one, not the one of least nuclear norm.”
- `problems/nuclear-bias-pairs/lean/README.md:67` — “Which masks of matrix completion satisfy the conjecture, in particular the masks of size three with four entries, is the next question…”
- Both records were first added 2026-12-11 in the public catalogue.

## Reproduction

```sh
git clone https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results.git
cd continuable-intelligence-mathematical-results
git checkout d4a06d49ec8641a3e308f8447216cdc5d2685bb2
nl -ba problems/nuclear-bias-dimension/lean/README.md | sed -n '67,70p'
nl -ba problems/nuclear-bias-pairs/README.md | sed -n '15,32p'
nl -ba problems/nuclear-bias-pairs/lean/README.md | sed -n '65,69p'
```

## Expected vs actual

| | |
|---|---|
| **Expected** | The dimension Lean README cites `nuclear-bias-pairs` Theorem 3 and Proposition 5, says the universal size-three question is settled negatively by an explicit counterexample, and leaves the mask-classification question open. |
| **Actual** | The dimension Lean README lists size-three matrix completion as an open next question with no companion citation. |

## Proposed fix

In `problems/nuclear-bias-dimension/lean/README.md:68-69`, cite `nuclear-bias-pairs` Theorem 3 and Proposition 5, state that some size-three matrix completion problems fail with the explicit `X_{12}=X_{13}=3, X_{23}=1` counterexample, and narrow the open question to the remaining mask classification (as in `nuclear-bias-pairs`). Add a cross-link from `nuclear-bias-pairs` to the dimension record where relevant. Leave all Lean statements and proofs unchanged.

## Acceptance criteria

- [ ] The dimension Lean README no longer presents the universal size-three matrix completion question as open.
- [ ] It cites the companion Theorem 3/Proposition 5 and identifies the remaining mask-classification question.
- [ ] No theorem, proof, or Lean source is changed.

## Notes / uncertainty

This is a status/attribution cross-reference defect, not a false theorem; both records were added in the same December 2026 batch. The companion's theorem settles the universal question, while its own Lean README still leaves the finer mask classification open.
