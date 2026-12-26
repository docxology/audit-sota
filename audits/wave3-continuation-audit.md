# Wave-3 continuation audit (2026-12-26)

**Targets:** `continuable-intelligence/continuable-intelligence-mathematical-results` at
`d4a06d49ec8641a3e308f8447216cdc5d2685bb2`; `continuable-intelligence/RNT-LIGHT` at
`db2a296f6ef853bbe250fe3136a0d1a35d7607ba`.
**Mode:** workflowz pools: four read-only scope items, three adversarial PR review items, and ten
edit-only prep items plus two corrective items. No new issue candidates were generated in this
wave; the work was adversarial review of the open PR set and opening/documenting feasible fixes.

## Verdict

- **15 open PRs were adversarially reviewed.** Two math PRs needed follow-up corrections, one RNT
  PR was failing provenance/statistics gates, and one RNT PR branch had conflicting fork history.
  - **PR #89 (coprime/Majchrzak)**: clarified that Majchrzak's `4 <= r <= 10` is the complete-covering
    range and not a bound on `r` for the theorem; distinguished general 7-vs-8 counterexamples from
    complete-covering counterexamples. Corrected in follow-up commit `b4f7442`.
  - **PR #90 (Hadwiger/Zaremba)**: distinguished the conditional checked-implication chain in
    Theorem 7(c) from the single-scale paper-chained remark after Theorem 7, removed the overstated
    "independent reproof" attribution, fixed the "one passage outside Lean" wording, and updated the
    Lean README Theorem 7 and Theorem 9 rows. Corrected in follow-up commit `16dbcc0`.
  - **RNT PR #14**: closed as superseded (stale digests, dirty/diverged fork history). Replaced by
    **PR #15** on a fresh branch based on target `db2a296`, with README badge fix, release-gate
    wording fix, governance docs, manifest digest refresh, `generated_at` refresh, and regenerated
    release statistics.
- **Eight new math-results PRs opened** (`#101`–`#108`) and **one new RNT-LIGHT PR** (`#15`).
  All currently report `MERGEABLE`.
- No new critical/scientific finding or false theorem was identified in this wave.

## New PRs opened

| PR | Branch | Issue(s) | Scope |
|---|---|---|---|
| [#101](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/pull/101) | `fix/binary-rota-lean-claim` | ISSUE-074 / #22 | Qualify binary-rota README Lean claim |
| [#102](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/pull/102) | `fix/thrackle-state-of-question` | ISSUE-077 / #25 | Update thrackle state of question with Filkovic bounds |
| [#103](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/pull/103) | `fix/root-readme-proof-links` | ISSUE-041 / #68 | Link headline Lean theorems in three record READMEs |
| [#104](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/pull/104) | `fix/g1-per-root-readmes` | ISSUE-040 / #67 | Add per-root READMEs for G1Odd and G1Window |
| [#105](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/pull/105) | `fix/unitary-arxiv-version-pin` | ISSUE-036 / #64 (partial) | Label unitary v4 Problem 7.4 reference historical |
| [#106](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/pull/106) | `fix/readme-pinned-verification` | ISSUE-039 / #66 | Pin local verification command to cited commit |
| [#107](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/pull/107) | `fix/workflow-prune-dead-g1` | ISSUE-058 / #83 (partial) | Remove dead G1 workflow conditions and keys |
| [#108](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/pull/108) | `fix/statement-footer-witness-links` | ISSUE-072 / #20 (partial) | Qualify existential links and add witness links |
| [#15](https://github.com/continuable-intelligence/RNT-LIGHT/pull/15) | `fix/rnt-docs-digests` | RNT-001/#1, RNT-008/#8, RNT-009/#9 partial, RNT-012/#13 | Docs/governance fixes plus digest refresh |

## Review findings and residual notes

- Review of PRs #87, #88, #91–#100 found them accurate within their stated Markdown scope; PDFs and
  generated site data remain outside the target repository.
- PR #93 has a non-blocking note that the cited Zenodo DOI is tombstoned (HTTP 410 after removal on
  18 December 2026); a parenthetical disclosure would be a useful follow-up.
- PR #94 adds a private-advisory reporting path, but GitHub Private Vulnerability Reporting is
  disabled on the target repository; repository administrators must enable it for that channel to
  work. The PR already includes a public-issue fallback.
- Partial-scope PRs: #105 leaves the golomb arXiv pin for after #87; #107 leaves timeout-policy and
  duplicate ExactUnbalanceEight keys untouched; #108 covers four conflict-free records and leaves
  prescribed-rates-range for after #91; RNT #15 refreshes `generated_at` but does not add a
  provenance check for timestamp semantics (RNT-009 remains partially open).

## Verification performed

- Math PR branches: per-worktree `git diff --check`, markdown local-link and `#Lnnn` anchor
  validation across all changed READMEs (all checked anchors valid), workflow YAML parsed with
  `yq -e`, and no stray/private markers in added lines.
- RNT branch: `python3 scripts/generate_stats.py --check` PASS; `python3 scripts/check_provenance.py`
  PASS; `tests/reference/test_provenance.py` 16/16 OK; `tests/reference/test_release_integrity.py`
  8/8 OK; fast `check_docs` validations (sections, claim ledger, public language, required content,
  prior art, local links, stats check) PASS. Full `check_docs.py` was not completed because
  `compile_readme_example` invokes `lake env lean` in an unbuilt checkout.
- No local Lean kernel rebuild was performed for either repository; conclusions remain static/CI-log
  and document-level checks.
- GitHub Actions on fork PRs report no check-runs (awaiting maintainer workflow approval on some
  branches); all open PRs inspected were `MERGEABLE`.
