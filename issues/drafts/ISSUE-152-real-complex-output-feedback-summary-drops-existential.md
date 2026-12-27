---
id: ISSUE-152
title: "real-complex-output-feedback catalogue summary drops the existential quantifier"
severity: minor
priority: P3
category: statement-fidelity
labels: ["statement-fidelity", "documentation"]
confidence: medium
submit_ready: true
affected:
  - "README.md:203-204"
  - "problems/real-complex-output-feedback/README.md:3,9"
  - "problems/real-complex-output-feedback/lean/OutputFeedbackGap/Statement.lean:55-57,68"
  - "commit d4a06d49ec8641a3e308f8447216cdc5d2685bb2"
source_finding_ids: []
source_candidate_ids: []
---

## Summary

The root catalogue summary (`README.md:203-204`, also mirrored in the public site's catalogue summary) states: “A real linear plant with one input and one output can be stabilized by a complex static output feedback gain and by no real gain exactly when its state dimension is at least three, also among controllable and observable plants and for any numbers of inputs and outputs.” As literally written this is a universal claim about arbitrary real plants and is false. The record README's opening paragraph (`problems/real-complex-output-feedback/README.md:3`) is similarly ambiguous: “a real linear plant with one input and one output can be stabilized … exactly in the state dimensions `n ≥ 3`”. The precise Theorem 1 at line 9 and the Lean `HasGap`/`HasMinimalGap` declarations are existential: “some real plant with one input, one output and `n` states …” and `∃ A B C, …`.

A minimal counterexample to the universal reading is a three-state Hurwitz controllable and observable plant, for example `A = diag(-1, -2, -3)`, `B = (1, 1, 1)ᵀ`, `C = (1, 1, 1)`, with real gain `k = 0`. The plant is controllable and observable because `A` has distinct eigenvalues and `B`, `C` have nonzero components in every eigen-direction; `A` is Hurwitz; and `k = 0` is a real gain for which `A + kBC = A` is Hurwitz. Thus this `n = 3` plant is stabilized by a real gain, so it is not a plant “stabilized by a complex gain and by no real gain”. The theorem itself and Lean declarations are correct; the defect is the dropped existential in the headline-level statements.

## Impact

The root catalogue summary is a primary public-facing claim and feeds the site catalogue; its universal wording asserts something false for ordinary stable plants (even at `n = 3`), and the record README's opening sentence does not unambiguously match Theorem 1. Readers comparing the headline with Theorem 1 or the Lean formalization receive a stronger, false statement. The mathematical theorem and Lean proofs are unaffected.

## Evidence

- `README.md:203-204` — “**[Real and complex static output feedback](problems/real-complex-output-feedback/)** … A real linear plant with one input and one output can be stabilized by a complex static output feedback gain and by no real gain exactly when its state dimension is at least three, also among controllable and observable plants and for any numbers of inputs and outputs. The plant with $`(s+w)^n=a(s)+i\,b(s)`$, $`w=e^{i\pi/n}`$, is stabilized by the gain $`i`$, while $`a+kb`$ equals $`-1`$ at zero for every real $`k`$ and so has a positive root.”
- `problems/real-complex-output-feedback/README.md:3` — “We prove, in a precise form stated by us, that a real linear plant with one input and one output can be stabilized by a complex static output feedback gain and by no real gain exactly in the state dimensions $`n\ge3`$, also among controllable and observable plants, and the same for any numbers of inputs and outputs.”
- `problems/real-complex-output-feedback/README.md:9` — “**Theorem 1.** For $`n\ge1`$ the following are equivalent: (i) some real plant with one input, one output and $`n`$ states is stabilized by a complex gain and by no real gain; (ii) some controllable and observable such plant is; (iii) $`n\ge3`$.”
- `problems/real-complex-output-feedback/lean/OutputFeedbackGap/Statement.lean:55-57` — `def HasGap (n : ℕ) : Prop := ∃ (A : Matrix (Fin n) (Fin n) ℝ) (B : Matrix (Fin n) (Fin 1) ℝ) (C : Matrix (Fin 1) (Fin n) ℝ), ComplexStabilizable A B C ∧ ¬ RealStabilizable A B C`.
- `problems/real-complex-output-feedback/lean/OutputFeedbackGap/Statement.lean:68` — `def Statement : Prop := ∀ n : ℕ, (HasGap n ↔ 3 ≤ n) ∧ (HasMinimalGap n ↔ 3 ≤ n)`, where `HasMinimalGap` at lines 61–63 also begins with `∃ A B C`.
- Counterexample: `n = 3`, `A = diag(-1, -2, -3)`, `B = (1, 1, 1)ᵀ`, `C = (1, 1, 1)`, `k = 0`. `A` has distinct eigenvalues and both `B` and `C` have nonzero components along each eigenvector, so the plant is controllable and observable; `A` is Hurwitz; and `A + 0·BC = A` is Hurwitz, so the real gain `k = 0` stabilizes it. Hence the plant does not have a complex-versus-real gap despite having state dimension `3`.

## Reproduction

```sh
git clone https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results.git
cd continuable-intelligence-mathematical-results
git checkout d4a06d49ec8641a3e308f8447216cdc5d2685bb2
nl -ba README.md | sed -n '201,205p'
nl -ba problems/real-complex-output-feedback/README.md | sed -n '1,12p'
nl -ba problems/real-complex-output-feedback/lean/OutputFeedbackGap/Statement.lean | sed -n '53,69p'
```

## Expected vs actual

| | |
|---|---|
| **Expected** | The root catalogue summary (and its site mirror) and the record README opening state an existential claim — “some real linear plant …” — matching Theorem 1 (`some real plant`) and the Lean `HasGap`/`HasMinimalGap` declarations (`∃ A B C`). |
| **Actual** | The root summary uses a universal “A real linear plant … can be stabilized … exactly when its state dimension is at least three”, which is false for a stable controllable and observable 3-state plant; the record README opening is ambiguous; Theorem 1 and Lean are existential. |

## Proposed fix

Insert “some” (or “there exists”) in the root catalogue summary at `README.md:203-204`, in `problems/real-complex-output-feedback/README.md:3`, and in the public site catalogue summary mirror (e.g. “Some real linear plant with one input and one output can be stabilized by a complex static output feedback gain and by no real gain exactly when its state dimension is at least three; the same holds for controllable and observable plants, and for any numbers of inputs and outputs”). Keep Theorem 1, Theorem 3, and the Lean `HasGap`/`HasMinimalGap`/`Statement` declarations unchanged.

## Acceptance criteria

- [ ] `README.md:203-204` states an existential claim matching Theorem 1, e.g. “some real linear plant …”.
- [ ] `problems/real-complex-output-feedback/README.md:3` states the existential unambiguously, matching Theorem 1 line 9.
- [ ] The public site catalogue summary mirror (`results.js` equivalent) is updated consistently.
- [ ] No theorem, proof, or Lean source is changed.

## Notes / uncertainty

Confidence is medium because the record README's line 3 can be read existentially, but the root catalogue summary's universal wording (“A real linear plant … exactly when its state dimension is at least three”) is literally false; the counterexample is a genuine Hurwitz controllable and observable `n = 3` plant with real stabilizing gain `k = 0`, not a degenerate shape. The theorem and Lean formalization are correct and need no change.
