---
id: RNT-011
title: "Replace or qualify the tautological permutation-orientation negative control in the star artifact"
severity: minor
priority: P3
category: verification
labels: ["verification", "benchmark"]
confidence: high
submit_ready: true
affected: ["benchmarks/star/star_fraction_oracle.py:460-464", "benchmarks/star/star_benchmark.cpp:595-599", "benchmarks/star/validate_star_artifact.py:509-512,724-728", "docs/TECHNICAL_VALIDATION.md:370-372", "artifacts/star-response-benchmark-v1.json (negative_controls.permutation_orientation)", "commit db2a296f6ef853bbe250fe3136a0d1a35d7607ba"]
source_finding_ids: []
source_candidate_ids: ["FRESH-RNT-W2-02"]
---

## Summary

The Technical Validation Note lists "the wrong permutation orientation" among the defects the star artifact rejects. The artifact-level `negative_controls.permutation_orientation` entry is a tautology: in `benchmarks/star/star_fraction_oracle.py:460-464`, the entry uses the literals `1 << 2` and `1 << 4` and sets `passed = (1 << 2) != (1 << 4)`, which is always true and never runs a wrong-orientation mutant through an evaluator. The C++ `permutation_orientation_canary` only checks `permute_word(Count{1}, {1,2,0}) == Count{4}`, the same helper result for all algorithms and `n >= 3`, not produced coefficient output.

## Impact

One of the eight advertised negative controls is non-discriminating. The other seven controls are unaffected. A reader relying on the validation note may believe the artifact contains an orientation-specific falsifier that would catch a wrong-orientation evaluator; the current control cannot fail on that basis.

## Evidence

- `benchmarks/star/star_fraction_oracle.py:460-464` — `"permutation_orientation": { "cycle_image_local_x0_word": 1 << 2, "inverse_cycle_image_local_x0_word": 1 << 4, "passed": (1 << 2) != (1 << 4) }`. The comparison is between literals and is always true; no permutation helper or evaluator is called.
- `benchmarks/star/star_benchmark.cpp:595-599` — prints `(n < 3 || (permute_word(Count{1}, std::vector<int>{1, 2, 0}) == Count{4})) ? "true" : "false"` for each algorithm/run; it does not depend on the selected algorithm or computed coefficients.
- `benchmarks/star/star_benchmark.cpp:281-289` — `permute_word` is otherwise used in dense diagnostic checks, not in the coefficient-production path.
- `benchmarks/star/validate_star_artifact.py:509-512,724-728` — validator requires each algorithm's canary to be true and requires `negative_controls` exactly equal to a hard-coded dict containing `cycle_image_local_x0_word=4`, `inverse_cycle_image_local_x0_word=16`, `passed=True`.
- `benchmarks/schema/star-response-benchmark-v1.schema.json:343-352` — schema requires `passed` const `true` and the integer fields; it cannot detect a tautological construction.
- `docs/TECHNICAL_VALIDATION.md:370-372` — "The artifact rejects a missing quadratic inverse term, a missing recurrence factor, omitted orbit multiplicity, the wrong permutation orientation, and an asymmetric non-exchangeable input."
- `artifacts/star-response-benchmark-v1.json` — `negative_controls.permutation_orientation = {cycle_image_local_x0_word: 4, inverse_cycle_image_local_x0_word: 16, passed: true}` and every correctness run algorithm record has `permutation_orientation_canary: true`.

## Reproduction

git clone https://github.com/continuable-intelligence/RNT-LIGHT.git
cd RNT-LIGHT
git checkout db2a296f6ef853bbe250fe3136a0d1a35d7607ba
nl -ba benchmarks/star/star_fraction_oracle.py | sed -n '460,464p'
nl -ba benchmarks/star/star_benchmark.cpp | sed -n '595,599p'
nl -ba benchmarks/star/validate_star_artifact.py | sed -n '509,512p;724,728p'
nl -ba docs/TECHNICAL_VALIDATION.md | sed -n '370,372p'

## Expected vs actual

| | |
|---|---|
| **Expected** | The artifact's negative controls exercise a wrong-orientation mutation and fail when the evaluator behaves incorrectly; the documentation describes the tested defect accurately. |
| **Actual** | The Python control compares two literals and is always true; the C++ canary tests only a word-permutation helper and is independent of evaluator output. |

## Proposed fix

Replace the tautological Python entry with a real orientation mutant computed by the same permutation/occupation machinery, or make an evaluator path consume the permutation map and assert that the wrong-orientation result is rejected. Regenerate the star artifact and update its schema/validator/checks and hash-bound metadata. As a narrower disclosure-only alternative, qualify `docs/TECHNICAL_VALIDATION.md:370-372` as an orientation-helper canary and note that it is not an evaluator-level negative control; a real mutant still requires source changes and artifact regeneration.

## Acceptance criteria

- [ ] The artifact either contains a discriminating wrong-orientation control or the documentation clearly states the limitation.
- [ ] If the artifact is regenerated, all source hashes, schema, validator, manifest, and release-stats metadata are refreshed.
- [ ] The other seven negative controls remain unaffected and documented accurately.

## Notes / uncertainty

Confirmed read-only on commit db2a296. No Lean or mathematical theorem error was found; this is a verification-control weakness, not a false mathematical result.
