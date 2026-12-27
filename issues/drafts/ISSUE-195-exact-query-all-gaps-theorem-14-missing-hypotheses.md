---
id: ISSUE-195
title: "exact-query-all-gaps README Theorem 14 omits the fixed weight 1 and shifted row ESD_1(d - 2; 1) from its conditional hypothesis"
severity: minor
priority: P3
category: statement-fidelity
labels: ["statement-fidelity", "documentation"]
confidence: high
submit_ready: true
affected:
  - "problems/exact-query-all-gaps/README.md:15,33"
  - "problems/exact-query-all-gaps/exact-query-all-gaps.pdf, Theorem 14(a), Section 5 item 8"
  - "problems/exact-query-all-gaps/lean/ExactGapFamilyTwo/ExactGapFamilyTwo/StatementWeightOne.lean:21-24"
source_finding_ids: []
source_candidate_ids: []
---

## Summary

`problems/exact-query-all-gaps/README.md:15` and `README.md:33` state Theorem 14 conditionally on “two degree-two rows” / “Two degree-two rows for $`d\ge9`$” without naming the two rows, their fixed weight $`a=1`$, or the shift $`d-2`$ in the second row. The note, its Section 5 item 8, and the Lean statement fix the hypothesis as $`\mathrm{ESD}_2(d;1)`$ and $`\mathrm{ESD}_1(d-2;1)`$ for every $`d\ge9`$.

## Impact

The conditional hypothesis is under-specified in the public README: a reader cannot tell which two rows and weights are assumed, nor that the second row is evaluated at $`d-2`$. The note and Lean statement are precise, and the result is not challenged; only the public summary of the hypothesis is incomplete.

## Evidence

- `problems/exact-query-all-gaps/README.md:15`: “**The family $`k=2`$, $`l=n-2`$ (Theorem 14).** If two degree-two rows hold for every $`d\ge9`$, then $`Q_E(\mathrm{EXACT}^n_{2,n-2})=n-3`$ for every $`n\ge6`$; …”
- `problems/exact-query-all-gaps/README.md:33`: “**Theorem 14 (the family $`k=2`$, $`l=n-2`$).** Two degree-two rows for $`d\ge9`$ give $`Q_E(\mathrm{EXACT}^n_{2,n-2})=n-3`$ for every $`n\ge6`$; …”
- `problems/exact-query-all-gaps/exact-query-all-gaps.pdf`, Theorem 14(a): “If $`\mathrm{ESD}_2(d;1)`$ and $`\mathrm{ESD}_1(d-2;1)`$ hold for every $`d\ge9`$, then $`Q_E(\mathrm{EXACT}^n_{2,n-2})=n-3`$ for every $`n\ge6`$.”
- `exact-query-all-gaps.pdf`, Section 5 item 8: “$`\forall d\ge9 : \mathrm{ESD}_2(d;1)\land\mathrm{ESD}_1(d-2;1)`$, the hypothesis of Theorem 14(a).”
- `lean/ExactGapFamilyTwo/ExactGapFamilyTwo/StatementWeightOne.lean:21-24`: `theorem statement_of_ESD_weight_one (h : ∀ d, 9 ≤ d → BaseESDAll 2 d 1 ∧ BaseESDAll 1 (d - 2) 1) : Statement`

## Reproduction

```sh
git clone https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results.git
cd continuable-intelligence-mathematical-results
nl -ba problems/exact-query-all-gaps/README.md | sed -n '15p;33p'
pdftotext -layout problems/exact-query-all-gaps/exact-query-all-gaps.pdf - | rg -n -A2 'Theorem 14|ESD2 \(d; 1\)'
nl -ba problems/exact-query-all-gaps/lean/ExactGapFamilyTwo/ExactGapFamilyTwo/StatementWeightOne.lean | sed -n '19,26p'
```

## Expected vs actual

| | |
|---|---|
| **Expected** | The README hypothesis names the two rows and their fixed weight and shift: $`\mathrm{ESD}_2(d;1)`$ and $`\mathrm{ESD}_1(d-2;1)`$ for every $`d\ge9`$. |
| **Actual** | Both README statements say only “two degree-two rows” / “Two degree-two rows for $`d\ge9`$”, omitting the weight $`1`$ and the shifted row $`\mathrm{ESD}_1(d-2;1)`$. |

## Proposed fix

In both `problems/exact-query-all-gaps/README.md:15` and `README.md:33`, replace the generic phrase with the specific hypothesis: “If the fixed-weight rows $`\mathrm{ESD}_2(d;1)`$ and $`\mathrm{ESD}_1(d-2;1)`$ hold for every $`d\ge9`$, then $`Q_E(\mathrm{EXACT}^n_{2,n-2})=n-3`$ for every $`n\ge6`$.” This matches Theorem 14(a), Section 5 item 8, and `statement_of_ESD_weight_one`. No Lean statement, proof, or theorem text changes are needed.

## Acceptance criteria

- [ ] Both README occurrences of the Theorem 14 hypothesis state the weight $`1`$ and the shifted row $`\mathrm{ESD}_1(d-2;1)`$.
- [ ] The README matches Theorem 14(a), Section 5 item 8, and `StatementWeightOne.lean`.
- [ ] No Lean statement, proof, or source logic is changed.
