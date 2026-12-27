---
id: ISSUE-155
title: "toeplitz-splitting README item (v) omits kappa*gamma <= 0 and is false as written"
severity: minor
priority: P3
category: statement-fidelity
labels: ["statement-fidelity", "mathematics"]
confidence: high
submit_ready: true
affected:
  - "problems/toeplitz-splitting-explicit/README.md:13"
  - "problems/toeplitz-splitting-explicit/lean/README.md:44-45,50-52"
  - "problems/toeplitz-splitting-explicit/lean/ToeplitzSplitting/Statement.lean:81-82"
  - "problems/toeplitz-splitting-explicit/toeplitz-splitting-explicit.pdf item (v)"
  - "commit d4a06d49ec8641a3e308f8447216cdc5d2685bb2"
source_finding_ids: []
source_candidate_ids: []
---

## Summary

`problems/toeplitz-splitting-explicit/README.md:13` states item (v): “For a Toeplitz perturbation $`T_n(e)`$ the lower bound holds up to $`\|e\|_1`$. The last $`|\kappa|`$ singular values remain exponentially small whenever $`e^{-\kappa\gamma}\|e\|_{e^\gamma}\lt d_{e^\gamma}(c)`$.” It omits the domain hypothesis $`\kappa\gamma\le0`$ that both the research note and the Lean statement impose.

Without that restriction the README claim is false. Take the Laurent polynomial $`e=0`$, $`\kappa=1`$, $`c(z)=1+z^{-1}`$, so $`b=z^\kappa c=1+z`$, and $`\gamma=1`$. On $`|z|=e^1`$, $`c(z)`$ takes values on the circle of centre $`1`$ and radius $`e^{-1}<1`$, so $`d_{e^\gamma}(c)=1-e^{-1}>0`$; meanwhile $`e^{-\kappa\gamma}\|e\|_{e^\gamma}=e^{-1}\cdot0=0<1-e^{-1}`$. Thus the README condition holds. But $`T_n(1+z)`$ is bidiagonal with singular values $`2\cos(k\pi/(2n+1))`$; its last singular value is $`2\sin(\pi/(4n+2))=O(1/n)`$, not exponentially small. The missing hypothesis is exactly $`\kappa\gamma\le0`$ (for $`\kappa>0`$ it excludes $`\gamma=1`$). The note's item (v) and `ToeplitzSplitting/Statement.lean:81` already include the restriction; only the README dropped it.

## Impact

The Result section presents item (v) as a valid consequence of the theorem, but as printed it asserts an exponential bound at points where $`\kappa\gamma>0`$ and the bound does not hold. A reader applying item (v) to a unit-winding symbol and a positive-radius contour gets a false conclusion ($`T_n(1+z)`$ has polynomially decaying smallest singular value). The theorem, note, and Lean formalization are correct; the defect is the missing quantifier in the README statement.

## Evidence

