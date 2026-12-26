---
id: ISSUE-076
title: "Update hadwiger-matching-reduction-plane-seven introduction to the post-23-September-2026 status"
severity: medium
priority: P2
category: attribution
labels: ["priority", "literature-status", "citations", "openai-preprints"]
confidence: high
submit_ready: true
affected: ["problems/hadwiger-matching-reduction-plane-seven/README.md:3-17,40-51,149-159", "https://github.com/openai/math/tree/main/preprints/A-counterexample-to-Hadwigers-conjecture-September-23-2026", "https://github.com/openai/math/tree/main/preprints/The-Euclidean-plane-is-not-five-colorable-September-23-2026", "https://arxiv.org/abs/1804.02385", "commit d4a06d49ec8641a3e308f8447216cdc5d2685bb2"]
source_finding_ids: []
source_candidate_ids: ["DEEP-PRIO-06"]
---

## Summary

The record introduction still says 'the question here is the range t >= 7', quotes '5 <= chi(R^2) <= 7 (de Grey, arXiv:1804.02385)' and describes the package as proving 'new theorems on the authors' question, on the way to its answer'. Yet the two 23 September 2026 OpenAI preprints it credits already disprove Hadwiger's conjecture (Hadwiger preprint Theorem 1.1 and Proposition 3.5) and prove chi(R^2) >= 6 (plane preprint Theorem 1.1: 6 <= chi(R^2) <= 7, alternatives six and seven unresolved). The record's Lemma 1 independently reproves the same minor bound as OpenAI Proposition 3.5, Theorem 7(c) explicitly reproves OpenAI's main theorem, and de Grey proved only the lower bound 5, not the upper bound 7 (Isbell is credited later).

## Impact

Readers may believe the t >= 7 range and 5 <= chi(R^2) <= 7 bounds remain the open state of the art and may overcredit the record's Theorem 3/7(c) as newly answering an open question; the de Grey attribution for the upper bound is inaccurate.

## Evidence

- `problems/hadwiger-matching-reduction-plane-seven/README.md:3-17` — Line 5: 'the question here is the range t >= 7'; line 7: 'The refereed bounds are 5 <= chi(R^2) <= 7 (de Grey, arXiv:1804.02385)'; line 8: 'This package proves new theorems on the authors' question, on the way to its answer'; lines 11-15 credit OpenAI preprints; line 15 credits Isbell for upper bound 7.
- `problems/hadwiger-matching-reduction-plane-seven/README.md:40-51,149-159` — Theorem 3 gives a conditional Hadwiger failure; Theorem 7(c) says it gives the main theorem and corollary of the OpenAI preprint and not Hadwiger for some t >= 7; lines 149-152 say the refutation is chained on paper; lines 154-156 credit OpenAI for the definitions and statements reproved.
- `https://raw.githubusercontent.com/openai/math/main/preprints/A-counterexample-to-Hadwigers-conjecture-September-23-2026/paper.pdf` — Abstract: 'We disprove Hadwiger's conjecture'; Theorem 1.1: arbitrarily large graphs with alpha <= 2 and cm < m/100; Proposition 3.5: h(G) <= (m + 4 cm(G) + 2)/3.
- `https://raw.githubusercontent.com/openai/math/main/preprints/The-Euclidean-plane-is-not-five-colorable-September-23-2026/paper.pdf` — Theorem 1.1: 'The Euclidean plane has no proper five-coloring, even when arbitrary color classes are allowed. Consequently, 6 <= chi(R^2) <= 7. The remaining alternatives six and seven are unresolved.'
- `https://arxiv.org/abs/1804.02385` — de Grey's abstract presents a finite unit-distance graph not 4-colourable, improving the lower bound; it does not prove the upper bound 7.

## Reproduction

RAW=https://raw.githubusercontent.com/continuable-intelligence/continuable-intelligence-mathematical-results/d4a06d49ec8641a3e308f8447216cdc5d2685bb2; curl -sL "$RAW/problems/hadwiger-matching-reduction-plane-seven/README.md" | nl -ba | sed -n '3,17p;40,51p;149,159p'; curl -sL 'https://raw.githubusercontent.com/openai/math/main/preprints/A-counterexample-to-Hadwigers-conjecture-September-23-2026/paper.pdf' | pdftotext - - | grep -E 'disprove|Theorem 1.1|Proposition 3.5|h\(G\)'; curl -sL 'https://raw.githubusercontent.com/openai/math/main/preprints/The-Euclidean-plane-is-not-five-colorable-September-23-2026/paper.pdf' | pdftotext - - | grep -E 'no proper five-coloring|unresolved|chi'; curl -sL https://arxiv.org/abs/1804.02385 | grep -oE 'improving the lower bound|1581 vertices' | head

## Expected vs actual

| | |
|---|---|
| **Expected** | The introduction should state the post-23-September-2026 status: Hadwiger's conjecture is already disproved by OpenAI's unrefereed Hadwiger preprint and Theorems 3/7(c) are independent Lean reproofs/consequences; 6 <= chi(R^2) <= 7 with lower bound from OpenAI's unrefereed plane preprint and upper bound from Isbell, leaving six versus seven unresolved; de Grey is cited only for the lower bound 5. |
| **Actual** | The introduction presents t >= 7 as the open range and 5 <= chi(R^2) <= 7 as the bounds without the OpenAI plane lower bound, frames Theorems 3/7(c) as new theorems on the way to an answer, and attributes the upper bound 7 to de Grey at line 7 (Isbell credited later). |

## Proposed fix

Rewrite README.md:3-17 to label the OpenAI preprints unrefereed and state the current status (Hadwiger disproved; 6 <= chi(R^2) <= 7 with Isbell upper bound; six vs seven open), label Theorems 3 and 7(c) as independent reproofs/consequences of OpenAI Theorem 1.1 and Proposition 3.5, and fix the de Grey citation to the lower bound only. Keep the accurate Chen-Deng and Proposition 4 attributions.

## Acceptance criteria

- [ ] The record introduction no longer presents Hadwiger t >= 7 as open or 5 <= chi <= 7 as the current bounds without the OpenAI 6 <= chi <= 7 status (labelled unrefereed).
- [ ] The record states Hadwiger's conjecture is already disproved by OpenAI (23 Sep 2026) and labels Theorems 3 and 7(c) as reproofs/consequences.
- [ ] The upper bound 7 is attributed to Isbell and de Grey only to the lower bound 5.
