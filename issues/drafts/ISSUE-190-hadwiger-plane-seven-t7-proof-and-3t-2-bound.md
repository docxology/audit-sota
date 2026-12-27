---
id: ISSUE-190
title: "hadwiger-matching-reduction-plane-seven still calls t <= 6 the known cases and t >= 7 the question, omitting the 14 December 2026 proof of t = 7 and Norin's 16 December 2026 3t - 2 bound"
severity: minor
priority: P3
category: attribution
labels: ["attribution", "literature"]
confidence: high
submit_ready: true
affected:
  - "problems/hadwiger-matching-reduction-plane-seven/README.md:3-9,16-17,154-160"
  - "problems/hadwiger-matching-reduction-plane-seven/GUIDE.pdf p.2 Section 4 (The question)"
  - "problems/hadwiger-matching-reduction-plane-seven/hadwiger-matching-reduction-plane-seven.pdf p.1 Section 1 (The questions)"
  - "problems/hadwiger-matching-reduction-plane-seven/lean/README.md:127-132"
  - "commit d4a06d49ec8641a3e308f8447216cdc5d2685bb2"
source_finding_ids: []
source_candidate_ids: ["W17-R02-01"]
---

## Summary

The 23–24 December 2026 record still presents the known range of Hadwiger's conjecture as $t \le 6$ and calls $t \ge 7$ the question in `README.md:3-5`, `GUIDE.pdf` Section 4, the note's Section 1 and `lean/README.md`, and its citation lists omit two December 2026 Hadwiger papers. In fact Dvořák–Norin–Turcotte (arXiv:2612.22338, 14 December 2026) prove the first open case $t=7$, every $K_7$-minor-free graph is 7-colorable, and Norin (arXiv:2612.26943, 16 December 2026) proves every $K_{t+1}$-minor-free graph is $(3t-2)$-colorable.

## Impact

A reader of the introduction, guide, note and Lean literature list is told that $t \le 6$ are the known cases and $t \ge 7$ is the question range as of 23–24 December 2026, although the $t=7$ case was proved true on 14 December 2026 and Norin's general $3t-2$ (equivalently $\chi(G) \le 3h(G)-2$) bound was posted on 16 December 2026. Together with the 23 September 2026 OpenAI counterexample already covered by the existing September-Hadwiger issue, the actual state is: $t \le 7$ true, some $t \ge 7$ false, and a general linear bound. The record's theorems and Lean declarations are unaffected; the defect is a stale state-of-the-question/literature omission.

## Evidence

- `problems/hadwiger-matching-reduction-plane-seven/README.md:3-5` — “Hadwiger's conjecture (H. Hadwiger, 1943) asserts that every finite graph with no `K_t` minor is `(t − 1)`-colourable; the cases `t ≤ 6` are known (Robertson, Seymour and Thomas, Combinatorica 13, 1993, for `t = 6`), and the question here is the range `t ≥ 7`.”
- `problems/hadwiger-matching-reduction-plane-seven/README.md:8-9` — “This package proves new theorems on the authors' question, on the way to its answer: laws that exclude classes of graphs of independence number two as counterexamples to Hadwiger's conjecture for `t ≥ 7`”
- `problems/hadwiger-matching-reduction-plane-seven/GUIDE.pdf`, Section 4 — “The cases t ≤ 6 are known, t = 6 by Robertson, Seymour and Thomas (Combinatorica 13, 1993); the question concerns t ≥ 7. OpenAI announces graphs of every large order with α ≤ 2 and cm < m/100.”
- `problems/hadwiger-matching-reduction-plane-seven/hadwiger-matching-reduction-plane-seven.pdf`, Section 1 — “The case t = 5 is equivalent to the Four Colour Theorem and the case t = 6 is due to Robertson, Seymour and Thomas [2]. OpenAI [4] announces graphs of every large order m with α(G) ≤ 2 and cm(G) < m/100, which refute the conjecture.”
- `problems/hadwiger-matching-reduction-plane-seven/lean/README.md:127-132` — citation list includes Hadwiger, Robertson–Seymour–Thomas, de Grey, Fox, Chen–Deng, de Bruijn–Erdős, with neither December 2026 paper.
- External primary records:
  - Zdeněk Dvořák, Sergey Norin and Jérémie Turcotte, “Every graph with no $K_7$ minor is 7-colorable”, arXiv:2612.22338v1, 14 December 2026 — “Motivated by the first open case of Hadwiger's conjecture, we prove that every $K_7$-minor-free graph is $7$-colorable.” <https://arxiv.org/abs/2612.22338>
  - Sergey Norin, “$3t-2$ colours suffice”, arXiv:2612.26943v1, 16 December 2026 — “We prove that if a graph $G$ has no $K_{t+1}$ minor for an integer $t \geq 1$, then $\chi(G)\le 3t-2$.” <https://arxiv.org/abs/2612.26943>

