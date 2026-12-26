---
id: ISSUE-079
title: "Align the formal status and Lean link of the explicit rank-four mass witness in matrix-moments-least-rank across README, note PDF and GUIDE.pdf"
severity: minor
priority: P2
category: statement-fidelity
labels: ["statement-fidelity", "lean", "documentation"]
confidence: high
submit_ready: true
affected: ["matrix-moments-least-rank", "problems/matrix-moments-least-rank/README.md:21,34,36", "problems/matrix-moments-least-rank/matrix-moments-least-rank.pdf p.2 (Proposition 4 and Remark (not checked in Lean))", "problems/matrix-moments-least-rank/GUIDE.pdf p.5 (Checked by Lean)", "problems/matrix-moments-least-rank/lean/CrossRank/Sanity.lean:167-172,278-280"]
source_finding_ids: ["PDFREM-01"]
source_candidate_ids: ["PDFREM-01"]
---

## Summary

README.md puts the explicit rank-4 mass witness (e1 e1* at x = ±1 and (3/2) f f* at y = ±sqrt(2/3)) inside bold Proposition 4 and says Lean proves Proposition 4, whereas the research note's Proposition 4 states only rank M = 4, e = 0 and least total rank 4, and places the mass witness in 'Remark (not checked in Lean)'. GUIDE.pdf narrows its Checked-by-Lean entry to 'Proposition 4 (least_singular: rank M = 4, e = 0, least total rank 4)'. Lean does contain exists_four, whose proof constructs exactly those masses, but its statement is only existential and neither the README footer nor the note/guide points to it, leaving the artifacts inconsistent about the witness's Lean status and linked declaration.

## Impact

Readers comparing the README, research note, and GUIDE.pdf see conflicting descriptions of whether the explicit rank-four mass witness is Lean-checked and which declaration proves it.

## Evidence

- `problems/matrix-moments-least-rank/README.md:21` — Bold Proposition 4 sentence ends: '... the least total rank is 4; a measure of total rank 4 has the masses e1e1* at x=±1 and (3/2)ff* at y=±sqrt(2/3), f=e1+e2.' The entire clause is presented inside Proposition 4.
- `problems/matrix-moments-least-rank/matrix-moments-least-rank.pdf p.2` — Note Proposition 4 ends at 'the matrix M has rank 4, e = 0, and the least total rank is 4.' The next block is 'Remark (not checked in Lean). ... In Proposition 4 M is singular; a measure of total rank 4 has the masses e1e1* at x = ±1 and 3/2 ff* at y = ±sqrt(2/3), f = e1 + e2.' (pdftotext -f 2 -l 2 -raw prints this Remark as lines 13-20 of the page).
- `problems/matrix-moments-least-rank/README.md:34,36` — Line 34 says 'Lean proves ... Proposition 2, Corollary 3 and Proposition 4.' The footer on line 36 links [A singular example with least total rank four](lean/CrossRank/Sanity.lean#L279 "CrossRank.least_singular"), whose statement is rank = 4 ∧ excess = 0 ∧ IsLeast ... 4; it does not link exists_four and states no masses.
- `problems/matrix-moments-least-rank/GUIDE.pdf p.5 (Checked by Lean)` — GUIDE.pdf says: 'Checked by Lean: Theorem 1 with both bounds, Proposition 2, Corollary 3, Proposition 4 (least_singular: rankM = 4, e = 0, least total rank 4), Lemmas 5 and 6.' The witness masses are absent from this checked description.
- `problems/matrix-moments-least-rank/lean/CrossRank/Sanity.lean:167-172,278-280` — exists_four : ∃ N, HasTotalRank 1 massS momA momB N ∧ N ≤ 4. Its proof defines u = ![1,0], v = ![1,1], A = u u*, B = (3/2) v v*, s = sqrt(2/3), and points ![1,-1] and ![s,-s]. least_singular has type (momentMatrix 1 massS momA momB).rank = 4 ∧ excess 1 massS momA momB = 0 ∧ IsLeast {N | HasTotalRank 1 massS momA momB N} 4 and uses exists_four, but neither statement names the masses/points.

## Reproduction

base=https://raw.githubusercontent.com/continuable-intelligence/continuable-intelligence-mathematical-results/d4a06d49ec8641a3e308f8447216cdc5d2685bb2/problems/matrix-moments-least-rank
curl -sL "$base/README.md" | nl -ba | sed -n '21p;34p;36p'
curl -sL "$base/matrix-moments-least-rank.pdf" -o /tmp/matrix-moments-least-rank.pdf
pdftotext -f 2 -l 2 -raw /tmp/matrix-moments-least-rank.pdf - | sed -n '13,20p'
curl -sL "$base/GUIDE.pdf" -o /tmp/matrix-moments-least-rank-guide.pdf
pdftotext -f 5 -l 5 -raw /tmp/matrix-moments-least-rank-guide.pdf - | sed -n '1,2p'
curl -sL "$base/lean/CrossRank/Sanity.lean" | nl -ba | sed -n '167,172p;278,280p'

## Expected vs actual

| | |
|---|---|
| **Expected** | The README, research note and GUIDE.pdf should use one consistent statement and formal-status description: either the explicit masses remain part of Proposition 4 (in which case the note Remark should not say 'not checked in Lean' and README/guide should link the declaration that states the witness), or the masses stay in a remark/outside-Lean note (in which case README Proposition 4 should not include them unqualified and should disclose the note's status). |
| **Actual** | README Proposition 4 includes the explicit masses and says Lean proves Proposition 4; the note PDF places the same masses in 'Remark (not checked in Lean)'; GUIDE.pdf limits Proposition 4 to least_singular's rank/excess/least-total-rank statement; README footer links least_singular only. Lean's exists_four constructs the exact masses but is unlinked, existential-only in type, and not mentioned in the note or guide checked lists. |

## Proposed fix

Choose one synchronized presentation. Prefer: keep the explicit witness statement but add/link a Lean declaration whose type names the witness (or explicitly point to CrossRank.Sanity.exists_four and explain that its proof constructs the masses), update note p.2 Remark from 'not checked in Lean' to the accurate status, and update GUIDE.pdf Checked-by-Lean and README footer accordingly. Alternative: move the mass clause out of README Proposition 4 into a separate remark and mark it outside Lean consistently in all three documents.

## Acceptance criteria

- [ ] README, matrix-moments-least-rank.pdf and GUIDE.pdf agree on whether the explicit masses are part of the Lean-checked statement.
- [ ] Any README claim that Lean proves Proposition 4 including the mass clause links a Lean declaration whose statement exposes the witness, or README/guide explicitly identify exists_four as the existential witness proof and qualify its type.
- [ ] README.md footer no longer leaves the witness lemma unlinked while presenting the witness as part of Proposition 4.
- [ ] No theorem statement or mathematical claim is weakened; only formal-status wording, theorem presentation and links are synchronized.
