---
id: ISSUE-180
title: "Seven later-release records copy or adapt substantial Lean modules from earlier companion projects without code-reuse disclosure"
severity: minor
priority: P3
category: duplication
labels: ["documentation", "provenance", "duplication", "lean"]
confidence: high
submit_ready: true
affected:
  - "problems/path-cover-route-search/README.md:21"
  - "problems/path-cover-route-search/lean/README.md:166"
  - "problems/tree-path-covers/README.md:15,29"
  - "problems/tree-path-covers/lean/README.md:95-98"
  - "problems/quadratic-line-coprime-mappings/README.md:30"
  - "problems/quadratic-line-coprime-mappings/lean/README.md:63"
  - "problems/orthonormal-bases-dimensions/README.md:27"
  - "problems/orthonormal-bases-dimensions/lean/README.md:60-61"
  - "problems/orthonormal-bases-spark/README.md:27"
  - "problems/harmonic-interval-region/README.md:13,24"
  - "problems/harmonic-interval-region/lean/README.md:55,62"
  - "problems/isoholonomic-mixed-tightness/README.md:10,37"
  - "problems/isoholonomic-mixed-tightness/lean/README.md:66-68"
  - "problems/zaremba-bound-five-powers-of-seven/README.md:50"
  - "problems/zaremba-bound-five-powers-of-seven/lean/README.md:114"
  - "README.md:116,148,269,275,362,369,381,389"
  - "commit d4a06d49ec8641a3e308f8447216cdc5d2685bb2"
source_finding_ids: []
source_candidate_ids: []
---

## Summary

Seven later-release records ship Lean modules that duplicate or adapt substantial code from earlier companion Lean projects while their README, Lean README, or catalogue summaries do not disclose the shared modules or link the source record. The reuse spans copied/adapted support libraries and, in several cases, broad proof modules; it is broader than the exact SHA-256 matches already covered by the catalogue's shared-project disclosure request.

| Later record | Companion source | Shared/adapted Lean evidence |
|---|---|---|
| `path-cover-route-search` | `tree-slides-not-quadratic` | `RouteSearch/{Basic,FillC,PackedC,MainC}` correspond to `TreeSlides` modules (e.g. `Basic.lean:21` and `tree-slides-not-quadratic/lean/TreeSlides/Basic.lean:21`). |
| `tree-path-covers` | `tree-slides-not-quadratic`, `spider-path-covers` | `TreePathCovers/{Packed,Main}` copy/adapt `TreeSlides`; `TreePathCovers/Line.lean:18,20` shares the `cnt`/counting proof block with `SpiderPathCovers/Leg.lean:18,20`. |
| `quadratic-line-coprime-mappings` | `gaussian-line-coprime-mappings` | `QuadraticLine/{Sieve,MulDense,Hall,...}` match `GaussianLine` modules; the Lean README already mentions the Gaussian result only as earlier work, not the repeated Lean modules (`lean/README.md:63`). |
| `orthonormal-bases-dimensions`, `orthonormal-bases-spark` | `orthonormal-bases-sharpness` | `BasesDim/{Sums,Necessity,Rotate,Field,Blocks,Simplex}` and `BasesSpark/{Sums,Rotate}` share code with `BasesSharp` (e.g. `BasesDim/Sums.lean:19` and `BasesSharp/Sums.lean:19`); the READMEs note the mathematical companion but not the module reuse. |
| `harmonic-interval-region` | `harmonic-interval-second-floor` | `HarmonicRegion/{Coth,Quality,Sharp,...}` reproduce/adapt the earlier harmonic-interval proof modules (`Coth.lean:10`, `Quality.lean:9`); the source README at `harmonic-interval-second-floor/README.md:26` itself says part of its code came from an earlier note, while the later record does not disclose the copied modules. |
| `isoholonomic-mixed-tightness` | `isoholonomic-exact-minimum` | `IsoholonomicMixed/Spectrum.lean:23` and support modules adapt the exact-minimum `Isoholonomic` development; the Lean README cites the paper as earlier work but does not state the module reuse. |
| `zaremba-bound-five-powers-of-seven` | `zaremba-powers-of-ten`, `zaremba-two-seven-family` | `ZarembaSeven/Words.lean:7,23` reproduces the `Words` module from the earlier Zaremba projects, while `lean/README.md:114` still says “No third-party code is copied or adapted”; `zaremba-two-seven-family/lean/README.md:86` discloses its own copied `Words`/`Fold`/`Pairs` modules. |

## Impact

The shared proof bases are invisible in record-level discovery: a reader may treat a later module as an independent formalization or miss that a bug in the shared code propagates across records. Several records also include blanket “no code copied” wording that is misleading for same-collection reuse. The mathematical claims and Lean proofs are not shown to be false; this is a provenance/code-reuse disclosure defect.

## Evidence

