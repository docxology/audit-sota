---
id: ISSUE-194
title: "toeplitz-splitting-explicit README item (iii) omits the gamma_0 = 0 exception when s = 0 or sum_{m != 0}|c_m| = 0"
severity: minor
priority: P3
category: statement-fidelity
labels: ["statement-fidelity", "documentation"]
confidence: high
submit_ready: true
affected:
  - "problems/toeplitz-splitting-explicit/README.md:11"
  - "problems/toeplitz-splitting-explicit/toeplitz-splitting-explicit.pdf, item (iii)"
  - "problems/toeplitz-splitting-explicit/GUIDE.pdf, item (iii)"
  - "problems/toeplitz-splitting-explicit/lean/ToeplitzSplitting/Statement.lean:55-58,69-72"
  - "problems/toeplitz-splitting-explicit/lean/README.md:54-55"
  - "commit d4a06d49ec8641a3e308f8447216cdc5d2685bb2"
source_finding_ids: []
source_candidate_ids: ["W18-F01-01"]
---

## Summary

`problems/toeplitz-splitting-explicit/README.md:11` prints item (iii) with the formula
$`\gamma_0=\frac1s\log(1+\frac d{2\sum_{m\ne0}|c_m|})`$
under only $`d=d_1(c)>0`$ and $`c_m=0`$ for $`|m|>s`$, without the convention $`\gamma_0=0`$ when $`s=0`$ or $`\sum_{m\ne0}|c_m|=0`$. The note, GUIDE, and Lean statement explicitly impose the zero-denominator convention; the README summary drops it.

## Impact

The nonempty degenerate family $`c=1`$ (with $`s=0`$ or $`s\ge0`$ and off-diagonal coefficients all zero) satisfies the printed hypotheses but makes both denominators vanish. The note and GUIDE define $`\gamma_0=0`$ there, and Lean's `x / 0 = 0` convention makes the formal statement true, so the theorem is not challenged; only the public README formula is incomplete and appears undefined in an allowed case.

## Evidence

- `problems/toeplitz-splitting-explicit/README.md:11`: “If $`d=d_1(c)\gt0`$ and $`c_m=0`$ for $`|m|\gt s`$, then with $`\gamma_0=\frac1s\log\bigl(1+\frac d{2\sum_{m\ne0}|c_m|}\bigr)`$ …”
- `problems/toeplitz-splitting-explicit/toeplitz-splitting-explicit.pdf`, item (iii): “Put $`\gamma_0=(1/s)\log(1+d/(2S(c)))`$, and $`\gamma_0=0`$ if $`s=0`$ or $`S(c)=0`$.”
- `GUIDE.pdf`, item (iii): “(gamma_0 = 0 if s = 0 or S(c) = 0)”.
- `lean/ToeplitzSplitting/Statement.lean:55-58,69-72` and `lean/README.md:54-55`: “Division by zero is zero in Lean: for `offSum c = 0` or `s = 0` the exponent of item 3 is `0`.”

## Reproduction

```sh
git clone https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results.git
cd continuable-intelligence-mathematical-results
git checkout d4a06d49ec8641a3e308f8447216cdc5d2685bb2
nl -ba problems/toeplitz-splitting-explicit/README.md | sed -n '9,13p'
rg -n 'gamma_0|s = 0|S\\(c\\)' problems/toeplitz-splitting-explicit/GUIDE.pdf
```

## Expected vs actual

| | |
|---|---|
| **Expected** | Item (iii) in the README states the same zero-denominator convention as the note, GUIDE, and Lean: $`\gamma_0=0`$ if $`s=0`$ or $`\sum_{m\ne0}|c_m|=0`$. |
| **Actual** | The README displays only the logarithmic quotient, which is undefined for the allowed case $`c=1`$ with $`s=0`$ or zero off-diagonal mass. |

## Proposed fix

In `problems/toeplitz-splitting-explicit/README.md:11`, specify that $`s\ge0`$ is an integer and add “(with $`\gamma_0=0`$ if $`s=0`$ or $`\sum_{m\ne0}|c_m|=0`$)”, matching the note, GUIDE, `Statement.lean` docstring, and `lean/README.md`. No Lean statement, proof, or theorem text changes are needed.

## Acceptance criteria

- [ ] README item (iii) defines $`\gamma_0=0`$ in both zero-denominator cases.
- [ ] The formula matches the note, GUIDE, and Lean convention.
- [ ] No Lean statement, proof, or source logic is changed.
