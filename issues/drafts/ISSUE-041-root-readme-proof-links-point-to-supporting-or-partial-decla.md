---
id: ISSUE-041
title: "Root README proof links point to supporting or partial declarations instead of the headline theorems in three projects"
severity: minor
priority: P3
category: docs
labels: ["documentation", "lean", "statement-fidelity"]
confidence: high
submit_ready: true
affected: ["fixed-signal-realization", "direct-lifts-of-flow-moves", "exact-mass-closure", "problems/fixed-signal-realization/README.md:3-11,21,27", "problems/fixed-signal-realization/lean/SwitchedRealization.lean:6-11", "problems/fixed-signal-realization/lean/SwitchedRealization/Minimum.lean:264-276", "problems/direct-lifts-of-flow-moves/README.md:3-7,18,24", "problems/direct-lifts-of-flow-moves/lean/ModularFlowLifting/Cycles.lean:332", "problems/direct-lifts-of-flow-moves/lean/ModularFlowLifting/Direct.lean:194-197", "problems/exact-mass-closure/README.md:3-9,21,27", "problems/exact-mass-closure/lean/ExactAtomicMasses/IntervalMeasured.lean:133-147", "problems/exact-mass-closure/lean/ExactAtomicMasses/Closure.lean:39-40,78-79"]
source_finding_ids: []
source_candidate_ids: ["FRESH-MATH-05"]
---

## Summary

In three problem READMEs, the only Lean link in the Files/verification line targets a supporting or partial declaration rather than the theorem(s) proving the main displayed claim, although the proof task says Lean verifies the headline result. The full declarations exist and are listed in lean/README.md, so this is an under-linkage/documentation defect rather than a missing proof.

## Impact

Readers landing from a headline claim cannot directly open the Lean declaration that states it, and may conclude the displayed theorem is only weakly formalized. The stronger declarations exist but are harder to discover.

## Evidence

- `problems/fixed-signal-realization/README.md:3-11,21,27 and lean/SwitchedRealization.lean:6-11` — README headline gives exact dimensions (1,2,1) when cos tau != 0 and (1,1,1) when cos tau = 0 and says Lean verifies explicit realizations and rank lower bounds. The sole linked Lean theorem is smaller_than_algorithm at SwitchedRealization.lean:8, whose conclusion is only Realizes (reduced s) s and 1+2+1 < algorithm dimension total; the exact threshold theorems minimum_nonzero/minimum_zero are at Minimum.lean:264-276.
- `problems/direct-lifts-of-flow-moves/README.md:3-7,18,24 and lean/ModularFlowLifting/Cycles.lean:332` — README headline gives two binary feasibility tests for a one-step integer lift. The sole linked theorem, Cycles.lean:332 obstruction_and_bypass, proves the k>=6 obstruction/witness; the actual criterion directLift_iff : DirectLift <-> UpperTest or LowerTest is in Direct.lean:194-197 and is not linked from the README.
- `problems/exact-mass-closure/README.md:3-9,21,27 and lean/ExactAtomicMasses/IntervalMeasured.lean:133-147, Closure.lean:39-40,78-79` — README headline gives exact attainable-mass condition, full closure slice and missing segment. The sole linked theorem measuredInterval_iff (IntervalMeasured.lean:133) states the exact-mass condition only; the closure and missing-boundary theorems measuredInterval_closure/measuredInterval_missing (and closure_exactMass/missing_masses) are in the same project but not linked from the problem README.

## Reproduction

```sh
git clone --quiet https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results.git
cd continuable-intelligence-mathematical-results
git checkout --quiet d4a06d49ec8641a3e308f8447216cdc5d2685bb2
for r in fixed-signal-realization direct-lifts-of-flow-moves exact-mass-closure; do
  echo "=== $r"
  grep -n 'lean/.*\.lean#L' problems/$r/README.md
done
grep -n 'minimum_nonzero\|minimum_zero' problems/fixed-signal-realization/lean/SwitchedRealization/Minimum.lean
grep -n 'theorem directLift_iff' problems/direct-lifts-of-flow-moves/lean/ModularFlowLifting/Direct.lean
grep -n 'theorem measuredInterval_closure\|theorem measuredInterval_missing' problems/exact-mass-closure/lean/ExactAtomicMasses/IntervalMeasured.lean
```

## Expected vs actual

| | |
|---|---|
| **Expected** | The root problem README's Lean links target the declarations that state the headline theorem (or list both the headline theorem and any auxiliary comparison theorem), so readers landing from the claim can open its actual formal statement. |
| **Actual** | The Files and verification lines link only smaller_than_algorithm, obstruction_and_bypass, and measuredInterval_iff respectively; the headline exact-dimension, direct-lift-criterion and closure/missing-boundary theorems are not directly linked from the problem README. |

## Proposed fix

Add direct links in each problem README to SwitchedRealization.Minimum.minimum_nonzero and minimum_zero, ModularFlowLifting.Direct.directLift_iff, and ExactAtomicMasses.IntervalMeasured.measuredInterval_closure/measuredInterval_missing (or the equivalent Closure declarations). Keep the existing links as secondary.

## Acceptance criteria

- [ ] Each of the three root READMEs links directly to the Lean declaration proving its main displayed theorem.
- [ ] Link line numbers and declaration names match the fresh clone/current Lean sources.
- [ ] No claim in the README is left supported only by an auxiliary theorem in the sole proof link.

## Notes / uncertainty

A prior cross-result review noted fixed-signal-realization's CI-selected main theorem; the same under-linkage pattern occurs in the other two projects. The lean/README.md files do list stronger declarations, so no missing proof is alleged.
