---
id: RNT-016
title: "README response-algebra claim-ledger row has no provenance-manifest claim or checker binding"
severity: minor
priority: P3
category: verification
labels: ["documentation", "verification", "provenance"]
confidence: high
submit_ready: true
affected:
  - "README.md:347-352"
  - "docs/PROVENANCE.md:94-129"
  - "artifacts/provenance-manifest-v2.json:2-470"
  - "scripts/check_provenance.py:193-202,1094-1137"
  - "scripts/check_docs.py:155-180,288-329"
  - "RNT/V2/Algebra/Presentation.lean:329"
  - "RNT/V2/Algebra/Model.lean:56"
  - "RNT/V2/Algebra/FiniteInverse.lean:155"
  - "RNT/V2/Jet/Response.lean:35,74"
  - "RNT/V2/Jet/Polynomial.lean:42"
  - "RNT/V2/Algebra/TensorPower.lean:43"
  - "commit db2a296f6ef853bbe250fe3136a0d1a35d7607ba"
source_finding_ids: []
source_candidate_ids: []
---

## Summary

The README claim ledger has a Machine-checked row for the seven-dimensional finite response calculus, exact inverse, typed mixed channels, and tensor carrier (`README.md:352`), naming `presentationAlgEquiv`, `finrank_responseAlgebra`, `matrix_perturbed_inverse_formula_two_sided`, `Jet2`, `evalJet2`, `polynomial_aeval_taylor_order_two`, and `responseTensorPower_finrank`. That row has no corresponding claim in `artifacts/provenance-manifest-v2.json`, and the provenance checker cannot detect the omission.

`docs/PROVENANCE.md:96` says every promoted public statement is assigned exactly one evidence class, and `docs/PROVENANCE.md:124-129` presents the manifest as the ledger of falsifiable claims, theorem and artifact anchors, and source hashes. The manifest `claims` array contains eight ids, none for this response-algebra row. The closest claim, `canonical-rnt-facade`, is an Executable validation claim that explicitly says it “is not a mathematical novelty claim”; its theorem-anchor list is empty. `scripts/check_provenance.py:193-202` hardcodes exactly those eight claim ids, and `scripts/check_provenance.py:1094-1137` enforces that fixed set; `scripts/check_docs.py:155-180,288-329` checks the README ledger rows and statuses independently, with no README-row-to-manifest-claim cross-check.

This is a provenance/traceability gap, not a failure of the Lean theorems: the named declarations are present in Lean and are covered by the public surface and axiom-guard checks. It means a reader or auditor cannot find the evidence class, theorem anchors, or source-hash bindings for the foundational response-algebra claim in the manifest.

## Impact

The README states that every public claim has one evidence class, and the manifest is described as the identity-free ledger of theorem/artifact anchors and source hashes. For the first Machine-checked claim row, that mapping is absent from the manifest and the checker pins the omission as the expected claim set. A future omission of a promoted claim would therefore pass both `check_docs.py` and `check_provenance.py` as long as the README ledger and the eight-hardcoded manifest ids remain internally consistent.

## Evidence

- `README.md:347` — “Every public claim has one evidence class.”
- `README.md:352` — row “Seven-dimensional finite response calculus, exact inverse, typed mixed channels, and tensor carrier” lists `presentationAlgEquiv`, `finrank_responseAlgebra`, `matrix_perturbed_inverse_formula_two_sided`, `Jet2`, `evalJet2`, `polynomial_aeval_taylor_order_two`, and `responseTensorPower_finrank`, with status **Machine-checked**.
- `docs/PROVENANCE.md:96-101` — every promoted public statement is assigned exactly one evidence class; the release gate checks documentation claims.
- `docs/PROVENANCE.md:124-129` — `provenance-manifest-v2.json` is “an identity-free ledger of anonymous verification workstreams, falsifiable claims, theorem and artifact anchors, source hashes, and open external-review gates.”
- `artifacts/provenance-manifest-v2.json:2-470` — the `claims` array contains exactly `canonical-rnt-facade`, `permutation-occupation-algebra`, `equivariant-star-compliance`, `star-radial-center-compliance`, `star-response-executable`, `release-evidence-contract`, `operator-specific-novelty`, and `runtime-10000x`; none of the seven response-algebra declaration names occurs anywhere in the manifest.
- `artifacts/provenance-manifest-v2.json:3-25` — `canonical-rnt-facade` has `status: "Executable validation"`, `theorem_anchors: []`, and ceiling “This checks the canonical import and public declaration surface; it is not a mathematical novelty claim.”
- `scripts/check_provenance.py:193-202` — `EXPECTED_CLAIM_STATUSES` hardcodes the same eight claim ids.
- `scripts/check_provenance.py:1094-1137` — `validate_claims` requires `set(ids) == set(EXPECTED_CLAIM_STATUSES)` (“claim set drift”), validates only claims in that fixed set, and has no README-ledger cross-reference.
- `scripts/check_docs.py:155-180` — `EXPECTED_CLAIM_LEDGER` contains the response-algebra row and the other ledger rows.
- `scripts/check_docs.py:288-329` — `validate_claim_ledger` checks the README ledger against `EXPECTED_CLAIM_LEDGER` but does not map rows to manifest claim ids.
- Source locations for the named declarations: `RNT/V2/Algebra/Presentation.lean:329` (`presentationAlgEquiv`), `RNT/V2/Algebra/Model.lean:56` (`finrank_responseAlgebra`), `RNT/V2/Algebra/FiniteInverse.lean:155` (`matrix_perturbed_inverse_formula_two_sided`), `RNT/V2/Jet/Response.lean:35,74` (`Jet2`, `evalJet2`), `RNT/V2/Jet/Polynomial.lean:42` (`polynomial_aeval_taylor_order_two`), and `RNT/V2/Algebra/TensorPower.lean:43` (`responseTensorPower_finrank`).

