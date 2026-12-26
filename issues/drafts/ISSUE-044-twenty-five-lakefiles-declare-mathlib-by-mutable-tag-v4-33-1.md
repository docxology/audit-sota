---
id: ISSUE-044
title: "Twenty-five lakefiles declare Mathlib by mutable tag v4.33.1 instead of its pinned commit"
severity: minor
priority: P3
category: metadata
labels: ["lean", "metadata", "pinning", "workflow"]
confidence: high
submit_ready: true
affected: ["problems/big-match-two-horizons/lean/lakefile.toml:14", "problems/cell-gramian-output-control/lean/lakefile.toml:15", "problems/chromatic-memory-borel-games/lean/lakefile.toml:14", "problems/common-compact-support/lean/lakefile.toml:14", "problems/direct-lifts-of-flow-moves/lean/lakefile.toml:14", "problems/dominated-competitive-spectral-radius/lean/lakefile.toml:15", "problems/evolution-dilations/lean/lakefile.toml:14", "problems/fixed-signal-realization/lean/lakefile.toml:14", "problems/frozen-semigroup-products/lean/lakefile.toml:14", "problems/guarded-forest-certificates/lean/lakefile.toml:14", "problems/isoholonomic-exact-minimum/lean/lakefile.lean:12", "problems/low-rank-kalman-bucy/lean/lakefile.toml:15", "problems/metzler-reachable-reduction/lean/lakefile.toml:14", "problems/oja-subspace-tracking/lean/lakefile.toml:15", "problems/passive-projection-products/lean/lakefile.toml:14", "problems/positive-realization-order/lean/lakefile.toml:14", "problems/posterior-compression-regret/lean/lakefile.toml:14", "problems/power-domination-reconstruction/lean/lakefile.toml:14", "problems/prescribed-unobservable-kernel/lean/lakefile.toml:14", "problems/projected-competitive-spectral-radius/lean/lakefile.toml:15", "problems/psd-tar-hamilton-cycle/lean/lakefile.toml:14", "problems/reachable-predecessors/lean/lakefile.toml:14", "problems/three-position-memory/lean/lakefile.toml:14", "problems/volume-sampling-gap/lean/lakefile.toml:14", "problems/word-hankel-rank-one/lean/lakefile.toml:14"]
source_finding_ids: ["LV-13", "GH-15"]
source_candidate_ids: ["FRESH-LEAN-CI-09"]
---

## Summary

24 lakefile.toml files and one lakefile.lean declare the Mathlib requirement with the mutable tag `rev = "v4.33.1"`; the other 185 lakefiles and all 210 lake-manifest.json files pin commit 0df444a360eaa60ab8c11dca51a86af692955474. The tag currently resolves to that commit, so existing builds are pinned via the manifest, but a lake update or regenerated manifest can drift if the tag moves, and the repository does not uniformly pin the revision it claims.

## Impact

A mutable tag in a require declaration undermines reproducible builds if manifests are regenerated or `lake update` is run, and masks inconsistency with the stated pinned-revision policy. Readers and verifiers relying on the exact commit get mixed signals between lakefile and manifest.

## Evidence

- `problems/big-match-two-horizons/lean/lakefile.toml:14` — rev = "v4.33.1".
- `problems/isoholonomic-exact-minimum/lean/lakefile.lean:12` — require "leanprover-community" / "mathlib" @ git "v4.33.1".
- `problems/big-match-two-horizons/lean/lake-manifest.json` — mathlib rev = 0df444a360eaa60ab8c11dca51a86af692955474; inputRev = v4.33.1.
- `repository scan at d4a06d4 of 210 lakefiles and 210 lake-manifest.json` — 25 lakefiles contain v4.33.1 (24 TOML + isoholonomic lakefile.lean); 185 lakefiles contain 0df444a...; all 210 manifests contain 0df444a....

## Reproduction

git clone https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results.git sota-verify
cd sota-verify
git checkout --detach d4a06d4
grep -rn 'v4\.33\.1' problems --include='lakefile.*' | grep -v lean-toolchain | wc -l
grep -rn 'v4\.33\.1' problems --include='lakefile.*' | grep -v lean-toolchain
grep -rl '0df444a360eaa60ab8c11dca51a86af692955474' problems --include='lakefile.*' | wc -l
find problems -name lake-manifest.json | wc -l

## Expected vs actual

| | |
|---|---|
| **Expected** | Every lakefile names the same immutable Mathlib commit as its manifest, matching the repository's pinned-revision statement. |
| **Actual** | 25 lakefiles use the mutable tag v4.33.1; the commit appears only separately in the manifest, so lakefile and manifest pinning differ. |

## Proposed fix

Replace `rev = "v4.33.1"` with `rev = "0df444a360eaa60ab8c11dca51a86af692955474"` in the 24 TOML lakefiles and replace the `@ git "v4.33.1"` tag in isoholonomic-exact-minimum/lean/lakefile.lean so all 210 lakefiles pin the commit directly.

## Acceptance criteria

- [ ] No lakefile requires Mathlib by tag; all 210 require declarations reference the same commit as lake-manifest.json.
- [ ] lake build remains green with the existing manifests.

## Notes / uncertainty

Uniform pinning holds at the manifest/toolchain level but not at the lakefile require level. Current CI uses the manifest rev, so there is no observed current build mismatch.
