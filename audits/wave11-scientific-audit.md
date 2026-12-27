# Wave-11 scientific audit and local Lean/Lake rebuild (2026-12-26/27)

Targets:

- `continuable-intelligence/continuable-intelligence-mathematical-results` at
  `d4a06d49ec8641a3e308f8447216cdc5d2685bb2` (2026-12-24).
- `continuable-intelligence/RNT-LIGHT` at
  `db2a296f6ef853bbe250fe3136a0d1a35d7607ba`.

## Method

- Four read-only scouts ran in parallel:
  - `MathPriorityWave11`: live primary-source priority/literature review across
    uncovered high-risk math records (arXiv, Zenodo, MathDB, GitHub, DOI
    metadata).
  - `MathStatementWave11`: README/Lean-README vs `Statement`/`Main`
    statement-fidelity audit of seven complex/nested records.
  - `MathVacuumWave11`: definition-level vacuity/domain/arithmetic audit of 25
    representative records.
  - `RNTSciWave11`: RNT-LIGHT README, Lean, artifacts, provenance, prior-art and
    checker audit.
- Every net-new candidate was checked against the target files, primary
  metadata, and the existing issue inventory (duplicate check). Two medium math
  priority issues and one minor RNT-LIGHT provenance issue were confirmed.
- Local Lean/Lake rebuild: installed Lean 4.33.1 and 4.21.0-rc3 on the fast
  internal disk (LaCie external-volume small-file latency made the original
  toolchain/cache ~100× slower); cloned Mathlib and dependencies, fetched the
  Mathlib cache for both toolchains, and copied the built dependency trees to
  a fast local cache. RNT-LIGHT was built locally; math-results was launched
  through a bounded `lake build` runner over all 210 Lake roots, with heavy
  modules isolated for sequential handling.

## New validated issues

