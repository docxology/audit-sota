---
id: RNT-017
title: "equivariant-star-compliance manifest anchors exceed the README claim-ledger row"
severity: minor
priority: P3
category: verification
labels: ["documentation", "verification", "provenance"]
confidence: high
submit_ready: true
affected:
  - "README.md:197-199,354,433-440"
  - "artifacts/provenance-manifest-v2.json:84-178"
  - "scripts/check_provenance.py:268-309"
  - "scripts/check_docs.py:164-168,331-352,770,791-851"
  - "docs/READMEExamples.lean:32-35"
  - "RNTTest/PublicSurface.lean:270"
  - "RNTTest/V2/Axioms.lean:779-780"
  - "commit db2a296f6ef853bbe250fe3136a0d1a35d7607ba"
source_finding_ids: []
source_candidate_ids: []
---

## Summary

The README claim-ledger row for the named star equilibrium (`README.md:354`) names five declarations: `starBaseMatrix_posDef`, `starSolve_spec`, `StarResponse.liftedStarMatrix_solution_unique`, `StarResponse.denseStarCompliance_eq_starCompliance`, and `StarResponse.invariantStarCompliance_eq_starOccupationEvaluator`. The corresponding provenance-manifest claim `equivariant-star-compliance` (`artifacts/provenance-manifest-v2.json:84-178`, id at line 134) locks eight theorem anchors, and `scripts/check_provenance.py:268-309` hardcodes the same eight. The three extra anchors are `RNT.StarResponse.liftedStarApply_equivariant`, `RNT.StarResponse.liftedStarLoad_fixed`, and `RNT.StarResponse.liftedStarSolution_fixed`.

README prose does claim “permutation equivariance” (`README.md:197-199`), and the README `#check` block lists `liftedStarApply_equivariant` and `liftedStarSolution_fixed` (`README.md:436-437`), but the ledger row neither names any equivariance theorem nor mentions the claim title “equivariant-star-compliance.” More starkly, `liftedStarLoad_fixed` occurs nowhere in `README.md` (grep returns no match), yet it is in the manifest theorem anchors (`artifacts/provenance-manifest-v2.json:153-156`), the checker binding (`scripts/check_provenance.py:290-293`), `RNTTest/PublicSurface.lean:270`, and the axiom guard (`RNTTest/V2/Axioms.lean:779-780`).

`scripts/check_docs.py:331-352` derives required README theorem names only from Machine-checked ledger rows, and lines 791-851 verify that ledger declarations appear in the README `#check` block and axiom guards; neither checks that manifest theorem anchors appear in the README checked surface or that README ledger rows map to manifest claims. `EXPECTED_CLAIM_LEDGER` (`scripts/check_docs.py:164-168`, including the star row at 167-168) pins the five-declaration row text, and `docs/READMEExamples.lean:32-35` must stay synchronized with the README Lean block (`scripts/check_docs.py:770`). All named Lean theorems exist and are axiom-guarded, so this is a provenance/traceability defect, not an unproven result.

## Impact

The manifest and checker advertise eight theorem anchors for `equivariant-star-compliance`, while the README claim-ledger row names five and the README checked surface omits `liftedStarLoad_fixed` entirely. A reader or auditor cannot reconcile the public claim row with the manifest anchors, and the checker cannot detect the drift: it verifies that ledger declarations are in the README `#check`/axiom guards, not that manifest anchors are in the README ledger row or `#check` block. If the README surface is later narrowed or the manifest anchor set drifts, both checks can remain internally consistent while the public documentation and provenance ledger disagree. The Lean results remain valid.

## Evidence

