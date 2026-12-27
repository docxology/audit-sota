---
id: ISSUE-173
title: "mub-ten-six-parity-classes README Theorem 4 (Gaussian class) omits the hypothesis that the middle matrix H2 is unitary"
severity: minor
priority: P3
category: statement-fidelity
labels: ["statement-fidelity", "lean", "documentation"]
confidence: high
submit_ready: true
affected:
  - "problems/mub-ten-six-parity-classes/README.md:10"
  - "problems/mub-ten-six-parity-classes/README.md:27"
  - "problems/mub-ten-six-parity-classes/lean/MubSixMaximum/MubSixMaximum/TwoAdicParity.lean:403-412"
  - "problems/mub-ten-six-parity-classes/mub-ten-six-parity-classes.pdf, Theorem 4(b)"
  - "commit d4a06d49ec8641a3e308f8447216cdc5d2685bb2"
source_finding_ids: []
source_candidate_ids: []
---

## Summary

`problems/mub-ten-six-parity-classes/README.md:10` and `problems/mub-ten-six-parity-classes/README.md:27` state the Gaussian-rational three-basis exclusion without requiring the middle matrix `H2` to be unitary. The research note's Theorem 4(b) requires `H2 unitary`, and the Lean theorem `no_three_gaussRational` includes `(u₂ : H₂ ∈ unitaryGroup (Fin (2 * m)) ℂ)`; its docstring at `TwoAdicParity.lean:405` states “Only the middle basis needs unitarity; the others enter through their entries.” Both README statements should restore the middle-matrix unitarity hypothesis.

The Lean declaration and the research note are unaffected; this is a statement-fidelity defect in the README wording.

## Impact

Without the `H2`-unitarity hypothesis the README states a stronger Gaussian-rational exclusion than the note and Lean prove. A reader comparing the README, the note, and `no_three_gaussRational` sees mismatched hypotheses, and a formalization attempt starting from the README wording would not match the checked theorem. The quantitative results and all Lean proofs remain valid.

## Evidence

- `problems/mub-ten-six-parity-classes/README.md:10` — “for every odd $`m`$, no three Gaussian-rational matrices unbiased to the identity are pairwise unbiased, so no four mutually unbiased bases of $`\mathbb C^{2m}`$ have transitions in $`\mathbb Q(i)/\sqrt{2m}`$ (`no_three_gaussRational`, `no_four_qi`, at $`d=10`$ `no_four_qi_ten`);”
- `problems/mub-ten-six-parity-classes/README.md:27` — “**Theorem 4** (the Gaussian class). For $`d=2m`$, $`m`$ odd: no three matrices unbiased to $`\mathbf 1`$ with $`L\sqrt d H\in M_d(\mathbb Z[i])`$, $`L`$ odd, are pairwise unbiased; every matrix unbiased to $`\mathbf 1`$ with entries in $`\mathbb Q(i)/\sqrt d`$ has such an $`L`$; and no four mutually unbiased bases have all transitions $`\sqrt d B_0^*B_i`$ in $`\mathbb Q(i)`$.”
- `problems/mub-ten-six-parity-classes/lean/MubSixMaximum/MubSixMaximum/TwoAdicParity.lean:403-412` — docstring: “Only the middle basis needs unitarity; the others enter through their entries.” Theorem: `theorem no_three_gaussRational {m : ℕ} (hm : Odd m) ... (u₂ : H₂ ∈ unitaryGroup (Fin (2 * m)) ℂ) ... ¬ (Unbiased H₁ H₂ ∧ Unbiased H₁ H₃ ∧ Unbiased H₂ H₃)`.
- `problems/mub-ten-six-parity-classes/mub-ten-six-parity-classes.pdf`, Theorem 4(b) — “Call $H \in M_d(\mathbb C)$ Gaussian-rational if $L\sqrt d H \in M_d(\mathbb Z[i])$ for an odd $L$. No three Gaussian-rational $H_1, H_2, H_3$, each unbiased to $\mathbf 1$, $H_2$ unitary, are pairwise unbiased.”

## Reproduction

```sh
git clone https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results.git
cd continuable-intelligence-mathematical-results
git checkout d4a06d49ec8641a3e308f8447216cdc5d2685bb2
nl -ba problems/mub-ten-six-parity-classes/README.md | sed -n '10p;27p'
nl -ba problems/mub-ten-six-parity-classes/lean/MubSixMaximum/MubSixMaximum/TwoAdicParity.lean | sed -n '403,412p'
pdftotext problems/mub-ten-six-parity-classes/mub-ten-six-parity-classes.pdf - | grep -n -A2 -B1 'Gaussian-rational'
```

## Expected vs actual

| | |
|---|---|
| **Expected** | Both README statements include the middle-matrix unitarity hypothesis (`H2` unitary), matching Theorem 4(b) of the note and the `u₂` hypothesis of `no_three_gaussRational`. |
| **Actual** | `README.md:10` says “no three Gaussian-rational matrices unbiased to the identity are pairwise unbiased” and `README.md:27` says “no three matrices unbiased to `1` with `L√d H ∈ M_d(Z[i])`, `L` odd, are pairwise unbiased”; neither requires `H2` to be unitary. |

## Proposed fix

In `problems/mub-ten-six-parity-classes/README.md:10`, restore the middle-matrix unitarity condition, e.g. “for every odd $m$, no three Gaussian-rational matrices $H_1,H_2,H_3$ unbiased to the identity, with $H_2$ unitary, are pairwise unbiased, so …”. In `README.md:27`, write “no three matrices $H_1,H_2,H_3$ unbiased to $\mathbf 1$ with $L\sqrt d H_j\in M_d(\mathbb Z[i])$, $L$ odd, and $H_2$ unitary, are pairwise unbiased”. Match note Theorem 4(b) and `no_three_gaussRational`'s `u₂` hypothesis. Do not weaken the Lean theorem or the note; if a non-unitary-middle strengthening is intended, it needs a separate declaration and proof.

## Acceptance criteria

- [ ] `problems/mub-ten-six-parity-classes/README.md:10` and `:27` include `H2` unitarity in the three-matrix Gaussian-rational hypothesis.
- [ ] The README statements match Theorem 4(b) of the note and the `u₂` hypothesis in `no_three_gaussRational`.
- [ ] No Lean theorem, proof, note, or other mathematical statement is changed.

## Notes / uncertainty

Verified at commit `d4a06d49ec8641a3e308f8447216cdc5d2685bb2` against the README lines, the Lean theorem and docstring, and a `pdftotext` extraction of Theorem 4(b). The issue does not claim the non-unitary-middle statement is false; it claims only that the current README omits a hypothesis present in both the note and the Lean theorem.
