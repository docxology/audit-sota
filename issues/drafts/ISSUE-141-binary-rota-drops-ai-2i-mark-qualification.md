---
id: ISSUE-141
title: "binary-rota README Theorem 8(a) drops the a_i = 2i qualification for a good placement"
severity: minor
priority: P3
category: statement-fidelity
labels: ["statement-fidelity", "documentation"]
confidence: high
submit_ready: true
affected:
  - "problems/binary-rota-basis-ranks-four-five/README.md:14,40"
  - "problems/binary-rota-basis-ranks-four-five/lean/RotaBinary/RungTwoParity.lean:310-311,386-392"
  - "commit d4a06d49ec8641a3e308f8447216cdc5d2685bb2"
source_finding_ids: []
source_candidate_ids: []
---

## Summary

`problems/binary-rota-basis-ranks-four-five/README.md:14` and `:40` summarize Theorem 8(a) in a way that drops the $`a_i=2i`$ qualification from its existence clause. Line 14 says “the marked cofactor sum vanishes over $`\mathbb F_2`$ in every even dimension $`\ge4`$ for every tuple of marks, although good placements respecting the marks exist (`cofactorSum_blind`).” Line 40 says “The marked cofactor sum vanishes at the coordinate frame in every even dimension $`\ge4`$ for every tuple of marks although a good placement respecting the marks exists”. Read after the universal vanishing claim (“for every tuple of marks”), the clause “although good placements respecting the marks exist” asserts—or at least invites the reading—that a good placement exists for every tuple of marks.

The research note's Theorem 8(a) qualifies the existence claim with “with the marks $`a_i=2i`$ a good placement respecting them exists.” The Lean declarations support only this qualified version: `cofactorSum_coord_eq_zero` at `RungTwoParity.lean:310-311` proves the vanishing for every mark tuple, whereas `cofactorSum_blind` at lines 386-392 constructs a good placement only with $`\sigma_i(i.\mathrm{castSucc}) = i.\mathrm{castSucc}+i.\mathrm{castSucc}`$, i.e. for the marks $`a_i=2i`$. Thus the README's existence clause is a statement-fidelity defect; the theorem is true and no Lean change is needed.

## Impact

A reader can incorrectly conclude from the README summary that a good placement respecting the marks exists for every tuple of marks, and can cite Theorem 8(a) that way. The universal vanishing claim is correct and formalized, and the existence claim is correct only under the qualified marks $`a_i=2i`$; the Lean project and research note are not affected. This is a documentation statement-fidelity issue, not a falsity in the theorem.

## Evidence

- `problems/binary-rota-basis-ranks-four-five/README.md:14` — “Cofactor sums (Theorem 8(a)): the marked cofactor sum vanishes over $`\mathbb F_2`$ in every even dimension $`\ge4`$ for every tuple of marks, although good placements respecting the marks exist (`cofactorSum_blind`).”
- `problems/binary-rota-basis-ranks-four-five/README.md:40` — “The marked cofactor sum vanishes at the coordinate frame in every even dimension $`\ge4`$ for every tuple of marks although a good placement respecting the marks exists”.
- `problems/binary-rota-basis-ranks-four-five/lean/RotaBinary/RungTwoParity.lean:310-311` — `cofactorSum_coord_eq_zero` proves the universal vanishing: `(a : Fin n → Fin (n + 1)) : cofactorSum (fun _ k => Pi.single k 1) a = 0 := by`. This gives vanishing for every tuple of marks.
- `problems/binary-rota-basis-ranks-four-five/lean/RotaBinary/RungTwoParity.lean:386-392` — `cofactorSum_blind {n : ℕ} (hn : 2 ≤ n) (hN : Even (n + 1)) : ... (∀ i, σ i i.castSucc = i.castSucc + i.castSucc) ∧ ...` constructs a placement with $`\sigma_i(i.\mathrm{castSucc})=i.\mathrm{castSucc}+i.\mathrm{castSucc}`$, i.e. marks $`a_i=2i`$, not an arbitrary tuple.
- `problems/binary-rota-basis-ranks-four-five/lean/README.md:40` — “Theorem 8. `cofactorSum_coord_eq_zero`, `cofactorSum_blind`,” lists both declarations for Theorem 8; the existence declaration is the qualified one.

## Reproduction

```sh
git clone https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results.git
cd continuable-intelligence-mathematical-results
git checkout d4a06d49ec8641a3e308f8447216cdc5d2685bb2

nl -ba problems/binary-rota-basis-ranks-four-five/README.md | sed -n '14p;40p'
nl -ba problems/binary-rota-basis-ranks-four-five/lean/RotaBinary/RungTwoParity.lean | sed -n '310,311p;386,392p'
nl -ba problems/binary-rota-basis-ranks-four-five/lean/README.md | sed -n '40p'
```

The record commands show that the README's two summary sentences state universal vanishing and existence without the $`a_i=2i`$ qualifier, while the Lean theorem at lines 386-392 only constructs a placement with $`\sigma_i(i.\mathrm{castSucc})=i.\mathrm{castSucc}+i.\mathrm{castSucc}`$ (marks $`a_i=2i`$); lines 310-311 give the universal vanishing separately.

## Expected vs actual

| | |
|---|---|
| **Expected** | `README.md:14,40` separate the universal vanishing claim from the existence claim and state that with the marks $`a_i=2i`$ a good placement respecting the marks exists (`cofactorSum_blind`), matching the research note's Theorem 8(a). |
| **Actual** | Both README sentences attach “although good placements respecting the marks exist” to “for every tuple of marks”, dropping the $`a_i=2i`$ qualification proved by `cofactorSum_blind`. |

## Proposed fix

Edit only the README summary wording; no theorem statement, proof, research note or Lean declaration needs to change.

1. Replace `problems/binary-rota-basis-ranks-four-five/README.md:14` with wording such as: “Cofactor sums (Theorem 8(a)): the marked cofactor sum vanishes over $`\mathbb F_2`$ in every even dimension $`\ge4`$ for every tuple of marks (`cofactorSum_coord_eq_zero`); with the marks $`a_i=2i`$, a good placement respecting the marks exists (`cofactorSum_blind`).”
2. Replace the corresponding sentence portion at `README.md:40` with: “The marked cofactor sum vanishes at the coordinate frame in every even dimension $`\ge4`$ for every tuple of marks; with the marks $`a_i=2i`$, a good placement respecting the marks exists; ...”, keeping the remaining Theorem 8 obstructions unchanged.
3. Optionally split the vanishing and existence statements into separate sentences so the universal quantifier cannot attach to the existence clause.

## Acceptance criteria

- [ ] `problems/binary-rota-basis-ranks-four-five/README.md:14` and `:40` state that the good placement respecting the marks exists with the marks $`a_i=2i`$, and no longer imply existence for every tuple of marks.
- [ ] The two declarations are distinguished correctly: `cofactorSum_coord_eq_zero` for universal vanishing and `cofactorSum_blind` for the $`a_i=2i`$ placement.
- [ ] No theorem statement, proof, research note, Lean declaration or build instruction is changed.

## Notes / uncertainty

The theorem is true and formally proved; only the README summary omitted the mark qualification. `cofactorSum_blind`'s witness satisfies $`\sigma_i(i.\mathrm{castSucc})=i.\mathrm{castSucc}+i.\mathrm{castSucc}`$, which corresponds to the marks $`a_i=2i`$ stated in the note, whereas `cofactorSum_coord_eq_zero` imposes no restriction on the mark tuple. No Lean rebuild was performed in this audit.