## Reproduction

```sh
git clone https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results.git
cd continuable-intelligence-mathematical-results
git checkout d4a06d49ec8641a3e308f8447216cdc5d2685bb2
nl -ba problems/hadwiger-matching-reduction-plane-seven/README.md | sed -n '1,18p;150,162p'
nl -ba problems/hadwiger-matching-reduction-plane-seven/lean/README.md | sed -n '125,134p'
pdftotext problems/hadwiger-matching-reduction-plane-seven/GUIDE.pdf - | grep -n -A4 'cases t ≤ 6'
```

## Expected vs actual

| | |
|---|---|
| **Expected** | The state-of-question paragraphs and citation lists state that the $t \le 7$ cases are known, with $t=7$ by Dvořák–Norin–Turcotte (arXiv:2612.22338v1, 14 December 2026), and cite Norin's arXiv:2612.26943v1 (16 December 2026) $3t-2$ bound, alongside the existing qualification that the general conjecture is false for some $t \ge 7$. |
| **Actual** | The introduction, guide, note and Lean literature list present $t \le 6$ as the known cases and $t \ge 7$ as the question, omitting both December 2026 papers. |

## Proposed fix

Update the Hadwiger state-of-question paragraphs and citation lists in `problems/hadwiger-matching-reduction-plane-seven/README.md:3-9,16-17,154-160`, `GUIDE.pdf` Section 4, the research note Section 1/bibliography, and `lean/README.md:127-132`, keeping all theorem statements and Lean declarations unchanged: (i) state that the $t \le 7$ cases are now known, with $t=7$ by Zdeněk Dvořák, Sergey Norin and Jérémie Turcotte, arXiv:2612.22338v1 (14 December 2026), “every graph with no $K_7$ minor is 7-colorable”; (ii) state Norin's arXiv:2612.26943v1 (16 December 2026), “$3t-2$ colours suffice”, giving $\chi(G) \le 3t-2$ when $G$ has no $K_{t+1}$ minor ($\chi(G) \le 3h(G)-2$ for every graph); (iii) retain and cross-reference the required post-23-September OpenAI qualification that the general conjecture is false for some $t \ge 7$, and label the December arXiv preprints unrefereed; (iv) note that these results do not affect the record's independent Lean theorems or its conditional reduction. No Lean code needs to change.

## Acceptance criteria

- [ ] The README, guide, note and Lean README state that $t \le 7$ are known and cite arXiv:2612.22338v1 and arXiv:2612.26943v1 with dates.
- [ ] The post-23-September OpenAI qualification (some $t \ge 7$ false) is retained and cross-referenced.
- [ ] No Lean statement, proof, or theorem is changed.

## Notes / uncertainty

The two December arXiv preprints were verified from their public abstracts and are labelled unrefereed here; they predate the 23–24 December 2026 record. The record's own theorems and Lean declarations are unaffected. This issue extends, but does not replace, the existing September-Hadwiger framing issue.
