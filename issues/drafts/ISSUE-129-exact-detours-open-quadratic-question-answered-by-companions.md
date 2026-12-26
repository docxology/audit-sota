---
id: ISSUE-129
title: "exact-detours calls Hoang's general quadratic upper-bound question open although companion records answer it negatively"
severity: medium
priority: P2
category: statement-fidelity
labels: ["statement-fidelity", "literature"]
confidence: high
submit_ready: true
affected:
  - "problems/exact-detours/README.md:21"
  - "problems/exact-detours/lean/README.md:47"
  - "problems/tree-slides-not-quadratic/README.md:3,9-19"
  - "problems/tree-path-covers/README.md:15"
  - "https://arxiv.org/abs/2610.31261v1"
  - "commit d4a06d49ec8641a3e308f8447216cdc5d2685bb2"
source_finding_ids: []
source_candidate_ids: []
---

## Summary

The record `problems/exact-detours/README.md:21` states that "The broader quadratic upper-bound question for arbitrary trees is open", and the formalization notes `problems/exact-detours/lean/README.md:47` list it as "The next question is whether the general quadratic upper bound holds (Crossing accounting, last sentence)." Two companion records in the same repository state the opposite. `problems/tree-slides-not-quadratic/README.md:3` says the authors answer D. A. Hoang's question "exactly as he posed it" and records the theorem that for every fixed `k ≥ 3` the least exponent is `3`, with cubic lower bounds, a global `18n³` upper bound, and an explicit quote of Hoang's Section 6 question. Lines 9-19 give the supporting Theorem 1, Theorem 2 and Corollary. `problems/tree-path-covers/README.md:15` likewise says the companion proves `18n³` for every `k ≥ 2` and cubic lower bounds for every `k ≥ 3`, and concludes that "the second sentence of Hoang's Section 6, on `O(n²)` slides, is answered in the negative."

This is a state-of-the-question and cross-record consistency defect, not a mathematical error in the exact-detours theorem. The record's exact slide-distance result on subdivided stars and its Lean proof remain valid; only its open-question statements omit the companion answers.

## Impact

Readers of the exact-detours README and Lean notes are told that the general quadratic upper bound for trees is still open and is "the next question", and are given no pointer to the two companion records that answer it negatively for every fixed `k ≥ 3` and give polynomial upper bounds. This misstates the current status of Hoang's Section 6 question and hides the records' own related results from readers and citers. The exact-detours theorem itself is unaffected; the defect is a public statement-fidelity and literature-status error.

## Evidence

- `problems/exact-detours/README.md:21` — "... Thus every shortest route has exactly $`r(k-b)`$ such pairs. The broader quadratic upper-bound question for arbitrary trees is open." No companion record is cited.
- `problems/exact-detours/lean/README.md:47` — "- The next question is whether the general quadratic upper bound holds (Crossing accounting, last sentence)." Listed under "Scope" / "Outside the Lean project".
- `problems/tree-slides-not-quadratic/README.md:3` — "We answer the question of D. A. Hoang exactly as he posed it: for no fixed $`k\ge3`$ do $`O(n^2)`$ token slides suffice between reachable $`k`$-path vertex covers of trees with $`n`$ vertices. For every $`k\ge3`$ and $`p\ge1`$ there are a tree with at most $`34kp`$ vertices and a reachable pair that needs at least $`p^3`$ slides, while $`18n^3`$ slides suffice for every $`k\ge2`$ on every tree, so for each $`k\ge3`$ the least exponent is $`3`$." It also quotes Hoang, Section 6: "It remains open whether $`O(n^2)`$ slides suffice for every fixed $`k\geq 3`$."
- `problems/tree-slides-not-quadratic/README.md:9-19` — Theorem 1 gives a reachable pair whose every route has length at least $`p^3\ge(n/(34k))^3`$, with explicit vertex counts at line 15 and a caterpillar witness for $`k=3`$; Theorem 2 gives a route of length at most $`18n^3`$ for every $`k\ge2`$; the Corollary at line 19 states that the least exponent is $`3`$ for every fixed $`k\ge3`$.
- `problems/tree-path-covers/README.md:15` — "A companion note of the same authors, with its own Lean project, proves the bound $`18n^3`$ for every $`k\ge2`$ and cubic lower bounds for every $`k\ge3`$; from it the note concludes that the number of the corollary is $`3`$ for every fixed $`k\ge3`$ and that the second sentence of Hoang's Section 6, on $`O(n^2)`$ slides, is answered in the negative." (Its Theorem 1 at line 9 gives the $`6n^4`$ existence bound for every $`k\ge2`$.)
- `https://arxiv.org/abs/2610.31261v1` — D. A. Hoang, source paper, Section 6 (arXiv:2610.31261v1, October 2026; read 26 December 2026). The question quoted in the companion READMEs is "It remains open whether $`O(n^2)`$ slides suffice for every fixed $`k\geq 3`$."; the HTML source link is `https://arxiv.org/html/2610.31261v1`.
- `problems/exact-detours/README.md:11` — the record says its family is "motivated by D. A. Hoang’s question about constructing polynomial-length routes in polynomial time on trees", so the stale "open" sentence at line 21 directly conflicts with the companion records in the same repository.