- `README.md:354` — “| Named star equilibrium and dense/occupation coefficient equality for every finite n | `starBaseMatrix_posDef`, `starSolve_spec`, `StarResponse.liftedStarMatrix_solution_unique`, `StarResponse.denseStarCompliance_eq_starCompliance`, `StarResponse.invariantStarCompliance_eq_starOccupationEvaluator` | **Machine-checked** |”
- `README.md:197-199` — “The base operator is positive definite. Lean proves existence and uniqueness of the lifted equilibrium, permutation equivariance, and equality between its center-compliance coefficients and the reduced evaluator for every finite `n`.”
- `README.md:433-440` — README `#check` block includes `#check RNT.StarResponse.liftedStarApply_equivariant` (line 436) and `#check RNT.StarResponse.liftedStarSolution_fixed` (line 437), along with the other star declarations; `grep -n 'liftedStarLoad' README.md` returns no match.
- `artifacts/provenance-manifest-v2.json:84-178` — claim id `equivariant-star-compliance` (line 134); axiom guards include `RNT.V2.StarResponse.liftedStarApply_equivariant`, `RNT.V2.StarResponse.liftedStarLoad_fixed`, `RNT.V2.StarResponse.liftedStarSolution_fixed` (lines 87-90); claim text (line 95) says “Lean verifies the named star equilibrium, permutation equivariance, uniqueness, and dense-to-occupation center-compliance equality for every finite leaf count.”; `theorem_anchors` (lines 136-177) has eight entries, including `public` anchors `RNT.StarResponse.liftedStarApply_equivariant` (line 149), `RNT.StarResponse.liftedStarLoad_fixed` (line 154), and `RNT.StarResponse.liftedStarSolution_fixed` (line 164).
- `scripts/check_provenance.py:268-309` — `EXPECTED_MACHINE_BINDINGS` for `equivariant-star-compliance` lists eight binding tuples, including `RNT.StarResponse.liftedStarApply_equivariant` (lines 285-287), `RNT.StarResponse.liftedStarLoad_fixed` (lines 290-292), and `RNT.StarResponse.liftedStarSolution_fixed` (lines 295-297).
- `scripts/check_docs.py:164-168` — `EXPECTED_CLAIM_LEDGER` pins the five-declaration star row (title and declaration cell at lines 167-168); `scripts/check_docs.py:331-352` (`machine_checked_ledger_declarations`) extracts required names from Machine-checked ledger rows only; `scripts/check_docs.py:770` requires the README Lean block to equal `docs/READMEExamples.lean`; `scripts/check_docs.py:791-851` checks required declarations/axiom guards, with line 849 `ledger_kernel_declarations <= guarded_declarations`.
- `docs/READMEExamples.lean:32-35` — includes `#check RNT.StarResponse.liftedStarApply_equivariant` (line 32), `#check RNT.StarResponse.liftedStarSolution_fixed` (line 33), `#check RNT.StarResponse.liftedStarMatrix_solution_unique` (line 34), `#check RNT.StarResponse.denseStarCompliance_eq_starCompliance` (line 35); no `liftedStarLoad_fixed`.
- `RNTTest/PublicSurface.lean:270` — `#check RNT.StarResponse.liftedStarLoad_fixed`.
- `RNTTest/V2/Axioms.lean:779-780` — “/-- info: 'RNT.V2.StarResponse.liftedStarLoad_fixed' depends on axioms: [propext, Classical.choice, Quot.sound] -/” and `#guard_msgs in #print axioms RNT.V2.StarResponse.liftedStarLoad_fixed`.
- `artifacts/provenance-manifest-v2.json:180-258` — the distinct claim `star-radial-center-compliance` (id at line 218) covers the center-compliance factorization row (`README.md:355`) and is not the named star equilibrium row (`README.md:354`); its existence does not supply the missing anchor mapping for `equivariant-star-compliance`.

## Reproduction

```sh
git clone https://github.com/continuable-intelligence/RNT-LIGHT.git
cd RNT-LIGHT
git checkout db2a296f6ef853bbe250fe3136a0d1a35d7607ba

nl -ba README.md | sed -n '197,199p;352,355p;433,440p'
grep -n 'liftedStarLoad_fixed' README.md || true
nl -ba artifacts/provenance-manifest-v2.json | sed -n '84,178p;180,258p'
jq -r '.claims[] | select(.id=="equivariant-star-compliance") | .theorem_anchors[].public' artifacts/provenance-manifest-v2.json
nl -ba scripts/check_provenance.py | sed -n '268,309p'
nl -ba scripts/check_docs.py | sed -n '164,170p;331,354p;766,772p;791,852p'
nl -ba docs/READMEExamples.lean | sed -n '28,37p'
nl -ba RNTTest/PublicSurface.lean | sed -n '268,272p'
nl -ba RNTTest/V2/Axioms.lean | sed -n '779,780p'
```

