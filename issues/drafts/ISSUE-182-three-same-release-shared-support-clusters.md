---
id: ISSUE-182
title: "Three same-release clusters share multi-module Lean support libraries under renamed namespaces, escaping the exact-hash shared-project inventory"
severity: minor
priority: P3
category: duplication
labels: ["documentation", "provenance", "duplication", "lean"]
confidence: high
submit_ready: true
affected:
  - "problems/arborescence-exchange-distances/README.md:15"
  - "problems/arborescence-exchange-distances/lean/README.md:1"
  - "problems/vertex-cover-reconfiguration-kernel/lean/ResidualFlow/WalkModel.lean:5,10"
  - "problems/token-sliding-distances/lean/TokenSlidingDistances/Model.lean:5,10"
  - "problems/low-rank-kalman-bucy/README.md:19"
  - "problems/oja-subspace-tracking/README.md:26"
  - "problems/cell-gramian-output-control/README.md:17"
  - "problems/low-rank-kalman-bucy/lean/LowRankFiltering/FundamentalSolution.lean:24"
  - "problems/oja-subspace-tracking/lean/OjaSubspaceTracking/FundSol.lean:44"
  - "problems/cell-gramian-output-control/lean/QuantumOutputControl/FundamentalSolution.lean:27,47"
  - "problems/wigner-dilation-bounds/README.md:26"
  - "problems/dominated-competitive-spectral-radius/README.md:21"
  - "problems/wigner-dilation-bounds/lean/WignerDilation/Support/CircleParseval.lean:12"
  - "problems/wigner-dilation-bounds/lean/WignerDilation/Support/PositiveMoments.lean:16"
  - "problems/dominated-competitive-spectral-radius/lean/SpectralSupport/SpectralApproximation.lean:18"
  - "problems/isoholonomic-exact-minimum/lean/Isoholonomic/Frames/CircleParseval.lean:12"
  - "problems/isoholonomic-exact-minimum/lean/Isoholonomic/LinearAlgebra/SpectralApproximation.lean:18"
  - "README.md:48,177,209,232,303"
  - "commit d4a06d49ec8641a3e308f8447216cdc5d2685bb2"
source_finding_ids: []
source_candidate_ids: []
---

## Summary

Three same-release (2026-11-27) clusters share multi-module Lean support libraries under renamed namespaces, with no record-level code-reuse disclosure or cross-links. Their files are not exact SHA-256 matches, so the catalogue's existing exact-hash shared-project inventory does not list them.

| Cluster | Records | Shared support library |
|---|---|---|
| Residual-flow cluster | `arborescence-exchange-distances`, `vertex-cover-reconfiguration-kernel`, `binary-tree-minors-in-bipartite-doubles`, `token-sliding-distances` | `ArborescenceDistances` and `ResidualFlow`/`TokenSlidingDistances` modules (`WalkModel`, `AugmentFlow`, `CutFlow`, `ResidualSearchCost`, `ResidualCutCost`, `BreadthTrace`, `BreadthSearch`, `FlowWalk`, `SearchCost`); e.g. `WalkModel.lean:5` declares `namespace TokenSlidingDistances`, while `vertex-cover-reconfiguration-kernel/lean/ResidualFlow/WalkModel.lean:5` uses `namespace WeightedWalk`; `BreadthTrace` shares 85/86 code lines. |
| Fundamental-solution cluster | `low-rank-kalman-bucy`, `oja-subspace-tracking`, `cell-gramian-output-control` | `LowRankFiltering/FundamentalSolution.lean`, `OjaSubspaceTracking/FundSol.lean`, and `QuantumOutputControl/FundamentalSolution.lean` share a 433-line ODE/distance estimate library (e.g. `absolutelyContinuousOnInterval_of_dist_le` in the first two; `FundamentalSolution.lean:27,47` in the third). |
| Spectral-support cluster | `wigner-dilation-bounds`, `dominated-competitive-spectral-radius`, `isoholonomic-exact-minimum` | 11 circle/frame support modules (e.g. `CircleParseval.lean:12` and `PositiveMoments.lean:16`) and 3 linear-algebra support modules (e.g. `SpectralApproximation.lean:18`), with namespace renaming (`Support`, `SpectralSupport`, `Isoholonomic`). |

## Impact

