# Wave-7 scientific audit (2026-12-26)

Target: `continuable-intelligence/continuable-intelligence-mathematical-results` at
`d4a06d49ec8641a3e308f8447216cdc5d2685bb2`; RNT-LIGHT no net-new issue in this wave.

## Method

Read-only parallel scouts audited late-December priority/literature status, statement
fidelity, and feasible documentation/CI gaps across the newest records. Candidate findings
were cross-checked against primary arXiv/Zenodo/GitHub sources and the existing issue
inventory before drafting. Three candidate complaints were rejected as ambiguous or
normalization false positives: Casas-Alvero wording, PPT-squared citation scope, and a MUB
normalization issue.

No false or vacuous Lean theorem and no new critical mathematical defect were established.

## New validated issues

| Issue | Live | Severity | Record | Finding |
|---|---|---:|---|---|
| ISSUE-103 | [#136](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/issues/136) | medium | `kuramoto-four-cluster-saddle` | Null-basin question and O'Keeffe-only citation omit the 16 December 2026 Huang and O'Keeffe μ0=0 proofs. |
| ISSUE-104 | [#137](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/issues/137) | medium | `e8-classical-bound` | Omits Pokutta's 22 November 2026 Lean proof of the 6104/9240 values and 165/109 ratio. |
| ISSUE-105 | [#138](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/issues/138) | medium | `harmonic-interval-comparable` | Omits `jasonjche/erdos-288` moment separation and Gao–Yuan singleton-classification status. |
| ISSUE-106 | [#139](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/issues/139) | minor | `exact-query-unbalance-five` | Cites an unidentified anonymous note; the primary record is Zenodo DOI 10.5281/zenodo.23509172. |
| ISSUE-107 | [#140](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/issues/140) | minor | `chowla-cosine-doubling` | Omits Jeremy Barreto from the seven-author arXiv:2610.17160 list. |

## PRs

- New issue-fix PRs: [#141](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/pull/141),
  [#142](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/pull/142),
  [#143](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/pull/143),
  [#144](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/pull/144),
  [#145](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/pull/145).
- Updated earlier PRs: #90 (hadwiger links), #101 (binary-rota links), #126 (remove generated
  Python bytecode).

All PRs are docs-only except PR #126, which removes committed bytecode from a docs/CI branch;
no Lean theorem statements were changed.

## Verification

- `scripts/collect_candidates_v2.py`: 23 candidate files, 108 schema-v2 candidates, 0 errors.
- `checks/validate_audit.py`: 108/108 passed.
- `checks/validate_dataset.py`: 45/45 passed.
- `checks/validate_dataset.py --deep --source /Volumes/GitVault/Local/tmp/sota-live`: 54/54 passed.
- Five PR branches: `git diff --check` and changed-file relative-link scan passed; no private
  audit paths or internal issue IDs in diffs.
- Live issue scan: 117 created submissions; no private/internal strings in published bodies.

## Residual gaps

- No local Lean/Lake rebuild for either repository; conclusions remain static/source/CI-log based.
- Full RNT `check_docs.py` requires a Lean/Lake environment and was not run end-to-end.
- `check_citations.py` requires the unavailable `sota-source` mount.
- Broader ISSUE-013 cache-step sweep and remaining ISSUE-034 bare-citation records stay open.
- Existing PRs await maintainer review/merge; generated site data and PDFs remain outside the repo.
