---
id: ISSUE-187
title: "binary-rota-basis-ranks-four-five README Proposition 7(d) drops the c != d and x_j(c) = 0 hypotheses, making the column-law equivalence false as written"
severity: minor
priority: P3
category: statement-fidelity
labels: ["statement-fidelity", "documentation"]
confidence: high
submit_ready: true
affected:
  - "problems/binary-rota-basis-ranks-four-five/README.md:13,38"
  - "problems/binary-rota-basis-ranks-four-five/binary-rota-basis-ranks-four-five.pdf, Proposition 7(d)"
  - "problems/binary-rota-basis-ranks-four-five/GUIDE.pdf, Section 5 (Proposition 7 summary)"
  - "problems/binary-rota-basis-ranks-four-five/lean/RotaBinary/ColumnLaw.lean:25-28"
  - "problems/binary-rota-basis-ranks-four-five/lean/RotaBinary/CycleFrameRado.lean:30-34"
  - "commit d4a06d49ec8641a3e308f8447216cdc5d2685bb2"
source_finding_ids: []
source_candidate_ids: ["W17-R00-01"]
---

## Summary

`problems/binary-rota-basis-ranks-four-five/README.md:38` states Proposition 7's column law unconditionally over any field: “$`(e_d,x)`$ is independent iff the restrictions of $`x`$ off $`\{c,d\}`$ are, iff $`x`$ is independent and $`e_d\notin\mathop{\mathrm{span}}\nolimits x`$ (any field)”. The research note's Proposition 7(d) and both Lean declarations require `c ≠ d` and `x_j(c) = 0` for every $j$. Without those hypotheses the README's first equivalence is false, so the README summary does not faithfully state the note or the formalized lemma.

## Impact

A reader relying on the root README is given an unconditional equivalence “over any field” that fails for an elementary choice of data; the same sentence is repeated in the short summary bullet at line 13. The note's Proposition 7(d) and the Lean theorems `RotaBinary.cons_single_indep_iff_restrict` and `RotaBinary.restrict_indep_iff_not_mem_span` are correct and unaffected; this is a dropped-hypothesis defect in the root README summary.

## Evidence

- `problems/binary-rota-basis-ranks-four-five/README.md:38` — “**Proposition 7 (column laws).** … the column law: $`(e_d,x)`$ is independent iff the restrictions of $`x`$ off $`\{c,d\}`$ are, iff $`x`$ is independent and $`e_d\notin\mathop{\mathrm{span}}\nolimits x`$ (any field), …”
- `problems/binary-rota-basis-ranks-four-five/binary-rota-basis-ranks-four-five.pdf`, Proposition 7(d) — “(d) Over any field, for $c \ne d$ and vectors with $x_j(c) = 0$: $(e_d, x_0, \ldots, x_{m-1})$ is independent iff the restrictions of the $x_j$ off $\{c, d\}$ are, iff the $x_j$ are independent and $e_d \notin \operatorname{span}(x)$.”
- `problems/binary-rota-basis-ranks-four-five/lean/RotaBinary/ColumnLaw.lean:25-28` — “theorem cons_single_indep_iff_restrict {K : Type*} [Field K] {n m : ℕ} (c d : Fin n) (hcd : c ≠ d) (x : Fin m → Fin n → K) (hx : ∀ j, x j c = 0) : LinearIndependent K (Fin.cons (Pi.single d 1) x : Fin (m + 1) → Fin n → K) ↔ LinearIndependent K (fun j (t : {t : Fin n // t ≠ c ∧ t ≠ d}) => x j t)”
- `problems/binary-rota-basis-ranks-four-five/lean/RotaBinary/CycleFrameRado.lean:30-33` — “theorem restrict_indep_iff_not_mem_span {K : Type*} [Field K] {n m : ℕ} (c d : Fin n) (hcd : c ≠ d) (x : Fin m → Fin n → K) (hx : ∀ j, x j c = 0) : LinearIndependent K (fun j (t : {t : Fin n // t ≠ c ∧ t ≠ d}) => x j t) ↔ LinearIndependent K x ∧ (Pi.single d 1 : Fin n → K) ∉ Submodule.span K (Set.range x)”
- Counterexample: take $K = \mathbb Q$, $n = 3$, $m = 1$, $c = 0$, $d = 1$, $x_0 = (1,0,0)$. Then $(e_1, x_0) = ((0,1,0),(1,0,0))$ is linearly independent, while the restriction of $x_0$ to the coordinates off $\{0,1\}$ is the single zero vector in $K^1$, which is not linearly independent.

## Reproduction

```sh
git clone https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results.git
cd continuable-intelligence-mathematical-results
git checkout d4a06d49ec8641a3e308f8447216cdc5d2685bb2
nl -ba problems/binary-rota-basis-ranks-four-five/README.md | sed -n '13p;38p'
nl -ba problems/binary-rota-basis-ranks-four-five/lean/RotaBinary/ColumnLaw.lean | sed -n '25,28p'
nl -ba problems/binary-rota-basis-ranks-four-five/lean/RotaBinary/CycleFrameRado.lean | sed -n '30,33p'
pdftotext problems/binary-rota-basis-ranks-four-five/binary-rota-basis-ranks-four-five.pdf - | grep -n -A4 'Column laws'
```

## Expected vs actual

| | |
|---|---|
| **Expected** | The README's Proposition 7(d) states the hypotheses `c ≠ d` and `x_j(c) = 0` for every `j`, matching the note and both Lean declarations. |
| **Actual** | The README states the column-law equivalence unconditionally “over any field”, omitting both hypotheses; the first equivalence then fails for $n=3, m=1, c=0, d=1, x_0=(1,0,0)$. |

## Proposed fix

In `problems/binary-rota-basis-ranks-four-five/README.md:38` (and the summary bullet at line 13), restore the hypotheses as in the note: “for $c \ne d$ and vectors $x_j$ with $x_j(c) = 0$, $(e_d,x)$ is independent iff the restrictions of $x$ off $\{c,d\}$ are, iff $x$ is independent and $e_d \notin \operatorname{span}(x)$ (any field)”. No note, Lean statement, or proof change is needed; Proposition 7(d), `cons_single_indep_iff_restrict` and `restrict_indep_iff_not_mem_span` already carry both hypotheses.

## Acceptance criteria

- [ ] `problems/binary-rota-basis-ranks-four-five/README.md:38` (and the summary bullet at line 13) include `c ≠ d` and `x_j(c) = 0`.
- [ ] The README statement matches Proposition 7(d) of the note and both Lean declarations.
- [ ] No Lean theorem, proof, or note statement is changed.

## Notes / uncertainty

Verified at commit `d4a06d49ec8641a3e308f8447216cdc5d2685bb2` against the README lines, the extracted Proposition 7(d) text, and the two Lean declarations. The Lean theorem and note are correct; the defect is confined to the README summary.
