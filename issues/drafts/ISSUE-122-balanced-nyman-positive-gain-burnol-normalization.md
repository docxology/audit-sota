---
id: ISSUE-122
title: "balanced-nyman-positive-gain misstates Burnol's sum as S/2 instead of S"
severity: minor
priority: P3
category: docs
labels: ["documentation", "citation"]
confidence: high
submit_ready: true
affected: ["problems/balanced-nyman-positive-gain/README.md:16,21,25", "problems/balanced-nyman-positive-gain/lean/README.md:24,31-33,63-71", "https://arxiv.org/abs/math/0103058v2", "https://doi.org/10.1006/aima.2001.2066", "commit d4a06d49ec8641a3e308f8447216cdc5d2685bb2"]
source_finding_ids: []
source_candidate_ids: []
---

## Summary

At `problems/balanced-nyman-positive-gain/README.md:21` the record says "Burnol's $`\sum m_\rho^2/|\rho|^2=S/2`$". The record defines $`S=2\sum_\rho m_\rho^2 b_\rho`$ over zeros $`\rho=\tfrac12+i\tau`$, $`\tau\gt 0`$, each once, at `README.md:16` (with $`b_\rho=|\rho|^{-2}`$), while Burnol's Theorem 1.3 in arXiv:math/0103058v2 (published as Adv. Math. 170 (2002) 56-70, DOI `10.1006/aima.2001.2066`) sums $`m_\rho^2/|\rho|^2`$ over all nontrivial zeros of $`\zeta`$. On the critical line that all-zero sum is $`2\sum_{\tau\gt 0}m_\rho^2/|\rho|^2=S`$, not $`S/2`$. This is a normalization/documentation error at line 21; the record's theorem, constants $`2Q`$ and $`4QS^2/(2S^2-Q)`$, and Lean declarations are unaffected. `README.md:25` and `lean/README.md:24,31-33,63-71` use the same $`S`$ normalization consistently.

## Impact

Readers comparing the record's unrestricted bound $`2Q`$ with Burnol's lower bound may insert a spurious factor of two or wrongly conclude that the record's normalization differs from Burnol's by a factor of two, when it does not. The record's own Theorem 1, constants, proof and Lean code remain valid; the defect is a minor documentation/citation normalization error in one explanatory sentence.

## Evidence

- `problems/balanced-nyman-positive-gain/README.md:13,16` — line 13: "Let $`\rho=\tfrac12+i\tau`$, $`\tau\gt 0`$, run over the zeros of $`\zeta`$ on the critical line, each once, with analytic order $`m_\rho`$ and $`b_\rho=(\tfrac14+\tau^2)^{-1}=|\rho|^{-2}`$"; line 16: "$`S=2\sum_\rho m_\rho^2b_\rho,\qquad Q=\sum_\rho m_\rho^2b_\rho^2`$." Thus $`S`$ is twice the sum over positive-ordinate critical zeros.
- `problems/balanced-nyman-positive-gain/README.md:21` — "The bound $`2Q`$ in place of Burnol's $`\sum m_\rho^2/|\rho|^2=S/2`$ comes from the target: in the balanced class the energy is the squared distance from $`\mathbf 1_{(0,1)}+x^{-1}\mathbf 1_{x\gt 1}`$ to the dilations, and at a critical zero this target pairs to $`1/\rho+1/(1-\rho)=1/(\rho(1-\rho))=b_\rho`$, a positive real number, in place of $`1/\rho`$." The $`S/2`$ is the error.
- `problems/balanced-nyman-positive-gain/README.md:25` — "Further questions are the value of $`L_+`$ and its comparison with $`2+\gamma-\log(4\pi)`$; the bound $`L_+\ge2Q+Q^2/S_1^2`$ with $`S_1=\sum_\rho m_\rho b_\rho`$; and the equality $`L=2Q`$, whose counterpart in Burnol's normalization Bettin, Conrey and Farmer prove under the Riemann hypothesis and a moment hypothesis on $`1/|\zeta'(\rho)|^2`$." This uses the same $`S`$-based normalization.
- `problems/balanced-nyman-positive-gain/README.md:44` — "Earlier results outside the Lean project include Burnol's lower bound for the distance from $`\mathbf 1_{(0,1]}`$ to the span of $`t\mapsto\{\theta/t\}`$ ... (Theorem 1.3); ... Bettin, Conrey and Farmer's statement of Burnol's bound for the Nyman–Beurling–Báez-Duarte distance, the identity $`\sum m(\rho)/|\rho|^2=2+\gamma-\log4\pi`$ under the Riemann hypothesis, and their asymptotic ..."
- `problems/balanced-nyman-positive-gain/lean/README.md:24` — "`burnolS = S = 2 ∑ m^2 b`, `quarticQ = Q = ∑ m^2 b^2`." Lines 31-33 say only critical-line zeros enter and the comparison with $`2+\gamma-\log(4\pi)`$ is outside `Statement`; lines 63-71 list Burnol, arXiv:math/0103058 (Adv. Math. 170 (2002), 56-70), and lines 68-69 state "Burnol's bound in the form `liminf d_N^2 log N ≥ ∑_{Re ρ = 1/2} m(ρ)^2/|ρ|^2` for the Nyman-Beurling-Báez-Duarte distance", i.e. over all zeros on the line, which equals $`S`$ under line 24's convention. These are consistent with the corrected reading and need no numerical change.
- `https://arxiv.org/abs/math/0103058v2` — Jean-François Burnol, *A lower bound in an approximation problem involving the zeros of the Riemann zeta function*, arXiv:math/0103058v2 (submitted 8 March 2001; v2 20 March 2001), published Adv. Math. 170 (2002) 56-70, DOI `10.1006/aima.2001.2066` (Crossref: title "A Lower Bound in an Approximation Problem Involving the Zeros of the Riemann Zeta Function", volume 170, pages 56-70, September 2002). On pp. 3-4 the paper says: "The sum on the right-hand side is over all non-trivial zeros $`\rho`$ of the zeta function, counted only once independently of their multiplicities $`m_\rho`$. We prove the following: Theorem 1.3 We have: $`\liminf_{\lambda\to0}D(\lambda)\log(1/\lambda)\ge\sqrt{\sum_\rho m_\rho^2/|\rho|^2}`$. So the zeros are counted according to the square of their multiplicities." The sum is over all nontrivial zeros (both conjugate signs), so it is $`2\sum_{\tau\gt0}m_\rho^2/|\rho|^2=S`$, not $`S/2`$.
- `https://doi.org/10.1006/aima.2001.2066` — journal version of Burnol's paper, *Advances in Mathematics* 170 (2002) 56-70, same Theorem 1.3 normalization.

