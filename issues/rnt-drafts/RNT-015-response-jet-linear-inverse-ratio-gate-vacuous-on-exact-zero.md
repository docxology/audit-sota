---
id: RNT-015
title: "response-jet linear-inverse ratio gate is vacuous when the quadratic inverse residual is exactly zero"
severity: minor
priority: P3
category: verification
labels: ["verification", "benchmark"]
confidence: high
submit_ready: true
affected: ["benchmarks/response_jet_reference.py:776-782,826-832,922-926", "scripts/check_docs.py:1456-1464,1488-1502", "benchmarks/schema/response-jet-benchmark-v1.schema.json:521-529,560,583", "tests/reference/test_response_jet.py:506-514", "docs/TECHNICAL_VALIDATION.md:211-213", "commit db2a296f6ef853bbe250fe3136a0d1a35d7607ba"]
source_finding_ids: []
source_candidate_ids: []
---

## Summary

The acceptance gate `linear_inverse_is_1e6_worse_than_quadratic` in `benchmarks/response_jet_reference.py:830-832` checks whether the incorrect linear inverse's residual is at least \(10^6\) times the correct quadratic inverse's residual. For the recorded canary, the quadratic inverse residual is exactly `0.0` and the linear inverse residual is `2.0`, so the gate reduces to `2.0 >= 0.0`, which is always true for nonnegative residuals. The pipeline itself records the ratio as `null` and `quadratic_inverse_residual_is_exact_zero: true` at lines 923-924, and `docs/TECHNICAL_VALIDATION.md:211-213` transparently states that no finite residual ratio is reported. The absolute gate `linear_inverse_negative_control_gt_0_1` at lines 826-829 still discriminates (`2.0 > 0.1`).

## Impact

One entry in `acceptance_gates` is non-discriminating in the recorded run, analogous to RNT-011 but in a separate subsystem (the response-jet reference benchmark, not the star artifact). A reader counting canary gates may treat `linear_inverse_is_1e6_worse_than_quadratic` as an independent \(10^6\)-separation check when, with an exact-zero denominator, it supplies only the nonnegativity tautology `2.0 >= 0.0`. The canary itself remains sound: the wrong linear inverse is rejected by the absolute threshold, the quadratic inverse is exact zero, and the documentation already discloses that no finite ratio exists. The practical risk is limited to over-reading the gate list and to duplicated special-case logic in the schema/checker/test.

## Evidence

- `benchmarks/response_jet_reference.py:776-782` — `inverse_correct_residual` is the quadratic inverse residual and `inverse_wrong_residual` is the linear inverse residual; `inverse_wrong_to_correct` is explicitly set to `None` when `inverse_correct_residual == 0.0`.
- `benchmarks/response_jet_reference.py:826-829` — `"linear_inverse_negative_control_gt_0_1": controls["full_canary"]["linear_inverse_residual_inf"] > 0.1`; with residual `2.0` this discriminates and rejects the wrong inverse.
- `benchmarks/response_jet_reference.py:830-832` — `"linear_inverse_is_1e6_worse_than_quadratic": (inverse_wrong_residual >= 1e6 * inverse_correct_residual)`; with `2.0` and `0.0` this is `2.0 >= 0.0`, true regardless of the \(10^6\) factor.
- `benchmarks/response_jet_reference.py:922-926` — `negative_control_ratios` records `"linear_to_quadratic_inverse_residual": inverse_wrong_to_correct` (`null`), `"quadratic_inverse_residual_is_exact_zero": inverse_correct_residual == 0.0` (`true`), and the mixed ratio.
- `docs/TECHNICAL_VALIDATION.md:211-213` — "The incorrect linear inverse has residual 2 and exceeds its absolute rejection threshold; the quadratic inverse has exact zero residual, so no finite residual ratio is reported."
- `scripts/check_docs.py:1456-1464` — fresh-canary validation requires `linear_inverse_residual_inf == float(2.0).hex()`, `quadratic_inverse_residual_inf == float(0.0).hex()`, `control_ratios["linear_to_quadratic_inverse_residual"] is None`, and `quadratic_inverse_residual_is_exact_zero is True`; lines 1488-1502 additionally require `linear_inverse_is_1e6_worse_than_quadratic` to be `True`, without distinguishing vacuous truth.
- `benchmarks/schema/response-jet-benchmark-v1.schema.json:521-529,560,583` — requires `linear_to_quadratic_inverse_residual` to be `null`, `quadratic_inverse_residual_is_exact_zero` boolean, and `linear_inverse_is_1e6_worse_than_quadratic` boolean among required `acceptance_gates`.
- `tests/reference/test_response_jet.py:506-514` — asserts `wrong_inverse > 1e-3`, `correct_inverse <= 1e-15`, `wrong_inverse >= 1e6 * correct_inverse` (the same `2.0 >= 0.0` form), and that `linear_to_quadratic_inverse_residual` is `None`.

