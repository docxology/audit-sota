---
id: ISSUE-065
title: "Clarify that prescribed-rates-range quantifies over positive integer coefficients, not arbitrary positive coefficients"
severity: medium
priority: P2
category: statement-fidelity
labels: ["summary-drift", "statement-fidelity", "documentation"]
confidence: high
submit_ready: true
affected: ["README.md:398", "https://sotaresearch.org/assets/results.js (prescribed-rates-range summary)", "problems/prescribed-rates-range/README.md:3,7,9,19,27", "problems/prescribed-rates-range/lean/PrescribedRates/Statement.lean:9-11,31-36", "problems/prescribed-rates-range/lean/PrescribedRates/Counting.lean:64-70", "commit d4a06d49ec8641a3e308f8447216cdc5d2685bb2"]
source_finding_ids: []
source_candidate_ids: ["DEEP-C09-001"]
---

## Summary

The record opening and root/site catalogue summary say the counterexample defeats representations 'for any positive coefficients', while the body defines r_{A,b} only for positive integers b_1,...,b_h, Theorem 1 quantifies over 'no positive integers b_1,...,b_h', and the Lean Statement quantifies over b : Fin h -> Nat with 0 < b i. The pigeonhole argument counts BM+1 integer values and its Lean form uses Nat-valued coefficients. The wider real-coefficient reading is neither proved nor stated in the formal theorem.

## Impact

Readers and citers may attribute a stronger real-coefficient theorem to the record and Lean package; the abstract and catalogue summary should state the actual positive-integer domain.

## Evidence

- `problems/prescribed-rates-range/README.md:3` — Abstract: '... because an explicit continuous regular function f in that range is the counting function of no set A whose h-fold representation function has order f(x)^h/x, for any positive coefficients.'
- `problems/prescribed-rates-range/README.md:7,9` — The notation is defined for positive integers b_1,...,b_h; Theorem 1 says 'there are no positive integers b_1,...,b_h and no A subset Z_{>=0} ...'.
- `problems/prescribed-rates-range/README.md:19,27` — Pigeonhole: weighted sums in [0,BM] with B=b_1+...+b_h and BM+1 values; formal verification says 'every positive coefficient vector'.
- `problems/prescribed-rates-range/lean/PrescribedRates/Statement.lean:9-11,31-36` — rep uses b : Fin h -> Nat; Statement quantifies only over b : Fin h -> Nat with forall i, 0 < b i.
- `problems/prescribed-rates-range/lean/PrescribedRates/Counting.lean:64-70` — exists_rep_ge uses Nat-valued b and the bound ((sum i, b i) * M : Nat) + 1.
- `README.md:398 and https://sotaresearch.org/assets/results.js` — The root catalogue summary repeats 'for any positive coefficients'; the live results.js carries the same sentence.

## Reproduction

RAW=https://raw.githubusercontent.com/continuable-intelligence/continuable-intelligence-mathematical-results/d4a06d49ec8641a3e308f8447216cdc5d2685bb2; curl -sL "$RAW/problems/prescribed-rates-range/README.md" | nl -ba | sed -n '3p;7p;9p;19p;27p'; curl -sL "$RAW/README.md" | nl -ba | sed -n '398p'; curl -sL "$RAW/problems/prescribed-rates-range/lean/PrescribedRates/Statement.lean" | nl -ba | sed -n '9,11p;31,36p'; curl -sL https://sotaresearch.org/assets/results.js | grep -o 'for any positive coefficients' | head -2

## Expected vs actual

| | |
|---|---|
| **Expected** | The abstract, root/site summary and verification paragraph should state 'positive integer coefficients b_1,...,b_h', matching Theorem 1 and the Lean Statement; if the real-coefficient version is intended, it needs a separate statement and proof. |
| **Actual** | The opening paragraph, root/site summary and verification paragraph say 'any positive coefficients' / 'every positive coefficient vector', wider than the defined and proved positive-integer domain. |

## Proposed fix

Insert 'integer' in problems/prescribed-rates-range/README.md:3 and README.md:398 ('for any positive integer coefficients'), change README.md:27 to 'every positive integer coefficient vector', and ask maintainers to regenerate the public site summary. Optionally clarify the same point in the PDFs if they are regenerated from README. No Lean changes needed.

## Acceptance criteria

- [ ] Record README and root/site summary state positive integer coefficients (or link a separately proved real-coefficient theorem).
- [ ] The abstract wording matches Theorem 1 and PrescribedRates/Statement.lean without widening the quantifier domain.
- [ ] The verification paragraph at README.md:27 does not describe a wider domain than the formal statement.
