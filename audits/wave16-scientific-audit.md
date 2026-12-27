# Wave-16 critical semantic audit (2026-12-27)

## Scope and method

- Target math snapshot: `continuable-intelligence/continuable-intelligence-mathematical-results` at `d4a06d49ec8641a3e308f8447216cdc5d2685bb2`.
- Target RNT snapshot: `continuable-intelligence/RNT-LIGHT` at `db2a296f6ef853bbe250fe3136a0d1a35d7607ba`.
- Six adversarial read-only workstreams aimed at critical scientific content rather than attribution/doc polish:
  - `W16LowA` / `W16LowB`: the 20 lowest-coverage math records, checking README/Lean statements, definitions, boundary cases, sources, and edge-case counterexamples.
  - `W16StatementSemantics`: all 202 `Statement.lean`/main-theorem definitions for vacuity, triviality, quantifier/domain errors, boundary cases, and weak conjunction/alias packaging.
  - `W16FormalScope`: all 202 records, comparing "Lean proves"/"outside Lean" headlines against the actual `Statement`/`Main` declarations.
  - `W16Triviality`: scan for semantically degenerate hypotheses/conclusions not caught by statement-vacuity checks.
  - `W16Contradictions`: cross-record consistency of overlapping constants, objects, and companion claims.
- Local comprehensive Lean rebuild remains **210/210 math roots, 0 failures**; RNT-LIGHT checks remain green.

## Verdict

- **No critical or major false-theorem / vacuous-statement / contradiction defect was confirmed.**
- **4 new validated issues submitted live** as `#238–#241` (ISSUE-183 through ISSUE-186): **1 medium/P2** and **3 minor/P3**:
  - `#238` / ISSUE-183 — `small-maximal-sidon-sets` even-m field and r=4,5 curve construction are misdescribed; Lean handles even m≥6 with q=2^{m-1}, m=4 via q=8 quotient, and r=4,5 by `small_case`.
  - `#239` / ISSUE-184 — `vicinal-prefix-counting` README drops the existential quantifier in the extremal half-graph statement; arbitrary graphs with the same order/Dilworth number are counterexamples.
  - `#240` / ISSUE-185 — `witsenhausen-cheap-control-rate` README states the two second-stage error indicator bounds separately; the standalone `a^2` bound is false on the overlap (explicit counterexample), while Lean/note use the correct additive bound.
  - `#241` / ISSUE-186 — `sparse-moment-extensions`' no-common-zero hypothesis forces the full-monomial cutoff, so the advertised equality clause is automatic; the general closure identity remains valid but the criterion is degenerate at intermediate cutoffs.
- **Zero candidates** from W16StatementSemantics (202 records), W16FormalScope (202 records), W16Triviality (besides confirming the sparse-moment issue), W16Contradictions, and W16LowA.
- Statement-semantics checks explicitly rejected apparent defects in `cyclic-sign-ppt-squared-four`, `depolarizing-threshold-bracket`, `b3-lower-limit`, `b3-liminf-limsup-block-law`, and `tridisc` after verifying definitions and README scope.

## Evidence

- `red-team/candidates/wave16-sci/low-a.json` — 0 candidates, ten records checked clean.
- `red-team/candidates/wave16-sci/low-b.json` — 4 candidates; six records checked clean.
- `red-team/candidates/wave16-sci/statement-semantics.json` — 0 candidates, 202 records checked.
- `red-team/candidates/wave16-sci/formal-scope.json` — 0 candidates, 202 records checked.
- `red-team/candidates/wave16-sci/triviality.json` — 0 additional candidates; sparse-moment confirmed.
- `red-team/candidates/wave16-sci/contradictions.json` — 0 net-new cross-record contradictions.
- Sparse-moment derivation: `all_degree_of_no_common_zero` (`LastPure.lean:65-94`) proves the no-common-zero hypothesis forces every degree-d monomial into the lex prefix; `lex_sparse_restriction_eq_of_no_common_zero` then derives equality from the full-monomial case.
- Witsenhausen counterexample: a=1, z₀=1/2, x=1/2, N=-3/2 gives squared second-stage error 4 while the README's standalone first bound claims at most a²=1; Lean `estimation_le` gives the additive indicator bound.

## Fix PRs

- Opened **#242** (`fix/wave16-small-sidon-catalogue`, `MERGEABLE`): corrects root and record README for ISSUE-183.
- Updated existing **PR #152** (`fix/cache-step-readmes`, `MERGEABLE`): vicinal README existential fix and sparse-moment README qualification.
- Updated existing **PR #217** (`fix/wave13-scientific-docs-batch1`, `MERGEABLE`): Witsenhausen additive indicator bound.
- All changes are documentation-only; no theorem statements, proofs, or Lean source logic changed.

## Verification

- Four issue drafts passed preflight; live creation succeeded (#238–#241); `submission-result.json` records **198 submitted** of **202** total issues (4 resolved/withdrawn).
- `checks/validate_audit.py`: **108/108 PASS** (after final artifact edit).
- `checks/validate_dataset.py`: **45/45 PASS**; deep validator **54/54 PASS**.
- Final audit-repo gate and push are recorded after the last artifact edit in the closing verification run.
