---
id: ISSUE-013
title: "Fifty-seven problem/Lean READMEs and 44 site commands omit the required `lake exe cache get` build step"
severity: medium
priority: P2
category: docs
labels: ["documentation", "build-instructions", "lean"]
confidence: high
submit_ready: true
affected: ["README.md:464-471", "sources/site/assets/papers.js (44 command fields without cache get; 158 include it)", "problems/affine-recovery-gap/README.md", "problems/arborescence-exchange-distances/README.md", "problems/atomic-dual-ternary-sextics/README.md", "problems/bcmp-k10-reset-uniformisation/lean/README.md", "problems/bcmp-k11-landing-ambiguity/lean/README.md", "problems/bcmp-k12-segment-coherence/lean/README.md", "problems/bcmp-k3-theorem-r/lean/README.md", "problems/bcmp-k8-residual-index/lean/README.md", "problems/big-match-two-horizons/README.md", "problems/binary-tree-minors-in-bipartite-doubles/README.md", "problems/cell-gramian-output-control/README.md", "problems/chebyshev-center-location/README.md", "problems/chebyshev-center-regularization/lean/README.md", "problems/chromatic-memory-borel-games/README.md", "problems/coatom-fiber-certificates/README.md", "problems/common-compact-support/README.md", "problems/direct-lifts-of-flow-moves/README.md", "problems/divisible-cptp-intrinsic-time/lean/README.md", "problems/dominated-competitive-spectral-radius/README.md", "problems/equiangular-seventh-triangle-free/lean/README.md", "problems/evolution-dilations/README.md", "problems/exact-detours/README.md", "problems/exact-mass-closure/README.md", "problems/fixed-signal-realization/README.md", "problems/frozen-semigroup-products/README.md", "problems/guarded-forest-certificates/README.md", "problems/harmonic-valence-quadratic-pencils/lean/ColumnTwoPencil/README.md", "problems/harmonic-valence-quadratic-pencils/lean/LundbergFamilyCap/README.md", "problems/isoholonomic-exact-minimum/README.md", "problems/low-rank-kalman-bucy/README.md", "problems/metzler-reachable-reduction/README.md", "problems/oja-subspace-tracking/README.md", "problems/order-convexity-of-exact-masses/README.md", "problems/passive-projection-products/README.md", "problems/pointwise-noise-multipliers/lean/README.md", "problems/positive-polynomial-adiabatic-reductions/README.md", "problems/positive-realization-order/README.md", "problems/posterior-compression-regret/README.md", "problems/power-domination-reconstruction/README.md", "problems/prescribed-unobservable-kernel/README.md", "problems/projected-competitive-spectral-radius/README.md", "problems/psd-tar-hamilton-cycle/README.md", "problems/reachable-predecessors/README.md", "problems/scalar-target-sdp/README.md", "problems/sharp-sdp-regularizer/README.md", "problems/small-noise-recovery/README.md", "problems/sparse-moment-extensions/README.md", "problems/switched-observability-conjecture/lean/README.md", "problems/three-position-memory/README.md", "problems/token-sliding-distances/README.md", "problems/two-moves-on-bipartite-polytopes/README.md", "problems/vertex-cover-reconfiguration-kernel/README.md", "problems/vicinal-prefix-counting/README.md", "problems/volume-sampling-gap/README.md", "problems/wigner-dilation-bounds/README.md", "problems/word-hankel-rank-one/README.md", "problems/zames-falb-two-frequencies/lean/README.md"]
source_finding_ids: []
source_candidate_ids: ["FRESH-LEAN-CI-08", "FRESH-CATALOGUE-DOCS-03"]
---

## Summary

The root README defines the build recipe as `lake exe cache get` then `lake build` and says to run the same commands for any result. Across 44 of 202 root record READMEs (18 under '## Check the proof', 8 under '## Build', 18 under other headings/tail prose) and 13 additional nested lean/subproject READMEs, the build block runs only `lake build`. The generated site papers.js has 44 commands without cache get (158 include it). This includes token-sliding-distances, the very example used in the root README.

