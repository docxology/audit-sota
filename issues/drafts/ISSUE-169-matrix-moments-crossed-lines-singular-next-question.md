---
id: ISSUE-169
title: "matrix-moments-crossed-lines Lean README, note PDF and GUIDE still call singular least total rank a next question although same-release companion matrix-moments-least-rank proves it"
severity: minor
priority: P3
category: attribution
labels: ["attribution", "literature"]
confidence: high
submit_ready: true
affected:
  - "problems/matrix-moments-crossed-lines/lean/README.md:70-72"
  - "problems/matrix-moments-crossed-lines/matrix-moments-crossed-lines.pdf p.3 §4 final paragraph"
  - "problems/matrix-moments-crossed-lines/GUIDE.pdf p.5 §8 Further questions (1)"
  - "problems/matrix-moments-crossed-lines/GUIDE.pdf p.1 §1 (already acknowledges the companion extends Theorem 2)"
  - "problems/matrix-moments-least-rank/README.md:3,15,21,34"
  - "problems/matrix-moments-least-rank/matrix-moments-least-rank.pdf p.1 Abstract and Theorem 1"
  - "commit d4a06d49ec8641a3e308f8447216cdc5d2685bb2"
source_finding_ids: []
source_candidate_ids: []
---

## Summary

`problems/matrix-moments-crossed-lines/lean/README.md:70-72`, the note PDF p.3 §4 final paragraph and `GUIDE.pdf` p.5 §8(1) list the least total rank for singular moment matrices as a next question. The same-release companion problem `matrix-moments-least-rank` (same 11 December 2026 commit `13e636e`) proves Theorem 1 for every positive semidefinite moment matrix recursive along both axes, i.e. every solvable moment matrix including singular `M`, giving least total rank `rank M + e` and a singular rank-4 example with `e = 0`. The crossed-lines `GUIDE.pdf` p.1 §1 already acknowledges that the companion extends Theorem 2 to every solvable moment matrix, so the remaining next-question wording is internally stale. Real symmetric masses and infinite-support measures remain open.

## Impact

Readers of the crossed-lines Lean README, note or GUIDE are told the singular least-total-rank problem is open even though the same collection's companion record answers it for all solvable data. The crossed-lines theorems, proofs and Lean declarations remain valid; this is a cross-record state-of-question attribution defect.

## Evidence

- `problems/matrix-moments-crossed-lines/lean/README.md:70-72` — “* The least total rank for singular moment matrices, real symmetric masses in `StatementRank` (the matrices are complex Hermitian), and infinitely supported measures are the next questions, stated at the end of Section 4.”
- `problems/matrix-moments-crossed-lines/matrix-moments-crossed-lines.pdf` p.3 §4 final paragraph — “Theorem 2 covers positive definite M; the least total rank for singular M, real symmetric masses in Theorem 2, and measures with infinite support are the next questions.”
- `problems/matrix-moments-crossed-lines/GUIDE.pdf` p.5 §8(1) — “Further questions. (1) The least total rank for a singular M that is positive semidefinite and recursive along both axes. (2) Theorem 2 with real symmetric masses. (3) Representing measures with infinite support.”
- `problems/matrix-moments-crossed-lines/GUIDE.pdf` p.1 §1 — “The package The least total rank of a representing matrix measure on two crossing lines of the same authors extends Theorem 2 to every solvable moment matrix and copies code from this one.”
- `problems/matrix-moments-least-rank/README.md:15` — “**Theorem 1.** For all $`q`$ and $`k`$: if $`M`$ is positive semidefinite and recursive along both axes, the least total rank of a representation is $`\mathrm{rank}\,M+e`$, and it is attained.”
- `problems/matrix-moments-least-rank/README.md:3` — the abstract says for moment matrices that are positive semidefinite and recursive along both axes, “which are exactly the data with a finitely atomic representing measure”, that “the least sum of the ranks of the masses is $`\mathrm{rank}\,M+e`$”.
- `problems/matrix-moments-least-rank/README.md:21` — “**Proposition 4.** For $`q=2`$, $`k=1`$, … the matrix $`M`$ has rank $`4`$, $`e=0`$, and the least total rank is $`4`$ …”; line 30 states “In Proposition 4 the moment matrix is singular.”
- `problems/matrix-moments-least-rank/matrix-moments-least-rank.pdf` p.1 Abstract and Theorem 1 — same statements; the PDF remark after Proposition 4 explicitly says “In Proposition 4 M is singular”.
- `problems/matrix-moments-least-rank/README.md:34` — states that the definitions and parts of the Lean construction are copied and adapted from the crossed-lines Lean project.
- Both records first appear in commit `13e636e` (2026-12-11); snapshot commit `d4a06d49ec8641a3e308f8447216cdc5d2685bb2` includes both.

