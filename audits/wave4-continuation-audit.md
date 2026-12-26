# Wave-4 continuation audit (2026-12-26)

**Targets:** `continuable-intelligence/continuable-intelligence-mathematical-results` at
`d4a06d49ec8641a3e308f8447216cdc5d2685bb2`; `continuable-intelligence/RNT-LIGHT` at
`db2a296f6ef853bbe250fe3136a0d1a35d7607ba`.
**Mode:** Five read-only feasibility scouts, seven edit-only workers for five new math-results
PRs, one corrective edit worker, and one RNT amendment lane. No new issue candidates or critical
scientific findings were generated in this wave.

## Verdict

- **Five new math-results PRs opened:** `#109`–`#113`, covering ISSUE-057/#82, ISSUE-079/#27,
  ISSUE-053/#79, ISSUE-082/#30, and ISSUE-038/#65. All are docs/config-only and currently report
  `MERGEABLE`.
- **Two existing PRs amended:** PR `#93` adds the removed-Zenodo-record disclosure for the He
  citation (commit `237e60a`); RNT-LIGHT PR `#15` now also addresses RNT-010/#11 and RNT-011/#12
  with refreshed manifest digests and release statistics (commit `96ada2e`).
- No false/vacuous Lean theorem, no new mathematical defect, and no new issue candidate was
  found in this wave.

## New PRs opened

| PR | Branch | Issue | Scope |
|---|---|---|---|
| [#109](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/pull/109) | `fix/dead-lean-lib-globs` | ISSUE-057 / #82 | Add `globs = ["<Name>.+"]` to ten dead `lean_lib` declarations in nine Lakefiles |
| [#110](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/pull/110) | `fix/matrix-moments-witness-link` | ISSUE-079 / #27 (README layer) | Link `CrossRank.exists_four` and distinguish existential types from the explicit witness proof |
| [#111](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/pull/111) | `fix/statement-layout-docs` | ISSUE-053 / #79 (root claim) | Soften the over-general uniform formalization-notes claim in root README |
| [#112](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/pull/112) | `fix/harmonic-supersession-links` | ISSUE-082 / #30 (record level) | Add reciprocal/companion links for harmonic interval records and quadratic pencils |
| [#113](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/pull/113) | `fix/catalogue-summary-missing-theorems` | ISSUE-038 / #65 (10 of 11) | Add missing main theorem clauses to ten root catalogue summaries; borcea excluded due to open PR #91 |

## Existing PR updates

- **PR #93 (ISSUE-064):** both files now disclose that the Zenodo record for He's 10 December
  posting was removed on 18 December 2026 while the Synapse page remains available. Commit
  `237e60a`; PR body updated.
- **RNT-LIGHT PR #15:** adds RNT-010 oracle-scope qualification (mirrored in `check_docs.py`'s
  expected string) and RNT-011 orientation-helper canary wording, refreshes the two
  `docs/TECHNICAL_VALIDATION.md` digests and `scripts/check_docs.py` digest in the manifest,
  updates `generated_at`, and regenerates release statistics. Commit `96ada2e`; PR body updated
  to cover #11 and #12.

## Feasibility scouting outcomes (not all opened this wave)

- **Safe and feasible, deferred:** ISSUE-044 (25 lakefiles + 25 manifests pinned from `v4.33.1`
  to Mathlib commit `0df444a360eaa60ab8c11dca51a86af692955474`); a 50-file mechanical PR with
  statically identical resolution. ISSUE-055's narrow scheduled lychee workflow.
  ISSUE-071's ten-record shared-Lean disclosure notes. ISSUE-013's 57-README cache-step update.
  ISSUE-034's zero-link citation conversions.
- **Blocked/unsafe now:** ISSUE-031 (concurrency policy redesign depends on ISSUE-005/056);
  ISSUE-058 remainder must wait for #107 merge; ISSUE-072 remainder waits for #91; RNT-002,
  RNT-004, and RNT-009 interact with the manifest/digest regions of open PR #15; RNT-005 needs a
  generated hashed dependency lock and maintainer sign-off; RNT-011's real discriminating
  mutant requires source/artifact regeneration beyond a docs PR.
- **Unchanged scope boundaries:** generated site catalogue (`results.js`), PDFs/GUIDE files,
  and live site headers remain outside this repository.

## Verification performed

- Math PR branches: `git diff --check`; all nine TOML files parse and every new glob resolves to
  a non-empty module subtree (10 globs total); `CrossRank.exists_four` exists at
  `Sanity.lean:168`; all relative companion links resolve; root README changes are confined to
  the intended lines and leave borcea untouched.
- RNT amendment: `scripts/generate_stats.py --write` and `--check` PASS; `check_provenance.py`
  PASS; fast `check_docs` validations PASS (14 local links); `test_provenance.py` and
  `test_release_integrity.py` 24/24 PASS; `git diff --check` PASS. Full `check_docs.py` was not
  completed because it invokes `lake env lean` in an unbuilt checkout.
- No local Lean kernel rebuild was performed for either repository.
