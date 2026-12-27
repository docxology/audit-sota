---
id: ISSUE-154
title: "tree-cover-degeneracy README component inequality is false for connected graphs"
severity: minor
priority: P3
category: statement-fidelity
labels: ["statement-fidelity", "mathematics"]
confidence: high
submit_ready: true
affected:
  - "problems/tree-cover-degeneracy/README.md:11"
  - "problems/tree-cover-degeneracy/tree-cover-degeneracy.pdf (Proof of Theorem 1; Proposition 3, Lemma 8)"
  - "problems/tree-cover-degeneracy/lean/TreeCoverDegeneracy/Disconnected.lean:19-20,60-62,163-165"
  - "README.md:317-318"
  - "https://sotaresearch.org/assets/papers.js (tree-cover-degeneracy result/idea mirror)"
  - "commit d4a06d49ec8641a3e308f8447216cdc5d2685bb2"
source_finding_ids: []
source_candidate_ids: []
---

## Summary

`problems/tree-cover-degeneracy/README.md:11` states: “For connected $`G`$ the proof is the chain $`T(G)\le\lceil n/2\rceil\le l(G)\le M_+(G)`$; with $`\kappa`$ connected components it becomes $`2T(G)\le n+\kappa\le2M_+(G)`$.” The last inequality is false when $`\kappa=1`$ (connected $`G`$). For the 4-cycle $`C_4`$, $`n=4`$, $`\kappa=1`$, $`T(C_4)=2`$ and $`M_+(C_4)=2`$: $`2T=4\le n+\kappa=5`$, but $`n+\kappa=5>4=2M_+`$.

The research note handles the cases separately in the proof of Theorem 1: for $`\kappa=1`$, $`T(G)\le\lceil n/2\rceil\le M_+(G)`$; for $`\kappa\ge2`$, $`2T(G)\le n+\kappa\le n+2\kappa-2\le2M_+(G)`$. The Lean component lemma gives the required weaker bound $`M_+(G[K])+\kappa\le M_+(G)+1`$, i.e. $`M_+(G)\ge\lceil n/2\rceil+\kappa-1`$, so the theorem and Lean proof are unaffected; only the added README chain is wrong. The public papers-data mirror carries the same false sentence in its `result` field.

## Impact

The displayed proof sketch in the Result section asserts a false inequality for every connected graph (where $`\kappa=1`$), even though the theorem itself and the note's case-split proof are correct. A reader checking the explanatory chain sees a contradiction at $`C_4`$ and may misread the proof or the theorem's scope. The root catalogue summary does not repeat the false chain, but the public site's `papers.js` mirror does; any correction should keep the record and mirror consistent.

## Evidence

