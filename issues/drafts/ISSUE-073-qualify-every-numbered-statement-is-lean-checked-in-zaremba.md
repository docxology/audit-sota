---
id: ISSUE-073
title: "Qualify 'every numbered statement is Lean-checked' in zaremba Corollary 2 and hadwiger Theorem 7(c)"
severity: medium
priority: P2
category: statement-fidelity
labels: ["verification", "statement-fidelity", "documentation"]
confidence: high
submit_ready: true
affected: ["problems/zaremba-bound-five-powers-of-seven/README.md:52,59,78", "problems/zaremba-bound-five-powers-of-seven/lean/README.md:49-50", "problems/zaremba-bound-five-powers-of-seven/lean/ZarembaSeven/Doubling.lean:183,187,195,212,275,286", "problems/hadwiger-matching-reduction-plane-seven/README.md:11,48-51,122,133,149-152", "problems/hadwiger-matching-reduction-plane-seven/lean/HadwigerAndPlane/HadwigerAndPlane/Statement.lean:69-70", "problems/hadwiger-matching-reduction-plane-seven/lean/HadwigerAndPlane/HadwigerAndPlane/Family.lean:50,69,81", "problems/hadwiger-matching-reduction-plane-seven/lean/HadwigerAndPlane/HadwigerAndPlane/FamilyReduce.lean:255", "problems/hadwiger-matching-reduction-plane-seven/lean/HadwigerAndPlane/HadwigerAndPlane/RawSupersat.lean:40,49", "problems/hadwiger-matching-reduction-plane-seven/lean/HadwigerAndPlane/HadwigerAndPlane/HoleData.lean:258,287", "commit d4a06d49ec8641a3e308f8447216cdc5d2685bb2"]
source_finding_ids: []
source_candidate_ids: ["DEEP-OUT-02"]
---

## Summary

Two records say Lean checks every numbered statement/theorem but explicitly leave a named statement or final composition outside Lean. In zaremba-bound-five-powers-of-seven, README:52 says Lean checks every numbered statement, while the table row for Corollary 2 (:59) lists component declarations and README:78 (and lean/README:49-50) says the universal induction on j is argued in the note; Doubling.lean has base cases and conditional/shaped results but no forall-j theorem. In hadwiger-matching-reduction-plane-seven, README:11 says every theorem is checked and :122 says every statement below is a Lean theorem or definition, while README:149-152 says Theorems 7(b), 6 and 3 compose on paper to the Hadwiger refutation and no theorem proves CounterexampleFamily or not HadwigerFromSeven unconditionally.

## Impact

Readers and verifiers may believe the full numbered statements/final refutation are kernel-checked when the universal Corollary 2 induction and the composed Hadwiger refutation are only argued on paper; the later outside-Lean disclosures do not fix the blanket completeness claims.

## Evidence

- `problems/zaremba-bound-five-powers-of-seven/README.md:52,59,78 and lean/README.md:49-50` — README:52 says 'Lean checks every numbered statement of the note; the one step argued only in the note is the induction on j in Corollary 2'; :78 and lean/README:49-50 say the induction is argued in the note.
- `problems/zaremba-bound-five-powers-of-seven/lean/ZarembaSeven/Doubling.lean:183,187,195,212,275,286` — Declarations are Shaped.sq, shaped_seven, shaped_pow_seven (conditional on odd-step hypothesis hO), shaped_pow_seven_of_odd, shaped_seven_cube and shaped_seven_sq; no theorem states forall j, Shaped (7^(2^j)) or forall j, Shaped (7^(3*2^j)).
- `problems/hadwiger-matching-reduction-plane-seven/README.md:11,48-51,122,133,149-152` — Line 11: 'Every theorem is checked by Lean 4 with mathlib'; :122: 'Every statement below is a Lean theorem or definition'; :149-152: 'Argued outside Lean. ... Theorem 7(b) ... Theorem 6 and Theorem 3 compose to a refutation of Hadwiger's conjecture (three checked theorems, chained on paper)'.
- `problems/hadwiger-matching-reduction-plane-seven/lean/HadwigerAndPlane/HadwigerAndPlane/Statement.lean:69-70 and Family.lean:69,81; FamilyReduce.lean:255; RawSupersat.lean:40,49; HoleData.lean:258,287` — Statement is a def; Family.lean theorems take a graph/family; FamilyReduce.lean:255 takes SparseTouchingFamily; RawSupersat/HoleData theorems are conditional on rawSupersatAt; no unconditional CounterexampleFamily or not HadwigerFromSeven theorem exists.

## Reproduction

git clone --quiet https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results.git; cd continuable-intelligence-mathematical-results; git checkout --quiet d4a06d49ec8641a3e308f8447216cdc5d2685bb2; nl -ba problems/zaremba-bound-five-powers-of-seven/README.md | sed -n '52p;59p;78p'; grep -R -nE 'theorem shaped|Shaped \(7 \^' problems/zaremba-bound-five-powers-of-seven/lean/ZarembaSeven; nl -ba problems/hadwiger-matching-reduction-plane-seven/README.md | sed -n '11p;48,51p;122p;133p;149,152p'; grep -R -nE 'theorem .*not_hadwigerFromSeven|theorem .*CounterexampleFamily|: Statement' problems/hadwiger-matching-reduction-plane-seven/lean

## Expected vs actual

| | |
|---|---|
| **Expected** | The completeness sentences and table rows should match the actual formalization: either add Lean theorems for the universal Corollary 2 induction and the composed Hadwiger refutation, or explicitly qualify Corollary 2 and Theorem 7(c) as conditional/partly outside Lean wherever completeness is claimed. |
| **Actual** | Both records assert complete Lean coverage of numbered statements/theorems, while the universal Corollary 2 induction and the final Hadwiger refutation composition are explicitly argued on paper and the linked declarations are only components or conditional implications. |

## Proposed fix

In zaremba, revise README:52 and the Corollary 2 row to state that Corollary 2's universal statement is obtained on paper from the listed Lean declarations, or add a Lean induction theorem for all j. In hadwiger, revise README:11, :122, the Theorem 7 row and the 'Our contribution' framing to mark Theorem 7(c) and the refutation as conditional/paper-chained unless an unconditional Lean theorem is added. Keep the existing outside-Lean paragraphs.

## Acceptance criteria

- [ ] zaremba README:52/59/78 no longer claims every numbered statement is Lean-checked without qualifying Corollary 2's universal induction.
- [ ] hadwiger README:11/122/133/149-152 clearly qualifies Theorem 7(c)'s refutation as not a Lean theorem unless an unconditional theorem is added.
- [ ] No formal-verification sentence in either record contradicts its own outside-Lean paragraph.
