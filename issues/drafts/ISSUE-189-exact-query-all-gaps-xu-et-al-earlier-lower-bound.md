---
id: ISSUE-189
title: "exact-query-all-gaps omits Xu–Xue–Zhang–Wu arXiv:2612.09507 (6 December 2026), the earlier independent proof of the symmetric-function lower bound credited only to the 8 December paper"
severity: minor
priority: P3
category: attribution
labels: ["attribution", "literature"]
confidence: high
submit_ready: true
affected:
  - "problems/exact-query-all-gaps/README.md:3,17,69"
  - "problems/exact-query-all-gaps/lean/README.md:20-24,43,100-110"
  - "problems/exact-query-all-gaps/exact-query-all-gaps.pdf (Section 1, p. 1; Credits, p. 5)"
  - "problems/exact-query-all-gaps/GUIDE.pdf (Sections 1 and 4, pp. 1-2)"
  - "commit d4a06d49ec8641a3e308f8447216cdc5d2685bb2"
source_finding_ids: []
source_candidate_ids: ["W17-R01-02"]
---

## Summary

The record's background, credits and Lean README cite only Ambainis–Iraids–Nagaj and Yao–Ye for the general exact-query status, so its state-of-question predates both December 2026 resolutions of the symmetric-function question. The existing December attribution issue asks only for citation of the 8 December Ye–Huang–Li–Zheng paper, omitting the earlier 6 December independent proof of the same symmetric-function lower bound by Xu–Xue–Zhang–Wu (arXiv:2612.09507v1).

## Impact

The record (dated 23 December 2026) omits both papers answering the 2013 Ambainis–Iraids–Smotrovs/Nagaj general question $Q_E(f) \ge \lceil n/2 \rceil$ for symmetric total functions. Adding only the 8 December arXiv:2612.12924v1 would leave the priority attribution incomplete and imply the 8 December paper is the first or sole source, although it explicitly cites Xu et al. arXiv:2612.09507v1 (6 December) as independent concurrent work proving the same Theorem 1.1 and Corollary 1.2. Xu et al. additionally prove $Q_E(f) = \Theta(d)$ for symmetric partial functions and NP-hardness of interval estimation. The record's Lean reductions and Conjecture 1 scope are unaffected; neither paper proves Conjecture 1 for EXACT.

## Evidence

- `problems/exact-query-all-gaps/README.md:3` — “They prove it for $`d\in\{2,3\}`$, the lower bound for every $`d\ge1`$ and the upper bound $`\max\{n-k,l\}+1`$ for $`d\ge4`$; Yao and Ye prove the cases $`k=0`$ and $`(k,l)=(1,n-1)`$ [P. Yao and Z. Ye, arXiv:2303.10935v5].”
- `problems/exact-query-all-gaps/README.md:69` — “Credits: the recursion and its two steps are those of A. Ambainis, J. Iraids and D. Nagaj, arXiv:1608.02374v2 … the invariant of Theorem 7(b) is that of P. Yao and Z. Ye, arXiv:2303.10935v5 …”
- `problems/exact-query-all-gaps/exact-query-all-gaps.pdf`, Section 1 — “Yao and Ye prove the cases k = 0 and (k, l) = (1, n − 1) for every gap [8, Theorem 2], with a Lean formalization in [6]; an anonymous note [2] certifies nine triples with n ≤ 9 and gaps four, five and six.”
- External primary records:
  - Guoliang Xu, Songyao Xue, Haoran Zhang and Mengfan Wu, “Estimating Exact Quantum Query Complexity: Bounds and NP-Hardness”, arXiv:2612.09507v1, 6 December 2026 — “Among all nonconstant symmetric total Boolean functions f on n ≥ 1 bits, the minimum of QE(f) is ⌈n/2⌉ and the maximum is n. … Our lower bound rules out such a function for every n ≥ 1.” <https://arxiv.org/abs/2612.09507>
  - Zekun Ye, Yunqi Huang, Lvzhou Li and Shenggen Zheng, “A tight lower bound on exact quantum query complexity for symmetric Boolean functions”, arXiv:2612.12924v1, 8 December 2026 — “In independent and concurrent work on estimating exact quantum query complexity, Xu, Xue, Zhang, and Wu [18] also proved Theorem 1.1 and Corollary 1.2.” <https://arxiv.org/abs/2612.12924>

## Reproduction

```sh
git clone https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results.git
cd continuable-intelligence-mathematical-results
git checkout d4a06d49ec8641a3e308f8447216cdc5d2685bb2
nl -ba problems/exact-query-all-gaps/README.md | sed -n '1,20p;65,72p'
nl -ba problems/exact-query-all-gaps/lean/README.md | sed -n '20,24p;43p;100,110p'
pdftotext problems/exact-query-all-gaps/exact-query-all-gaps.pdf - | grep -n -A3 'Yao and Ye'
```

## Expected vs actual

| | |
|---|---|
| **Expected** | The state-of-question and credit lists cite both Xu–Xue–Zhang–Wu arXiv:2612.09507v1 (6 December 2026) and Ye–Huang–Li–Zheng arXiv:2612.12924v1 (8 December 2026) as independent proofs of $Q_E(f) \ge \lceil n/2 \rceil$ for nonconstant symmetric total Boolean functions, with 09507 earlier and 12924 acknowledging it as independent concurrent work. |
| **Actual** | The README, note, guide and Lean README mention neither December paper and present only Ambainis–Iraids–Nagaj and Yao–Ye for the general symmetric-function status. |

## Proposed fix

In `problems/exact-query-all-gaps/README.md:3,17,69`, `lean/README.md`, `exact-query-all-gaps.pdf` and `GUIDE.pdf`, add both December 2026 references to the state-of-question and credit list: Xu, Xue, Zhang and Wu, arXiv:2612.09507v1 (6 December 2026), and Ye, Huang, Li and Zheng, arXiv:2612.12924v1 (8 December 2026), noting that both independently prove $Q_E(f) \ge \lceil n/2 \rceil$ for every nonconstant symmetric total Boolean function $f$ (Corollary 3.11 of 09507; Corollary 1.2 of 12924), hence $D(f) \le 2 Q_E(f)$, with 09507 earlier and 12924 calling it independent concurrent work; mention 09507's symmetric-partial $\Theta(d)$ and NP-hardness results if not too tangential, and state that neither proves Conjecture 1 for EXACT. Keep all Lean declarations unchanged.

## Acceptance criteria

- [ ] The README, note, guide and Lean README cite both arXiv:2612.09507v1 and arXiv:2612.12924v1 with dates and independent/concurrent-work attribution.
- [ ] The text states that neither paper settles Conjecture 1 for EXACT.
- [ ] No Lean statement or proof is changed.

## Notes / uncertainty

Both papers were verified from their public arXiv abstracts/PDFs; their proofs were not independently checked. Their lower bound $Q_E(f) \ge \lceil n/2 \rceil$ does not settle the Ambainis–Iraids–Nagaj Conjecture 1 for EXACT, and the record's Lean theorem statements are unaffected. This issue extends, but does not replace, the existing request to cite the 8 December paper.
