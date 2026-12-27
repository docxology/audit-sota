---
id: ISSUE-196
title: "mub-ten-six-parity-classes README Theorem 11 residue-data summary omits the FrameResidues self equation and distinct-index restrictions"
severity: minor
priority: P3
category: statement-fidelity
labels: ["statement-fidelity", "documentation"]
confidence: high
submit_ready: true
affected:
  - "problems/mub-ten-six-parity-classes/README.md:34"
  - "problems/mub-ten-six-parity-classes/mub-ten-six-parity-classes.pdf, Theorem 11(b)"
  - "problems/mub-ten-six-parity-classes/lean/MubTenMaximum/MubTenMaximum/FiveAdicFrames.lean:229-233,460-465"
source_finding_ids: []
source_candidate_ids: []
---

## Summary

`problems/mub-ten-six-parity-classes/README.md:34` summarizes the Theorem 11 residue-data nonexistence claim with only $`A_{ab}^{\mathsf T}A_{ac}=0`$ and $`A_{ab}^{\mathsf T}B_{ac}-B_{ab}^{\mathsf T}A_{ac}=-A_{bc}`$. It omits the self equation $`A_{ab}^{\mathsf T}B_{ab}-B_{ab}^{\mathsf T}A_{ab}=0`$ and the distinct-index restrictions. The note's Theorem 11(b) and Lean's `FrameResidues` / `no_four_frames_mod_five` include both.

## Impact

The abbreviated README conditions appear weaker and less precise than the actual five-adic frame law: a reader checking the summary would not see that the self equation is required for $`a\ne b`$, nor that the cross equation requires distinct $`a,b,c`$ and the first equation requires $`a\ne b`$ and $`a\ne c`$. The theorem and Lean proof are unaffected; only the public summary is incomplete.

## Evidence

- `problems/mub-ten-six-parity-classes/README.md:34`: “no residue data of four frames modulo $`\varpi^2`$, $`\varpi=\sqrt{-15}`$, exist (signs $`A_{ab}`$ over $`\mathbb F_5`$ with $`A_{ab}^{\mathsf T}A_{ac}=0`$ and $`A_{ab}^{\mathsf T}B_{ac}-B_{ab}^{\mathsf T}A_{ac}=-A_{bc}`$); …”
- `problems/mub-ten-six-parity-classes/mub-ten-six-parity-classes.pdf`, Theorem 11(b): “There are no $`A,B:\{0,1,2,3\}^2\to M_{10}(\mathbb F_5)`$ with the entries of $`A_{ab}`$ in $`\{\pm1\}`$ for $`a\ne b`$, $`A_{ab}^{\mathsf T}A_{ac}=0`$ for $`a\ne b`$, $`a\ne c`$, $`A_{ab}^{\mathsf T}B_{ac}-B_{ab}^{\mathsf T}A_{ac}=-A_{bc}`$ for distinct $`a,b,c`$, and $`A_{ab}^{\mathsf T}B_{ab}-B_{ab}^{\mathsf T}A_{ab}=0`$ for $`a\ne b`$.”
- `lean/MubTenMaximum/MubTenMaximum/FiveAdicFrames.lean:229-233`: `FrameResidues` has `sign` for `a ≠ b`, `iso : ... a ≠ b → a ≠ c → ...`, `cross : ... a ≠ b → a ≠ c → b ≠ c → ...`, and `self : ∀ a b, a ≠ b → (A a b)ᵀ * B a b - (B a b)ᵀ * A a b = 0`.
- `FiveAdicFrames.lean:460-465`: `no_four_frames_mod_five` assumes `hsign`, `hiso`, `hcross`, and `hself` with the same index restrictions.

## Reproduction

```sh
git clone https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results.git
cd continuable-intelligence-mathematical-results
nl -ba problems/mub-ten-six-parity-classes/README.md | sed -n '34p'
pdftotext -layout problems/mub-ten-six-parity-classes/mub-ten-six-parity-classes.pdf - | rg -n -A4 'Theorem 11|frame law'
nl -ba problems/mub-ten-six-parity-classes/lean/MubTenMaximum/MubTenMaximum/FiveAdicFrames.lean | sed -n '229,233p;460,465p'
```

## Expected vs actual

| | |
|---|---|
| **Expected** | The README's residue-data summary states the index restrictions and all three matrix equations, including the self equation $`A_{ab}^{\mathsf T}B_{ab}-B_{ab}^{\mathsf T}A_{ab}=0`$. |
| **Actual** | The README lists only the iso and cross equations without index restrictions or the self equation. |

## Proposed fix

In `problems/mub-ten-six-parity-classes/README.md:34`, replace the parenthetical summary with: “no residue data of four frames modulo $`\varpi^2`$, $`\varpi=\sqrt{-15}`$, exist (signs $`A_{ab}`$ over $`\mathbb F_5`$ for $`a\ne b`$, with $`A_{ab}^{\mathsf T}A_{ac}=0`$ for $`a\ne b`$, $`a\ne c`$; $`A_{ab}^{\mathsf T}B_{ac}-B_{ab}^{\mathsf T}A_{ac}=-A_{bc}`$ for distinct $`a,b,c`$; and $`A_{ab}^{\mathsf T}B_{ab}-B_{ab}^{\mathsf T}A_{ab}=0`$ for $`a\ne b`$).” No Lean statement, proof, or theorem text changes are needed.

## Acceptance criteria

- [ ] The README residue-data summary includes the self equation $`A_{ab}^{\mathsf T}B_{ab}-B_{ab}^{\mathsf T}A_{ab}=0`$.
- [ ] The README states the distinct-index restrictions for the iso, cross, and self equations, matching Theorem 11(b) and `FrameResidues`.
- [ ] No Lean statement, proof, or source logic is changed.