## Reproduction

```sh
git clone https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results.git
cd continuable-intelligence-mathematical-results
git checkout d4a06d49ec8641a3e308f8447216cdc5d2685bb2

# The stale open-question statements
nl -ba problems/exact-detours/README.md | sed -n '21p'
nl -ba problems/exact-detours/lean/README.md | sed -n '47p'

# The companion answers
nl -ba problems/tree-slides-not-quadratic/README.md | sed -n '3p;9,19p'
nl -ba problems/tree-path-covers/README.md | sed -n '9p;15p'

# Confirm both companion records are present in the same checkout
test -f problems/tree-slides-not-quadratic/README.md && \
test -f problems/tree-path-covers/README.md && echo 'companions present'
```

The first two `nl` commands show the "open"/"next question" claims; the next two show the negative answer, the `18n³`/cubic bounds, and the companion `6n⁴` bound.

## Expected vs actual

| | |
|---|---|
| **Expected** | `problems/exact-detours/README.md:21` and `problems/exact-detours/lean/README.md:47` state that the general quadratic upper-bound question of Hoang Section 6 is answered negatively by companion records: `problems/tree-slides-not-quadratic` gives cubic lower bounds and an `18n³` upper bound with least exponent `3` for every fixed `k ≥ 3`, and `problems/tree-path-covers` gives a `6n⁴` existence bound for every `k ≥ 2`; any remaining algorithmic question is qualified as such. |
| **Actual** | `problems/exact-detours/README.md:21` says "The broader quadratic upper-bound question for arbitrary trees is open", and `problems/exact-detours/lean/README.md:47` calls it "the next question", with no mention of either companion record. |

## Proposed fix

1. In `problems/exact-detours/README.md:21`, replace "The broader quadratic upper-bound question for arbitrary trees is open." with a cross-reference to the companion records, for example: "The broader quadratic upper-bound question for arbitrary trees is answered in the negative by companion records: `problems/tree-slides-not-quadratic` gives cubic lower bounds and an $`18n^3`$ upper bound, with least exponent $`3`$ for every fixed $`k\ge3`$, and `problems/tree-path-covers` gives a $`6n^4`$ upper bound for every $`k\ge2`$. These results assert existence of routes and claim no algorithm or running time." Keep the theorem statements, the exact-length formula and the cut identity unchanged.
2. In `problems/exact-detours/lean/README.md:47`, replace the "Scope" bullet with the same status, naming `tree-slides-not-quadratic` and `tree-path-covers`, and noting that the quadratic upper bound is settled negatively while the cited results are existence statements with no algorithm or running time claimed.
3. Do not alter `problems/tree-slides-not-quadratic/README.md` or `problems/tree-path-covers/README.md`; they already carry the answers. Do not change any Lean declaration, theorem statement or proof in any of the three records.
4. Optionally add the same one-line companion pointer near `problems/exact-detours/README.md:11` if maintainers want the source-question paragraph to point to the answers, but do not expand the record's own claims beyond the cited statements.

## Acceptance criteria

- [ ] `problems/exact-detours/README.md:21` no longer calls the general quadratic upper-bound question open and cites `tree-slides-not-quadratic` (cubic lower bounds, `18n³` upper bound, least exponent `3` for fixed `k ≥ 3`) and/or `tree-path-covers` (`6n⁴` bound for `k ≥ 2`).
- [ ] `problems/exact-detours/lean/README.md:47` no longer calls the general quadratic upper bound "the next question" and gives the same companion status.
- [ ] The fix makes clear that the companion results are existence statements and do not claim an algorithm or running time.
- [ ] All exact-detours theorem statements, the displayed exact length, the cut identity, Lean declarations and proofs are unchanged.
- [ ] No statement in either README implies that Hoang's Section 6 quadratic question remains open.

## Notes / uncertainty

The companion records are public in the same repository and state the negative answer explicitly; their Lean proofs and the exact-detours proofs were not re-run for this issue. This is a documentation/state-of-question inconsistency, not a correction to the exact-distance theorem. The phrase "the broader quadratic upper-bound question for arbitrary trees" might have been intended to refer only to a different open problem (for example an algorithmic or constant-related question); if so, maintainers should reword it to say which question is open rather than calling the general quadratic upper-bound question open.
