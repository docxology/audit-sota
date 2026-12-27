---
id: ISSUE-186
title: "sparse-moment-extensions' no-common-zero hypothesis forces the full-monomial cutoff, making the advertised equality clause automatic"
severity: medium
priority: P2
category: statement-fidelity
labels: ["documentation", "statement-fidelity"]
confidence: high
submit_ready: true
affected:
  - "problems/sparse-moment-extensions/README.md:5,13"
  - "problems/sparse-moment-extensions/lean/README.md:35-41"
  - "problems/sparse-moment-extensions/lean/SparseMomentExtension/LastPure.lean:65-94,163"
  - "problems/sparse-moment-extensions/lean/SparseMomentExtension/GeneralStatement.lean:18-34"
  - "commit d4a06d49ec8641a3e308f8447216cdc5d2685bb2"
source_finding_ids: []
source_candidate_ids: []
---

## Summary

`problems/sparse-moment-extensions/README.md:5` advertises that for every cutoff and degree, $M_i\subseteq E_i$ and $\overline{M_i}=\overline{E_i}$, and “If the retained monomials have no common zero on the unit sphere, then $M_i=E_i$.” That conditional equality is true only in a degenerate case: in the lexicographic-prefix setup used by the record, the no-common-zero hypothesis forces the cutoff to be the terminal pure monomial, so every degree-$d$ monomial is retained, the retained product span is the full homogeneous degree-$2d$ space, and $M_i=E_i$ follows immediately from $C_i=P$ without a substantive sparse-moment theorem. Lean itself proves this implication (`LastPure.lean:65-94` and `163`), while the general closure identity remains nontrivial for intermediate cutoffs.

## Impact

The README presents the no-common-zero equality as a general criterion for equality of sparse moment images. In fact it identifies only the full-monomial cutoff, where both cones are the full cone and equality is tautological. This misleads readers about the content of the equality clause and its relation to the two boundary examples; the formal statement is not false, but the advertised criterion is a trivial/degenerate branch rather than a substantive sparse-moment theorem. The first inclusion/closure identity remains valid and is not challenged.

## Evidence

- `problems/sparse-moment-extensions/README.md:5`: “If the retained monomials have no common zero on the unit sphere, then $M_i=E_i$.”
- `problems/sparse-moment-extensions/README.md:13` uses a positive lower bound on the retained-square sum on the sphere as the compactness/mass-bound argument; this is also the setting of the no-common-zero branch.
- `problems/sparse-moment-extensions/lean/SparseMomentExtension/LastPure.lean:65-70`:
  `theorem all_degree_of_no_common_zero ... (hno : ∀ x, (∑ j, x j^2)=1 → ∃ i : PrefixExponent a, evalPowers (lexExponents a) x i ≠ 0) : ∀ y, (∑ j, y j)=∑ j, a j → IsLexPrefix a y`
  The proof tests the last coordinate axis and shows every degree-$d$ monomial is retained.
- `LastPure.lean:163-169` (`lex_sparse_restriction_eq_of_no_common_zero`) derives equality from `all_products_of_all_degree a (all_degree_of_no_common_zero ...)`; when every degree monomial is retained, the retained span is the full homogeneous space and $C_i=P$ makes the equality immediate.
- `problems/sparse-moment-extensions/lean/README.md:35-41` separately lists equality under no common zero and the mass-bound/closedness results, presenting the equality as a general sparse restriction result.

Derivation of the degeneracy: let $d=\sum a>0$ and let $t$ be the largest coordinate. Evaluate every retained degree-$d$ prefix monomial at the unit vector $e_t$. If $a_t<d$, any degree-$d$ lexicographic prefix either equals $a$ or first exceeds $a$ at an earlier coordinate, and its $t$-coordinate is zero; hence every retained monomial vanishes at $e_t$, contradicting no common zero. Therefore $a_t=d$ and all other coordinates are zero, so the cutoff is terminal and every degree-$d$ monomial is in the prefix.

## Reproduction

```sh
git clone https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results.git
cd continuable-intelligence-mathematical-results
git checkout d4a06d49ec8641a3e308f8447216cdc5d2685bb2
nl -ba problems/sparse-moment-extensions/README.md | sed -n '1,19p'
nl -ba problems/sparse-moment-extensions/lean/README.md | sed -n '30,46p'
nl -ba problems/sparse-moment-extensions/lean/SparseMomentExtension/LastPure.lean | sed -n '55,100p;158,175p'
```

## Expected vs actual

| | |
|---|---|
| **Expected** | The README describes the no-common-zero equality clause as a degenerate/full-monomial case (or omits it from the advertised general criterion), while presenting the closure identity and the genuine boundary examples for intermediate cutoffs. |
| **Actual** | The README advertises the no-common-zero hypothesis as a general sufficient condition for sparse equality; under the lex-prefix setup used in Lean it can hold only for the terminal pure cutoff, where equality is automatic. |

## Proposed fix

Qualify `problems/sparse-moment-extensions/README.md:5,13` and `lean/README.md:35-41`: note that for a nonterminal lexicographic cutoff the retained prefix always has a common unit-sphere zero (the last-coordinate axis argument), so the no-common-zero branch is the full-monomial cutoff and $M_i=E_i$ reduces to $C_i=P$; retain the general inclusion/closure theorem and the genuine intermediate-cutoff examples. Keep the Lean statements and proof unchanged.

## Acceptance criteria

- [ ] The READMEs no longer present the no-common-zero condition as a nondegenerate sparse-moment equality criterion; they identify the full-monomial/automatic case.
- [ ] The general inclusion/closure identity and the two boundary examples remain accurately described.
- [ ] No Lean theorem, proof, or source logic is changed.
