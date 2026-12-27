---
id: ISSUE-162
title: "bcmp-k2-gs-memory Lean README still calls the binary-tree simulation memory a next question although same-release bcmp-k5-binary-simulation answers it"
severity: minor
priority: P3
category: attribution
labels: ["attribution", "literature"]
confidence: high
submit_ready: true
affected:
  - "problems/bcmp-k2-gs-memory/lean/README.md:93-94"
  - "problems/bcmp-k5-binary-simulation/README.md:3"
  - "problems/bcmp-k5-binary-simulation/lean/README.md:44-49"
  - "commit d4a06d49ec8641a3e308f8447216cdc5d2685bb2"
source_finding_ids: []
source_candidate_ids: []
---

## Summary

`problems/bcmp-k2-gs-memory/lean/README.md:93-94` lists as the first next question “the memory Eve needs in the simulation of `G_s` on the binary tree quoted in the remark of Section 1.” The same-release companion `bcmp-k5-binary-simulation` proves a binary-tree simulation preserving winning memories for both players for every finite game and every memory type, and its `Prop41Binary` result specifically realizes `G_s` on the binary tree with `2s+1` states, winning with `s+1` memory and with no memory of at most `s` states. The two records were both first added on 2026-12-04. Thus the Lean README's first open question is already answered by the same collection; the remaining unresolved part is the quantitative computable memory bound for the classes, not the binary-simulation memory statement itself.

## Impact

A reader of `bcmp-k2-gs-memory` is told that the memory needed in the binary-tree simulation remains open even though the companion record proves the relevant memory-preservation and `G_s` realization results. This is a cross-record state-of-question attribution defect; none of the theorem statements or proofs is affected.

## Evidence

- `problems/bcmp-k2-gs-memory/lean/README.md:93-94` — “The next questions, stated in "Further questions": the memory Eve needs in the simulation of `G_s` on the binary tree quoted in the remark of Section 1, and a computable `c` with the memory property for the classes `G_alt(2, n)`.”
- `problems/bcmp-k5-binary-simulation/README.md:3` — proves a binary-tree game with the same states and priorities, winning sets pulled back along a continuous decoding of branches, and the same winning memories for both players; also states `Prop41Binary` for every `s` with `2s+1` states, winning with `s+1` memory and no memory of at most `s` states.
- `problems/bcmp-k5-binary-simulation/lean/README.md:44-49` — `BinarySimulation` states the simulation theorem for every finite type `D`, type `Q`, `k` and `G : PrioritizedGame D Q k`, and the corresponding `Prop41Binary` declarations cover the binary-tree game.
- The public collection adds `bcmp-k2-gs-memory` and `bcmp-k5-binary-simulation` in the same 2026-12-04 batch (both records are present in the 4 December 2026 publication commit history).

## Reproduction

```sh
git clone https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results.git
cd continuable-intelligence-mathematical-results
git checkout d4a06d49ec8641a3e308f8447216cdc5d2685bb2
nl -ba problems/bcmp-k2-gs-memory/lean/README.md | sed -n '92,95p'
nl -ba problems/bcmp-k5-binary-simulation/README.md | sed -n '3p'
nl -ba problems/bcmp-k5-binary-simulation/lean/README.md | sed -n '42,50p'
git log --all --format='%h %ad %s' --date=short -- problems/bcmp-k2-gs-memory/README.md problems/bcmp-k5-binary-simulation/README.md | sort -k2,2 | head -6
```

## Expected vs actual

| | |
|---|---|
| **Expected** | The `bcmp-k2` Lean README cites `bcmp-k5-binary-simulation` (and its `BinarySimulation`/`Prop41Binary` declarations) as answering the binary-tree simulation-memory question, and keeps only the genuinely remaining question (explicit computable bounds/other classes) as open. |
| **Actual** | The first “next question” is the binary-tree simulation memory, which the same-release companion proves. |

## Proposed fix

In `problems/bcmp-k2-gs-memory/lean/README.md:93-94` (and a short cross-reference in the root README if appropriate), cite `bcmp-k5-binary-simulation` and its `BinarySimulation`/`Prop41Binary` results and remove or narrow the binary-simulation memory question. Leave Lean statements and proofs unchanged.

## Acceptance criteria

- [ ] The Lean README no longer presents the binary-tree simulation memory as an open next question without acknowledging the companion result.
- [ ] The cross-reference names the companion record and distinguishes the remaining computable-bound question.
- [ ] No theorem, proof, or Lean source is changed.

## Notes / uncertainty

This is a literature/status cross-reference issue, not a mathematical defect. The companion record may define its simulation in its own namespace; the claim about `G_s` specifically is supported by `bcmp-k5-binary-simulation` importing the `BCMPK2` modules (Lean README line 27) and by the shared source Proposition 41 statement.