## Reproduction

```sh
git clone https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results.git
cd continuable-intelligence-mathematical-results
git checkout d4a06d49ec8641a3e308f8447216cdc5d2685bb2
nl -ba problems/matrix-moments-crossed-lines/lean/README.md | sed -n '64,76p'
pdftotext -layout problems/matrix-moments-crossed-lines/matrix-moments-crossed-lines.pdf - | sed -n '/positive definite M/,+3p'
pdftotext -layout problems/matrix-moments-crossed-lines/GUIDE.pdf - | grep -n -B1 -A5 'Further questions'
pdftotext -layout problems/matrix-moments-crossed-lines/GUIDE.pdf - | sed -n '1,45p'
nl -ba problems/matrix-moments-least-rank/README.md | sed -n '3p;15p;21p;30p;34p'
```

## Expected vs actual

| | |
|---|---|
| **Expected** | Crossed-lines `lean/README.md:70-72`, note PDF p.3 §4 and `GUIDE.pdf` p.5 §8(1) cross-reference `matrix-moments-least-rank` Theorem 1 (and its singular example) as settling the least total rank for singular solvable `M`, retaining only real symmetric masses and infinite-support measures (and any genuinely open non-solvable/generalizations) as next questions. |
| **Actual** | All three crossed-lines documents still list the singular least-total-rank case as a next/further question without citing the same-release companion, although `GUIDE.pdf` p.1 §1 already acknowledges that the companion extends Theorem 2 to every solvable moment matrix. |

## Proposed fix

In `problems/matrix-moments-crossed-lines/lean/README.md:70-72`, `GUIDE.pdf` p.5 §8(1), and the final paragraph of Section 4 of `matrix-moments-crossed-lines.pdf`, remove the singular least-total-rank case from the next-questions list and cross-reference `problems/matrix-moments-least-rank` Theorem 1 (for every positive semidefinite moment matrix recursive along both axes, including singular `M`, with least total rank `rank M + e` and Proposition 4's singular rank-4 example). Retain real symmetric masses and infinite-support measures as open next questions, and optionally add the companion note to the crossed-lines README outside-Lean remarks. Do not alter any theorem statement, proof or Lean declaration.

## Acceptance criteria

- [ ] Crossed-lines Lean README Scope, note PDF §4 final paragraph, and `GUIDE.pdf` §8(1) no longer present the singular least-total-rank case as open without acknowledging `matrix-moments-least-rank`.
- [ ] Each updated location names the companion record and its Theorem 1 scope (positive semidefinite and recursive along both axes, including singular `M`), while retaining only genuinely open questions.
- [ ] No theorem, proof, note theorem statement or Lean source in either record is changed.

## Notes / uncertainty

This is a cross-record state-of-question/attribution correction, not a mathematical defect or priority dispute; both records were added in the same 11 December 2026 commit `13e636e`. The crossed-lines `GUIDE.pdf` p.1 §1 already discloses the companion, which strengthens the inconsistency. The companion's Theorem 1 requires `M` to be positive semidefinite and recursive along both axes (the solvable data), and its singular example is Proposition 4; a separate report concerns the formal-status/link wording of that example, which this issue does not repeat.
