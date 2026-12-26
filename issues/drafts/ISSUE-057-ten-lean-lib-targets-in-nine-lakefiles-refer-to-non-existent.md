---
id: ISSUE-057
title: "Ten lean_lib targets in nine lakefiles refer to non-existent root modules"
severity: minor
priority: P3
category: workflow
labels: ["lean", "build", "workflow"]
confidence: medium
submit_ready: true
affected: ["problems/bipyramid-fuglede/lean/lakefile.toml:21 (FivePointFuglede)", "problems/g1-stability-and-zames-falb/lean/G1Odd/lakefile.toml:21 (G1AbsStability)", "problems/g1-stability-and-zames-falb/lean/G1Window/lakefile.toml:24 (G1AbsStability)", "problems/pair-mortality-rational-parameters/lean/PairMortalityFinite/lakefile.toml:21 (PairMortalityThree)", "problems/pair-mortality-rational-parameters/lean/PairMortalityFinite/lakefile.toml:24 (PairMortalityOrbit)", "problems/pair-mortality-rational-parameters/lean/PairMortalityOrbit/lakefile.toml:21 (PairMortalityThree)", "problems/qubit-mub-blocks/lean/lakefile.toml:21 (QubitMub)", "problems/subsampled-gaussian-privacy/lean/lakefile.toml:21 (Ehrhard)", "problems/thrackle-pattern-laws-even-eight/lean/lakefile.toml:21 (CurveIndex)", "problems/two-column-equality/lean/lakefile.toml:21 (SeidelVolumeSampling)"]
source_finding_ids: []
source_candidate_ids: ["FRESH-LEAN-CI-10"]
---

## Summary

Lake's default lean_lib roots are [name] and default globs are one per root, so each of these ten lean_lib declarations expects a top-level <Name>.lean file that does not exist. Default `lake build` succeeds because defaultTargets is a different library that imports the submodules, but `lake build <Name>` or targeting the library fails with 'no such file or directory'. The declarations are dead targets and will break anyone who targets them.

## Impact

Developers or tools building a named library target hit confusing failures, and the lakefile declarations do not reflect the real module layout. CI is unaffected today because defaultTargets excludes these libraries, so the defect can persist unnoticed.

## Evidence

- `problems/g1-stability-and-zames-falb/lean/G1Window/lakefile.toml:20-24` — [[lean_lib]] name = "G1AbsStability" but G1Window/G1AbsStability.lean does not exist (the directory G1Window/G1AbsStability/ exists).
- `problems/pair-mortality-rational-parameters/lean/PairMortalityFinite/lakefile.toml:20-24` — lean_lib PairMortalityThree and PairMortalityOrbit declared; neither root .lean file exists, though subdirectories do; PairMortalityOrbit/lakefile.toml also repeats PairMortalityThree at line 21.
- `checkout check at d4a06d4 of all ten expected root files` — All ten root .lean files are absent: FivePointFuglede, G1AbsStability (x2), PairMortalityThree (x2), PairMortalityOrbit, QubitMub, Ehrhard, CurveIndex, SeidelVolumeSampling. All explicit roots/globs arrays that exist are valid.
- `minimal Lake 4.35 reproduction` — Lake package with defaultTargets=["Main"] and lean_lib Sub (no Sub.lean, only Sub/X.lean imported by Main): `lake build` succeeded; `lake build Sub` failed with 'no such file or directory ... Sub.lean'.

## Reproduction

git clone https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results.git sota-verify
cd sota-verify
git checkout --detach d4a06d4
for p in problems/bipyramid-fuglede/lean/FivePointFuglede.lean problems/g1-stability-and-zames-falb/lean/G1Odd/G1AbsStability.lean problems/g1-stability-and-zames-falb/lean/G1Window/G1AbsStability.lean problems/pair-mortality-rational-parameters/lean/PairMortalityFinite/PairMortalityThree.lean problems/pair-mortality-rational-parameters/lean/PairMortalityFinite/PairMortalityOrbit.lean problems/pair-mortality-rational-parameters/lean/PairMortalityOrbit/PairMortalityThree.lean problems/qubit-mub-blocks/lean/QubitMub.lean problems/subsampled-gaussian-privacy/lean/Ehrhard.lean problems/thrackle-pattern-laws-even-eight/lean/CurveIndex.lean problems/two-column-equality/lean/SeidelVolumeSampling.lean; do test -e "$p" || echo "missing $p"; done

## Expected vs actual

| | |
|---|---|
| **Expected** | Every declared lean_lib target points at an existing module or declares explicit roots/globs; direct target builds succeed or the target is removed. |
| **Actual** | Ten lean_lib declarations have no root module; default target builds hide the breakage. |

## Proposed fix

Either give each library explicit `globs = ["Name.+"]` / `roots` listing its modules, or remove the unnecessary lean_lib declarations and rely on the default library plus transitive imports.

## Acceptance criteria

- [ ] For every lean_lib in every lakefile, either its root module exists or its globs/roots resolve to existing modules.
- [ ] Targeting each declared library succeeds under the pinned Lean 4.33.1 toolchain.

## Notes / uncertainty

Behavior was reproduced with local Lake 4.35.0 (Lean 4.33.1 was not installed locally), so confidence is medium for the exact 4.33.1 target-mode message; the missing root files are a verified static fact. G1Window's G1AbsExact root does exist. Default lake build and the CI workflow are unaffected today because defaultTargets excludes these declarations.
