---
id: ISSUE-074
title: "Qualify the binary-rota README claim that Lean proves the binary matroid rank-at-most-four case"
severity: medium
priority: P2
category: statement-fidelity
labels: ["statement-fidelity", "documentation", "lean", "verification-claim"]
confidence: high
submit_ready: true
affected: ["problems/binary-rota-basis-ranks-four-five/README.md:1,3,20,32,52,59,67", "problems/binary-rota-basis-ranks-four-five/lean/RotaBinary/BridgeMain.lean:17-19", "problems/binary-rota-basis-ranks-four-five/lean/RotaBinary/BridgeBackward.lean:30-32,89", "problems/binary-rota-basis-ranks-four-five/lean/RotaBinary/LowRank.lean:26", "problems/binary-rota-basis-ranks-four-five/lean/RotaBinary/RankThree.lean:188", "problems/binary-rota-basis-ranks-four-five/lean/RotaBinary/EsLaw.lean:83", "problems/binary-rota-basis-ranks-four-five/lean/RotaBinary/Bridge.lean:24,30", "commit d4a06d49ec8641a3e308f8447216cdc5d2685bb2"]
source_finding_ids: []
source_candidate_ids: ["DEEP-SCI3-001"]
---

## Summary

The README title and abstract say the package proves in Lean the case of binary matroids of rank at most four, and line 52 says the Lean project checks every numbered statement. Lean proves VectorStatementAt for dimensions three and four (and <=2) and the global bridge main_bridge : Statement <-> VectorStatement for all binary matroids/all dimensions; statement_of_vectorStatement requires a full VectorStatement and uses h (n+1). There is no Lean theorem deriving a rank-restricted binary matroid theorem from the rank-at-most-four vector theorems alone, and line 67 itself says the rank-by-rank reading of Theorem 1 giving the binary case of ranks at most four is 'Argued outside Lean'.

## Impact

Readers and verifiers may believe the binary-matroid rank-at-most-four case is kernel-checked when only the vector form and global bridge are formalized; following the proof link does not produce a rank-restricted matroid theorem.

## Evidence

- `problems/binary-rota-basis-ranks-four-five/README.md:1,3,52,67` — Title/abstract: 'We prove in Lean the case of binary matroids of rank at most four'; line 52: 'The Lean project in lean/ checks every numbered statement of the note'; line 67: 'Argued outside Lean: ... the rank-by-rank reading of Theorem 1 ... so that Theorem 4 gives the binary case of ranks at most four'.
- `problems/binary-rota-basis-ranks-four-five/README.md:20,32,59` — Line 20 credits Chan/Cheung/Kirchweger et al. for ranks three and four; line 32 Theorem 4 states R2'(2), R2'(3), vector form in every dimension n<=4, and reduction to n>=5; line 59 verification row lists only vector-level Declaration plus vectorStatement_iff_five_le.
- `problems/binary-rota-basis-ranks-four-five/lean/RotaBinary/BridgeMain.lean:18-19 and Bridge.lean:24-26,30-31` — main_bridge : BridgeStatement = Statement <-> VectorStatement; VectorStatement quantifies over every n, Statement over every binary matroid rank.
- `problems/binary-rota-basis-ranks-four-five/lean/RotaBinary/BridgeBackward.lean:32,89` — statement_of_vectorStatement (h : VectorStatement) : Statement, and line 89 applies h (n+1); no rank-restricted matroid theorem.
- `problems/binary-rota-basis-ranks-four-five/lean/RotaBinary/LowRank.lean:26, RankThree.lean:188, EsLaw.lean:83` — vectorStatementAt_of_le_two, vectorStatementAt_three, vectorStatementAt_four are the rank-at-most-four formal results; grep finds no statement_of_vectorStatementAt.

## Reproduction

git clone --quiet https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results.git; cd continuable-intelligence-mathematical-results; git checkout --quiet d4a06d49ec8641a3e308f8447216cdc5d2685bb2; grep -n 'We prove in Lean\|Lean project\|Lean checks every numbered\|Argued outside Lean' problems/binary-rota-basis-ranks-four-five/README.md; grep -n 'theorem main_bridge' problems/binary-rota-basis-ranks-four-five/lean/RotaBinary/BridgeMain.lean; grep -n 'theorem statement_of_vectorStatement\|h (n + 1)' problems/binary-rota-basis-ranks-four-five/lean/RotaBinary/BridgeBackward.lean; grep -R -nE 'theorem vectorStatementAt_three|theorem vectorStatementAt_four|statement_of_vectorStatementAt' problems/binary-rota-basis-ranks-four-five/lean/RotaBinary

## Expected vs actual

| | |
|---|---|
| **Expected** | Either add a Lean theorem deriving the rank-restricted binary-matroid statement from the rank-at-most-four vector theorems, or state in the title/abstract/table that Lean checks the vector form in dimensions at most four and the global bridge, with the rank-by-rank binary-matroid corollary argued outside Lean as line 67 already says. |
| **Actual** | The title/abstract unconditionally claim the binary-matroid rank-at-most-four case is proved in Lean; Lean proves only vectorStatementAt_three/four and the global main_bridge, and line 67 says the rank-restricted matroid deduction is argued outside Lean. |

## Proposed fix

Reword README title/abstract and lines 20/32/52/59 to say Lean checks the vector form in dimensions at most four and the global equivalence, while the rank-by-rank binary-matroid corollary is derived on paper; or add and link a Lean declaration such as statement_of_vectorStatementAt that applies the vector theorem only in the matroid's rank. Keep the mathematical theorem and Lean code unchanged unless adding the declaration.

## Acceptance criteria

- [ ] The README abstract/title no longer unconditionally states the binary-matroid rank-at-most-four case itself is proved in Lean, or a Lean rank-restricted theorem is added and linked.
- [ ] The line 67 'Argued outside Lean' disclosure is consistent with the abstract and verification table.
- [ ] No claim of a kernel-checked rank-restricted matroid theorem remains unless that declaration exists.
