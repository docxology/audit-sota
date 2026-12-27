---
id: ISSUE-150
title: "positive-realization-order omits Fathi's earlier Zenodo criterion and (I+2P)/3 construction"
severity: medium
priority: P2
category: attribution
labels: ["attribution", "literature"]
confidence: high
submit_ready: true
affected:
  - "README.md:187-188"
  - "problems/positive-realization-order/README.md:5,11,19,23"
  - "problems/positive-realization-order/positive-realization-order.pdf pp. 1-3"
  - "problems/positive-realization-order/GUIDE.pdf pp. 1-3"
  - "problems/positive-realization-order/lean/README.md:27,29,51-58"
  - "https://doi.org/10.5281/zenodo.24047298"
  - "https://doi.org/10.5281/zenodo.24356987"
  - "https://doi.org/10.5281/zenodo.24047297"
  - "commit d4a06d49ec8641a3e308f8447216cdc5d2685bb2"
source_finding_ids: []
source_candidate_ids: []
---

## Summary

The record's headline contribution is the exact boundary criterion at `r² = 1/3`, the `G_{r,a}` minimum-order jump at `a = 2/9`, and the explicit positive realization `A = (I + 2P)/3`. All three appear in substance, with the same inequalities up to positive rescaling and the same construction, in Kevin Fathi's public Zenodo working paper *Positive Realization: Structural Methods and Exact Minimum Problems*, whose v1 (8 November 2026, DOI `10.5281/zenodo.24047298`) and v8 (19 November 2026, DOI `10.5281/zenodo.24356987`, concept DOI `10.5281/zenodo.24047297`) both precede the record's 27 November 2026 release date and 2 December 2026 first commit.

The record cites Taghavian–Sjölund for the source paper and Ran–Teng for the classical spectral triangle/circulant construction, and states “The present coefficient criterion resolves the boundary” (`problems/positive-realization-order/README.md:23`), but never cites Fathi's deposit. In v8, Fathi's Theorem 68.1 gives a general three-state criterion from the first three response coefficients; Theorem 78.1/78.4 gives the complete three-versus-four classification for the nonnegative cubic family (77.1), including the `q = 1/3` inequalities; Proposition 77.2 and Theorem 78.1 also cover the `F_r` order transition; and Remark 78.5 states that every critical order-three realization is diagonally similar, after a permutation, to `(I + 2P)/3`. These numbered theorem citations are from v8; v1 already contains the same criterion and construction in substance. For the record's normalized moment vector `h = (1, 1 + 3a, 1)`, Fathi's third inequality is `4/9 - 2a ≥ 0`, i.e. `a ≤ 2/9`, exactly the record's `G_{r,a}` threshold. The record's quantities are positive scalings of Fathi's: `(3h₁ - h₀)/2 = (3/2)(h₁ - h₀/3)` and `(9h₂ - 6h₁ + h₀)/4 = (9/4)(h₂ - (2/3)h₁ + (1/9)h₀)`.

The record's Lean formalization and its supplementary contributions — all-block finite Hankel nonnegative-rank results for `F_r`, the Sperner-based exact rank/order-four theorem for `G_{r,a}`, the literal controllable Markov companion orders `N_M = 4`, and the rescaling/witness computations — remain distinct, but the priority/attribution claim needs correction. Fathi's deposit is an unrefereed working paper; its proofs were not independently re-derived.

## Impact

The root catalogue summary, record README, research note, guide, and Lean README present the boundary coefficient criterion and `(I + 2P)/3` construction as the note's resolution of the boundary without acknowledging a prior public working paper that contains the same criterion, classification, and construction and predates the record. Readers and priority assessments are therefore misled about the novelty and attribution of the headline result, while the record's Lean formalization and supplementary exact-rank/Sperner/Markov-companion work remain valid contributions.

## Evidence