- `problems/toeplitz-splitting-explicit/README.md:13` — “- (v) For a Toeplitz perturbation $`T_n(e)`$ the lower bound holds up to $`\|e\|_1`$. The last $`|\kappa|`$ singular values remain exponentially small whenever $`e^{-\kappa\gamma}\|e\|_{e^\gamma}\lt d_{e^\gamma}(c)`$.”
- `problems/toeplitz-splitting-explicit/toeplitz-splitting-explicit.pdf`, item (v) — “Let $`e`$ be a Laurent polynomial. Then $`\sigma_i(T_n(b)+T_n(e))\ge d_1(c)-\|e\|_1`$ if $`i+|\kappa|\lt n`$; and for every $`\gamma\in\mathbb R`$ with $`\kappa\gamma\le0`$ and $`e^{-\kappa\gamma}\|e\|_{e^\gamma}<d_{e^\gamma}(c)`$, $`\sigma_i(T_n(b)+T_n(e))\le \frac{(\|c\|_1+\|e\|_1)^2}{d_{e^\gamma}(c)-e^{-\kappa\gamma}\|e\|_{e^\gamma}}q_n(\gamma)`$ if $`n\le i+|\kappa|`$.”
- `problems/toeplitz-splitting-explicit/lean/ToeplitzSplitting/Statement.lean:81-82` — `(∀ γ : ℝ, (κ : ℝ) * γ ≤ 0 → Real.exp (-((κ : ℝ) * γ)) * supNorm e (Real.exp γ) < gap c (Real.exp γ) →`
- `problems/toeplitz-splitting-explicit/lean/README.md:44-45` — “2. `sv A i ≤ supNorm c 1 ^ 2 / gap c e^γ * decay κ n γ` for `i ≥ n - |κ|`, for every real `γ` with `κ γ ≤ 0` and `gap c e^γ > 0`.”
- `problems/toeplitz-splitting-explicit/lean/README.md:50-52` — “5. For a Laurent polynomial `e`: item 1 for `A + toeplitz n e` with `gap c 1 - supNorm e 1`; and, if `e^{-κγ} supNorm e e^γ < gap c e^γ`, item 2 with the constant `(supNorm c 1 + supNorm e 1)² / (gap c e^γ - e^{-κγ} supNorm e e^γ)`.” (Item 5 uses item 2's $`\kappa\gamma\le0`$ domain.)
- Counterexample check: $`\kappa=1>0`$, $`\gamma=1`$, $`c(z)=1+z^{-1}`$, $`e=0`$; $`d_{e}(c)=1-e^{-1}>0`$ and $`e^{-1}\|e\|_e=0<d_e(c)`$, yet the last singular value of $`T_n(1+z)`$ is $`2\sin(\pi/(4n+2))`$, which is $`O(1/n)`$ rather than exponentially small.

## Reproduction

```sh
git clone https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results.git
cd continuable-intelligence-mathematical-results
git checkout d4a06d49ec8641a3e308f8447216cdc5d2685bb2

nl -ba problems/toeplitz-splitting-explicit/README.md | sed -n '7,15p'
nl -ba problems/toeplitz-splitting-explicit/lean/README.md | sed -n '40,52p'
nl -ba problems/toeplitz-splitting-explicit/lean/ToeplitzSplitting/Statement.lean | sed -n '78,87p'
pdftotext problems/toeplitz-splitting-explicit/toeplitz-splitting-explicit.pdf - | grep -n -A8 '^.*(v) Let e be a Laurent polynomial'
```

## Expected vs actual

| | |
|---|---|
| **Expected** | README item (v) matches the note and `Statement.lean:81`: the upper decay bound and the “last $`\|\kappa\|` singular values” statement quantify over real $`\gamma`$ with $`\kappa\gamma\le0`$ (and a positive gap denominator), or state the explicit quantitative bound with that hypothesis. |
| **Actual** | README:13 states the condition “whenever $`e^{-\kappa\gamma}\|e\|_{e^\gamma}\lt d_{e^\gamma}(c)`$” with no $`\kappa\gamma\le0`$ restriction, and its qualitative “remain exponentially small” conclusion fails at $`e=0`$, $`\kappa=1`$, $`c(z)=1+z^{-1}`$, $`\gamma=1`$, where the last singular value is $`O(1/n)`$. |

## Proposed fix

Restore the missing hypothesis in `README.md:13`: “For every real $`\gamma`$ with $`\kappa\gamma\le0`$ and $`e^{-\kappa\gamma}\|e\|_{e^\gamma}<d_{e^\gamma}(c)`$, the last $`|\kappa|`$ singular values satisfy the quantitative bound … (in particular are exponentially small).” Match the note's item (v) and `ToeplitzSplitting/Statement.lean:81`; if the qualitative phrase “remain exponentially small” is kept, also state $`\gamma\ne0`$ or display the actual bound with $`q_n(\gamma)`$ and the perturbation denominator. No theorem, proof, note, or Lean changes are required.

## Acceptance criteria

- [ ] `README.md:13` includes the $`\kappa\gamma\le0`$ domain condition (and positive denominator) for the Toeplitz-perturbation upper bound.
- [ ] The README's conclusion matches the note's quantitative bound (or is qualified with $`\gamma\ne0`$ if phrased as exponential decay).
- [ ] No theorem, proof, note, or Lean source is modified.

## Notes / uncertainty

The note's item (v) and the Lean statement already have the correct restriction; this is a README-only dropped quantifier. The counterexample uses $`e=0`$, which is a valid Laurent polynomial perturbation. The lower bound in item (v) is unaffected; only the upper exponential/small-singular-values claim without $`\kappa\gamma\le0`$ is false.
