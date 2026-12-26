---
id: ISSUE-077
title: "Update thrackle-pattern-laws-even-eight state of the question with Filkovic's 5n/4 and 6n/5 bounds"
severity: medium
priority: P2
category: citations
labels: ["priority", "citations", "literature-status", "conjecture"]
confidence: high
submit_ready: true
affected: ["problems/thrackle-pattern-laws-even-eight/README.md:5-17,121-130", "https://arxiv.org/abs/2612.01414v1", "https://arxiv.org/abs/2612.39642", "commit 00d8007 (record first added 2026-12-23)", "commit d4a06d49ec8641a3e308f8447216cdc5d2685bb2"]
source_finding_ids: []
source_candidate_ids: ["DEEP-PRIO-04"]
---

## Summary

The record cites Filkovic arXiv:2612.01414v1 but its state-of-question reports only the refereed Xu 1.393 bound and an unreferenced Houlberg 29/24 Zenodo claim, omitting Filkovic's Theorem 1.2 m <= floor(5(n-1)/4) for n >= 5 from the very paper cited. It also omits Filkovic's follow-up arXiv:2612.39642 (submitted 2026-12-23T18:07:27Z): Theorem 1.1(b) excludes C_p join C_q for even p,q >= 6 with p+q <= 22 (the eight figure-eights on 17, 19 and 21 vertices) and Theorem 1.2 gives m <= floor(6(n-1)/5) for n >= 6. The record's own new laws are not questioned, but the state-of-question and priority framing are stale.

## Impact

Readers may think the even figure-eights from 17 vertices are wholly unaddressed and miss the better unreferenced 5n/4 and 6n/5 bounds; the record's 'core of the question from 17 vertices on' framing overstates what remains open for the first 17-21 vertex cases.

## Evidence

- `problems/thrackle-pattern-laws-even-eight/README.md:5-17` — Cites arXiv:2612.01414v1 and calls even figure-eights 'the core of the question from 17 vertices on'; state-of-question lists only Xu's refereed 1.393 bound and Houlberg's 29/24 claim, with no 5n/4 or 6n/5 mention.
- `https://arxiv.org/abs/2612.01414v1` — Title: 'Conway's thrackle conjecture: an upper bound of 5n/4'; Theorem 1.2 gives m <= floor(5(n-1)/4) for n >= 5 and m <= floor(5(n-2)/4) for bipartite n >= 10 (computer-assisted), with Conway verified through 16 vertices.
- `https://arxiv.org/abs/2612.39642 and PDF` — Submitted 2026-12-23T18:07:27Z; Theorem 1.1(b): for even p,q >= 6 with p+q <= 22, no thrackleable graph contains C_p join C_q (eight figure-eights on 17,19,21 vertices); Theorem 1.2: m <= floor(6(n-1)/5) for n >= 6, bipartite n >= 12; abstract notes improvement on 29/24.
- `git history` — Record first appears in commit 00d8007 authored 2026-12-23T12:28:43-08:00 (20:28:43Z), about 2h21m after the 18:07:27Z arXiv posting; the follow-up is same-day/parallel, while the 5n/4 omission from the already-cited paper is independent of timing.

## Reproduction

RAW=https://raw.githubusercontent.com/continuable-intelligence/continuable-intelligence-mathematical-results/d4a06d49ec8641a3e308f8447216cdc5d2685bb2; curl -sL "$RAW/problems/thrackle-pattern-laws-even-eight/README.md" | nl -ba | sed -n '5,17p;121,130p'; curl -sL https://arxiv.org/abs/2612.01414 | grep -oE 'upper bound of[^<]*|Submitted on[^<]*'; curl -sL https://arxiv.org/pdf/2612.01414 | pdftotext - - | grep -A3 -E 'Theorem 1.2'; curl -sL https://arxiv.org/abs/2612.39642 | grep -oE 'Submitted on[^<]*|excluding eight figure-eights[^<]*'; curl -sL https://arxiv.org/pdf/2612.39642 | pdftotext - - | grep -A4 -E 'Theorem 1.1|Theorem 1.2'; curl -sL 'https://export.arxiv.org/api/query?id_list=2612.01414,2612.39642' | grep -E '<title>|<published>'

## Expected vs actual

| | |
|---|---|
| **Expected** | The state-of-question should cite Filkovic's Theorem 1.2 (5n/4) from the already-cited paper, the follow-up 6n/5 bound and eight figure-eight exclusions of arXiv:2612.39642 (noting it is same-day/computer-assisted), and distinguish what remains open for general even figure-eights from what is already settled for p+q <= 22. |
| **Actual** | The record reports only the refereed 1.393 bound and the unreferenced 29/24 claim, omitting 5n/4 in the cited paper and the 6n/5 follow-up; it frames even figure-eights from 17 vertices as the core open question without noting the 17-21 vertex exclusions. |

## Proposed fix

Update the State of the question in problems/thrackle-pattern-laws-even-eight/README.md:14-17 to cite arXiv:2612.01414v1 Theorem 1.2 (5n/4), arXiv:2612.39642 Theorem 1.1(b) and 1.2 (6n/5; eight figure-eights on 17,19,21 vertices excluded), and add the follow-up to the reference list. Adjust the opening/priority paragraph to note the general even figure-eight question remains open while those first cases are now settled by computer-assisted work.

## Acceptance criteria

- [ ] The record README cites both the 5n/4 theorem of its already-cited source and arXiv:2612.39642 (6n/5; eight figure-eight exclusions).
- [ ] The state-of-question no longer presents 17-vertex even figure-eights as unaddressed without noting the p+q <= 22 exclusions.
- [ ] The record's own new theorems remain scoped as distinct new laws.
