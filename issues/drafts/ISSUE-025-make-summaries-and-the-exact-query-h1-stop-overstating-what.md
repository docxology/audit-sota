---
id: ISSUE-025
title: "Make the binary-rota rank-five summary state its conditionality on two unproved occupancy statements"
severity: medium
priority: P2
category: statement-fidelity
labels: ["documentation", "verification"]
confidence: high
submit_ready: true
affected: ["problems/binary-rota-basis-ranks-four-five", "README.md:261-262", "problems/binary-rota-basis-ranks-four-five/lean/RotaBinary/OccupancySplit.lean:41,50,60,79", "problems/binary-rota-basis-ranks-four-five/lean/RotaBinary/FullFlat.lean:13,43"]
source_finding_ids: []
source_candidate_ids: ["FRESH-CATALOGUE-DOCS-09"]
---

## Summary

For binary-rota-basis-ranks-four-five, the root README summary says two occupancy conditions 'suffice to settle the remaining frames and hence the binary rank-five case', but in Lean DoublyOccupiedStatement and SinglyOccupiedStatement are unproved def ... : Prop assumptions used as hypotheses (OccupancySplit.lean:41,50,60,79), the record README calls rank five a reduction to two statements, and FullFlat.lean:13 documents NoFullFlatStatement as the one open formula of the step. The summary presents an open conditional reduction as a settled result.

## Impact

The root/site summary presents an open conditional reduction as a settled proof, and the exact-query headline claims coverage broader than the proved results. Readers and citers may overstate what the Lean formalization establishes.

## Evidence

- `README.md:261-262` — 'Two conditions on the occupancy of codimension-two flats suffice to settle the remaining frames and hence the binary rank-five case.'
- `problems/binary-rota-basis-ranks-four-five/README.md:3,36` — Intro says 'reduce binary rank five to two statements on the occupancy'; Theorem 6 says if every frame without a full flat has one then R2'(4) and the vector form hold, and that hypothesis follows from DoublyOccupiedStatement and SinglyOccupiedStatement.
- `problems/binary-rota-basis-ranks-four-five/lean/RotaBinary/OccupancySplit.lean:41,50,60,79` — def DoublyOccupiedStatement : Prop; def SinglyOccupiedStatement : Prop; used as theorem hypotheses; no theorem proves either definition.
- `problems/binary-rota-basis-ranks-four-five/lean/RotaBinary/FullFlat.lean:13,43` — Comment 'NoFullFlatStatement is the one open formula of the step'; def NoFullFlatStatement and theorem r2'_four_of_noFullFlat (h : NoFullFlatStatement).

## Reproduction

Read README.md:261-262, README.md:326 and problems/exact-query-all-gaps/README.md:1-3; grep 'Statement' in problems/binary-rota-basis-ranks-four-five/lean/RotaBinary; inspect theorem hypotheses in OccupancySplit.lean and FullFlat.lean.

## Expected vs actual

| | |
|---|---|
| **Expected** | The binary-rota root/site summary states that the rank-five case is reduced to two unproved occupancy statements (DoublyOccupiedStatement and SinglyOccupiedStatement), not that it is settled. |
| **Actual** | Root summary uses 'suffice to settle ... binary rank-five case' without saying the two occupancy statements are unproved; Lean defines them as unproved propositions. |

## Proposed fix

Reword the binary-rota root/site summary to 'reduces the binary rank-five case to two unproved occupancy statements' and regenerate results.js; keep Lean statements unchanged. Handle the exact-query H1 title consistency separately in ISSUE-042.

## Acceptance criteria

- [ ] The binary-rota root/site summary is explicitly conditional on the two unproved occupancy statements (DoublyOccupiedStatement, SinglyOccupiedStatement).
- [ ] The regenerated results.js matches the revised summary.
- [ ] No Lean statement or proof is weakened by the wording change.

## Notes / uncertainty

The exact-query H1 'Toward the exact quantum query complexity of EXACT at every gap' is qualified by 'Toward' and the README states coverage (lower bound every gap, d=8, k=2, conjecture as one Lean proposition); its title-consistency edit belongs in ISSUE-042. The binary-rota occupancy statements are correctly stated as hypotheses in the record README and Lean; only the public summary omits the unproved status.
