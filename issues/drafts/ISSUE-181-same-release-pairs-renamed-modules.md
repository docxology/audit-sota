---
id: ISSUE-181
title: "Two same-release companion pairs share core Lean proof and counterexample modules under renamed namespaces without cross-reference or code-reuse disclosure"
severity: minor
priority: P3
category: duplication
labels: ["documentation", "provenance", "duplication", "lean"]
confidence: high
submit_ready: true
affected:
  - "problems/unitary-evolution-dilations/README.md:20"
  - "problems/unitary-evolution-dilations/lean/README.md:18-30"
  - "problems/evolution-dilations/README.md:19"
  - "problems/evolution-dilations/lean/README.md:22-30"
  - "problems/gaussian-ridge-approximation/README.md:47"
  - "problems/gaussian-ridge-approximation/lean/README.md:20-35"
  - "problems/ridge-depth-separation/README.md:36"
  - "problems/ridge-depth-separation/lean/README.md:20-35"
  - "README.md:34,44,128,420"
  - "commit d4a06d49ec8641a3e308f8447216cdc5d2685bb2"
source_finding_ids: []
source_candidate_ids: []
---

## Summary

Two pairs of same-release records ship core Lean proof/counterexample modules under renamed namespaces with no reciprocal cross-link or code-reuse disclosure.

1. `unitary-evolution-dilations` and `evolution-dilations` share seven core modules — `FiniteKernel`, `ChronologicalGram`, `KernelFeatures`, and the `L^2(R)` `Counterexample` family — including the same definitions/theorems such as `kernelForm` and `QL`. Their READMEs/Lean READMEs describe the mathematical results without saying the Lean development is shared or duplicated.
2. `gaussian-ridge-approximation` and `ridge-depth-separation` share all 136 code lines of `GaussianRidge/Oscillation.lean` inside `RidgeDepthSeparation/Energy.lean`, and all 54 code lines of `GaussianRidge/Profile.lean` inside `RidgeDepthSeparation/Density.lean` (for example `integral_sin_sq_half` and `exists_measurable_profile`). Their READMEs and Lean READMEs have no reciprocal disclosure.

The mathematical statements and proofs are not challenged; the missing provenance and cross-links hide that the two pairs have shared formal cores.

## Impact

The shared formal cores are invisible in the record-level documentation: readers may treat the two pairs as independent Lean developments, miss that errors or changes in the shared modules affect both records, and overlook the provenance relationship. The underlying theorems and Lean proofs are not shown to be false; this is a code-reuse disclosure and reciprocal-link defect.

## Evidence

- `problems/unitary-evolution-dilations/lean/UnitaryDilation/FiniteKernel.lean:13` and `problems/evolution-dilations/lean/EvolutionDilation/FiniteKernel.lean:13` define the same `kernelForm`; `Counterexample/Projection.lean:13` defines the same `QL` in both projects.
- `problems/unitary-evolution-dilations/README.md:20` and `problems/evolution-dilations/README.md:19` describe the Lean results without mentioning that seven modules are shared.
- `problems/gaussian-ridge-approximation/lean/GaussianRidge/Oscillation.lean:14,28` and `problems/ridge-depth-separation/lean/RidgeDepthSeparation/Energy.lean:14,28` contain the same `integral_sin_sq_half`/oscillation proof block; `Profile.lean:15` and `Density.lean:16` contain the same `exists_measurable_profile` theorem.
- No reciprocal links or code-reuse note appear in the two pairs' README, Lean README, or root catalogue entries (`README.md:34,44,128,420`).

## Reproduction

```sh
git clone https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results.git
cd continuable-intelligence-mathematical-results
git checkout d4a06d49ec8641a3e308f8447216cdc5d2685bb2
nl -ba problems/unitary-evolution-dilations/lean/UnitaryDilation/FiniteKernel.lean | sed -n '1,25p'
nl -ba problems/evolution-dilations/lean/EvolutionDilation/FiniteKernel.lean | sed -n '1,25p'
nl -ba problems/gaussian-ridge-approximation/lean/GaussianRidge/Oscillation.lean | sed -n '1,35p'
nl -ba problems/ridge-depth-separation/lean/RidgeDepthSeparation/Energy.lean | sed -n '1,35p'
rg -n -i 'shared|copied|adapted|companion|evolution-dilations|unitary-evolution|gaussian-ridge|ridge-depth' problems/unitary-evolution-dilations problems/evolution-dilations problems/gaussian-ridge-approximation problems/ridge-depth-separation -g 'README.md'
```

## Expected vs actual

| | |
|---|---|
| **Expected** | Each pair's README, Lean README, and catalogue summary includes a reciprocal companion link and an explicit code-reuse note naming the shared modules (with namespace-renaming noted). |
| **Actual** | Neither pair discloses the shared Lean modules or links the companion; the shared definitions/theorems appear only when comparing files directly. |

## Proposed fix

Add reciprocal companion/code-reuse notes to the README, Lean README, and catalogue summaries of `unitary-evolution-dilations` and `evolution-dilations` (naming the shared `FiniteKernel`, `ChronologicalGram`, `KernelFeatures`, and `Counterexample` modules) and of `gaussian-ridge-approximation` and `ridge-depth-separation` (naming the shared oscillation lemma block and `Profile`/`Density` material). Link the two records in each pair and consider consolidating the shared modules into a common support library. No theorem statement or Lean proof changes are required.

## Acceptance criteria

- [ ] Both pairs have reciprocal companion/code-reuse notes in README, Lean README, and catalogue surfaces.
- [ ] The notes name the shared/adapted modules and state the namespace-renaming where applicable.
- [ ] The shared-project reuse inventory mentions these pairs, which are invisible to exact-hash-only scanning.
- [ ] No theorem statement or proof is changed.
