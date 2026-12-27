# Wave-19 new-commit and critical scientific audit (2026-12-27)

## Target

- `continuable-intelligence/continuable-intelligence-mathematical-results` commit
  `a6b1f8cfe97bb707b97c97eb2218d51ff49586b2`, parent `4ccbec3c3a2cd9d9ef536eb9841662b2ff3b2842`.
- New commit changes `README.md`, adds `CORRECTIONS.md`, and regenerates all 202
  `problems/*/GUIDE.pdf`; it does not change research-note PDFs, Lean sources,
  Lakefiles, or workflow files. It also incorporates the four previously merged
  contribution PRs (#85, #103, #104, #128).

## Scope and method

Seven parallel read-only slices were dispatched:

1. New-commit metadata/README/CORRECTIONS/verification claims.
2. GUIDE-claim audit A–M (109 records) and GUIDE-claim audit N–Z (93 records).
3. High-risk critical audit A (five priority/FOM records).
4. High-risk critical audit B (five combinatorial/quantum/control records).
5. RNT-LIGHT current-head provenance/scientific audit.
6. Open-PR surface and obsolete/missing-commit audit.

All candidates were then independently validated against target lines, Lean
declarations, note PDFs, git history, CI metadata, and the existing 212-issue
manifest. No target edits were made by the read-only slices.

## Findings

### New commit changes

- All 202 extracted GUIDE texts contain the new sentence
  `Verification. The accompanying formal proof has been verified by the Lean
  kernel...`; no old `independent audit` wording remains. All 202 retain the
  standard axiom assertion.
- Commit scope, contributor-change accounting (8 README files / 6 records),
  PR/issue/CI credits, merge commit references, and verification-run credits
  are accurate.
- **ISSUE-001 (GitHub #1)** guide-wording defect is substantively addressed;
  GitHub issue #1 is closed/completed.
- **ISSUE-002 (GitHub #2)** autonomy disclosure is addressed by the new
  README team-role and internal-check paragraphs; GitHub issue #2 is
  closed/completed (model implementation details remain private by maintainer
  explanation).
- **ISSUE-005 / ISSUE-006** remain resolved by the `d4a06d4` full successful
  build; current run `52170382714` at `a6b1f8c` is success and the live badge
  is passing.
- Persisting **duplicate/existing** findings, not net-new issues:
  - **ISSUE-004 (GitHub #4)** 21 December withdrawal omission remains.
  - **ISSUE-007 (GitHub #5)** release-log/CI process gating remains open.
  - **ISSUE-008 (GitHub #6)** per-project axiom/sorry/native_decide gate
    remains absent from `.github/workflows/lean.yml`.
  - **ISSUE-016 (GitHub #44)** 27 November pre-repository archive/verification
    provenance remains unsubstantiated and is repeated in `CORRECTIONS.md`.
- GUIDE corpus A–M and N–Z: no net-new major/critical scientific error,
  vacuity, false theorem/scope claim, or false Lean-verification claim found.
- High-risk math records (10): no net-new major/critical false theorem,
  vacuous main statement, wrong quantifier/constant, or proof-trust defect
  confirmed. Existing issues cover their known priority/statement points.
- RNT-LIGHT at `db2a296f6ef853bbe250fe3136a0d1a35d7607ba`: no net-new
  major/critical provenance or scientific defect; quantitative claims,
  dimensional ledger, recurrence closure, canaries, and timing artifacts
  reconcile.

### Validated net-new issues (2 minor/P3)

| Issue | Live | Finding |
|---|---|---:|
| ISSUE-195 | [#252](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/issues/252) | `exact-query-all-gaps` README Theorem 14 summarizes its hypothesis as “two degree-two rows” without weight 1 or the shifted row `ESD_1(d−2;1)`; note Theorem 14(a) and Lean `ExactGapFamilyTwo.statement_of_ESD_weight_one` require `∀ d ≥ 9, ESD_2(d;1) ∧ ESD_1(d−2;1)` (with `ESD_0(d−4;1)` from `RowOdd.esd0_one`). |
| ISSUE-196 | [#253](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/issues/253) | `mub-ten-six-parity-classes` README Theorem 11 summary omits the `FrameResidues` self equation `A_ab^T B_ab − B_ab^T A_ab = 0` and the distinct-index restrictions; note Theorem 11(b), `FrameResidues`, and `no_four_frames_mod_five` include them. |

## Fix PRs and PR state

- **PR #124** updated with ISSUE-196 wording (preserving its Lemma 7 correction);
  **PR #125** updated with ISSUE-195 wording (preserving its citation updates).
- **PR #101** updated to qualify the summary bullet alongside the existing
  Proposition 7(d) correction.
- **PR #123** and **PR #166** updated with the missing local wave-17 commits;
  all five PRs report `MERGEABLE` and `CLEAN`.
- **PR #254** opened for the feasible documentation part of major ISSUE-004:
  retained 21 December withdrawal row, 23 December composition clarification,
  and 13-record mapping in `CORRECTIONS.md`; repo documentation-only (site
  release data remains outside the repository). PR #254 is `MERGEABLE/CLEAN`.

## Verification

- `checks/validate_audit.py`: 108 passed, 0 failures.
- `checks/validate_dataset.py`: 45 passed, 0 failures.
- deep dataset validator: 54 passed, 0 failures.
- Live issues #252/#253 bodies passed private-path/internal-ID hygiene checks.
- Local comprehensive Lean/Lake rebuild archive remains 210/210 math Lake
  roots successful, 0 failures; RNT-LIGHT checks remain green.
- Audit repo working tree clean and pushed.