- `README.md:187-188` — “**[Minimum positive realization order at quarter-turn poles](problems/positive-realization-order/)** … At the quarter-turn spectral boundary $`r^2=1/3`$, three explicit inequalities in the initial Markov parameters decide whether three positive states suffice. With the poles fixed, changing the numerator amplitude across $`2/9`$ raises the minimum realization order from three to four in an explicit family.”
- `problems/positive-realization-order/README.md:5,11` — “At $`r^2=1/3`$, a three-state positive realization exists exactly when all three quantities … are nonnegative. The poles can thus stay fixed while the minimum positive order changes. For the family with transfer function $`G_{r,a}(z)=1/(z-1)+(a/r^2)/(z^2+r^2)`$, $`0\lt a\le1`$, at this same radius the minimum is three when $`a\le2/9`$ and four when $`a\gt 2/9`$. The note also computes the order for a cosine family and supplies a nonnegative-rank certificate for four states.”
- `problems/positive-realization-order/README.md:19` — “Conversely, call those quantities $`m_0,m_1,m_2`$. Take $`P`$ to be the cyclic permutation of the three coordinate vectors, take $`A=(I+2P)/3`$, and set $`b=e_1`$, $`c=(m_0,m_1,m_2)^{\mathsf T}`$.”
- `problems/positive-realization-order/README.md:23` — “The paper’s earlier pole criterion applies outside the three-state spectral region. The present coefficient criterion resolves the boundary, and its interior conclusions concern the explicit families in the note.”
- `problems/positive-realization-order/positive-realization-order.pdf` pp. 1–3 and `problems/positive-realization-order/GUIDE.pdf` pp. 1–3 — Theorem 1 states the same three inequalities at `r² = 1/3`; Theorem 2 states `d₊(F_r) = 3` for `r² ≤ 1/3` and `4` for `r² > 1/3`, and at `r² = 1/3` `d₊(G_{r,a}) = 3` for `a ≤ 2/9` and `4` for `a > 2/9`; the proof gives the same `A = (I + 2P)/3` construction; Theorem 3 gives the Sperner rank certificate.
- `problems/positive-realization-order/lean/README.md:27,29,51-58` — the statement table lists “Theorem 1 from the reduced transfer denominator and its explicit witness” and “Theorem 2”; “Reading of the source” cites Taghavian–Sjölund, Ran–Teng, the `F_r` order-transition pole observation, Benvenuti–Farina, and Bocci–Carlini–Rapallo, with no Fathi citation; the `Scope` section starts at line 57.
- Kevin Fathi, *Positive Realization: Structural Methods and Exact Minimum Problems*, Zenodo working paper: v1 deposited 2026-11-08, record 24047298, DOI `10.5281/zenodo.24047298`; v8 deposited 2026-11-19, record 24356987, DOI `10.5281/zenodo.24356987`; concept DOI `10.5281/zenodo.24047297`. The following numbered citations are from v8; v1 already contains the same criterion and construction in substance. Theorem 68.1 gives the complete three-state positive-realization criterion from the first three response coefficients; Theorem 78.1 and Theorem 78.4 (at `q = 1/3`) give the complete three-versus-four classification for the nonnegative cubic family (77.1): the minimum order is three iff `h₀ ≥ 0`, `h₁ - h₀/3 ≥ 0`, and `h₂ - (2/3)h₁ + (1/9)h₀ ≥ 0`, and four outside that region; Proposition 77.2 and Theorem 78.1 also cover the `F_r` order transition; Remark 78.5 states every critical order-three realization is diagonally similar, after a permutation, to `(I + 2P)/3`.
- Dates: Fathi v1 (2026-11-08) and v8 (2026-11-19) both precede the record's 2026-11-27 release date and 2026-12-02 first commit.

## Reproduction