- `problems/path-cover-route-search/lean/README.md:166`: cites the earlier project as “our earlier work [SO1], proved in its own Lean project”, but does not say the `RouteSearch` modules are copied/adapted.
- `problems/tree-path-covers/lean/README.md:95-98`: cites a companion note without a module-reuse statement; `TreePathCovers/Line.lean:18,20` and `SpiderPathCovers/Leg.lean:18,20` contain the identical `def cnt ...` / counting block.
- `problems/quadratic-line-coprime-mappings/lean/README.md:63`: “our earlier work [so], proved in its own Lean project” while `QuadraticLine/Sieve.lean:14`, `MulDense.lean:12`, `Hall.lean:16` match the Gaussian project.
- `problems/orthonormal-bases-dimensions/README.md:27` and `orthonormal-bases-spark/README.md:27` mention the mathematical companion, but `BasesDim/Sums.lean:19` and `BasesSpark/Sums.lean:19` share the `exists_no_root` theorem with `BasesSharp/Sums.lean:19`.
- `problems/harmonic-interval-region/lean/README.md:55` cites earlier work, while `HarmonicRegion/Coth.lean:10` and `Quality.lean:9` share definitions/theorems with `HarmonicSecondFloor`; `harmonic-interval-second-floor/README.md:26` explicitly uses a copied-code convention that the later record does not repeat.
- `problems/isoholonomic-mixed-tightness/lean/README.md:66-68` cites the exact-minimum note as earlier work; `IsoholonomicMixed/Spectrum.lean:23` duplicates the spectral-log construction from the exact-minimum project.
- `problems/zaremba-bound-five-powers-of-seven/lean/README.md:114` says no third-party code is copied, while `ZarembaSeven/Words.lean:7,23` is the shared `Words` development; `zaremba-two-seven-family/lean/README.md:86` documents the same-module reuse for a sibling record.

## Reproduction

```sh
git clone https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results.git
cd continuable-intelligence-mathematical-results
git checkout d4a06d49ec8641a3e308f8447216cdc5d2685bb2
rg -n 'No third-party code|earlier work|companion|proved in its own' \
  problems/path-cover-route-search/lean/README.md \
  problems/tree-path-covers/lean/README.md \
  problems/quadratic-line-coprime-mappings/lean/README.md \
  problems/orthonormal-bases-dimensions/lean/README.md \
  problems/orthonormal-bases-spark/lean/README.md \
  problems/harmonic-interval-region/lean/README.md \
  problems/isoholonomic-mixed-tightness/lean/README.md \
  problems/zaremba-bound-five-powers-of-seven/lean/README.md
nl -ba problems/tree-path-covers/lean/TreePathCovers/Line.lean | sed -n '14,24p'
nl -ba problems/spider-path-covers/lean/SpiderPathCovers/Leg.lean | sed -n '14,24p'
nl -ba problems/zaremba-two-seven-family/lean/README.md | sed -n '82,90p'
```

## Expected vs actual

| | |
|---|---|
| **Expected** | Each later record's README, Lean README, and catalogue summary names the companion modules that are copied/adapted (or points to the shared-module inventory), links the source record, and avoids blanket “no code copied” wording that excludes same-collection reuse. |
| **Actual** | The later record READMEs/Lean READMEs cite mathematical earlier work at most, do not disclose the copied/adapted Lean modules, and in `zaremba-bound-five-powers-of-seven` claim no code is copied or adapted. |

## Proposed fix

Add a code-reuse/companion note to each record's README, Lean README, and catalogue summary: `path-cover-route-search`, `tree-path-covers`, `quadratic-line-coprime-mappings`, `orthonormal-bases-dimensions`, `orthonormal-bases-spark`, `harmonic-interval-region`, `isoholonomic-mixed-tightness`, and `zaremba-bound-five-powers-of-seven`, naming the source modules and linking `tree-slides-not-quadratic`, `spider-path-covers`, `gaussian-line-coprime-mappings`, `orthonormal-bases-sharpness`, `harmonic-interval-second-floor`, `isoholonomic-exact-minimum`, and the two Zaremba records as applicable. Use the collection's existing disclosure convention (for example `harmonic-interval-second-floor/README.md:26` and `zaremba-two-seven-family/lean/README.md:86`), correct the “No third-party code” wording, and extend the shared-project inventory beyond exact file hashes. Preserve all theorem statements and proofs.

## Acceptance criteria

- [ ] Every listed later record's README, Lean README, and catalogue summary discloses the copied/adapted companion modules and links the source record.
- [ ] `zaremba-bound-five-powers-of-seven` no longer states unqualified “No third-party code is copied or adapted”.
- [ ] The shared-project inventory covers the non-identical namespace-renamed/adapted modules, not only byte-identical files.
- [ ] No theorem statement, proof, or Lean source logic is changed.
