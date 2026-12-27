# Wave-15 scientific audit (2026-12-27)

## Scope and method

- Target math snapshot: `continuable-intelligence/continuable-intelligence-mathematical-results` at `d4a06d49ec8641a3e308f8447216cdc5d2685bb2`.
- Target RNT snapshot: `continuable-intelligence/RNT-LIGHT` at `db2a296f6ef853bbe250fe3136a0d1a35d7607ba`.
- Four read-only workstreams:
  - `W15ZeroIssue` audited all 11 math records with no prior issue mention: `anderson-numerical-radius`, `gaussian-line-coprime-mappings`, `matrix-completion-threshold`, `partition-polytope-distances`, `ssm-function-composition`, `ssm-one-family`, `ssm-one-family-explicit`, `subdivided-trees-e-positivity`, `triangular-two-paving`, `triangular-two-paving-limit`, `zero-diagonal-two-paving`.
  - `W15SharedLean` hashed and compared all 4,232 Lean files across 202 records and checked 177 cross-record identical-file hashes plus namespace-renamed/adapted modules against README/Lean README/catalogue disclosures; an independent reviewer consolidated 13 raw candidates to four non-duplicative issues and dropped two as already disclosed helper reuse.
  - `W15Frontier` scanned all 202 records' README/Lean README frontier claims (`next question`, `further question`, `remains open`, etc.; 298 core lines) against companions and existing issues.
  - `W15RNT` re-audited RNT-LIGHT at `db2a296`: 49 manifest evidence hashes, 39 release-stats hashes, 300 axiom guards, 296 facade exports/PublicSurface checks, exact response calculus/oracle statements, star artifact 960 samples, and all 11 PRIOR_ART metadata/links; zero net-new defects beyond RNT-001..RNT-017.
- Independent/reviewer checks confirmed primary sources and line evidence; two shared-Lean raw candidates (B3 helper reuse and aliquot counting lemmas) were dropped because the Lean files already explicitly disclose the reuse and the records cite the source; one reviewer correction dropped a false date/inclusion claim for shared support clusters.

## Verdict

- **6 net-new issues validated and submitted live** as math-results `#231–#236` (ISSUE-177 through ISSUE-182), all minor/P3:
  - **2 frontier/supersession issues**: Kalman record still calls uniform stability below 73/34 open although `g1-stability-and-zames-falb` proves it; `g1-absolute-stability-interval` still presents the 107/50–73/34 bracket as current after the exact 73/34 margin exists.
  - **4 consolidated code-reuse disclosure issues**: tridisc-tetrablock stripped companion headers and says no code is copied; seven later-release records reuse earlier companion Lean modules without disclosure; two same-release companion pairs share core proof/counterexample modules under renamed namespaces; three 2026-11-27 clusters share multi-module Lean support libraries under renamed namespaces and escape exact-hash inventory.
- **No critical or major scientific defect** and no false/vacuous theorem was confirmed. All six findings concern stale frontier/state-of-question documentation or missing code-reuse/provenance disclosure; underlying theorem statements and Lean proofs remain valid.
- **RNT-LIGHT:** zero net-new defects; existing RNT-001..RNT-017 remain distinct.
- **Zero-issue record pass:** the 11 previously unmentioned records were checked against root/Lean README, source papers, post-record literature, and existing issues; no net-new high-confidence defects found.
- Local comprehensive Lean/Lake rebuild from wave-12 remains fully green: **210/210 math Lake roots succeeded, 0 failures**; RNT-LIGHT build/docs/provenance/tests remain green.

## New validated issues

| Issue | Live | Severity | Target | Finding |
|---|---|---:|---|---|
| ISSUE-177 | [#231](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/issues/231) | minor | `kalman-discrete-period-three` | Lean README calls uniform robust stability for `κ < 73/34` the next question; `g1-stability-and-zames-falb` proves `RobustlyStable κ ↔ κ < 73/34` for the same plant (`G1AbsExact.main`/`Statement`). |
| ISSUE-178 | [#232](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/issues/232) | minor | `g1-absolute-stability-interval` | Title/abstract and Lean README still present the 107/50–73/34 bracket as the current margin after the exact companion proved `κ_abs = 73/34`; no reciprocal pointer to the exact result. |
| ISSUE-179 | [#233](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/issues/233) | minor | `tridisc-tetrablock-least-size-three` | Copies 9 verbatim and 5 adapted Lean modules from `tetrablock-parrott-four-by-four`/`pentablock-rational-dilation`, strips source attribution headers, and states no code is copied or adapted. |
| ISSUE-180 | [#234](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/issues/234) | minor | 7 later-release records | Path-cover, quadratic-line, orthonormal-bases, harmonic-region, isoholonomic-mixed and zaremba records reuse/adapt substantial Lean modules from earlier companions without record-level disclosure. |
| ISSUE-181 | [#235](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/issues/235) | minor | two same-release pairs | `unitary-evolution-dilations`/`evolution-dilations` share seven core modules; `gaussian-ridge-approximation`/`ridge-depth-separation` share core oscillation/profile proof modules under renamed namespaces, with no cross-reference. |
| ISSUE-182 | [#236](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/issues/236) | minor | three 2026-11-27 support clusters | ResidualFlow/Arborescence, FundamentalSolution, and circle/frame spectral-support libraries are shared across records under renamed namespaces; exact-hash-only inventory omits them. |

## Raw candidate audit trail

- `red-team/candidates/wave15-sci/zero-issue.json`: 0 candidates, 11 no-issue records.
- `red-team/candidates/wave15-sci/frontier.json`: 2 candidates (`W15-FRONT-01`, `W15-FRONT-02`), both kept.
- `red-team/candidates/wave15-sci/shared-lean.json`: 13 raw candidates; `shared-review.json` kept/consolidated into four and dropped two as already-disclosed helper reuse; all merged/dropped subclaims are recorded there.
- `red-team/candidates/wave15-sci/rnt.json`: 0 candidates; 17 existing RNT issues checked.
- `audits/wave12-record-coverage.tsv`: prior 202-record audit coverage matrix (plus RNT-LIGHT row) used to choose the zero-issue set and avoid duplicate broad sweeps.

## Fix PRs

- Open PR **#237** (`fix/wave15-shared-lean-disclosures`, worktree `/Volumes/GitVault/Local/caches/pr-wave15/shared`): README/Lean README code-reuse and companion disclosures for ISSUE-179 through ISSUE-182 (and header-comment restoration for ISSUE-179).
- Updated existing overlapping PRs for the two frontier issues: PR **#153** (Kalman README) and PR **#168** (G1 interval/companion README).
- PR #153/#168 and the new PR remain documentation-only; no theorem statements, proofs, or Lean source logic are changed.

## Verification

- Six issue drafts passed preflight/sanitization; live creation succeeded (#231–#236); `submission-result.json` recorded 194 submitted issues.
- Final repository gates and commit/push are recorded after the last artifact edit in the closing verification run.
- RNT-LIGHT current checks remain green; comprehensive local rebuild result remains 210/210 math roots with 0 failures.
