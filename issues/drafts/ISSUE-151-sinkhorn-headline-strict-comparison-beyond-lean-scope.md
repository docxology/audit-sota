---
id: ISSUE-151
title: "sinkhorn headline's strict Birkhoff comparison exceeds Lean scope"
severity: minor
priority: P3
category: verification
labels: ["verification", "documentation"]
confidence: high
submit_ready: true
affected:
  - "problems/sinkhorn-uniform-contraction/README.md:3,31"
  - "problems/sinkhorn-uniform-contraction/GUIDE.pdf p. 1"
  - "problems/sinkhorn-uniform-contraction/lean/SinkhornUniform/Statement.lean:43-46,51-55"
  - "problems/sinkhorn-uniform-contraction/lean/SinkhornUniform/Sanity.lean:37-39"
  - "problems/sinkhorn-uniform-contraction/lean/README.md:47"
  - "commit d4a06d49ec8641a3e308f8447216cdc5d2685bb2"
source_finding_ids: []
source_candidate_ids: []
---

## Summary

The README headline (`problems/sinkhorn-uniform-contraction/README.md:3`) and the `GUIDE.pdf` summary (p. 1) say that in the remaining odd-`n` case the local factor is the root of the quadratic equation, “which is strictly smaller” (or “which is smaller”) than Birkhoff's constant `T = (√κ - 1)/(√κ + 1)`. Taken without a `κ > 1` qualification this is false at `κ = 1`: then `T = 0` and the quadratic-branch root is also `t = 0`, so `t = T`. More importantly for formal verification, the Lean development does not prove the strict comparison for general odd `n ≥ 5`. `IsFactor` and `Statement` in `Statement.lean` encode existence/uniqueness of `t`, extremality of the local factor, and the second-singular-value clause for even `n` and `n = 3`, but no inequality `t < T`. The only strict-comparison theorem is `three_lt_birkhoff` in `Sanity.lean:37-39`, for `n = 3` and `κ > 1`.

`README.md:31` accurately says Lean verifies `t < T` for `n = 3`, but does not disclose that the general odd-`n` comparison is outside Lean, and `lean/README.md:47`'s “Not claimed in Lean” list omits it. The note states `t < T` only for `n = 3` and does not prove the general odd-`n ≥ 5` comparison. Thus the headline and guide claim a strict comparison beyond both the Lean scope and the note's proof, and the unqualified wording is also false at `κ = 1`.

## Impact

Readers and auditors may believe the general odd-`n` strict improvement over Birkhoff's constant is kernel-checked or proved in the note, when only the `n = 3` case is formalized and the general comparison is neither in Lean nor established by the note. The defect is a formal-verification completeness/attribution gap and an unqualified boundary (`κ > 1`) wording issue, not a false theorem in the Lean statement.

## Evidence

- `problems/sinkhorn-uniform-contraction/README.md:3` — “over all $`n\times n`$ kernels with row and column sums one and cross ratios at most $`\kappa`$, the largest local factor at the fixed point is Birkhoff's constant $`\tanh(\tfrac14\log\kappa)=(\sqrt\kappa-1)/(\sqrt\kappa+1)`$ (Birkhoff's paper cited, not read) for even $`n`$ and for odd $`n`$ with $`(n-1)^2\le\kappa(n-3)^2`$, and otherwise the root of an explicit quadratic equation, which is strictly smaller.”
- `problems/sinkhorn-uniform-contraction/README.md:31` — “Lean verifies the theorem as stated: for every $`n\ge2`$ and $`\kappa\ge1`$, existence and uniqueness of $`t`$, that $`t`$ is the greatest local factor over the class, and, for even $`n`$ and $`n=3`$, the greatest second singular value; it verifies every lemma, the extremal kernels and $`t\lt T`$ for $`n=3`$.”
- `problems/sinkhorn-uniform-contraction/GUIDE.pdf` p. 1 — “for even `n` and for odd `n` with `(n - 1)² ≤ κ(n - 3)²`, and otherwise the root of an explicit quadratic equation, which is smaller; for even `n` and `n = 3` it is also the largest second singular value, with a complete proof checked by the Lean proof assistant and by an independent audit.” The summary omits `κ > 1` and does not restrict the strict comparison to `n = 3`.
- `problems/sinkhorn-uniform-contraction/lean/SinkhornUniform/Statement.lean:43-46` — `IsFactor n κ t` is either `t = (√κ - 1)/(√κ + 1)` or the quadratic-branch conditions `0 ≤ t ∧ t * (n - 2) < 1 ∧ κ * ((n - 1 - 2 * t) * (n + 1 - 2 * (n - 1) * t)) = (n - 1) * (1 + 2 * t) * (n + 1 + 2 * t)`; it contains no comparison between the branch root and `T`.
- `problems/sinkhorn-uniform-contraction/lean/SinkhornUniform/Statement.lean:51-55` — `Statement` asserts `∃ t, IsFactor n κ t`, uniqueness of `t`, `IsGreatest` for `localFactor`, and for `Even n ∨ n = 3` `IsGreatest` for `secondValue`; no strict Birkhoff comparison appears.
- `problems/sinkhorn-uniform-contraction/lean/SinkhornUniform/Sanity.lean:37-39` — “/-- For `n = 3` the factor is smaller than Birkhoff's constant when `κ > 1`. -/ theorem three_lt_birkhoff {κ t : ℝ} (hκ : 1 < κ) (ht : IsFactor 3 κ t) : t < (√κ - 1) / (√κ + 1)”
- `problems/sinkhorn-uniform-contraction/lean/README.md:47` — “Not claimed in Lean: * the second singular value for odd `n ≥ 5`, non-uniform marginals, global rates; * the remark of the note, which concerns the literature.” The general odd-`n` strict comparison is not listed.
- Boundary `κ = 1`: `T = (√1 - 1)/(√1 + 1) = 0`, and at `κ = 1`, `t = 0` satisfies the quadratic-branch equations in `IsFactor` (for odd `n ≥ 5`, `(n - 1)² ≤ (n - 3)²` fails, so the quadratic branch applies), so `t = T = 0`; “strictly smaller” fails at `κ = 1`.
- The research note (`problems/sinkhorn-uniform-contraction/sinkhorn-uniform-contraction.pdf` p. 1) states only “For `n = 3` the equation is `(1 + 2t)(2 + t) = 2κ(1 - t)²`; there `t < T` for every `κ > 1`” and does not claim the general odd-`n ≥ 5` comparison.