## Reproduction

```sh
git clone https://github.com/continuable-intelligence/RNT-LIGHT.git
cd RNT-LIGHT
git checkout db2a296f6ef853bbe250fe3136a0d1a35d7607ba

nl -ba README.md | sed -n '347,353p'
nl -ba docs/PROVENANCE.md | sed -n '94,101p;122,129p'
jq -r '.claims[].id' artifacts/provenance-manifest-v2.json
grep -nE 'presentationAlgEquiv|finrank_responseAlgebra|matrix_perturbed_inverse_formula_two_sided|Jet2|evalJet2|polynomial_aeval_taylor_order_two|responseTensorPower_finrank' artifacts/provenance-manifest-v2.json || true
nl -ba scripts/check_provenance.py | sed -n '193,202p;1094,1137p'
nl -ba scripts/check_docs.py | sed -n '155,180p;288,329p'
```

## Expected vs actual

| | |
|---|---|
| **Expected** | The README response-algebra Machine-checked row has a manifest claim with the same evidence class, theorem anchors, evidence paths, and source-hash bindings, and a checker binding that prevents the row from disappearing from the manifest unnoticed. |
| **Actual** | The manifest contains eight claims, none for the response-algebra row; the checker pins exactly those eight ids and never cross-checks README ledger rows against manifest claims. |

## Proposed fix

1. Add a Machine-checked claim (for example `response-algebra-certificates`) to `artifacts/provenance-manifest-v2.json` with the seven theorem anchors, the corresponding source/evidence paths, the existing warning-clean validation command, and an appropriate ceiling consistent with the existing `permutation-occupation-algebra` claim.
2. Extend `EXPECTED_CLAIM_STATUSES`, `EXPECTED_CLAIM_CONTENT`, `EXPECTED_EVIDENCE_PATHS`, and `EXPECTED_MACHINE_BINDINGS` in `scripts/check_provenance.py` for the new claim, including the axiom guards and source paths.
3. Add a cross-check in the provenance or documentation checker that every Machine-checked README claim-ledger row maps to a manifest claim id (and vice versa), so future rows cannot silently omit provenance bindings.
4. Refresh any affected manifest/release-statistics hashes and run the existing provenance, release-integrity, and documentation checks.

## Acceptance criteria

- [ ] `artifacts/provenance-manifest-v2.json` contains a Machine-checked claim covering the seven declarations in `README.md:352`, with theorem anchors, evidence paths, and source hashes.
- [ ] `scripts/check_provenance.py` binds the new claim id, status, content, evidence paths, axiom guards, and theorem anchors.
- [ ] A checker cross-check fails if a README Machine-checked claim-ledger row has no corresponding manifest claim.
- [ ] Existing provenance, release-integrity, and documentation checks pass with refreshed bindings where required.

## Notes / uncertainty

The seven named Lean declarations exist and are already checked by the public surface and axiom-guard checks; this issue concerns provenance/traceability, not the truth of the theorem. It is distinct from the existing executable-validation response-jet provenance gap and from the claim-set divergence in the star-radial center-compliance row. The exact set of source files/evidence paths for the new claim should be chosen to match the repository's evidence-hash conventions; the listed source locations identify the declaration-bearing files.