- `problems/tree-cover-degeneracy/README.md:11` — “In particular the inequality holds when the minimum degree is at least $`\lceil n/2\rceil\ge1`$. For connected $`G`$ the proof is the chain $`T(G)\le\lceil n/2\rceil\le l(G)\le M_+(G)`$; with $`\kappa`$ connected components it becomes $`2T(G)\le n+\kappa\le2M_+(G)`$.”
- `problems/tree-cover-degeneracy/tree-cover-degeneracy.pdf`, Proof of Theorem 1 — “By Proposition 3, $`2T(G)\le n+\kappa`$. If $`\kappa=1`$, then $`T(G)\le\lceil n/2\rceil\le M_+(G)`$. If $`\kappa\ge2`$, then $`2T(G)\le n+\kappa\le n+2\kappa-2\le2M_+(G)`$.” Proposition 3 states “If $`G`$ has $`\kappa`$ connected components, then $`2T(G)\le n+\kappa`$.”
- `problems/tree-cover-degeneracy/lean/TreeCoverDegeneracy/Disconnected.lean:19-20` — `theorem two_mul_treeCoverNumber_le (G : SimpleGraph V) : 2 * treeCoverNumber G ≤ Fintype.card V + Nat.card G.ConnectedComponent := by`
- `problems/tree-cover-degeneracy/lean/TreeCoverDegeneracy/Disconnected.lean:60-62` — `theorem maxPsdNullity_component_le (G : SimpleGraph V) (c : G.ConnectedComponent) [Fintype c.supp] : maxPsdNullity (G.induce c.supp) + Nat.card G.ConnectedComponent ≤ maxPsdNullity G + 1 := by`
- `problems/tree-cover-degeneracy/lean/TreeCoverDegeneracy/Disconnected.lean:163-165` — `theorem main_all ... (h : DegeneracyAtLeast G ((Fintype.card V + 1) / 2)) : treeCoverNumber G ≤ maxPsdNullity G := by`
- `C_4` counterexample: $`n=4`$, $`\kappa=1`$, $`T(C_4)=2`$ (the README's own 4-cycle paragraph exhibits a cover by two trees and a Gram matrix in $`\mathcal S_+(C_4)`$ of nullity $`2`$; $`M_+(C_4)=2`$), so $`2T(C_4)=4\le4+1=5`$ but $`4+1=5>4=2M_+(C_4)`$.
- `README.md:317-318` — root summary: “For every simple graph on $`n`$ vertices of degeneracy at least $`\lceil n/2\rceil`$, connected or not, the tree cover number is at most the real positive semidefinite maximum nullity …; for connected graphs it follows from results of Bozeman and Hall.” It does not repeat the false chain.
- `https://sotaresearch.org/assets/papers.js` (`tree-cover-degeneracy`, `result`) — mirrors the record's Result section, including “with $`\kappa`$ connected components it becomes $`2T(G)\le n+\kappa\le2M_+(G)`$.”

## Reproduction

```sh
git clone https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results.git
cd continuable-intelligence-mathematical-results
git checkout d4a06d49ec8641a3e308f8447216cdc5d2685bb2

nl -ba problems/tree-cover-degeneracy/README.md | sed -n '7,13p'
pdftotext problems/tree-cover-degeneracy/tree-cover-degeneracy.pdf - | grep -n -A10 'Proof of Theorem 1'
nl -ba problems/tree-cover-degeneracy/lean/TreeCoverDegeneracy/Disconnected.lean | sed -n '18,21p;59,63p;162,166p'
nl -ba README.md | sed -n '317,318p'
curl -sSL https://sotaresearch.org/assets/papers.js | grep -o 'connected components it becomes [^"]*' | head -1
```

## Expected vs actual

| | |
|---|---|
| **Expected** | The README component discussion matches the note and Lean: state $`2T(G)\le n+\kappa`$; when $`\kappa=1`$ use $`T(G)\le\lceil n/2\rceil\le M_+(G)`$; when $`\kappa\ge2`$ use $`2T(G)\le n+\kappa\le n+2\kappa-2\le2M_+(G)`$ (or a clearly justified weaker bound with the parity step). |
| **Actual** | `README.md:11` states $`2T(G)\le n+\kappa\le2M_+(G)`$ for all $`\kappa`$, which fails for connected graphs ($`\kappa=1`$), e.g. $`C_4`$ where $`n+\kappa=5>4=2M_+`$; the public `papers.js` mirror repeats the same sentence. |

## Proposed fix

Replace the false chain at `README.md:11` by the note's case split: keep $`2T(G)\le n+\kappa`$, use $`T(G)\le\lceil n/2\rceil\le M_+(G)`$ when $`\kappa=1`$, and use $`n+\kappa\le n+2\kappa-2\le2M_+(G)`$ when $`\kappa\ge2`$ (or write $`2T(G)\le n+\kappa\le2M_+(G)+1`$ and explain the parity step). Regenerate or update the public `papers.js` mirror if it is built from the README. Leave the root summary's theorem statement unchanged; no theorem, proof, or Lean source is changed.

## Acceptance criteria

- [ ] `README.md:11` no longer asserts $`n+\kappa\le2M_+(G)`$ for all $`\kappa`$; it gives the valid case split (or the corrected $`+1`$ bound with parity explanation).
- [ ] The public `papers.js` mirror is updated consistently if it mirrors the record README.
- [ ] The root summary remains accurate; no theorem, proof, or Lean source is modified.

## Notes / uncertainty

The theorem, note, and Lean proof are correct; only the explanatory inequality added in the README is false. `M_+(C_4)=2` follows from the C4 pattern (the README's exhibited Gram matrix gives nullity $`2`$, and a rank-one PSD matrix cannot have the C4 zero pattern with nonzero edges). The Lean theorem `main_all` is independent of the false README chain, and the component lemma gives the weaker bound that closes the proof.
