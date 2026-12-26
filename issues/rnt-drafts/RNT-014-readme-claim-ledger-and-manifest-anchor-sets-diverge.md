---
id: RNT-014
title: "README claim-ledger row and provenance manifest lock in different theorem sets for star-radial-center-compliance"
severity: minor
priority: P3
category: verification
labels: ["documentation", "verification", "provenance"]
confidence: high
submit_ready: true
affected: ["README.md:355-356", "artifacts/provenance-manifest-v2.json:218-257", "scripts/check_provenance.py:310-349", "RNTTest/V2/Axioms.lean:314-315", "RNTTest/PublicSurface.lean:167", "RNT.lean:259", "commit db2a296f6ef853bbe250fe3136a0d1a35d7607ba"]
source_finding_ids: []
source_candidate_ids: []
---

## Summary

The README claim ledger and the provenance manifest lock the `star-radial-center-compliance` claim to different theorem sets. `README.md:355` — the "Center-compliance factorization and exact \(4^n\) to \(\binom{n+3}{3}\) to \(\binom{n+2}{2}\) ledger" row — names five declarations including `StarResponse.radialOccupationFiberEquiv`, and `README.md:356` names the three unbounded-ratio theorems as a separate row. The manifest claim `star-radial-center-compliance` at `artifacts/provenance-manifest-v2.json:218-257` instead has seven `theorem_anchors`: the four `StarRadialQuotient` declarations plus the three unbounded-ratio theorems, and it does **not** include `radialOccupationFiberEquiv`. `scripts/check_provenance.py:310-349` hardcodes the same seven-anchor set in `EXPECTED_MACHINE_BINDINGS`.

## Impact

This is a traceability divergence, not an unverified theorem. `StarResponse.radialOccupationFiberEquiv` is stated in `RNT/V2/Physics/StarRadialFibers.lean:98`, exported through `RNT.lean:259`, checked at `RNTTest/PublicSurface.lean:167`, and axiom-guarded at `RNTTest/V2/Axioms.lean:314-315`, yet a reader or auditor mapping the README ledger to the manifest's machine-checked anchors cannot find it in the manifest. Conversely, the three ratio theorems appear in the manifest claim's anchors while the README presents them as a different ledger row, so the manifest claim bundles content that the README splits across two claims. The split also means the manifest claim's anchor set cannot be derived one-to-one from either README row.

## Evidence

- `README.md:355` — row "Center-compliance factorization and exact 4^n to choose(n+3,3) to choose(n+2,2) ledger" lists `StarResponse.invariantStarCompliance_eq_radialLift`, `StarResponse.occupationConvolution_starZ_radial_finite`, `StarResponse.starResponse_carrier_dimensions`, `StarResponse.starResponse_carrier_dimensions_eleven`, and `StarResponse.radialOccupationFiberEquiv`.
- `README.md:356` — row "Unbounded dense/occupation, dense/radial, and occupation/radial coordinate-count ratios" lists `dense_to_occupation_coordinate_ratio_unbounded`, `dense_to_radial_coordinate_ratio_unbounded`, and `occupation_to_radial_coordinate_ratio_unbounded` separately.
- `artifacts/provenance-manifest-v2.json:218-257` — claim `star-radial-center-compliance` has seven `theorem_anchors`: the four `StarRadialQuotient.lean` declarations (`invariantStarCompliance_eq_radialLift`, `occupationConvolution_starZ_radial_finite`, `starResponse_carrier_dimensions`, `starResponse_carrier_dimensions_eleven`) and the three `DimensionGrowth.lean` ratio theorems; `radialOccupationFiberEquiv` is absent from the entire manifest.
- `scripts/check_provenance.py:310-349` — `EXPECTED_MACHINE_BINDINGS["star-radial-center-compliance"]` hardcodes the same seven `(public, kernel, source)` tuples and omits `radialOccupationFiberEquiv`; the claim content at line 220 also describes both factorization/ledger and unbounded ratios under one claim.
- `RNTTest/V2/Axioms.lean:314-315` — `#guard_msgs in #print axioms RNT.V2.StarResponse.radialOccupationFiberEquiv` asserts the theorem depends only on `[propext, Classical.choice, Quot.sound]`.
- `RNTTest/PublicSurface.lean:167` and `RNT.lean:259` — export and check `RNT.StarResponse.radialOccupationFiberEquiv`.
- `scripts/check_provenance.py:373-380` — the claim evidence-file set already includes `RNT/V2/Physics/StarRadialFibers.lean`, where `radialOccupationFiberEquiv` is defined, so the source file is covered even though the theorem anchor is missing.

