---
id: ISSUE-193
title: "mub-ten-six-parity-classes README Lemma 7 asserts complementary supports without the kernel-2, c-not-divisible-by-4 and entry-norm hypotheses of note Lemma 7(b) and split_support"
severity: minor
priority: P3
category: statement-fidelity
labels: ["statement-fidelity", "documentation"]
confidence: high
submit_ready: true
affected:
  - "problems/mub-ten-six-parity-classes/README.md:30"
  - "problems/mub-ten-six-parity-classes/mub-ten-six-parity-classes.pdf, Lemma 7(b)"
  - "problems/mub-ten-six-parity-classes/lean/MubTenMaximum/MubTenMaximum/FiveAndSplit.lean:128-136"
  - "commit d4a06d49ec8641a3e308f8447216cdc5d2685bb2"
source_finding_ids: []
source_candidate_ids: ["W17-R03-03"]
---

## Summary

`problems/mub-ten-six-parity-classes/README.md:30` summarizes Lemma 7(b) under only $\psi(c)=0$ and $EE^*=c\mathbf 1$ as saying “consecutive cross Grams have residues with product $0$, and their supports are complementary”. The note's Lemma 7(b) and the Lean theorem `MubTenMaximum.split_support` attach the support-complementarity/exactly-one-vanishing conclusion to extra hypotheses — every element of $\ker\psi \cap \ker(\psi \circ *)$ divisible by 2, $c$ not divisible by 4, and every entry $z$ of a cross Gram $X$ satisfying $z z^* = c$ — after which exactly one of $\psi(X_{ab})$, $\psi((X^*)_{ba})$ vanishes.

## Impact

Without the extra hypotheses the complementary-support/exactly-one-vanishing conclusion is false, so the README makes an overstrong unqualified claim in the public numbered theorem summary. The note's Lemma 7(b) and the Lean theorem are correct; this is a dropped-hypothesis defect in the README wording.

## Evidence

- `problems/mub-ten-six-parity-classes/README.md:30` — “7. **Lemma 7** (residue laws). $`E(E^\sigma)^{\mathsf T}=0`$ over a field gives $`2\,\mathrm{rank}\,E\le n`$; for a ring map $`\psi`$ to a field with $`\psi(c)=0`$ and $`EE^*=c\mathbf 1`$, $`\mathrm{rank}\,\psi(E)+\mathrm{rank}\,\psi(E^*)\le n`$, consecutive cross Grams have residues with product $`0`$, and their supports are complementary.”
- `problems/mub-ten-six-parity-classes/mub-ten-six-parity-classes.pdf`, Lemma 7(b) — “(b) Let R be a commutative ring with an involution, ψ : R → F a homomorphism to a field, c ∈ R with ψ(c) = 0, and E ∈ Mn(R) with EE∗ = c1. Then rank ψ(E) + rank ψ(E∗) ≤ n, and ψ(Xxy)ψ(Xyz) = 0 for Xxy = Ex∗Ey, Xyz = Ey∗Ez, Ey = E. If moreover every element of ker ψ ∩ ker(ψ ◦ ∗) is divisible by 2, c is not divisible by 4 and every entry z of X has zz∗ = c, then exactly one of ψ(Xab), ψ((X∗)ba) vanishes.”
- `problems/mub-ten-six-parity-classes/lean/MubTenMaximum/MubTenMaximum/FiveAndSplit.lean:128-136` — docstring: “Complementary supports: the residue matrices of a cross Gram `X` (entries of norm `c`) and of `Xᴴ`, read transposed, never vanish together and never both survive.” Theorem: `theorem split_support ... (hker : ∀ r : R, ψ r = 0 → ψ (star r) = 0 → ∃ s, r = 2 * s) {c : R} (hc : ψ c = 0) (hc4 : ∀ s : R, c ≠ 4 * s) ... (hX : ∀ a b, X a b * star (X a b) = c) (a b : Fin n) : (X.map ψ a b = 0 ∨ Xᴴ.map ψ b a = 0) ∧ ¬ (X.map ψ a b = 0 ∧ Xᴴ.map ψ b a = 0)`
- Counterexample: take $R = \mathbb Z[i]$ with $*$ complex conjugation, $\psi : \mathbb Z[i] \to \mathbb F_2$, $a+bi \mapsto (a+b) \bmod 2$, $c = 2$, and $E = [1+i]$. Then $\psi(c) = 0$ and $EE^* = (1+i)(1-i) = 2 = c\mathbf 1$, and every entry $z = 1+i$ of $X = [1+i]$ satisfies $z z^* = 2$, but $\psi(1+i) = 0$ and $\psi(1-i) = 0$, so both residues vanish and the supports are not complementary; $1+i \in \ker\psi \cap \ker(\psi \circ *)$ is not divisible by 2 in $\mathbb Z[i]$.

## Reproduction

```sh
git clone https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results.git
cd continuable-intelligence-mathematical-results
git checkout d4a06d49ec8641a3e308f8447216cdc5d2685bb2
nl -ba problems/mub-ten-six-parity-classes/README.md | sed -n '28,32p'
nl -ba problems/mub-ten-six-parity-classes/lean/MubTenMaximum/MubTenMaximum/FiveAndSplit.lean | sed -n '126,140p'
pdftotext problems/mub-ten-six-parity-classes/mub-ten-six-parity-classes.pdf - | grep -n -A6 'residue laws'
```

## Expected vs actual

| | |
|---|---|
| **Expected** | The README's Lemma 7 summary retains the conditional clause: if every element of $\ker \psi \cap \ker(\psi\circ *)$ is divisible by 2, $c$ is not divisible by 4, and every entry $z$ of a cross Gram $X$ has $z z^* = c$, then exactly one of $\psi(X_{ab})$ and $\psi((X^*)_{ba})$ vanishes (matching the note's Lemma 7(b) and `split_support`). |
| **Actual** | The README states “and their supports are complementary” unconditionally after only $\psi(c)=0$ and $EE^*=c\mathbf 1$, omitting the kernel-2, $c \nmid 4$ and entry-norm hypotheses. |

## Proposed fix

In `problems/mub-ten-six-parity-classes/README.md:30`, replace the final unqualified clause by the note's conditional clause: “and, if every element of $\ker\psi \cap \ker(\psi\circ *)$ is divisible by 2, $c$ is not divisible by 4, and every entry $z$ of a cross Gram $X$ has $z z^* = c$, then exactly one of $\psi(X_{ab})$ and $\psi((X^*)_{ba})$ vanishes (split_support)”. Optionally add `split_support`/`split_chain` to the Lemma 7 row of the formal-verification table. No note, Lean statement or proof change is needed.

## Acceptance criteria

- [ ] `problems/mub-ten-six-parity-classes/README.md:30` states the kernel-2, $c \nmid 4$ and entry-norm $z z^* = c$ hypotheses before the complementary-support/exactly-one-vanishing conclusion.
- [ ] The README matches the note's Lemma 7(b) and the `split_support` hypotheses.
- [ ] No Lean theorem, proof, or note statement is changed.

## Notes / uncertainty

Verified at commit `d4a06d49ec8641a3e308f8447216cdc5d2685bb2` against the README line, the extracted Lemma 7(b), and `FiveAndSplit.lean:128-136`. The note and Lean theorem are correct; the defect is confined to the README summary.
