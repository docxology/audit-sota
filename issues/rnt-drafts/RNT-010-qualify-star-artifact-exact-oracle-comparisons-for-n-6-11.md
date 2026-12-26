---
id: RNT-010
title: "Qualify the star artifact's exact-oracle comparisons for the n=6..11 binary64 sweep"
severity: minor
priority: P3
category: verification
labels: ["documentation", "verification"]
confidence: high
submit_ready: true
affected: ["docs/TECHNICAL_VALIDATION.md:330-338", "benchmarks/star/run_star_benchmark.py:364-367,882-885,1005", "benchmarks/star/validate_star_artifact.py:429-432,643-648", "benchmarks/star/star_fraction_oracle.py:117-374", "artifacts/star-response-benchmark-v1.json (scope.fraction_oracle_n=[0,5])", "commit db2a296f6ef853bbe250fe3136a0d1a35d7607ba"]
source_finding_ids: []
source_candidate_ids: ["FRESH-RNT-W2-01"]
---

## Summary

The Technical Validation Note says the Python `Fraction` oracle independently evaluates both exact paths over `n = 0..5`, then reports a binary64 sweep `n = 4..11` with "worst relative error against the exact oracle is 1.6659592014273654e-13". For every correctness run, however, `correctness_run` uses `radial_closed(n, active, mixed)` as its exact reference, while the two independent exact oracle paths run only through `verify_exact_range(exact_n_max)` with `exact_n_max = 5` (full) or `3` (smoke).

## Impact

The reported numbers are sound and `radial_closed` is exact rational and Lean-linked for all `n`, but the note is ambiguous about which reference is used for `n = 6..11`. The two independent Fraction oracle paths do not cover that range; for algorithm `closed`, the binary64 sweep compares two implementations of the same closed formula.

## Evidence

- `benchmarks/star/run_star_benchmark.py:364-367` — `correctness_run` computes `exact_reference = [float(radial_closed(n, n - occupation[0], occupation[3])) ...]` for every `n`; the `exact_fraction_*` fields compare binary64 outputs to this reference for `n = 4..11`.
- `benchmarks/star/run_star_benchmark.py:882-885,1005` — `exact_n_max = 5 if is_full else 3`; `exact_report = verify_exact_range(exact_n_max)`; `scope.fraction_oracle_n = [0, exact_n_max]`.
- `benchmarks/star/star_fraction_oracle.py:332-379` — `verify_exact_range` loops over `n = 0..n_max` and checks `exact_algebra_compliance(n) == exact_physical_coefficients(n)` against `radial_closed`; `radial_closed` is defined at lines 296-306.
- `benchmarks/star/validate_star_artifact.py:429-432,643-648` — the standalone validator also builds per-run exact values and the fraction-oracle exact-vector digest from `radial_closed`.
- `artifacts/star-response-benchmark-v1.json` — `scope.fraction_oracle_n = [0, 5]`, while all correctness runs `n = 4..11` carry `exact_fraction_absolute_inf_binary64_bits` and `exact_fraction_relative_inf_binary64_bits`.
- `RNT/V2/Physics/StarRadialBridge.lean:771-774` — `closedRadialTensor_eq_starCompliance (n : Nat) : closedRadialTensor n = starCompliance n` links the closed radial formula to the certified compliance for every finite `n`.
- `docs/TECHNICAL_VALIDATION.md:330-338` — reports the two-path oracle over `n = 0..5` and then the sweep `n = 4..11` without identifying `radial_closed` as the `n = 6..11` reference.

## Reproduction

git clone https://github.com/continuable-intelligence/RNT-LIGHT.git
cd RNT-LIGHT
git checkout db2a296f6ef853bbe250fe3136a0d1a35d7607ba
nl -ba benchmarks/star/run_star_benchmark.py | sed -n '364,367p;882,885p;1005p'
nl -ba benchmarks/star/star_fraction_oracle.py | sed -n '296,306p;332,379p'
nl -ba benchmarks/star/validate_star_artifact.py | sed -n '429,432p;643,648p'
nl -ba docs/TECHNICAL_VALIDATION.md | sed -n '330,338p'

## Expected vs actual

| | |
|---|---|
| **Expected** | The note clearly distinguishes the two independent Fraction oracle paths (`n = 0..5`) from the `radial_closed` reference used for the broader binary64 sweep (`n = 4..11`). |
| **Actual** | The sweep is described as "against the exact oracle" immediately after the two-path oracle paragraph, implying all `n = 4..11` were checked against both independent paths. |

## Proposed fix

Clarify `docs/TECHNICAL_VALIDATION.md:330-338` to state that the two independent Fraction oracle paths cover `n = 0..5`, while `n = 6..11` is compared against the exact rational closed-form radial coefficient function, which is checked against both oracle paths on `n = 0..5` and linked to the Lean theorem for all `n`. Because this paragraph is pinned by `scripts/check_docs.py`, update that expected string and refresh the digest-bound manifest/release-stats metadata together; no Lean/C++/Python behavior change is required.

## Acceptance criteria

- [ ] Technical Validation Note states the reference and scope for the binary64 sweep unambiguously.
- [ ] The note does not imply the independent two-path oracle covers `n = 6..11`.
- [ ] Documentation checker and digest-bound metadata stay consistent.

## Notes / uncertainty

The numerical results were independently decoded from the artifact and are unchanged: worst relative error `1.6659592014273654e-13` at `n = 11`, algorithm `closed`; worst `n >= 6` relative error is the same value; at `n = 6` maximum relative error is `0.0`. This is a documentation/scope finding, not a numerical error.