```sh
git clone https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results.git
cd continuable-intelligence-mathematical-results
git checkout d4a06d49ec8641a3e308f8447216cdc5d2685bb2
nl -ba README.md | sed -n '185,189p'
nl -ba problems/positive-realization-order/README.md | sed -n '1,26p'
nl -ba problems/positive-realization-order/lean/README.md | sed -n '24,30p;48,58p'
pdftotext -layout problems/positive-realization-order/positive-realization-order.pdf - | sed -n '1,100p'
git log --reverse --format='%h %ad %s' --date=short -- problems/positive-realization-order/README.md | head

# Public sources:
# https://doi.org/10.5281/zenodo.24047298  (v1, 2026-11-08)
# https://doi.org/10.5281/zenodo.24356987  (v8, 2026-11-19)
# https://doi.org/10.5281/zenodo.24047297  (concept)
```

## Expected vs actual

| | |
|---|---|
| **Expected** | The root catalogue summary, record README/note/guide, and Lean README cite Fathi's earlier Zenodo working paper for the boundary coefficient criterion, the `G_{r,a}` `2/9` threshold, the `(I + 2P)/3` construction, and the `F_r` order transition, and frame the record as a Lean formalization and extension with the remaining distinct contributions identified. |
| **Actual** | The record cites Taghavian–Sjölund and Ran–Teng but never cites Fathi's deposit, states “The present coefficient criterion resolves the boundary”, and presents the boundary criterion and construction without the prior working-paper attribution. |

## Proposed fix

1. Cite Fathi's Zenodo working paper in the root catalogue summary, `problems/positive-realization-order/README.md`, the research note, `GUIDE.pdf`, and `problems/positive-realization-order/lean/README.md` (“Reading of the source”/Scope), with both prior versions: v1 (2026-11-08, DOI `10.5281/zenodo.24047298`) and v8 (2026-11-19, DOI `10.5281/zenodo.24356987`; concept DOI `10.5281/zenodo.24047297`), explicitly qualified as an unrefereed working paper predating the record's 2026-11-27 release and 2026-12-02 first commit.
2. Attribute to Fathi the boundary coefficient criterion (Theorem 68.1), the `G_{r,a}` `2/9` threshold and three-versus-four classification (Theorem 78.1/78.4 and Proposition 77.2), the `F_r` order transition (Proposition 77.2/Theorem 78.1), and the `(I + 2P)/3` construction (Remark 78.5).
3. Change `problems/positive-realization-order/README.md:23` from “The present coefficient criterion resolves the boundary” to a statement that the note gives a Lean formalization and extension of Fathi's prior criterion, and state explicitly the remaining distinct contributions: the Lean formalization, all-block finite Hankel nonnegative-rank bounds for `F_r`, the Sperner-based exact rank/order-four theorem for `G_{r,a}`, the literal controllable Markov companion results with `N_M = 4`, and the rescaling/witness computations.
4. Do not alter any theorem, proof, or Lean source.

## Acceptance criteria

- [ ] The root README summary, record README, note/guide, and Lean README cite Fathi's working paper with v1 (2026-11-08, DOI `10.5281/zenodo.24047298`) and v8 (2026-11-19, DOI `10.5281/zenodo.24356987`; concept DOI `10.5281/zenodo.24047297`), noted as unrefereed and preceding the record's 2026-11-27 release and 2026-12-02 first commit.
- [ ] The boundary coefficient criterion, `G_{r,a}` `2/9` classification, `F_r` transition, and `(I + 2P)/3` construction are attributed to Fathi's stated results (Theorem 68.1, Proposition 77.2, Theorem 78.1/78.4, Remark 78.5).
- [ ] `problems/positive-realization-order/README.md:23` and the other public summaries are reframed as a Lean formalization/extension, explicitly identifying the remaining distinct Lean, all-block Hankel-rank, Sperner, Markov-companion, rescaling, and witness contributions.
- [ ] No theorem, proof, or Lean source is changed.

## Notes / uncertainty

Fathi's deposit is an unrefereed Zenodo working paper; its theorem statements, dates, and DOIs were checked against the public deposit, but its proofs were not independently re-derived. The issue concerns attribution and credit, not the correctness of the record's Lean proofs or supplementary exact-rank/Markov-companion results, which remain distinct.