## Reproduction

git clone https://github.com/continuable-intelligence/RNT-LIGHT.git
cd RNT-LIGHT
git checkout db2a296f6ef853bbe250fe3136a0d1a35d7607ba
nl -ba README.md | sed -n '355,356p'
nl -ba artifacts/provenance-manifest-v2.json | sed -n '218,257p'
nl -ba scripts/check_provenance.py | sed -n '310,349p'
grep -rn "radialOccupationFiberEquiv" README.md artifacts/provenance-manifest-v2.json scripts/check_provenance.py RNTTest/V2/Axioms.lean RNTTest/PublicSurface.lean RNT.lean
nl -ba RNT/V2/Physics/StarRadialFibers.lean | sed -n '95,102p'

## Expected vs actual

| | |
|---|---|
| **Expected** | Each README claim-ledger row maps to the same anchor set as the corresponding provenance-manifest claim and `EXPECTED_MACHINE_BINDINGS` entry. |
| **Actual** | The README center-compliance row names five declarations including `radialOccupationFiberEquiv`; the manifest/checker claim has four of those plus the three ratio theorems, with `radialOccupationFiberEquiv` present in checked Lean exports but absent from the manifest. |

## Proposed fix

Align the README ledger and the manifest/checker anchor sets. Either:

- **Split the claim:** keep `star-radial-center-compliance` for the center-compliance factorization and ledger, with anchors `invariantStarCompliance_eq_radialLift`, `occupationConvolution_starZ_radial_finite`, `starResponse_carrier_dimensions`, `starResponse_carrier_dimensions_eleven`, and `radialOccupationFiberEquiv`; and add a separate manifest claim for the three unbounded-ratio theorems matching `README.md:356`, updating `EXPECTED_MACHINE_BINDINGS`, claim statuses, and related metadata accordingly.

Or, as a smaller documentation alignment:

- **Align in place:** update `README.md:355-356` and the manifest claim so both name the same theorem set, deciding explicitly whether the three ratio theorems belong to `star-radial-center-compliance` and moving or adding `radialOccupationFiberEquiv` in the manifest and `EXPECTED_MACHINE_BINDINGS`.

After editing `README.md`, the manifest, or `scripts/check_provenance.py`, refresh their SHA-256 bindings in `artifacts/provenance-manifest-v2.json` and regenerate `artifacts/release-stats-v1.json`. No Lean proof changes are required unless the claim is re-scoped.

## Acceptance criteria

- [ ] The `README.md` claim-ledger row(s) and the `artifacts/provenance-manifest-v2.json` theorem anchors for `star-radial-center-compliance` (and any split claim) name the same declarations.
- [ ] `scripts/check_provenance.py` `EXPECTED_MACHINE_BINDINGS` matches the manifest exactly.
- [ ] `StarResponse.radialOccupationFiberEquiv` is either present in its claim's manifest anchors or explicitly accounted for by the chosen README/manifest mapping.
- [ ] Manifest and release-statistics digests are refreshed and the provenance checker passes.

## Notes / uncertainty

Confirmed read-only on the pinned commit. No Lean theorem is missing or false: `radialOccupationFiberEquiv` is exported and axiom-guarded, and the seven manifest anchors are machine-checked. The defect is claim-to-anchor traceability between README, manifest, and checker.
