---
id: ISSUE-149
title: "mub-ten Theorem 9 omits m >= 3 and balanced-vector hypotheses in the conference-matrix clause"
severity: medium
priority: P2
category: statement-fidelity
labels: ["statement-fidelity", "documentation"]
confidence: high
submit_ready: true
affected:
  - "problems/mub-ten-six-parity-classes/README.md:32"
  - "problems/mub-ten-six-parity-classes/lean/MubTenMaximum/MubTenMaximum/Turyn.lean:13,148-154,241-265"
  - "problems/mub-ten-six-parity-classes/mub-ten-six-parity-classes.pdf Theorem 9(c)"
  - "commit d4a06d49ec8641a3e308f8447216cdc5d2685bb2"
source_finding_ids: []
source_candidate_ids: []
---

## Summary

The conference-matrix clause of Theorem 9 in `problems/mub-ten-six-parity-classes/README.md:32` states: “for a conference matrix `C` of order `2m`, `m` odd, the sign involutions of `1` and `(C+i1)/√(2m)` never anticommute”. It omits two hypotheses present in the research note's Theorem 9(c) and in the Lean theorem `MubTenMaximum.turyn_not_anticomm`: the order must have odd `m ≥ 3`, and the sign vectors must be balanced. Without `m ≥ 3`, the README statement is false at the boundary `m = 1` (`d = 2`), where a conference matrix of order 2 exists and its sign involutions do anticommute. Without the balanced-vector hypothesis, the statement is also incomplete relative to the note and Lean formalization.

The note PDF's Theorem 9(c) states: “For odd `m ≥ 3`, a conference matrix `C` of order `2m` and balanced `e0`, `e1`, `s(1, e0)` and `s(turyn(C), e1)` do not anticommute.” The Lean theorem at `Turyn.lean:151-154` takes `(hm : Odd m) (h3 : 3 ≤ m)` and `(h₀ : BalancedSigns e₀) (h₁ : BalancedSigns e₁)`, and its module docstring at line 13 says “for every odd `m ≥ 3` and every conference matrix of order `2m`: for every pair of balanced sign vectors `e₀, e₁`”. Only the README statement drops them.

## Impact

The README is the public numbered theorem list for the record. As written, its Theorem 9 conference-matrix clause makes an unqualified claim over all odd `m`, which is false at `d = 2`, and omits the balanced-vector restriction used by the note and Lean proof. Readers relying on the README receive a stronger and incomplete statement than the verified one. The research note, Lean theorem, and proofs are correct and unaffected.

## Evidence

- `problems/mub-ten-six-parity-classes/README.md:32` — “9. **Theorem 9** (two triples). No Gaussian Hadamard matrix of odd order $`m\ge3`$ exists; for a conference matrix $`C`$ of order $`2m`$, $`m`$ odd, the sign involutions of $`\mathbf 1`$ and $`(C+i\mathbf 1)/\sqrt{2m}`$ never anticommute; the chirp triple $`(\mathbf 1,F_{10},C_{10})`$ carries pairwise anticommuting balanced involutions; a triple $`(\mathbf 1,T_{10},K)`$ through the Paley–Turyn basis $`T_{10}`$ exists and carries none.”
- `problems/mub-ten-six-parity-classes/lean/MubTenMaximum/MubTenMaximum/Turyn.lean:13-15` — “`turyn_not_anticomm` (for every odd `m ≥ 3` and every conference matrix of order `2 m`): for every pair of balanced sign vectors `e₀, e₁`, `diag(e₀)` and `W diag(e₁) Wᴴ / n` do not anticommute.”
- `.../Turyn.lean:148-154` — docstring and theorem:
  “/-- For `d = 2 m`, `m` odd, `m ≥ 3`, and every conference matrix `C` of order `d`, the MU pair `(1, turyn C)` carries no balanced signs `e₀, e₁` with `signInv 1 e₀` and `signInv (turyn C) e₁` anticommuting. -/”
  `theorem turyn_not_anticomm {m : ℕ} (hm : Odd m) (h3 : 3 ≤ m)`
  `    {C : Matrix (Fin (2 * m)) (Fin (2 * m)) ℤ} (hC : IsConference C) (e₀ e₁ : Fin (2 * m) → ℂ)`
  `    (h₀ : BalancedSigns e₀) (h₁ : BalancedSigns e₁) :`
  `    ¬ (signInv 1 e₀ * signInv (turyn C) e₁ = -(signInv (turyn C) e₁ * signInv 1 e₀)) := by`