## Expected vs actual

| | |
|---|---|
| **Expected** | The README claim-ledger row, README `#check` block, `docs/READMEExamples.lean`, manifest `equivariant-star-compliance` anchors, and `scripts/check_provenance.py` binding name the same declaration set; every manifest theorem anchor appears in the corresponding README ledger row and/or `#check` surface, with a checker cross-check preventing drift. |
| **Actual** | The README row names five declarations; the manifest claim and checker bind eight, adding `liftedStarApply_equivariant`, `liftedStarLoad_fixed`, and `liftedStarSolution_fixed`. README `#check` lists two of the extras (lines 436-437) but never `liftedStarLoad_fixed`, which occurs nowhere in `README.md`; `EXPECTED_CLAIM_LEDGER` pins the five-name row and the checker has no README-row-to-manifest-anchor cross-check. |

## Proposed fix

Choose one alignment and apply it consistently:

1. **Expand the README surface:** rename/expand `README.md:354` so the row title includes equivariance and list `StarResponse.liftedStarApply_equivariant`, `StarResponse.liftedStarLoad_fixed`, and `StarResponse.liftedStarSolution_fixed` (in addition to the existing five). Add `#check RNT.StarResponse.liftedStarLoad_fixed` to the README Lean block and `docs/READMEExamples.lean` (keeping them byte-synchronized per `check_docs.py:770`), update the `EXPECTED_CLAIM_LEDGER` star row in `scripts/check_docs.py`, and keep the existing axiom guard.
2. **Narrow the manifest:** constrain the `equivariant-star-compliance` manifest `theorem_anchors`, `scripts/check_provenance.py` `EXPECTED_MACHINE_BINDINGS`, and axiom guards to the five declarations actually in the row; if the equivariance anchors are meant to be public, move them to a separate ledger row and manifest claim rather than leaving the row silent.

In either case, add a checker cross-check that every manifest `theorem_anchors` public name appears in its README claim-ledger row or `#check` surface (and that ledger rows map to manifest claim ids), and refresh affected manifest/release-statistics hashes. Update `EXPECTED_CLAIM_LEDGER` and `docs/READMEExamples.lean` as needed; no Lean theorem statements need to change.

## Acceptance criteria

- [ ] The README claim-ledger row, README `#check` block, `docs/READMEExamples.lean`, manifest `equivariant-star-compliance` theorem anchors, and `scripts/check_provenance.py` bindings agree on the same declaration set.
- [ ] If the manifest retains `liftedStarLoad_fixed`, the README ledger row and `#check` block (and synchronized `docs/READMEExamples.lean`) include it and the other equivariance anchors; if narrowed, manifest/checker anchors match the five row declarations and any extra anchors move to a distinct ledger row/claim.
- [ ] A checker cross-check fails if a manifest theorem anchor is missing from the corresponding README ledger row/`#check` surface, or if a ledger row has no manifest claim.
- [ ] `EXPECTED_CLAIM_LEDGER` and `docs/READMEExamples.lean` are updated for the chosen alignment, affected hashes are refreshed, and existing provenance/documentation/release checks pass.

## Notes / uncertainty

All named Lean theorems exist and are axiom-guarded; this is a provenance/traceability mismatch, not an unproven result. This expands public issue #17; the affected claim here is `equivariant-star-compliance` and the mismatch involves the three equivariance declarations. The manifest claim `star-radial-center-compliance` is a separate claim for the center-compliance factorization row (`README.md:355`), not a binding for `equivariant-star-compliance`. The exact source evidence paths for any new/moved claim should follow the repository's existing manifest hash conventions.
