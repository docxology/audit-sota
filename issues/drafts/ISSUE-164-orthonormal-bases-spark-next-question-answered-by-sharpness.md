---
id: ISSUE-164
title: "orthonormal-bases-spark Lean README calls smaller-coherence equality a next question although earlier orthonormal-bases-sharpness proves the full iff characterization"
severity: minor
priority: P3
category: attribution
labels: ["attribution", "literature"]
confidence: high
submit_ready: true
affected:
  - "problems/orthonormal-bases-spark/lean/README.md:66"
  - "problems/orthonormal-bases-spark/README.md:3"
  - "problems/orthonormal-bases-sharpness/README.md:3,15"
  - "problems/orthonormal-bases-sharpness/lean/README.md:47"
  - "commit d4a06d49ec8641a3e308f8447216cdc5d2685bb2"
source_finding_ids: []
source_candidate_ids: []
---

## Summary

`problems/orthonormal-bases-spark/lean/README.md:66` says “Equality in the bound with coherence smaller than `1 / (L - 1)` is the next question, stated in "Further questions".” The earlier record `orthonormal-bases-sharpness` (first added 2026-12-04) proves the sharpness iff characterization: for `L≥3`, a union of `L` orthonormal bases with coherence `μ` has spark `(1+1/(L-1))/μ` if and only if `μ = 1/((L-1)m)` for a positive integer `m` (`README.md:3,15`). Taking `m≥2` gives `μ = 1/((L-1)m) < 1/(L-1)`, answering the stated next question over both `ℝ` and `ℂ` for every `L≥3`. The spark record's theorem is the `m=1` case; it does not cite sharpness. Separately, sharpness's Lean README at line 47 calls the spark note “Our earlier work [SO]” even though the spark record was first added a week later; that chronology should be clarified or documented as manuscript chronology.

## Impact

The spark record's Lean formalization notes tell readers that the natural equality question below coherence `1/(L-1)` is still open, when the earlier companion record's theorem already settles it and the present record proves the boundary case `m=1`. The record also lacks the reciprocal companion citation. The mathematical theorems and Lean proofs are unaffected.

## Evidence

- `problems/orthonormal-bases-spark/lean/README.md:66` — “Equality in the bound with coherence smaller than `1 / (L - 1)` is the next question, stated in "Further questions".”
- `problems/orthonormal-bases-sharpness/README.md:3` — “For `L≥3`, some union of `L` orthonormal bases with coherence `μ` has spark exactly `(1+1/(L-1))/μ` if and only if `1/((L-1)μ)` is a positive integer, over the reals and over the complex numbers.”
- `problems/orthonormal-bases-sharpness/README.md:15` — “There are a dimension `N` and a union of `L` orthonormal bases of `ℝ^N` with coherence `μ` and spark `(1+1/(L-1))/μ` if and only if `μ=1/((L-1)m)` for a positive integer `m`. The same holds over `ℂ`.”
- `problems/orthonormal-bases-sharpness/lean/README.md:47` — “Our earlier work [SO] ("Unions of orthonormal bases with extremal spark"), proved in its own Lean project: the case `m = 1`, quoted in the remark of Section 1.”
- Public record history: `orthonormal-bases-sharpness` first added 2026-12-04; `orthonormal-bases-spark` first added 2026-12-11.

## Reproduction

```sh
git clone https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results.git
cd continuable-intelligence-mathematical-results
git checkout d4a06d49ec8641a3e308f8447216cdc5d2685bb2
nl -ba problems/orthonormal-bases-spark/lean/README.md | sed -n '65,68p'
nl -ba problems/orthonormal-bases-sharpness/README.md | sed -n '3p;15p'
nl -ba problems/orthonormal-bases-sharpness/lean/README.md | sed -n '45,49p'
```

## Expected vs actual

| | |
|---|---|
| **Expected** | The spark Lean README cites `orthonormal-bases-sharpness` as resolving the equality question for coherence `< 1/(L-1)` and removes or narrows that open-question bullet; the sharpness/comparison wording distinguishes the source-note chronology from the record dates or cites the spark result as a companion. |
| **Actual** | The spark Lean README calls the equality question next, and sharpness calls the later-dated spark note “Our earlier work [SO]” without explaining the chronology. |

## Proposed fix

In `problems/orthonormal-bases-spark/lean/README.md:66`, cite `orthonormal-bases-sharpness` and its iff theorem (`m≥2` for `μ < 1/(L-1)`) and remove the equality question from the list of open next questions (keeping genuinely open dimension/Problem 1 questions if supported). In `problems/orthonormal-bases-sharpness/lean/README.md:47`, replace or qualify “Our earlier work [SO]” with a companion/source-note chronology consistent with the public record dates, and add reciprocal cross-links where appropriate. No Lean statement or proof changes.

## Acceptance criteria

- [ ] Spark's Lean README no longer calls equality below `1/(L-1)` an open next question without citing sharpness.
- [ ] Sharpness and spark cross-reference each other and the chronology wording is accurate or explicitly explained.
- [ ] No theorem, proof, or Lean source is changed.

## Notes / uncertainty

The equality question is mathematically answered by sharpness's stated theorem; the chronology wording may refer to an earlier manuscript version rather than the catalogue first-added date, so the fix should distinguish those if needed. This is an attribution/status issue, not a falsity in either record.
