---
id: ISSUE-143
title: "chebyshev-center-regularization README links omit the η=1 counterexample clause"
severity: minor
priority: P3
category: statement-fidelity
labels: ["statement-fidelity", "verification"]
confidence: high
submit_ready: true
affected:
  - "problems/chebyshev-center-regularization/README.md:15,32,34"
  - "problems/chebyshev-center-regularization/lean/ChebyshevRegularization/Statement.lean:64-71"
  - "problems/chebyshev-center-regularization/lean/ChebyshevRegularization/Main.lean:97-103"
  - "problems/chebyshev-center-regularization/lean/README.md:17"
  - "commit d4a06d49ec8641a3e308f8447216cdc5d2685bb2"
source_finding_ids: []
source_candidate_ids: []
---

## Summary

`problems/chebyshev-center-regularization/README.md:15` states Theorem 1 with two parts: the recovery equivalence for every `m` and every `Λ` with `ΛΛ* = Id_m` and `ker P ∩ ker Λ = {0}` if and only if `P` is a scaled projection, and the quantitative existence clause “If $`P`$ is not a scaled projection, a counterexample exists with $`\eta=1`$.”

The linked `Statement` type (`lean/ChebyshevRegularization/Statement.lean:64-71`) and its theorem `ChebyshevRegularization.main` (`Main.lean:228`, linked from `README.md:34`) formalize only the equivalence. The equal-tolerance counterexample clause is proved separately by `ChebyshevRegularization.exists_observation` (`Main.lean:97-103`), whose conclusion explicitly contains `(feasible P Λ y ε 1).Nonempty` and `c ∉ closure (regularizers P Λ y)`. The formalization notes `lean/README.md:17` map `ChebyshevRegularization.exists_observation` alongside `Statement` and `main`, but the root README footer at `README.md:34` omits it, so a reader following the advertised model-map links sees only the equivalence and cannot locate the `η=1` clause.

## Impact

A reader checking whether the displayed equal-tolerance counterexample clause of Theorem 1 is formalized is directed by the root README only to `main`, whose statement is `(∀ m Λ, ... RegularizationRecovers P Λ) ↔ IsScaledProjection P`. The clause is in fact kernel-checked by `exists_observation`; the defect is statement packaging and link fidelity, not a mathematical error. The mention at `README.md:32` that “Lean proves both theorems as equivalences” gives no indication that the separate `η=1` existence clause is supplied by another declaration.

## Evidence

- `problems/chebyshev-center-regularization/README.md:15` — “**Theorem 1.** Regularization recovers the center for $`(P,\Lambda)`$ for every $`m`$ and every $`\Lambda`$ with $`\Lambda\Lambda^*=\mathrm{Id}_m`$ and $`\ker P\cap\ker\Lambda=\{0\}`$ if and only if $`P`$ is a scaled projection. If $`P`$ is not a scaled projection, a counterexample exists with $`\eta=1`$.”
- `problems/chebyshev-center-regularization/README.md:32` — “Lean proves both theorems as equivalences, and every proposition and lemma of the argument.”
- `problems/chebyshev-center-regularization/README.md:34` — links `ChebyshevRegularization.main`, `ChebyshevRegularization.observation_main`, `ChebyshevRegularization.recovers_of_scaled`, and `ChebyshevRegularization.plane_not_mem`; `exists_observation` is not linked.
- `problems/chebyshev-center-regularization/lean/ChebyshevRegularization/Statement.lean:64-71` — `def Statement : Prop := ... (∀ (m : ℕ) (Λ : H →ₗ[ℝ] EuclideanSpace ℝ (Fin m)), Λ ∘ₗ LinearMap.adjoint Λ = LinearMap.id → LinearMap.ker P ⊓ LinearMap.ker Λ = ⊥ → RegularizationRecovers P Λ) ↔ IsScaledProjection P`; there is no `η=1` or counterexample-existence conjunct.
- `problems/chebyshev-center-regularization/lean/ChebyshevRegularization/Main.lean:97-103` — `theorem exists_observation ... (hP : ¬ IsScaledProjection P) : ∃ (m : ℕ) (Λ : ...) (y : ...) (ε : ℝ) (c : H), Λ ∘ₗ LinearMap.adjoint Λ = LinearMap.id ∧ LinearMap.ker P ⊓ LinearMap.ker Λ = ⊥ ∧ 0 < ε ∧ (feasible P Λ y ε 1).Nonempty ∧ IsChebyshevCenter (feasible P Λ y ε 1) c ∧ c ∉ closure (regularizers P Λ y)`.
- `problems/chebyshev-center-regularization/lean/README.md:17` — table row `| `thm:model` | `ChebyshevRegularization.Statement`, `ChebyshevRegularization.main`, `ChebyshevRegularization.exists_observation` |`.

## Reproduction

```sh
git clone https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results.git
cd continuable-intelligence-mathematical-results
git checkout d4a06d49ec8641a3e308f8447216cdc5d2685bb2
nl -ba problems/chebyshev-center-regularization/README.md | sed -n '15p;32,34p'
nl -ba problems/chebyshev-center-regularization/lean/ChebyshevRegularization/Statement.lean | sed -n '64,71p'
nl -ba problems/chebyshev-center-regularization/lean/ChebyshevRegularization/Main.lean | sed -n '97,103p;228p'
nl -ba problems/chebyshev-center-regularization/lean/README.md | sed -n '17p'
grep -n 'exists_observation' problems/chebyshev-center-regularization/README.md || true
```

## Expected vs actual

| | |
|---|---|
| **Expected** | The root README footer or formal-scope text links `ChebyshevRegularization.exists_observation` (or a named theorem/Statement covering the `η=1` clause), and distinguishes `Statement`/`main` (the equivalence) from the declaration supplying the equal-tolerance counterexample. |
| **Actual** | `README.md:34` links only `main`, `observation_main`, `recovers_of_scaled`, and `plane_not_mem`; `Statement`/`main` state only the equivalence, while the proved `η=1` clause sits in the unlinked `exists_observation` declaration. |

## Proposed fix

Link `ChebyshevRegularization.exists_observation` (`lean/ChebyshevRegularization/Main.lean#L97`) from the root README footer at `README.md:34`, or expose the equal-tolerance counterexample clause in a named theorem/Statement. State explicitly in the README or formal-scope text that `Statement`/`main` cover the recovery equivalence while `exists_observation` supplies the `η=1` counterexample clause. No theorem, proof, or Lean source change is required; the declaration is already proved and mapped at `lean/README.md:17`.

## Acceptance criteria

- [ ] The root README links or names the declaration that proves the `η=1` counterexample clause of Theorem 1.
- [ ] The README/formal-scope wording distinguishes the equivalence (`Statement`/`main`) from the equal-tolerance existence clause (`exists_observation`).
- [ ] No theorem, proof, or Lean source is changed.

## Notes / uncertainty

The equivalence and the `η=1` existence statement are both checked by the Lean kernel; this is a statement-packaging and link-fidelity issue, not a false or missing theorem. It expands public issue #20 to this record. No statement of the underlying mathematical result needs weakening.
