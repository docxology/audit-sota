---
id: ISSUE-040
title: "G1Odd and G1Window lake roots lack per-root README.md files"
severity: minor
priority: P3
category: docs
labels: ["documentation", "lean"]
confidence: high
submit_ready: true
affected: ["problems/g1-stability-and-zames-falb/lean/G1Odd/README.md", "problems/g1-stability-and-zames-falb/lean/G1Window/README.md", "problems/g1-stability-and-zames-falb/lean/README.md"]
source_finding_ids: ["LV-08"]
source_candidate_ids: ["FRESH-LEAN-CI-15"]
---

## Summary

208 of 210 Lake roots have a root-level README.md; only G1Odd and G1Window do not. The shared problems/g1-stability-and-zames-falb/lean/README.md contains the proof map and build commands, and the problem README also documents both projects, so the information exists at the bundle level, but GitHub browsing or tooling that expects a README per Lake root finds none for these two roots. The 13 Lake roots in the other six multi-root bundles all have per-root README.md files.

## Impact

Readers browsing either Lake root directly see no README or build instructions, and tooling expecting a per-root README flags these two as inconsistent with the other 208 roots.

## Evidence

- `fresh-clone loop over 210 Lake roots` — Only problems/g1-stability-and-zames-falb/lean/G1Odd and .../lean/G1Window are missing README.md (208/210 present).
- `problems/g1-stability-and-zames-falb/lean/README.md:1-30` — Shared formalization notes, proof map and build commands covering both projects.

## Reproduction

```sh
git clone --quiet https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results.git
cd continuable-intelligence-mathematical-results
git checkout --quiet d4a06d49ec8641a3e308f8447216cdc5d2685bb2
for d in $(find problems -name lean-toolchain -printf '%h\n' | sort); do [ -f "$d/README.md" ] || echo "$d"; done
```

## Expected vs actual

| | |
|---|---|
| **Expected** | Each Lake root has a README.md (or a documented pointer to the shared bundle notes), matching the other 208 roots and the repository's per-project formalization-notes practice. |
| **Actual** | G1Odd and G1Window roots have no README.md; only the parent lean/README.md exists. |

## Proposed fix

Add short README.md files in G1Odd and G1Window linking to the shared lean/README.md and stating the build commands, or explicitly document the exception in the problem/lean README.

## Acceptance criteria

- [ ] Both root directories contain README.md files or a documented exception.
- [ ] Root and problem README instructions remain consistent.

## Notes / uncertainty

An earlier repository-structure check recorded this low-severity omission; a fresh check at d4a06d4 confirms exactly 2 of 210 roots are missing README.md and that the shared notes are present.
