---
id: ISSUE-098
title: "exact-query-all-gaps must cite the 8 December 2026 symmetric-function lower bound resolving the Ambainis-Iraids-Nagaj question"
severity: minor
priority: P3
category: citations
labels: ["citations", "literature"]
confidence: high
submit_ready: true
affected: ["problems/exact-query-all-gaps/README.md:3,17,69", "https://arxiv.org/abs/2612.12924", "https://arxiv.org/pdf/2612.12924", "commit d4a06d49ec8641a3e308f8447216cdc5d2685bb2"]
source_finding_ids: []
source_candidate_ids: []
---

## Summary

The record (dated 23 December 2026) describes Ambainis, Iraids and Nagaj's Conjecture 1 for EXACT and cites only AIN (arXiv:1608.02374v2), Yao and Ye (arXiv:2303.10935v5), and supporting sources in README.md:3,17,69. It omits Ye, Huang, Li and Zheng, 'A tight lower bound on exact quantum query complexity for symmetric Boolean functions', arXiv:2612.12924v1, submitted 8 December 2026. That paper proves every nonconstant symmetric total Boolean function on n bits satisfies Q_E(f) >= ceil(n/2), tight for parity, hence D(f) <= 2 Q_E(f), answering the open question of Ambainis, Iraids and Nagaj (SOFSEM 2017); it also proves Q_E(f) >= floor(N/2) for every nonconstant symmetric partial Boolean function defined on N Hamming weights and characterizes the equality case for odd N with a single accepted Hamming weight. This is a state-of-question and citation update, not a priority conflict: the paper does not prove AIN's Conjecture 1 for EXACT (the exact value max{n-k,l}-1) and does not duplicate the record's recursion laws or finite reductions.

## Impact

Readers relying on the opening and credits may think the general symmetric-function question of Ambainis, Iraids and Nagaj (whether D(f) <= 2 Q_E(f) for every nonconstant symmetric total Boolean function) remains open, and may miss the 8 December 2026 answer. The record's own results for EXACT are unaffected; its state-of-question is simply stale. The new lower bound does not establish Conjecture 1 for EXACT, so no priority or theorem claim of the record is contradicted.

## Evidence

- `problems/exact-query-all-gaps/README.md:3` — States AIN's Conjecture 1, says AIN prove it for d in {2,3}, the lower bound for every d >=1 and the upper bound max{n-k,l}+1 for d >=4, and that Yao and Ye prove k=0 and (k,l)=(1,n-1) (arXiv:2303.10935v5). No mention of arXiv:2612.12924 or the symmetric-function lower bound.
- `problems/exact-query-all-gaps/README.md:17` — 'Proved again here, with credit' credits AIN arXiv:1608.02374v2 Theorem 5 for the lower bound and Yao-Ye arXiv:2303.10935v5 Theorem 2 with Lemma 2 for (k,l)=(1,n-1); no 2612.12924.
- `problems/exact-query-all-gaps/README.md:69` — Credits repeat the AIN recursion and Yao-Ye invariant, then list other citations; no 2612.12924.
- `https://arxiv.org/abs/2612.12924` and `https://arxiv.org/pdf/2612.12924` — Authors Zekun Ye, Yunqi Huang, Lvzhou Li, Shenggen Zheng; submitted 8 December 2026. Abstract: every nonconstant symmetric total Boolean function f on n bits satisfies Q_E(f) >= ceil(n/2), tight for parity; since D(f)=n, this gives D(f) <= 2 Q_E(f) and answers an open question of Ambainis, Iraids and Nagaj (SOFSEM 2017). Also: every nonconstant symmetric partial Boolean function defined on N Hamming weights satisfies Q_E(f) >= floor(N/2), and for N=2T+1 and a single accepted weight, Q_E(f)=T iff f is a generalized Deutsch-Jozsa function. Question 1 in the paper is precisely whether D(f) <= 2 Q_E(f) for every nonconstant symmetric total Boolean function; the paper answers it affirmatively.

## Reproduction

RAW=https://raw.githubusercontent.com/continuable-intelligence/continuable-intelligence-mathematical-results/d4a06d49ec8641a3e308f8447216cdc5d2685bb2; curl -sL "$RAW/problems/exact-query-all-gaps/README.md" | nl -ba | sed -n '3p;17p;69p'; curl -sL https://arxiv.org/abs/2612.12924 | grep -oE 'Submitted on [^]]+|citation_author" content="[^"]+"|citation_date" content="[^"]+"'; curl -sL https://arxiv.org/pdf/2612.12924 | pdftotext - - | grep -n -iE 'symmetric total Boolean functions|Question 1|symmetric partial Boolean function|⌈n/2⌉|⌊N/2⌋' | head -12

## Expected vs actual

| | |
|---|---|
| **Expected** | README.md:3,17,69 should cite Ye, Huang, Li and Zheng, arXiv:2612.12924v1 (8 December 2026), as the current state of the general symmetric-function question: Q_E(f) >= ceil(n/2) for every nonconstant symmetric total Boolean function, tight for parity, D(f) <= 2 Q_E(f), answering AIN's open question; and should note the partial-function bound Q_E(f) >= floor(N/2). The text should make clear this does not prove Conjecture 1 for EXACT and does not alter the record's contributions. |
| **Actual** | The background, repeated-credit paragraph and credits cite only AIN (arXiv:1608.02374v2) and Yao-Ye (arXiv:2303.10935v5); the 8 December 2026 symmetric-function lower bound is omitted. |

## Proposed fix

Add arXiv:2612.12924v1 to problems/exact-query-all-gaps/README.md:3 and to the credits at line 69 (and the repeated-credit paragraph at line 17 if appropriate), with its scope: Q_E(f) >= ceil(n/2) for nonconstant symmetric total functions, tight for parity, D(f) <= 2 Q_E(f), answering AIN's open question, plus the partial-function floor(N/2) bound. State explicitly that it does not prove Conjecture 1 for EXACT and does not conflict with the record's recursion laws or finite reductions. Regenerate citation metadata if present.

## Acceptance criteria

- [ ] README.md:3 and :69 cite Ye, Huang, Li and Zheng, arXiv:2612.12924v1 (8 December 2026), for Q_E(f) >= ceil(n/2) on nonconstant symmetric total Boolean functions, tight for parity, hence D(f) <= 2 Q_E(f).
- [ ] The text states that this answers AIN's general symmetric-function question but does not prove Conjecture 1 for EXACT.
- [ ] The partial-function bound Q_E(f) >= floor(N/2) is cited with its scope, if mentioned.
- [ ] Citation/reference data are updated if generated; the record's theorem statements and priority claims remain unchanged.