The shared support libraries are a material part of the proof base and can propagate defects or changes across several records, but record-level README/Lean README and catalogue surfaces present the developments independently. Exact-hash-based inventories miss them, so the disclosure gap persists even if the earlier shared-project request is accepted. The mathematical statements and Lean proofs are not shown to be false; this is provenance/reuse disclosure.

## Evidence

- `problems/arborescence-exchange-distances/lean/ArborescenceDistances/WalkModel.lean:5` declares `namespace TokenSlidingDistances`, sharing the source with `problems/vertex-cover-reconfiguration-kernel/lean/ResidualFlow/WalkModel.lean:5` (`namespace WeightedWalk`); their `BreadthTrace` files share 85/86 code lines.
- `problems/low-rank-kalman-bucy/lean/LowRankFiltering/FundamentalSolution.lean:24` and `problems/oja-subspace-tracking/lean/OjaSubspaceTracking/FundSol.lean:44` contain the same `absolutelyContinuousOnInterval_of_dist_le` theorem; `problems/cell-gramian-output-control/lean/QuantumOutputControl/FundamentalSolution.lean:27,47` is part of the same 433-line ODE library.
- `problems/wigner-dilation-bounds/lean/WignerDilation/Support/CircleParseval.lean:12` matches `problems/isoholonomic-exact-minimum/lean/Isoholonomic/Frames/CircleParseval.lean:12`; `problems/dominated-competitive-spectral-radius/lean/SpectralSupport/SpectralApproximation.lean:18` matches `problems/isoholonomic-exact-minimum/lean/Isoholonomic/LinearAlgebra/SpectralApproximation.lean:18`.
- None of the involved record READMEs or Lean READMEs contains a reciprocal companion link or code-reuse note; the exact-hash shared-project inventory omits all three clusters because their files are not byte-identical.

## Reproduction

```sh
git clone https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results.git
cd continuable-intelligence-mathematical-results
git checkout d4a06d49ec8641a3e308f8447216cdc5d2685bb2
nl -ba problems/arborescence-exchange-distances/lean/ArborescenceDistances/WalkModel.lean | sed -n '1,20p'
nl -ba problems/vertex-cover-reconfiguration-kernel/lean/ResidualFlow/WalkModel.lean | sed -n '1,20p'
nl -ba problems/low-rank-kalman-bucy/lean/LowRankFiltering/FundamentalSolution.lean | sed -n '18,30p'
nl -ba problems/oja-subspace-tracking/lean/OjaSubspaceTracking/FundSol.lean | sed -n '38,50p'
nl -ba problems/wigner-dilation-bounds/lean/WignerDilation/Support/CircleParseval.lean | sed -n '1,18p'
nl -ba problems/isoholonomic-exact-minimum/lean/Isoholonomic/Frames/CircleParseval.lean | sed -n '1,18p'
```

## Expected vs actual

| | |
|---|---|
| **Expected** | Each involved record's README, Lean README, and catalogue summary cross-links the companion records and names the shared/adapted support modules; the shared-project reuse inventory includes normalized/namespace-renamed modules as well as exact hashes. |
| **Actual** | The records' public surfaces do not disclose these shared support libraries, and the exact-hash inventory omits them. |

## Proposed fix

Add support-library cross-references and code-reuse notes to the README/Lean README/catalogue surfaces for the three clusters: (1) `arborescence-exchange-distances` and its ResidualFlow/TokenSliding companions, identifying the shared `WalkModel`/flow/search modules and namespace renaming; (2) `low-rank-kalman-bucy`, `oja-subspace-tracking`, and `cell-gramian-output-control`, identifying the shared 433-line `FundamentalSolution`/`FundSol` ODE library; and (3) `wigner-dilation-bounds`, `dominated-competitive-spectral-radius`, and `isoholonomic-exact-minimum`, identifying the shared circle/frame and spectral-approximation support modules. Extend the shared-project reuse map beyond exact SHA-256 matches. No theorem statement or proof changes are required.

## Acceptance criteria

- [ ] All three clusters have reciprocal record/catalogue links and code-reuse notes naming the shared support modules.
- [ ] The shared-project reuse inventory covers namespace-renamed/adapted support modules, not only byte-identical hashes.
- [ ] No theorem statement, proof, or Lean source logic is changed.
