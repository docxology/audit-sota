---
id: ISSUE-168
title: "arborescence-packing-distances Lean README calls finding any polynomial-time reconfiguration sequence open although source Theorem 1.1 gives one"
severity: minor
priority: P3
category: attribution
labels: ["attribution", "literature"]
confidence: high
submit_ready: true
affected:
  - "problems/arborescence-packing-distances/lean/README.md:133"
  - "https://arxiv.org/abs/2304.13217v2"
  - "commit d4a06d49ec8641a3e308f8447216cdc5d2685bb2"
source_finding_ids: []
source_candidate_ids: []
---

## Summary

`problems/arborescence-packing-distances/lean/README.md:133` says “Finding a shortest sequence, or any sequence, in polynomial time is the next question, stated in "Further questions".” The source paper Kobayashi, Mahara and Schwarcz (arXiv:2304.13217v2) already proves in Theorem 1.1 (and Theorem 1.2 for free roots) that a reconfiguration sequence can be found in polynomial time; only finding a shortest sequence in polynomial time is left open in Section 9. The record's `README.md:3`, note PDF p.6 and `GUIDE.pdf` p.5 all correctly ask only the shortest-sequence question, so the Lean README bullet is an internal and source-fidelity contradiction.

## Impact

Readers of the Lean README are told that finding any polynomial-time reconfiguration sequence is still open, contradicting the cited source and the record's own other documentation. The record's distance theorems, proofs and Lean declarations are unaffected.

## Evidence

- `problems/arborescence-packing-distances/lean/README.md:133` — “* Finding a shortest sequence, or any sequence, in polynomial time is the next question, stated in "Further questions".”
- `problems/arborescence-packing-distances/README.md:3` — “The problem comes from a list of open problems drawn from the research literature; the second question of the same paragraph, finding a shortest sequence in polynomial time, is not addressed.”
- `problems/arborescence-packing-distances/arborescence-packing-distances.pdf` p.6 Further questions — “The second one, whether a shortest sequence can be found in polynomial time for given S and T, is the next question, and so are the questions of [2, Section 9] about other pairs of matroids.”
- `problems/arborescence-packing-distances/GUIDE.pdf` p.5 §8 — “Further questions. (1) The second sentence of the same paragraph: given S and T, can a shortest sequence be found in polynomial time?”
- `https://arxiv.org/abs/2304.13217v2` — Yusuke Kobayashi, Ryoga Mahara and Tamás Schwarcz, “Reconfiguration of the Union of Arborescences”; arXiv:2304.13217v2 (v2 online 2023-11-15; Algorithmica 87 (2025) 1040-1059, DOI 10.1007/s00453-025-01310-2). Theorem 1.1: “Furthermore, such a sequence can be found in polynomial time.” Theorem 1.2 states the same for free roots; Section 3.4 says the reconfiguration sequence can be computed in polynomial time.
- Section 9 of arXiv:2304.13217v2 — “It is also open whether we can find a shortest reconfiguration sequence from S to T in polynomial time if S and T are given as input.”

## Reproduction

```sh
git clone https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results.git
cd continuable-intelligence-mathematical-results
git checkout d4a06d49ec8641a3e308f8447216cdc5d2685bb2
nl -ba problems/arborescence-packing-distances/lean/README.md | sed -n '130,136p'
nl -ba problems/arborescence-packing-distances/README.md | sed -n '3p'
pdftotext -layout problems/arborescence-packing-distances/GUIDE.pdf - | grep -n -A4 'Further questions'
pdftotext -layout problems/arborescence-packing-distances/arborescence-packing-distances.pdf - | grep -n -A4 'Further questions'
curl -sSL https://arxiv.org/pdf/2304.13217v2 | pdftotext -layout - - | sed -n '/Theorem 1.1/,/Theorem 1.2/p'
curl -sSL https://arxiv.org/pdf/2304.13217v2 | pdftotext -layout - - | grep -n -A2 'It is also open'
```

## Expected vs actual

| | |
|---|---|
| **Expected** | The Scope bullet states that finding a shortest reconfiguration sequence in polynomial time is open (per Section 9 and `README.md:3`), while noting that the source's Theorem 1.1/1.2 already gives a polynomial-time algorithm for some reconfiguration sequence for fixed `k`. |
| **Actual** | `lean/README.md:133` says “Finding a shortest sequence, or any sequence, in polynomial time is the next question”, incorrectly including “any sequence”. |

## Proposed fix

Correct the Scope bullet at `problems/arborescence-packing-distances/lean/README.md:133` to say that finding a shortest reconfiguration sequence in polynomial time is open (as the record's `README.md:3`, note §6 and `GUIDE.pdf` §8 say), and that the source's Theorem 1.1 and 1.2 already provide a polynomial-time algorithm for some reconfiguration sequence for fixed `k`. Do not alter the theorem statements, note, GUIDE, proofs or Lean declarations.

## Acceptance criteria

- [ ] `lean/README.md:133` no longer says “or any sequence”; it limits the open question to shortest sequences and acknowledges the source's polynomial-time existence algorithm.
- [ ] The corrected wording is consistent with `README.md:3`, the note's Further questions and `GUIDE.pdf` §8.
- [ ] No theorem, proof, note PDF, or Lean source is changed.

## Notes / uncertainty

None material. The source's v2 online date is 2023-11-15, and the journal version is Algorithmica 87 (2025) 1040-1059; the record already cites arXiv:2304.13217v2. The arXiv v2 PDF contains Theorem 1.1 and the Section 9 open question.
