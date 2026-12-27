---
id: ISSUE-138
title: "bcmp-k1-h1 omits its reciprocal companion link to earlier bcmp-k7-hs-memory"
severity: minor
priority: P3
category: attribution
labels: ["attribution", "literature"]
confidence: high
submit_ready: true
affected:
  - "problems/bcmp-k1-h1/README.md:3"
  - "problems/bcmp-k1-h1/lean/README.md:73"
  - "problems/bcmp-k7-hs-memory/lean/README.md:133"
  - "commit d4a06d49ec8641a3e308f8447216cdc5d2685bb2"
source_finding_ids: []
source_candidate_ids: []
---

## Summary

`bcmp-k1-h1` (dated 11 December 2026) proves that its two-state prioritized Borel game $`H_1`$ on the binary tree with two states, three priorities, $`W_1=2^\omega`$ and $`W_2=\emptyset`$ is Borel, that Eve wins it with two memory states, and that Eve does not win with any memory of size at most one. The earlier companion record `bcmp-k7-hs-memory` (dated 4 December 2026) defines a family $`H_s`$ on branching $`2s`$ for every $`s\ge1`$ and proves `HsMemory`: $`H_s`$ has $`s+1`$ states and is Borel, Eve wins with memory $`Fin(s+1)`$, and no memory set of size at most $`s`$ suffices.

At $`s=1`$, `HsMemory` is isomorphic on reachable positions to `bcmp-k1-h1`'s $`H_1`$, modulo a `Bool` versus `Fin 2` encoding difference and the extra unreachable $`(w,p)`$ filler edge in `bcmp-k7-hs-memory` added only so that every position has an outgoing edge. Both games have two states and two directions, the same reachable edges, the same winning condition ($`W_3`$ is the set of branches in which $`c_2`$ occurs infinitely often), and the same memory conclusion: Eve wins with a two-element memory and with no memory of size at most one. The earlier record's README at line 34 itself calls out this $`s=1`$ two-state game, and `bcmp-k7-hs-memory.pdf` §6 and `problems/bcmp-k7-hs-memory/lean/README.md:133` already cite the $`H_1`$ note. However, `problems/bcmp-k1-h1/README.md:3` and `problems/bcmp-k1-h1/lean/README.md:73` cite only the arXiv source and do not mention `bcmp-k7-hs-memory`.

This is strictly an internal companion cross-link addendum: it does not dispute the published LICS 2026 paper's priority over both records (Bojańczyk, Casares, Manthe and Parys, DOI `10.4230/LIPIcs.LICS.2026.21`, 9 July 2026) and makes no priority claim for `bcmp-k7-hs-memory` over `bcmp-k1-h1`. The contents of both records' theorem statements, proofs and Lean formalizations are unaffected.

## Impact

Readers of `bcmp-k1-h1` see it presented as a standalone precise form of $`H_1`$ and are not pointed to the same-collection companion whose $`s=1`$ specialization states the same two-state/two-memory result with the same proof scheme; the cross-link is currently one-way. The theorem and Lean proof remain valid, and the published LICS 2026 paper retains priority for the two-state statement; the defect is incomplete internal cross-referencing.

## Evidence

- `problems/bcmp-k1-h1/README.md:3` — “$`H_1`$ is our two-state variant of their game $`G_1`$, with its two Adam states merged into one.” The source link on the same line points only to `https://arxiv.org/abs/2611.10136v1`; `bcmp-k7-hs-memory` is not mentioned.
- `problems/bcmp-k1-h1/lean/README.md:73` — “* The sentence of Section 2 that `H_1` is not in the paper and is a two-state variant of `G_1` with the Adam states `q̂` and `q_1` merged.” No reference to `bcmp-k7-hs-memory`.
- `problems/bcmp-k7-hs-memory/README.md:34` — “For $`s=1`$, at $`q_1`$ every edge has priority $`1`$ and goes to $`q_1`$ in either direction or to $`p`$ in direction $`c_1`$, and $`W_3`$ is the set of branches with $`c_2`$ infinitely often: a two-state game in which Eve needs two memory states.”
- `problems/bcmp-k7-hs-memory/lean/BCMPK7/Statement.lean:125` — `HsMemory` asserts $`|\mathrm{HState}(s)|=s+1`$, Borelness, `WinsWithMemory ... (Fin (s+1))`, and failure of every memory $`M`$ with $`|M|\le s`$. `problems/bcmp-k7-hs-memory/lean/BCMPK7/Main.lean:14` — `theorem main : Statement := ⟨hsMemory, binaryLowerBoundN_of_sim BCMPK5.binarySimulation⟩`.
- `problems/bcmp-k1-h1/lean/BCMPK1/Statement.lean:64` — `Statement` asserts `H1.IsBorel`, `WinsWithMemory H1.toGame .eve (Fin 2)`, and failure for every memory $`M`$ with $`|M|\le1`$. This is the $`s=1`$ instance of `HsMemory` up to the `Bool`/`Fin 2` naming and the unreachable $`(w,p)`$ totality edge.
- `bcmp-k7-hs-memory.pdf` §6 and `problems/bcmp-k7-hs-memory/lean/README.md:133` already cite the $`H_1`$ note, so the link is missing only in the reciprocal direction in `bcmp-k1-h1`.

