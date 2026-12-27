---
id: ISSUE-145
title: "chromatic-memory README's positional-strategy link points to a conditional path result"
severity: minor
priority: P3
category: verification
labels: ["verification", "documentation"]
confidence: high
submit_ready: true
affected:
  - "problems/chromatic-memory-borel-games/README.md:7,17,19"
  - "problems/chromatic-memory-borel-games/lean/BorelVisibility.lean:650-656"
  - "problems/chromatic-memory-borel-games/lean/BorelVisibility/Bitwise.lean:1113-1128,1133-1146,1153-1168"
  - "problems/chromatic-memory-borel-games/lean/README.md:54-56"
  - "commit d4a06d49ec8641a3e308f8447216cdc5d2685bb2"
source_finding_ids: []
source_candidate_ids: []
---

## Summary

`problems/chromatic-memory-borel-games/README.md:7` states that “With the full address visible, a positional strategy wins,” and `README.md:17` says Lean checks “the positional strategy for our arena with the full address visible.” The root README footer link `[Full-address positional strategy](lean/BorelVisibility.lean#L650)` at `README.md:19` points to `full_address_positional_win` (`BorelVisibility.lean:650-656`). That theorem is conditional: it takes an already-given infinite path `x : ℕ → Bool` together with `legal : ∀ n, legalEdge R ca co (branchPrefix x n) (branchPrefix x (n + 1))` and a `follows` equation fixing the path's bits to `positionalBit`, and concludes only the winning-condition equivalence for that path. It neither defines a strategy on all positions nor proves that the positional choice is legal at every reachable state.

The completed positional policy and its legality/winning properties are in `Bitwise.lean`: `fullAddressBit_wins_on_completed_tree` (`:1113-1128`), the total policy `completedFullAddressBit` (`:1133-1136`), `completedFullAddressBit_legal` (`:1144-1146`, proving `completedEdge R ca co v (v ++ [completedFullAddressBit R ca co v])` for every list `v`), and `completedFullAddressBit_wins` (`:1155-1168`). These are mapped in `lean/README.md:54-56` but omitted from the root README footer.

## Impact

A reader following “Full-address positional strategy” at `README.md:19` reaches a conditional path-level objective equivalence, not a completed positional-strategy theorem: the link target assumes both a legal infinite path and that the path follows `positionalBit` for its bits. The legality and winning of the total completed policy are proved separately in `Bitwise.lean` and listed in the formalization notes, so the mathematical result is not missing; the root README link and claim overstate what the linked declaration states.

## Evidence