- `.../Turyn.lean:10-12` — the `IsConference` definition: “`IsConference C`: an integer conference matrix of order `n` (symmetric, zero diagonal, `±1` off the diagonal, `C C = (n - 1) 1`).”
- Boundary counterexample at `m = 1` (`d = 2`): `C = paley1 = !![0, 1; 1, 0]` is an integer conference matrix of order `2` (`Cᵀ = C`, zero diagonal, ±1 off-diagonal, `C C = 1 = (2 - 1) I`). By `.../Turyn.lean:243-254`, `anticomm_of_order_two` proves that any unitary pair and any balance anticommute at order 2; `.../Turyn.lean:255-265` defines `paley1`, proves `paley1_isConference`, and states `turyn_two_anticomm_witness`: there is a balanced `e` for which `signInv 1 e * signInv (turyn paley1) e = -(signInv (turyn paley1) e * signInv 1 e)`. Thus the README's unqualified claim for odd `m` is false at `m = 1`.
- `problems/mub-ten-six-parity-classes/mub-ten-six-parity-classes.pdf`, Theorem 9(c) — “For odd `m ≥ 3`, a conference matrix `C` of order `2m` and balanced `e0`, `e1`, `s(1, e0)` and `s(turyn(C), e1)` do not anticommute; in particular for `T10`.”

## Reproduction

```sh
git clone https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results.git
cd continuable-intelligence-mathematical-results
git checkout d4a06d49ec8641a3e308f8447216cdc5d2685bb2
nl -ba problems/mub-ten-six-parity-classes/README.md | sed -n '30,34p'
nl -ba problems/mub-ten-six-parity-classes/lean/MubTenMaximum/MubTenMaximum/Turyn.lean | sed -n '10,15p;148,155p;241,266p'
pdftotext -layout problems/mub-ten-six-parity-classes/mub-ten-six-parity-classes.pdf - | grep -A5 'Theorem 9'
```

## Expected vs actual

| | |
|---|---|
| **Expected** | README Theorem 9's conference-matrix clause states both the `m ≥ 3` condition and the balanced sign-vector hypothesis, matching note Theorem 9(c) and Lean `turyn_not_anticomm`. |
| **Actual** | README states the clause for every odd `m` without `m ≥ 3` and without mentioning balanced sign vectors; the unqualified clause is false at `m = 1` (`d = 2`). |

## Proposed fix

Amend the conference-matrix clause of `problems/mub-ten-six-parity-classes/README.md:32` to include both hypotheses, for example: “for a conference matrix `C` of order `2m`, `m ≥ 3` odd, and balanced sign vectors `e₀, e₁`, the sign involutions of `1` and `(C+i1)/√(2m)` never anticommute”, matching note Theorem 9(c) and `turyn_not_anticomm`. No Lean or proof changes are needed.

## Acceptance criteria

- [ ] `problems/mub-ten-six-parity-classes/README.md:32` states `m ≥ 3` (odd) and the balanced sign-vector hypothesis in the conference-matrix clause of Theorem 9.
- [ ] The README clause matches note Theorem 9(c) and Lean `turyn_not_anticomm`.
- [ ] No theorem, proof, note, or Lean source is changed.

## Notes / uncertainty

The omission is confined to the README transcription: the note PDF, Lean docstring, and Lean theorem already contain `m ≥ 3` and `BalancedSigns`. The `m = 1` counterexample is non-vacuous by the Lean `IsConference` definition and is explicitly formalized by `anticomm_of_order_two` and `turyn_two_anticomm_witness`.