## Impact

A reader following a record README from a fresh clone runs lake build without precompiled Mathlib, forcing a long source build of Mathlib that can exhaust laptop time/memory or fail offline, contrary to the documented root build path and inconsistent across the catalogue.

## Evidence

- `README.md:464-471` — Root example: git clone ...; cd .../problems/token-sliding-distances/lean; lake exe cache get; lake build. Text: 'The cache command downloads precompiled mathlib files. To build another result, run the same Lake commands in its lean/ directory.'
- `fresh-clone scan of problems/**/README.md` — 417 READMEs contain lake build; 57 contain lake build and never cache get: 44 root record READMEs plus 13 nested lean/subproject READMEs (listed in affected).
- `fresh-clone heading breakdown of the 44 root record READMEs` — 18 use '## Check the proof', 8 use '## Build' (three-position-memory, token-sliding-distances, two-moves-on-bipartite-polytopes, vertex-cover-reconfiguration-kernel, vicinal-prefix-counting, volume-sampling-gap, wigner-dilation-bounds, word-hankel-rank-one), and 18 place the build block under other headings or closing prose.
- `problems/token-sliding-distances/README.md:27-34` — Build block is only `cd lean` / `lake build`; no cache get, while the root README example uses token-sliding-distances with cache get.
- `https://sotaresearch.org/assets/papers.js` — 202 command fields: 44 have 'lake build' without 'cache get'; 158 include 'cache get'.
- `problems/affine-recovery-gap/lean/README.md:14-15` — Prose notes 'Running `lake exe cache get` before the build can download available precompiled Mathlib files', confirming the step is expected but omitted from the record-level command shown to readers.

## Reproduction

```sh
git clone https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results.git
cd continuable-intelligence-mathematical-results
grep -L 'cache get' problems/*/README.md | wc -l
python3 - <<'PY'
from pathlib import Path
hits = [p for p in Path('problems').rglob('README.md') if 'lake build' in p.read_text() and 'cache get' not in p.read_text()]
print(len(hits), sum(1 for p in hits if p.parent.parent == Path('problems')), sum(1 for p in hits if p.parent.parent != Path('problems')))
PY
curl -sSL https://sotaresearch.org/assets/papers.js | python3 -c "import re,sys; c=re.findall(r'command\"\s*:\s*\"([^\"]*)\"', sys.stdin.read()); print(len(c), sum(1 for x in c if 'lake build' in x and 'cache get' not in x), sum(1 for x in c if 'cache get' in x))"
```

## Expected vs actual

| | |
|---|---|
| **Expected** | Every record README build recipe and the site command includes `lake exe cache get` before `lake build` (or explicitly states it is optional and when network is required), matching the root README. |
| **Actual** | 57 README files (44 root records plus 13 nested Lean/subproject READMEs) and 44 papers.js command fields instruct readers to run `lake build` alone; token-sliding-distances contradicts the root example. |

## Proposed fix

Insert `lake exe cache get` before `lake build` in the 57 READMEs and regenerate the 44 papers.js command fields from the same template; add a test checking all 202 record commands contain `cache get` or an explicit opt-out.

## Acceptance criteria

- [ ] All 202 record README shell blocks and papers.js commands include `lake exe cache get` before `lake build` (or an explicit documented opt-out).
- [ ] The root example and token-sliding-distances record agree.
- [ ] A scan of problems/**/README.md and papers.js reports zero missing cache-get steps.

## Notes / uncertainty

Consolidates the missing-cache-step reports from the catalogue and Lean-CI audits. Correction to the earlier catalogue-docs evidence: it said 36 use '## Check the proof'; fresh scan finds 18 '## Check the proof', 8 '## Build', 18 other headings/prose. The affected list preserves both source lists: 44 root records plus 13 nested READMEs = 57 files. Site papers.js count verified 44/158.