- `problems/chromatic-memory-borel-games/README.md:7` — “Every finite nonempty graph occurs as $`G_R`$ with at most two compatible symbols per observation. With the full address visible, a positional strategy wins.”
- `problems/chromatic-memory-borel-games/README.md:17` — “Lean checks the coding threshold, the all-history counterstrategy, the bitwise equivalence, measurability of the specified reports, and the positional strategy for our arena with the full address visible.”
- `problems/chromatic-memory-borel-games/README.md:19` — “[Exact chromatic threshold for legal bitwise controllers in Lean](lean/BorelVisibility/Bitwise.lean#L873) · [Full-address positional strategy](lean/BorelVisibility.lean#L650)”
- `problems/chromatic-memory-borel-games/lean/BorelVisibility.lean:650-656` — `theorem full_address_positional_win ... (x : ℕ → Bool) (legal : ∀ n, legalEdge R ca co (branchPrefix x n) (branchPrefix x (n + 1))) (follows : ∀ r (i : Fin a), x ((a + 1 + o + a + a) * r + (a + 1 + o) + i.val) = positionalBit a o (branchPrefix x ((a + 1 + o + a + a) * r + (a + 1 + o) + i.val))) : ((infinitelyOften fun t => priorityTwoAtChild a o (branchPrefix x (t + 1))) ↔ infinitelyOften (echoMatchesChallenge a o x))`.
- `problems/chromatic-memory-borel-games/lean/BorelVisibility/Bitwise.lean:1113-1120` — `theorem fullAddressBit_wins_on_completed_tree ... (x : ℕ → Bool) (path : ∀ n, completedEdge R ca co (branchPrefix x n) (branchPrefix x (n + 1))) (choices : ...) : ...`, a path-level statement on the completed tree.
- `problems/chromatic-memory-borel-games/lean/BorelVisibility/Bitwise.lean:1131-1136` — “The full-address policy on the completed arena. At dead addresses it selects the fixed zero child supplied by the completion.” `noncomputable def completedFullAddressBit ... : Bool := by ... exact if ∃ w, legalEdge R ca co v w then fullAddressBit R ca co v else false`.
- `problems/chromatic-memory-borel-games/lean/BorelVisibility/Bitwise.lean:1144-1146` — `theorem completedFullAddressBit_legal ... (v : List Bool) : completedEdge R ca co v (v ++ [completedFullAddressBit R ca co v])`.
- `problems/chromatic-memory-borel-games/lean/BorelVisibility/Bitwise.lean:1153-1168` — “The everywhere-legal positional policy wins from the root of the completed arena. Every root path stays on addresses with legal children.” `theorem completedFullAddressBit_wins ... (x : ℕ → Bool) (path : ∀ n, completedEdge ...) (choices : ∀ r (i : Fin a), ... x t = completedFullAddressBit R ca co (branchPrefix x t)) : ((infinitelyOften ...) ↔ infinitelyOften (echoMatchesChallenge a o x))`.
- `problems/chromatic-memory-borel-games/lean/README.md:54-56` — “- `completedFullAddressBit_legal` and `completedFullAddressBit_wins` verify legality of the positional choice on the completed tree and its winning condition on every path from the root that follows it.”

## Reproduction

```sh
git clone https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results.git
cd continuable-intelligence-mathematical-results
git checkout d4a06d49ec8641a3e308f8447216cdc5d2685bb2
nl -ba problems/chromatic-memory-borel-games/README.md | sed -n '7p;17,19p'
nl -ba problems/chromatic-memory-borel-games/lean/BorelVisibility.lean | sed -n '648,658p'
nl -ba problems/chromatic-memory-borel-games/lean/BorelVisibility/Bitwise.lean | sed -n '1113,1120p;1131,1146p;1153,1168p'
nl -ba problems/chromatic-memory-borel-games/lean/README.md | sed -n '54,56p'
```

## Expected vs actual

| | |
|---|---|
| **Expected** | The root README link labelled “Full-address positional strategy” points to the completed legal/winning strategy declarations (`completedFullAddressBit_legal`, `completedFullAddressBit_wins`), with `full_address_positional_win` presented as a path-level corollary. |
| **Actual** | The footer links `full_address_positional_win`, a conditional objective equivalence assuming an already-given legal path and `follows` equation; the completed strategy declarations appear only in `lean/README.md:54-56`. |

## Proposed fix

Link `BorelVisibility.Bitwise.completedFullAddressBit_legal` (`Bitwise.lean#L1144`) and `BorelVisibility.Bitwise.completedFullAddressBit_wins` (`Bitwise.lean#L1155`) from the root README as the positional-strategy declaration(s), optionally also noting `completedFullAddressBit` / `fullAddressBit_wins_on_completed_tree`. Keep `full_address_positional_win` as the conditional path-level corollary. No theorem, proof, or Lean source change is required.

## Acceptance criteria

- [ ] The root README's positional-strategy link points to the completed legality/winning declarations (or names them alongside the path corollary).
- [ ] The README wording makes clear that `full_address_positional_win` is a conditional path statement, not the total positional strategy.
- [ ] No theorem, proof, or Lean source is changed.

## Notes / uncertainty

The strategy result itself is already proved; this is a link/claim-fidelity defect. `fullAddressBit_wins` (`Bitwise.lean:630`) and `fullAddressBit_wins_on_completed_tree` (`:1113`) are also conditional path/choices statements and should remain secondary. This expands public issue #41 to a fourth project.
