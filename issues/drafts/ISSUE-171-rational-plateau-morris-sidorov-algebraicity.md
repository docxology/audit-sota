---
id: ISSUE-171
title: "rational-plateau-gap presents degree-at-most-two algebraicity of the plateau endpoint in Theorem 1(i) without crediting Morris and Sidorov's explicit observation"
severity: minor
priority: P3
category: attribution
labels: ["attribution", "literature"]
confidence: high
submit_ready: true
affected:
  - "problems/rational-plateau-gap/README.md:3,15-17"
  - "problems/rational-plateau-gap/rational-plateau-gap.pdf p.1 Abstract, Theorem 1(i), Remark (sources)"
  - "problems/rational-plateau-gap/GUIDE.pdf p.2 §2 and p.5 §8 Predecessors and attributions"
  - "https://arxiv.org/abs/1107.3506v3"
  - "commit d4a06d49ec8641a3e308f8447216cdc5d2685bb2"
source_finding_ids: []
source_candidate_ids: []
---

## Summary

`problems/rational-plateau-gap/README.md:15` states Theorem 1(i): there are integers $`c_2\ne0`$, $`c_1`$, $`c_0`$ with $`c_2e^2+c_1e+c_0=0`$ and $`|c_i|\le2H^2`$. `README.md:17` credits Morris and Sidorov Theorem 2.3(ii) only for the closed formula and the identification of $`e`$ with the left plateau endpoint of a standard pair.

Morris and Sidorov's arXiv:1107.3506v3, Section 2 p. 8, explicitly observe immediately after Theorem 2.3: “a direct consequence of Theorem 2.3(ii) is that when all of the entries of $`A_0`$ and $`A_1`$ are rational, the endpoints of $`\mathfrak r^{-1}(p/q)`$ are algebraic numbers of degree either 1 or 2. In the latter case both endpoints belong to the same quadratic field.” The target's fixed $`A_0,A_1`$ are integer, so for standard pairs the qualitative degree-$`\le2`$ algebraicity of $`e`$ is prior. The target contribution is the effective height bound $`2H^2`$ and the extension to arbitrary integer $`B_1,B_2`$ and $`q,q_1`$ not tied to word lengths; this should be framed as making the prior observation effective rather than presenting the algebraicity as wholly new. No theorem or Lean declaration change is required.

## Impact

Readers of the README, note and GUIDE see Theorem 1(i) and the source discussion without learning that Morris and Sidorov already observed degree-1/2 algebraicity of the endpoints for rational matrices; the record's effective coefficient bound and wider-data extension are still new, so this is a small attribution/scope correction rather than a mathematical defect.

## Evidence

- `problems/rational-plateau-gap/README.md:15` — “**Theorem 1.** (i) There are integers $`c_2\ne0`$, $`c_1`$, $`c_0`$ with $`c_2e^2+c_1e+c_0=0`$ and $`|c_i|\le2H^2`$.”
- `problems/rational-plateau-gap/README.md:17` — “For a standard pair $`(u,v)`$ of a rational $`p/q`$, with $`B_1=\mathcal A(u)`$, $`B_2=\mathcal A(v)`$, $`q=|u|+|v|`$ and $`q_1=|u|`$, the number $`e`$ is the left endpoint of the plateau $`\mathfrak r^{-1}(p/q)`$ (Morris and Sidorov, Theorem 2.3(ii)). The theorem is stated on wider data: the pair need not be standard, and $`q,q_1`$ are not tied to word lengths.”
- `problems/rational-plateau-gap/rational-plateau-gap.pdf` p.1 Remark (sources) credits Theorem 2.3(ii) only for the endpoint identification; it does not mention the degree-1/2 observation.
- `problems/rational-plateau-gap/GUIDE.pdf` p.2 §2 states “Morris and Sidorov show that for special choices ... this $`e`$ is the left endpoint ...”; p.5 §8 Predecessors lists Theorem 2.3(ii), Theorem 2.3(iii) and Corollary 6.6 only.
- `https://arxiv.org/abs/1107.3506v3` (I. D. Morris and N. Sidorov, “On a Devil's staircase associated to the joint spectral radii of a family of pairs of matrices,” v3 2013-06-10; v1 2011-07-18; J. Eur. Math. Soc. 15 (2013) 1747-1782) — Section 2 p. 8 after Theorem 2.3(iii): “Note that a direct consequence of Theorem 2.3(ii) is that when all of the entries of $`A_0`$ and $`A_1`$ are rational, the endpoints of $`r^{-1}(p/q)`$ are algebraic numbers of degree either 1 or 2. In the latter case both endpoints belong to the same quadratic field.”
- The source family (1.1) has integer $`A_0,A_1`$; the target `README.md:17` identifies $`e`$ as the left plateau endpoint for a standard pair.

## Reproduction

```sh
git clone https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results.git
cd continuable-intelligence-mathematical-results
git checkout d4a06d49ec8641a3e308f8447216cdc5d2685bb2
nl -ba problems/rational-plateau-gap/README.md | sed -n '3p;15,17p'
pdftotext -layout problems/rational-plateau-gap/rational-plateau-gap.pdf - | rg -n -A5 'Remark \(sources'
curl -sSL https://arxiv.org/pdf/1107.3506v3 | pdftotext -layout - - | sed -n '/Note that a direct consequence/,+3p'
```

## Expected vs actual

| | |
|---|---|
| **Expected** | The README sources remark, note PDF Remark (sources) and GUIDE attribution prose credit Morris and Sidorov's explicit observation that rational $`A_0,A_1`$ give endpoints algebraic of degree 1 or 2 in the same quadratic field, and frame Theorem 1(i) as making that observation effective (explicit coefficients $`\le2H^2`$) and extending it to wider integer $`B_1,B_2`$ and arbitrary $`q,q_1`$. |
| **Actual** | The record credits Morris and Sidorov Theorem 2.3(ii) only for the closed formula and endpoint identification; the degree-$`\le2`$ algebraicity observation is not mentioned in the README, note sources remark or GUIDE. |

## Proposed fix

Add a sentence to the sources remark of `problems/rational-plateau-gap/README.md` (near line 17), the note PDF Remark (sources), and `GUIDE.pdf` p.2 §2/p.5 §8 attributions stating that Morris and Sidorov already observed after Theorem 2.3 (p. 8 of arXiv:1107.3506v3) that rational $`A_0,A_1`$ give endpoints of $`\mathfrak r^{-1}(p/q)`$ algebraic of degree 1 or 2 in the same quadratic field. Frame Theorem 1(i) as making that observation effective with explicit coefficients/height $`2H^2`$ and extending it to arbitrary integer $`B_1,B_2`$ and $`q,q_1`$ not tied to word lengths. Keep all theorem statements, proofs, examples and Lean declarations unchanged.

## Acceptance criteria

- [ ] The README sources remark, note PDF Remark (sources) and GUIDE attributions cite the Morris-Sidorov degree-1/2 algebraicity observation and distinguish it from the new effective bound and wider-data theorem.
- [ ] No theorem statement, proof, example or Lean declaration is changed.

## Notes / uncertainty

The source observation is explicitly called a direct consequence of Theorem 2.3(ii) and applies to rational $`A_0,A_1`$; the target extends beyond standard pairs, so this is a partial prior attribution rather than a preemption of the whole Theorem 1. The paragraph is on p. 8 after Theorem 2.3(iii) in the v3 PDF.