## Reproduction

```sh
git clone https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results.git
cd continuable-intelligence-mathematical-results
git checkout d4a06d49ec8641a3e308f8447216cdc5d2685bb2

nl -ba problems/bcmp-k1-h1/README.md | sed -n '3p'
nl -ba problems/bcmp-k1-h1/lean/README.md | sed -n '73p'
nl -ba problems/bcmp-k7-hs-memory/README.md | sed -n '34p'
nl -ba problems/bcmp-k7-hs-memory/lean/README.md | sed -n '133p'
nl -ba problems/bcmp-k7-hs-memory/lean/BCMPK7/Statement.lean | sed -n '125p'
nl -ba problems/bcmp-k7-hs-memory/lean/BCMPK7/Main.lean | sed -n '14p'
grep -n 'bcmp-k7-hs-memory\|k7' problems/bcmp-k1-h1/README.md problems/bcmp-k1-h1/lean/README.md || echo 'no cross-reference to bcmp-k7-hs-memory in bcmp-k1-h1'
```

The record commands show that `bcmp-k1-h1` cites only arXiv:2611.10136v1, with no reference to `bcmp-k7-hs-memory`, while `bcmp-k7-hs-memory` records the $`s=1`$ two-state game and its Lean `HsMemory` gives the same Borel, two-memory, one-memory-impossible conclusion.

## Expected vs actual

| | |
|---|---|
| **Expected** | `problems/bcmp-k1-h1/README.md:3` and `problems/bcmp-k1-h1/lean/README.md:73` carry a dated cross-reference to the earlier companion `bcmp-k7-hs-memory` (4 December 2026), noting that $`H_1`$ is its $`s=1`$ specialization on reachable positions (modulo `Bool` vs `Fin 2` and the unreachable $`(w,p)`$ totality edge) and that `HsMemory` already states the two-state/two-memory result, while preserving the published LICS 2026 paper's priority over both records. |
| **Actual** | Both `bcmp-k1-h1` files cite only arXiv:2611.10136v1 and contain no cross-reference to `bcmp-k7-hs-memory`, even though `bcmp-k7-hs-memory`'s README, PDF §6 and Lean README already point to the $`H_1`$ note. |

## Proposed fix

Add a dated internal cross-reference to the existing source sentences; do not alter theorem statements, proofs, Lean declarations or build instructions.

1. In `problems/bcmp-k1-h1/README.md:3`, after the source link, add a companion note: `bcmp-k7-hs-memory` (4 December 2026) proves `HsMemory` for every $`s\ge1`$; its $`s=1`$ specialization is the same two-state game on reachable positions, up to the `Bool`/`Fin 2` encoding and the unreachable $`(w,p)`$ filler edge, and already states the two-state/two-memory conclusion.
2. In `problems/bcmp-k1-h1/lean/README.md:73`, add the same dated cross-reference and note that the sentence there is a reading of arXiv:2611.10136v1, while the published LICS 2026 version (DOI `10.4230/LIPIcs.LICS.2026.21`) already identifies $`G_1`$ with $`H_1`$ and states Proposition 28/Lemma 29.
3. Keep `bcmp-k7-hs-memory`'s existing mention/link to the $`H_1`$ note in its PDF §6 and `lean/README.md:133`, so the cross-link is reciprocal. Present the link strictly as an internal companion note and preserve the LICS 2026 paper's priority.

## Acceptance criteria

- [ ] `problems/bcmp-k1-h1/README.md:3` and `problems/bcmp-k1-h1/lean/README.md:73` name `bcmp-k7-hs-memory` with its 4 December 2026 date and state that $`H_1`$ is its $`s=1`$ specialization on reachable positions, with the `Bool`/`Fin 2` and unreachable $`(w,p)`$ caveats.
- [ ] The wording preserves the published LICS 2026 paper's priority over both records and makes no priority claim for `bcmp-k7-hs-memory` over `bcmp-k1-h1`.
- [ ] The existing `bcmp-k7-hs-memory` reference to the $`H_1`$ note remains reciprocal.
- [ ] No theorem statement, proof, Lean source or build instruction is changed.

## Notes / uncertainty

The equivalence is at the level of reachable positions, winning set and memory bounds; the `Bool`/`Fin 2` naming and `bcmp-k7-hs-memory`'s unreachable $`(w,p)`$ filler edge prevent literal syntactic identity, so the cross-reference should state those caveats rather than claim identical definitions. The published LICS 2026 paper predates both records, and neither Lean project was rebuilt in this audit.
