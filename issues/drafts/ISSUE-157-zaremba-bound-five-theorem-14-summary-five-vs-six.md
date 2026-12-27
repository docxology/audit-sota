---
id: ISSUE-157
title: "zaremba-bound-five Theorem 14 summary says five obstructions but lists six-part theorem"
severity: minor
priority: P3
category: statement-fidelity
labels: ["statement-fidelity", "documentation"]
confidence: high
submit_ready: true
affected:
  - "problems/zaremba-bound-five-powers-of-seven/README.md:18,24-25,44,72"
  - "problems/zaremba-bound-five-powers-of-seven/zaremba-bound-five-powers-of-seven.pdf Abstract and Theorem 14"
  - "problems/zaremba-bound-five-powers-of-seven/lean/README.md:65-66"
  - "problems/zaremba-bound-five-powers-of-seven/lean/ZarembaSeven/LetteredLaws.lean:353"
  - "problems/zaremba-bound-five-powers-of-seven/lean/ZarembaSeven/PureDemand.lean:296"
  - "commit d4a06d49ec8641a3e308f8447216cdc5d2685bb2"
source_finding_ids: []
source_candidate_ids: []
---

## Summary

`problems/zaremba-bound-five-powers-of-seven/README.md:18` summarizes **Theorem 14** as “Five obstructions” and lists only `no_congruence_certificate`, `middle_word_wall`, `selfFold_junction_barrier`, `linkage_fold_blocked`, and `pure_prefix_exclusion`. It omits the classical-fold obstruction **Theorem 14(c)** (`oddOrb_classical_even`) and its even-exponent condition—if $`1\le z\le6`$ and $`zq^2=7^n`$, then $`z=1`$ and $`n`$ is even; a classical fold with letters at most five never lands on an odd power of seven—and it also omits the suffix half of part (f), `pure_suffix_exclusion` (“no pure name whose odd production keeps the name as its right half”).

The same README at line 44 and the formalization table at line 72 say “six obstructions.” The Lean README at lines 65-66 lists the full seven declarations (`no_congruence_certificate`, `middle_word_wall`, `oddOrb_classical_even`, `selfFold_junction_barrier`, `linkage_fold_blocked`, `pure_prefix_exclusion`, `pure_suffix_exclusion`), and the Lean theorems `pure_prefix_exclusion` (`LetteredLaws.lean:353`) and `pure_suffix_exclusion` (`PureDemand.lean:296`) both exist. However, the README table row at line 72 includes `oddOrb_classical_even` and `pure_prefix_exclusion` but omits `pure_suffix_exclusion`.

Importantly, `oddOrb_classical_even` is **not** uncredited: `README.md:24` (“Proved again here, with credit”) explicitly credits the classical-fold obstruction (Theorem 14(c), `oddOrb_classical_even`) to T. B. Hughes, Lemma 3(2). The note's abstract says “Five further obstructions … follow (Theorem 14…)” and separately lists the classical-fold obstruction among the results claimed earlier by Hughes that are proved again in the kernel; the five further/new parts are (a), (b), (d), (e), and (f) (with (c) a credited re-proof), while Theorem 14 has six labelled parts (a)-(f), with (f) containing both pure-name clauses. The issue is therefore an internal five-vs-six and missing-declaration mismatch, not a missing credit.

## Impact

The main contribution bullet at `README.md:18` omits a credited part of Theorem 14 (with its even-exponent condition) and the suffix clause, contradicting the same README's lines 44 and 72, the Lean README, and the note's six labelled parts (a)-(f). Readers relying on the contribution summary see a five-part theorem while the formalization table and Lean list a sixth obstruction (and seven declarations). The theorem and Lean proofs are correct; only the summary and table need alignment.

## Evidence

- `problems/zaremba-bound-five-powers-of-seven/README.md:18` — “**Theorem 14.** Five obstructions: no congruence on the denominator excludes a power of seven; a middle word gluing words of $`7^c`$ and $`7^{c_2}`$ into a word of $`7^{c+c_2+1}`$ is the single letter $`6`$ (the prime-seven form of a statement for the prime eleven in the README of Svyable/zaremba-fold); a junction of two self-folds of words of $`7^a`$, $`a\ge2`$, onto $`7^N`$, $`N\ge2a+2`$, has self-fold connectors one; a word of $`7^c`$, one letter and a classical fold word of $`2^b7^c`$ with $`4c<b`$ never glue to a power of seven; and no system has a pure name that is its own left half (`no_congruence_certificate`, `middle_word_wall`, `selfFold_junction_barrier`, `linkage_fold_blocked`, `pure_prefix_exclusion`).”
- `problems/zaremba-bound-five-powers-of-seven/README.md:24-25` — “Proved again here, with credit. This package also gives an independent proof, checked by the Lean kernel, of a result claimed earlier: T. B. Hughes, Theorem 1 … The reduction to odd exponents (Theorem 4, `statement_of_odd_shaped`) is his Proposition 4 read as an induction, and the classical-fold obstruction (Theorem 14(c), `oddOrb_classical_even`) is his Lemma 3(2).”
- `problems/zaremba-bound-five-powers-of-seven/README.md:44` — “The note adds … Theorem 14 (six obstructions) …”
- `problems/zaremba-bound-five-powers-of-seven/README.md:72` — table row “| Theorem 14 | six obstructions |” lists `no_congruence_certificate`, `middle_word_wall`, `oddOrb_classical_even`, `selfFold_junction_barrier`, `linkage_fold_blocked`, `pure_prefix_exclusion`; it omits `pure_suffix_exclusion`.
- `problems/zaremba-bound-five-powers-of-seven/lean/README.md:65-66` — “* Theorem 14. `no_congruence_certificate`, `middle_word_wall`, `oddOrb_classical_even`, `selfFold_junction_barrier`, `linkage_fold_blocked`, `pure_prefix_exclusion`, `pure_suffix_exclusion`.”
- `problems/zaremba-bound-five-powers-of-seven/lean/ZarembaSeven/LetteredLaws.lean:353` — `theorem pure_prefix_exclusion ...`
- `problems/zaremba-bound-five-powers-of-seven/lean/ZarembaSeven/PureDemand.lean:296` — `theorem pure_suffix_exclusion ...`
- `problems/zaremba-bound-five-powers-of-seven/zaremba-bound-five-powers-of-seven.pdf`, Theorem 14 — has six labelled parts: (a) no congruence; (b) middle word $`6`$; (c) “If $`1\le z\le6`$ and $`zq^2=7^n`$, then $`z=1`$ and $`n`$ is even: a classical fold with letters at most five never lands on an odd power of seven [3, Lemma 3(2)]”; (d) self-folds; (e) linkage; (f) pure name with $`X_0\star=Y_0\star=X_1\star=\star`$ or $`X_0\star=Y_0\star=Y_1\star=\star`$.
- `zaremba-bound-five-powers-of-seven.pdf` Abstract — “Five further obstructions, a calibration system and a theorem on tower systems follow (Theorem 14, Proposition 15, Theorem 16)”; “Along the way we give kernel-checked proofs of results claimed earlier by Hughes: the doubling …, the reduction to odd exponents and the classical-fold obstruction.” Thus the abstract's “five further” counts new obstructions beyond the credited classical-fold re-proof; it is not a count of five total Theorem 14 parts.