## Reproduction

```sh
git clone https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results.git
cd continuable-intelligence-mathematical-results
git checkout d4a06d49ec8641a3e308f8447216cdc5d2685bb2

nl -ba problems/balanced-nyman-positive-gain/README.md | sed -n '13,25p;44p'
nl -ba problems/balanced-nyman-positive-gain/lean/README.md | sed -n '23,33p;63,71p'

# Primary Burnol source: all-nontrivial-zeros convention and Theorem 1.3
curl -sL https://arxiv.org/pdf/math/0103058v2 -o burnol.pdf
pdftotext burnol.pdf - | grep -n -A8 -B6 'Theorem 1.3'

# Journal metadata
curl -sL https://api.crossref.org/works/10.1006/aima.2001.2066 | jq -r '
  .message.title[0],
  .message["container-title"][0],
  (.message.published["date-parts"][0] | join("-")),
  .message.volume,
  .message.page
'
```

The repository commands show the definition $`S=2\sum_{\tau\gt0}m_\rho^2b_\rho`$ at line 16 and the contradictory `S/2` at line 21, while the Lean README defines `burnolS = S = 2 ∑ m^2 b`. The Burnol extraction shows "all non-trivial zeros" and Theorem 1.3's sum $`\sum_\rho m_\rho^2/|\rho|^2`$ over those zeros, and the Crossref query confirms the arXiv paper's journal publication (Adv. Math. 170 (2002) 56-70).

## Expected vs actual

| | |
|---|---|
| **Expected** | `problems/balanced-nyman-positive-gain/README.md:21` says Burnol's sum equals $`S`$ (or explicitly notes that Burnol sums over all nontrivial zeros while $`S`$ restricts to $`\tau\gt0`$ with the factor 2), consistent with the definition at line 16, the further-questions comparison at line 25, and `lean/README.md:24,31-33,63-71`. |
| **Actual** | `README.md:21` says Burnol's $`\sum m_\rho^2/|\rho|^2=S/2`$, introducing a spurious factor of two relative to line 16's $`S=2\sum_\rho m_\rho^2b_\rho`$ and Burnol's all-nontrivial-zeros sum. |

## Proposed fix

1. In `problems/balanced-nyman-positive-gain/README.md:21`, replace `Burnol's $\sum m_\rho^2/|\rho|^2=S/2$` with `Burnol's $\sum m_\rho^2/|\rho|^2=S$`; optionally add a short parenthetical: "Burnol sums over all nontrivial zeros, while $`S`$ sums over $`\tau\gt0`$ and the factor $`2`$ matches the conjugate pair." Keep the explanation of the target pairing $`1/\rho+1/(1-\rho)=b_\rho`$ unchanged.
2. Keep `README.md:16`'s definition $`S=2\sum_\rho m_\rho^2b_\rho`$, `README.md:25`'s further questions, and `lean/README.md:24,31-33,63-71` unchanged; if touched only for wording, keep them numerically consistent with $`S`$.
3. Do not change Theorem 1, the constants $`2Q`$ and $`4QS^2/(2S^2-Q)`$, the proof outline, Lean declarations or build instructions. Correct only the normalization sentence and cite Burnol's arXiv:math/0103058v2 Theorem 1.3 / Adv. Math. 170 (2002) 56-70 consistently with the existing citations.

## Acceptance criteria

- [ ] `problems/balanced-nyman-positive-gain/README.md:21` no longer asserts Burnol's sum equals $`S/2`$; it states equality with $`S`$ or explains the factor of 2 between all nontrivial zeros and $`\tau\gt0`$.
- [ ] The corrected sentence is consistent with the definition at `README.md:16`, the further-questions paragraph at `README.md:25`, and `lean/README.md:24,31-33,63-71`.
- [ ] Burnol's arXiv:math/0103058v2 Theorem 1.3 and Adv. Math. 170 (2002) 56-70 (DOI `10.1006/aima.2001.2066`) remain cited as the source.
- [ ] All theorem statements, constants, proofs, Lean declarations, formal-scope statements and build instructions are unchanged; no Lean file is modified.

## Notes / uncertainty

Burnol's paper explicitly says that if the Riemann Hypothesis fails the theorem is true but trivial as the left side is then $`+\infty`$, and proceeds assuming RH; the record works with critical-line zeros without assuming RH for zeros off the critical line. This issue concerns only the normalization statement at `README.md:21`, not the RH hypothesis or any theorem's validity. The journal title, volume, pages and DOI were verified via Crossref; Burnol's Theorem 1.3 itself was not re-proved here.