## Reproduction

git clone https://github.com/continuable-intelligence/RNT-LIGHT.git
cd RNT-LIGHT
git checkout db2a296f6ef853bbe250fe3136a0d1a35d7607ba
nl -ba benchmarks/response_jet_reference.py | sed -n '776,782p;826,832p;922,926p'
nl -ba scripts/check_docs.py | sed -n '1456,1464p;1488,1502p'
nl -ba docs/TECHNICAL_VALIDATION.md | sed -n '211,213p'
python3 benchmarks/response_jet_reference.py | jq '{gate: .acceptance_gates.linear_inverse_is_1e6_worse_than_quadratic, absolute: .acceptance_gates.linear_inverse_negative_control_gt_0_1, ratios: .negative_control_ratios, residuals: .negative_controls.full_canary | {linear_inverse_residual_inf, quadratic_inverse_residual_inf}}'

## Expected vs actual

| | |
|---|---|
| **Expected** | A ratio-based acceptance gate either discriminates the wrong inverse from the correct one or is explicitly marked not applicable when the denominator is zero. |
| **Actual** | `linear_inverse_is_1e6_worse_than_quadratic` evaluates `2.0 >= 0.0` in the recorded run, so it is vacuously true; the absolute gate and the recorded `null` ratio carry the actual discrimination and disclosure. |

## Proposed fix

Make the ratio gate conditional on the denominator, mirroring the ratio computation at lines 778-782:

- Record the ratio gate as not applicable (e.g. `None` or a separate `linear_inverse_is_1e6_worse_than_quadratic: null`/excluded field) when `inverse_correct_residual == 0.0`, and require `linear_inverse_is_1e6_worse_than_quadratic` only when a finite ratio exists; or replace it with an absolute normalized criterion that remains meaningful at exact zero.
- Keep `linear_inverse_negative_control_gt_0_1`, which still discriminates the wrong inverse (`2.0 > 0.1`).
- Update the schema, `scripts/check_docs.py` fresh-canary expectations, and `tests/reference/test_response_jet.py` so the gate semantics match. If the artifact format changes, refresh the response-jet artifact, manifest, and release-statistics digests.

A documentation-only alternative is to qualify in `docs/TECHNICAL_VALIDATION.md` that the ratio gate is vacuous on the exact-zero canary and that the absolute threshold is the operative negative-control gate, but the code/schema still advertise the vacuous gate.

## Acceptance criteria

- [ ] `acceptance_gates` no longer reports a vacuous ratio gate when the quadratic inverse residual is exactly zero.
- [ ] The absolute negative-control gate remains and still rejects the linear inverse residual `2.0`.
- [ ] Schema, fresh-canary checks in `scripts/check_docs.py`, and reference tests are updated consistently; artifact/manifest/release-stats digests are refreshed if the output shape changes.
- [ ] `docs/TECHNICAL_VALIDATION.md` accurately describes the operative negative controls.

## Notes / uncertainty

Confirmed read-only on the pinned commit. This is a verification-gate weakness, not a false mathematical result or a failing benchmark: `all_passed` remains legitimate because the absolute gate and exact-zero quadratic residual hold. Distinct from RNT-011 (tautological permutation-orientation control in the star artifact) and from RNT-012 (README statistics wording).
