# Wave-8 scientific audit (2026-12-26)

Target: `continuable-intelligence/continuable-intelligence-mathematical-results` at
`d4a06d49ec8641a3e308f8447216cdc5d2685bb2`; RNT-LIGHT at `db2a296`.

## Method

- Priority/literature scout revisited records dated December 2026 or with recent
  preprints, excluding the 16 wave-5–7 slugs; checked primary sources and existing issue
  inventory.
- Statement-risk scout read all 16 recent records end-to-end (README plus statement and
  definition files) and independently re-derived constants and boundary cases.
- Feasibility review checked the remaining unaddressed live issues, open PR overlap, and
  RNT-LIGHT provenance/CI residues.

No new mathematical statement defect or false/vacuous Lean theorem was confirmed by the
statement-risk scout. Five net-new attribution/literature issues were confirmed.

## New validated issues

| Issue | Live | Severity | Record | Finding |
|---|---|---:|---|---|
| ISSUE-108 | [#146](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/issues/146) | medium | `pentablock-rational-dilation` | Omits Pal–Tomar arXiv:2612.14194v1 (9 December 2026), which independently establishes failure of rational dilation on the hexablock and pentablock; the record is dated 4 December 2026, so the issue is stale literature framing, not a priority overclaim. |
| ISSUE-109 | [#147](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/issues/147) | medium | `harmonic-interval-value-two` | Calls singleton finiteness “the next question”, omitting Gao–Yuan v0.3.0 Lean finiteness (22 Dec) and v0.4.0/v0.5.0 complete classification (25 Dec). |
| ISSUE-110 | [#148](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/issues/148) | medium | `harmonic-interval-region` | Omits Gao–Yuan complete classification, which makes the value-one list exact with bound `b < 10,000,000` and empties the `log b > 10^1000` branch. |
| ISSUE-111 | [#149](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/issues/149) | medium | `harmonic-interval-second-floor` | Calls singleton finiteness “the next question”, omitting Gao–Yuan finiteness and complete classification. |
| ISSUE-112 | [#150](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/issues/150) | minor | `harmonic-interval-unit-fraction` | Omits Gao–Yuan singleton finiteness and value-one classification from its literature discussion; expands the existing literature scope. |

The statement-risk scout confirmed no new mathematical statement defect across the 16
recent records. Several candidate complaints were rejected as already covered or not
contradictory (e.g. `tetrablock-parrott-four-by-four` already cites the December Pal–Tomar
and Gupta–Mandal–Pal–Paul examples).

## PR updates and new PR

- Updated PR [#108](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/pull/108)
  for ISSUE-108/#146 (pentablock README and Lean notes).
- Updated PR [#112](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/pull/112)
  for ISSUE-111/#149 and ISSUE-112/#150 (second-floor and unit-fraction records).
- Opened PR [#151](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/pull/151)
  for ISSUE-109/#147 and ISSUE-110/#148 (value-two and region records).
- Updated PR [#90](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/pull/90)
  and PR [#101](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/pull/101)
  for ISSUE-094/#117 (Sadhu `t ≤ 42` connected matching) and ISSUE-097/#120 (Petkov
  partial rank-five result and Correia companion).
- Updated RNT-LIGHT PR [#15](https://github.com/continuable-intelligence/RNT-LIGHT/pull/15)
  with ISSUE-004/#4 (per-claim validation builds `RNTTest`) and ISSUE-005/#5 (pinned CI
  actions/runner/elan SHA-256 and hash-pinned lint requirements). Local RNT checks:
  `generate_stats.py --check`, `check_provenance.py`, fast `check_docs`, `pip install
  --dry-run --require-hashes`, and 24 provenance/release-integrity tests pass.

Docs-only changes in math-results; RNT changes are docs/CI/provenance with no theorem edits.
No new Lean rebuild was possible locally (RNT toolchain v4.21.0-rc3 is absent; no `.lake`
cache).

## Verification

- `scripts/collect_candidates_v2.py`: `files=23 all=108 errors=0`.
- `checks/validate_audit.py`: 108/108 passed.
- `checks/validate_dataset.py`: 45/45 passed.
- `checks/validate_dataset.py --deep --source /Volumes/GitVault/Local/tmp/sota-live`:
  54/54 passed.
- RNT: `generate_stats.py --write`/`--check`, `check_provenance.py`, fast
  `check_docs`, and 24 provenance/release-integrity tests passed.
- Target PR diffs: `git diff --check`, changed-file relative-link scan, and live issue-body
  sanitization passed.

## Residual gaps

- RNT-014/#17 (README claim-ledger vs manifest theorem anchor sets) and RNT-015/#18
  (vacuous ratio gate at exact-zero denom) remain unfixed; both need coordinated
  manifest/schema/artifact changes.
- Site issues ISSUE-066/#14, ISSUE-080/#28, ISSUE-081/#29, ISSUE-085/#33, ISSUE-087/#35
  target `sotaresearch.org` assets, which are not present in either audited source repo.
- Broader ISSUE-013 cache-step and ISSUE-034 bare-citation sweeps remain open.
- Generated site data/PDFs remain outside the repository; PRs update Markdown sources.
