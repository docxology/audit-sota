---
id: ISSUE-026
title: "Thrackle table lists Conway's conjecture as a proved Theorem 1 via an unproved `def Statement`"
severity: medium
priority: P2
category: statement-fidelity
labels: ["statement-fidelity", "documentation", "lean"]
confidence: high
submit_ready: true
affected: ["thrackle-pattern-laws-even-eight", "problems/thrackle-pattern-laws-even-eight/README.md:36,61-70", "problems/thrackle-pattern-laws-even-eight/lean/ConwayThrackle/Statement.lean:52-56", "problems/thrackle-pattern-laws-even-eight/thrackle-pattern-laws-even-eight.pdf (Theorem 1)"]
source_finding_ids: ["LV-10", "SF-02"]
source_candidate_ids: ["FRESH-LEAN-CI-18", "FRESH-MATH-02"]
---

## Summary

The README says 'Lean proves every numbered statement of the note', but its main declaration table labels Conway's conjecture as 'Theorem 1' and links it to `ConwayThrackle.Statement`, which is only a `def Statement : Prop`. The note's actual Theorem 1 is the three-part restriction/pullback/bicyclic result at README:36 and PDF Theorem 1, and no theorem proves `ConwayThrackle.Statement`. The actual Theorem 1(a)-(c) rows follow at lines 68-70, so the numbering and proved-status labeling are inconsistent.

## Impact

Readers and citers may believe Conway's thrackle conjecture has been proved in Lean (or that the project claims to prove it), when the project proves structural/laws results toward the conjecture. The theorem-to-declaration mapping is misleading for verification.

## Evidence

- `problems/thrackle-pattern-laws-even-eight/README.md:61-70` — Line 61: 'Lean proves every numbered statement of the note'; line 67 table row: 'Theorem 1 | Conway's conjecture as a proposition: every thrackle has |E|<=|V| | Statement.lean:55 Statement'; lines 68-70 map Theorem 1(a)-(c) to restrict, condK_comap, bicyclic_of_card.
- `problems/thrackle-pattern-laws-even-eight/README.md:36` — The note's Result Theorem 1 is: a thrackle restricts to subgraphs; (K) pulls back along embeddings; |E|>|V| gives two disjoint cycles, a figure-eight or a theta graph.
- `problems/thrackle-pattern-laws-even-eight/lean/ConwayThrackle/Statement.lean:52-56` — def Statement : Prop := forall (V : Type) [Finite V] (G : SimpleGraph V), Thrackle G -> Nat.card G.edgeSet <= Nat.card V; a proposition definition with no proof.
- `grep -rn '\bStatement\b' problems/thrackle-pattern-laws-even-eight/lean --include='*.lean'` — Only ConwayThrackle/Statement.lean:55 defines Statement; other occurrences are imports and Sanity.lean examples. No theorem has type Statement or proves the Conway inequality.
- `problems/thrackle-pattern-laws-even-eight/thrackle-pattern-laws-even-eight.pdf (pdftotext -layout)` — The note's 'Theorem 1. (a) A thrackle of G restricts to a thrackle of every subgraph G' <= G...' is the restriction/pullback/bicyclic theorem, not Conway's conjecture.

## Reproduction

```sh
git clone --quiet https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results.git
cd continuable-intelligence-mathematical-results
git checkout --quiet d4a06d49ec8641a3e308f8447216cdc5d2685bb2
sed -n '36p;59,71p' problems/thrackle-pattern-laws-even-eight/README.md
sed -n '52,57p' problems/thrackle-pattern-laws-even-eight/lean/ConwayThrackle/Statement.lean
grep -rn '\bStatement\b' problems/thrackle-pattern-laws-even-eight/lean --include='*.lean'
pdftotext -layout problems/thrackle-pattern-laws-even-eight/thrackle-pattern-laws-even-eight.pdf - | grep -n -A2 '^Theorem 1'
```

## Expected vs actual

| | |
|---|---|
| **Expected** | The theorem table does not present Conway's conjecture as a proved numbered theorem or as 'Theorem 1'. If the proposition is listed for context, label it as an unproved conjecture/definition outside the proved-theorem table; list the actual Theorem 1 clauses and their Lean proof terms. |
| **Actual** | Row 67 is labeled Theorem 1 and lists the unproved `def Statement`; the actual Theorem 1 rows follow at 68-70, making numbering and proved-status labeling inconsistent under a claim that every numbered statement is proved. |

## Proposed fix

Remove row 67 from the proved-theorem table or relabel it 'Conway's conjecture (definition, not proved here)' and place it in an unproved/context section. Update the sentence at README:61 and lean/README.md formalization notes to match the rewritten table; retain the Theorem 1(a)-(c) rows.

## Acceptance criteria

- [ ] No table row calls Conway's conjecture 'Theorem 1' or implies the `def Statement` is proved.
- [ ] The table's Theorem 1 rows match the note's Theorem 1 (restriction, pullback, bicyclic clauses).
- [ ] README:61 and lean/README.md wording no longer claim every numbered statement is proved when the Conway Statement is unproved.

## Notes / uncertainty

Combines related statement-fidelity observations. Only one record (thrackle) has a theorem-table row pointing to an unproved def Statement : Prop; the two records without a Statement.lean file are a different pattern. The Theorem 1(a) row's `restrict` declaration is a proof term for restriction existence and is not itself problematic. No claim that Conway's conjecture is false.