## Reproduction

```sh
git clone https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results.git
cd continuable-intelligence-mathematical-results
git checkout d4a06d49ec8641a3e308f8447216cdc5d2685bb2
nl -ba problems/sinkhorn-uniform-contraction/README.md | sed -n '1,4p;29,32p'
nl -ba problems/sinkhorn-uniform-contraction/lean/SinkhornUniform/Statement.lean | sed -n '41,56p'
nl -ba problems/sinkhorn-uniform-contraction/lean/SinkhornUniform/Sanity.lean | sed -n '35,41p'
nl -ba problems/sinkhorn-uniform-contraction/lean/README.md | sed -n '43,49p'
pdftotext -f 1 -l 1 problems/sinkhorn-uniform-contraction/GUIDE.pdf - | sed -n '1,45p'
pdftotext -f 1 -l 1 problems/sinkhorn-uniform-contraction/sinkhorn-uniform-contraction.pdf - | sed -n '1,45p'
```

## Expected vs actual

| | |
|---|---|
| **Expected** | The headline and guide qualify the strict comparison with `κ > 1`, and either Lean proves the general odd-`n ≥ 5` quadratic-branch `t < T` theorem or all public formal-verification summaries disclose that the comparison is not proved in Lean or the note and list it under “Not claimed in Lean”. |
| **Actual** | README:3 and GUIDE p.1 say “strictly smaller”/“smaller” without `κ > 1`; Lean `Statement` has no comparison; `three_lt_birkhoff` covers only `n = 3, κ > 1`; README:31 mentions only `n = 3`; `lean/README.md:47` omits the general odd-`n` comparison; the note proves only `n = 3`. |

## Proposed fix

Either:

1. Add and link a Lean proof of the general odd-`n` strict comparison in the quadratic branch, for example `IsFactor n κ t → (n odd ∧ (n - 1)² > κ (n - 3)² ∧ 1 < κ) → t < (√κ - 1)/(√κ + 1)`, and update `README.md:31`/`GUIDE.pdf`/`lean/README.md` accordingly; or
2. Qualify `README.md:3` and `GUIDE.pdf` p. 1 with `κ > 1` (noting `t = T = 0` at `κ = 1`), state that the strict comparison for general odd `n ≥ 5` is not proved in Lean or the note, clarify in `README.md:31` that Lean verifies `t < T` only for `n = 3` and `κ > 1`, and add the general odd-`n` strict comparison to `lean/README.md:47`'s “Not claimed in Lean” list (and any outside-Lean/scope list in the note).

Do not change the existing Lean `Statement`, `IsFactor`, or `three_lt_birkhoff` unless adding the new comparison theorem.

## Acceptance criteria

- [ ] `README.md:3` and `GUIDE.pdf` p. 1 include the `κ > 1` qualification (with `t = T = 0` at `κ = 1`).
- [ ] Either Lean contains and links a proof of the general odd-`n ≥ 5` quadratic-branch `t < T` comparison, or the README, guide, formal-verification paragraph, and Lean README explicitly state that the general comparison is not proved in Lean or the note.
- [ ] `lean/README.md:47`'s “Not claimed in Lean” list includes the general odd-`n` strict comparison (unless the comparison is newly proved in Lean and linked).
- [ ] Existing theorems, proofs, and statements remain unchanged unless the optional comparison theorem is added.

## Notes / uncertainty

The mathematical inequality is a formal-verification-scope issue rather than a reported false theorem: the only Lean strict-comparison declaration is `three_lt_birkhoff` for `n = 3` with `κ > 1`, and the note states `t < T` only for `n = 3`; the unqualified headline `strictly smaller` also fails at `κ = 1` where both constants are zero. Confidence is high in the exact Lean and README wording; no proof of the general odd-`n` inequality is claimed here.