## Reproduction

```sh
git clone https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results.git
cd continuable-intelligence-mathematical-results
git checkout d4a06d49ec8641a3e308f8447216cdc5d2685bb2

nl -ba problems/zaremba-bound-five-powers-of-seven/README.md | sed -n '18p;24,25p;44p;72p'
nl -ba problems/zaremba-bound-five-powers-of-seven/lean/README.md | sed -n '63,68p'
nl -ba problems/zaremba-bound-five-powers-of-seven/lean/ZarembaSeven/LetteredLaws.lean | sed -n '348,358p'
nl -ba problems/zaremba-bound-five-powers-of-seven/lean/ZarembaSeven/PureDemand.lean | sed -n '291,302p'
pdftotext problems/zaremba-bound-five-powers-of-seven/zaremba-bound-five-powers-of-seven.pdf - | grep -n -A3 -B3 'Five further obstructions'
```

## Expected vs actual

| | |
|---|---|
| **Expected** | `README.md:18` labels Theorem 14 with six obstructions (or clearly distinguishes five new obstructions plus the credited classical-fold re-proof), includes Theorem 14(c) with its even-exponent condition and Hughes Lemma 3(2) credit consistent with line 24, and includes both pure-name clauses (`pure_prefix_exclusion` and `pure_suffix_exclusion`); the table at line 72 lists `pure_suffix_exclusion` as well. |
| **Actual** | `README.md:18` says “Five obstructions” and lists only five declarations, omitting `oddOrb_classical_even` (Theorem 14(c)) and `pure_suffix_exclusion`; line 72 says six obstructions but omits `pure_suffix_exclusion`; line 24 already credits the classical-fold obstruction to Hughes Lemma 3(2), and lines 44/72 and Lean README say six. |

## Proposed fix

1. Rewrite `README.md:18` to align with lines 24, 44, 72 and the note: say “Six obstructions” (or explicitly “Five new obstructions plus the re-proved classical-fold obstruction”) and include part (c) with its condition and credit (“the classical-fold obstruction (Theorem 14(c), `oddOrb_classical_even`), credited to Hughes Lemma 3(2): if $`1\le z\le6`$ and $`zq^2=7^n`$ then $`z=1`$ and $`n`$ is even”) and both pure-name clauses (`pure_prefix_exclusion` and `pure_suffix_exclusion`), restoring the missing conditions from the note.
2. Add `pure_suffix_exclusion` to the Theorem 14 declaration list in the table at `README.md:72` (and keep `oddOrb_classical_even` there).
3. Keep the credit paragraph at lines 24-25 as is; do not remove or reattribute `oddOrb_classical_even`.
4. Do not change any theorem, proof, or Lean source; align the summary/table only.

## Acceptance criteria

- [ ] `README.md:18` no longer says “Five obstructions” without qualification; it labels six obstructions (or clearly distinguishes five new + credited classical-fold re-proof) and includes `oddOrb_classical_even` with its even-exponent condition and Hughes Lemma 3(2) credit.
- [ ] `README.md:18` includes both `pure_prefix_exclusion` and `pure_suffix_exclusion` (or explicitly states both pure-name clauses).
- [ ] The table at `README.md:72` lists `pure_suffix_exclusion` alongside the other six declarations, consistent with `lean/README.md:65-66`.
- [ ] No theorem, proof, or Lean source is changed.

## Notes / uncertainty

`oddOrb_classical_even` is already explicitly credited at `README.md:24` to Hughes Lemma 3(2), so this is not an attribution issue; the validator nuance is that line 18's “Five obstructions” should not be framed as omitting credit. The PDF abstract's “Five further obstructions” counts the new parts of Theorem 14, excluding the credited classical-fold re-proof (c); the theorem has six labelled parts (a)-(f), and part (f) has two pure-name declarations. The off-by-one in the cited README line for the credit paragraph (`README.md:24` in the pinned commit; line 25 is blank) does not affect the substance.
