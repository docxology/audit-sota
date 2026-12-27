---
id: ISSUE-183
title: "small-maximal-sidon-sets READMEs misstate the even-m field and the r=4,5 curve construction"
severity: minor
priority: P3
category: statement-fidelity
labels: ["documentation", "statement-fidelity"]
confidence: high
submit_ready: true
affected:
  - "README.md:394"
  - "problems/small-maximal-sidon-sets/README.md:3,21-24"
  - "problems/small-maximal-sidon-sets/lean/SmallMaximalSidon/Families.lean:247-286"
  - "problems/small-maximal-sidon-sets/lean/SmallMaximalSidon/Main.lean:141-164"
  - "commit d4a06d49ec8641a3e308f8447216cdc5d2685bb2"
source_finding_ids: []
source_candidate_ids: []
---

## Summary

The root catalogue summary (`README.md:394`) says the parity-check columns are the points of the three cubic curves $(x,0,x^3)$, $(0,y,y^3)$, $(z,z,z^3)$ over $\mathbb F_{2^m}$, and the record README says “the same three curves” give the maximal Sidon sets for $r\equiv3,4,5\pmod 6$ (`problems/small-maximal-sidon-sets/README.md:3`). Neither statement matches the actual construction, and the even-$m$ field is wrong.

The construction requires $q=2^m$ with $m$ odd so cubing is a bijection: for even $m\ge4$ Theorem 1 uses $q=2^{m-1}$ (for $m=4$, the README itself says $q=8$); for $m=4$ it additionally uses the quotient by one difference (`README.md:24`). For $r=4,5$, the curves over $\mathbb F_2$ do not give maximal Sidon sets; Lean proves those two cases by a separate small-case argument (`small_case`), not by the three curves (`Main.lean:141-164`). The stated theorems remain true; the defect is the mathematical description of the construction and the even-$m$ field.

## Impact

Readers trying to reconstruct the codes or Sidon sets from the advertised three-curve construction over $\mathbb F_{2^m}$ for even $m$ hit a non-injective cubing map and do not obtain the stated Sidon property; for $r=4,5$ the stated curve attribution is also wrong. This is a statement/description error in the root and record README, not a false formal theorem.

## Evidence

- `README.md:394`: “The parity check columns are the points of three cubic curves $`(x,0,x^3)`$, $`(0,y,y^3)`$, $`(z,z,z^3)`$ over $`\mathbb F_{2^m}`$, which form a maximal Sidon set; the same curves give linear codes of redundancy $`3m`$ and $`3m+2`$ and maximal Sidon sets of size at most $`3\cdot2^{r/3}`$ in $`\mathbb F_2^r`$ for $`r\equiv3,4,5\pmod6`$.”
- `problems/small-maximal-sidon-sets/README.md:3`: repeats “The same three curves” for the $r\equiv3,4,5$ families.
- `problems/small-maximal-sidon-sets/README.md:21`: “Let $`F=\mathbb F_q`$, $`q=2^m`$, $`m`$ odd, so that cubing is a bijection”; line 24 explicitly uses $q=8$ for $m=4$.
- `problems/small-maximal-sidon-sets/lean/SmallMaximalSidon/Families.lean:247-286`: `main_struik` handles $m=4$ by `golay_quotient` with $q=8$, and handles even $m\ge6$ by reducing to $q=2^{m-1}$ via `2*j+1`.
- `problems/small-maximal-sidon-sets/lean/SmallMaximalSidon/Main.lean:141-164`: `small_case` handles $r=4$ and $r=5$ using `exists_isMaximalSidon`, not the three-curve construction; `main_sidon` dispatches to it before the odd-case curve proof.

Explicit counterexample to the literal even-$m$ curve claim: in $\mathbb F_{16}$ with $\omega^2+\omega+1=0$ (so $\omega^3=1$), the four distinct points $(0;\omega^2,0,1)$, $(0;0,\omega^2,1)$, $(1;1,1,1)$, $(1;\omega,\omega,1)$ on the literal $q=2^4$ curves have equal pair sums, violating the Sidon property.

## Reproduction

```sh
git clone https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results.git
cd continuable-intelligence-mathematical-results
git checkout d4a06d49ec8641a3e308f8447216cdc5d2685bb2
nl -ba README.md | sed -n '388,398p'
nl -ba problems/small-maximal-sidon-sets/README.md | sed -n '1,25p'
nl -ba problems/small-maximal-sidon-sets/lean/SmallMaximalSidon/Families.lean | sed -n '245,290p'
nl -ba problems/small-maximal-sidon-sets/lean/SmallMaximalSidon/Main.lean | sed -n '140,168p'
```

## Expected vs actual

| | |
|---|---|
| **Expected** | The root and record README describe the correct parameters: for even $m\ge6$, the curves are over $q=2^{m-1}$; for $m=4$, they use $q=8$ and the stated quotient; the $r=4,5$ Sidon sets are attributed separately to the small-case argument (and the $r\equiv4,5$ curve construction, if stated, should use the parameters that actually work). |
| **Actual** | Both READMEs say the curves are over $\mathbb F_{2^m}$ and together give all $r\equiv3,4,5$ families, without the $q=2^{m-1}$ restriction or the separate $r=4,5$ argument. |

## Proposed fix

Correct `README.md:394` and `problems/small-maximal-sidon-sets/README.md:3,21-24`: state the odd-$q$ curve construction, the even-$m$ reduction to $q=2^{m-1}$ with the $m=4$ quotient, and that Lean's `small_case` supplies $r=4,5$ separately (not the three curves). Keep all formal statements and proofs unchanged.

## Acceptance criteria

- [ ] The root and record READMEs state the correct field parameter for even $m$ and $m=4$.
- [ ] The description of the $r=4,5$ maximal Sidon sets no longer attributes them to the three curves.
- [ ] No Lean statement, proof, or code is changed.