| Issue | Live | Severity | Target | Finding |
|---|---|---:|---|---|
| ISSUE-132 | [#180](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/issues/180) | medium | `power-domination-reconstruction` | README line 3 says the record “settles” Bjorkman et al. and the catalogue says “settling”; omits MJ Kang's earlier public MathDB draft 353203 (`mathdb:2611.00034v1`, submitted 4 Nov 2026; PDF 3 Nov) stating the same TAR-uniqueness theorem and labelled core. The draft is unrefereed/AI-assisted and disclaims priority; the record should cite and qualify it. |
| ISSUE-133 | [#181](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/issues/181) | medium | `seidel-volume-sampling` | README line 3 says the all-spectra `R(4,2)` inequality “is added here” and credits only Holden; The Blank Beyond, Zenodo DOI `10.5281/zenodo.24876046` (published 28 Nov 2026; first GitHub commit 28 Nov), Theorem 1.1 proves `inf x2/y2 = (3+√5)/6` for all positive four-spectra, 13 days before the record's first commit (11 Dec). The record retains its equality characterization for every `k` and `n-2` distinct-spectrum results. |
| RNT-016 | [#19](https://github.com/continuable-intelligence/RNT-LIGHT/issues/19) | minor | RNT-LIGHT | README line 352 is a Machine-checked response-algebra claim row naming seven declarations; no corresponding claim exists in `artifacts/provenance-manifest-v2.json` (eight hardcoded claim ids), and `check_docs.py`/`check_provenance.py` do not cross-check README rows against manifest claims. Lean theorems and axiom guards are present; this is a traceability gap. |

Duplicate checks:

- No existing math issue mentions Kang/MathDB or The Blank Beyond for these
  records; the records appeared only in cross-cutting ISSUE-013/044/071 items.
- RNT-016 is distinct from RNT-002 (response-jet executable claim), RNT-004
  (per-claim validation command), and RNT-014 (star-radial anchor-set
  divergence).

## No-issue verdicts and rejected candidates

- `MathStatementWave11`: no net-new high-confidence statement-fidelity defect
  in the seven priority records. Four borderline compression items (Hadwiger
  α≤2 prefix, Lieb–Thirring μ>0 summary, MUB field corollary wording,
  harmonic-valence explicit-member qualification) were examined and rejected as
  true/ambiguous rather than false claims.
- `MathVacuumWave11`: 25 representative records audited at definition level; no
  net-new high-confidence vacuity, domain, arithmetic, or normalization defect.
- `RNTSciWave11`: checked the three-branch response table, dimension ledger,
  Schur/observable definitions, A7 multiplication/cohomology, axiom guards,
  Lean/Mathlib pins, star artifact bindings, and live PRIOR_ART citations; all
  clean or already covered, except RNT-016 and existing RNT-010/011/012/015.
- `MathPriorityWave11`: 20 additional records checked with no net-new finding
  (including zero-diagonal-two-paving, triangular-two-paving,
  qubit-mub-incompatibility, subsampled-gaussian-privacy, nuclear-bias-dimension,
  tree-cover-degeneracy, lipsdp-exactness, sector-two-by-two-constant,
  hamiltonian-cayley-p-times-two, arborescence-packing-distances,
  real-complex-output-feedback, orthonormal-bases-spark,
  orthonormal-bases-dimensions, wigner-dilation-bounds, volume-sampling-gap,
  two-column-equality, qubit-ppt-no-symmetric-extension, three-position-memory,
  big-match-two-horizons, posterior-compression-regret,
  positive-realization-order).
- No false/vacuous Lean theorem or critical mathematical defect was confirmed.

## PRs

- [#152](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/pull/152)
  updated (`e18c967`) with the power-domination README/root-summary priority
  correction addressing #180.
- [#168](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/pull/168)
  updated (`343851f`) with the seidel-volume-sampling README/root-summary
  priority correction addressing #181.
- Both remain `MERGEABLE`; RNT-LIGHT [#15](https://github.com/continuable-intelligence/RNT-LIGHT/pull/15)
  remains open. RNT-016 needs coordinated manifest/checker/hash changes and was
  submitted without a conflicting new PR.

## Local Lean/Lake rebuild

- Toolchains: Lean `leanprover/lean4:v4.33.1` and
  `leanprover/lean4:v4.21.0-rc3`, installed under a fast internal elan home.
- Dependencies: all 210 math Lake roots pin the same nine packages and
  `mathlib` rev `0df444a360eaa60ab8c11dca51a86af692955474` (Lean 4.33.1);
  RNT-LIGHT pins Mathlib `48cebe313b2cc4203ff3f01ccaa171dc6197a528` (Lean
  4.21.0-rc3).
- Cache: Mathlib cache fetch completed (8,690 math files; 6,793 RNT files) and
  was unpacked on fast storage. `LEAN_IMPORT_WORKERS=8` reduced the Mathlib
  import probe from ~10.3s to ~4.6s; B3's 9 modules built locally in 135.8s
  with the shared internal cache.
- RNT-LIGHT: `lake build` completed successfully (2,678 jobs, 76.4s after the
  first partial run). Full `scripts/check_docs.py` passed (14 external links),
  `scripts/check_provenance.py` passed (7 workstreams, 8 claims, novelty gate
  open), `scripts/generate_stats.py --check` passed, and
  `tests/reference/test_provenance.py` + `test_release_integrity.py` passed
  (24/24).
- Math-results: comprehensive runner launched for all 202 non-heavy Lake roots
  with two workers, a one-large-project memory gate, 1,800s per-project
  timeout, and `LEAN_IMPORT_WORKERS=8`; heavy roots (ExactGapFamilyTwo,
  ExactUnbalanceEight, exact-query-unbalance-seven/eight, G1Window,
  binary-rota, borcea, G1 heavy variants) are isolated for sequential handling.
  At the 2026-12-27T02:13Z report snapshot, 74/202 normal projects had completed
  with 74/74 successes (no failures); the supervised resume-aware
  `lean-rebuild-all` service is continuing through the remaining 128 normal
  roots and will then process the eight heavy roots sequentially. Per-project
  records are in
  `/Volumes/GitVault/Local/caches/lean-rebuild-results.jsonl`; logs are in
  `/Volumes/GitVault/Local/caches/lean-rebuild-logs/`.

## Verification

- `submit_issues.py --preflight` → 2 math + 1 RNT ready; live create returned
  #180, #181 and RNT #19.
- Issue-body sanitization: no private paths/internal IDs in live bodies.
- PR branch `git diff --check` and link checks passed; GitHub reports #152/#168
  `MERGEABLE`.
- Audit repo gates and local rebuild final counts are recorded after the last
  edits in the closing verification run.

## Follow-up priority/statement pass (2026-12-27)

A second priority/statement pass added four validated math issues and one new
PR; all four issues were submitted live and the affected open PRs were updated:

| Issue | Live | Severity | Finding |
|---|---|---:|---|
| ISSUE-134 | https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/issues/182 | medium | `zaremba-two-seven-family` omits Wang's Hexagon `2612.03262v1` (17 December 2026) and the public `inazuma-7` repository (20 December 2026) for powers-of-seven partial-quotient bounds. |
| ISSUE-135 | https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/issues/183 | minor | `switched-observability-conjecture` says Engelaar has no example against the extended-range "if" direction, but Example 5.4.3 already contradicts it via its observable scalar tail. |
| ISSUE-136 | https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/issues/184 | minor | `switched-minimal-realization` and `switched-minimal-generic` omit that Hossain-Trenn Example 19 asserts minimality for `tau_1 != k*pi/2`, which their calculations and Lean declarations contradict. |
| ISSUE-137 | https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/issues/185 | minor | `zaremba-bound-five-powers-of-seven` omits the earlier public `inazuma-7` computational claim through odd part 99, citing Wang only through 73. |

- PR fixes: updated #90 (`21201db`), #153 (`a0f376d`), #166 (`2d2cdb2`), and opened
  #186 (`a40430f`) for the switched-minimal disclosure; all reported
  `MERGEABLE`.
- A statement-fidelity control slice covering 15 switched/system and
  numeric/certificate records found no net-new high-confidence statement
  defect.
