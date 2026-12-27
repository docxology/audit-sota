# Wave-13 deep scientific audit (2026-12-27)

## Scope and method

- Target math snapshot: `continuable-intelligence/continuable-intelligence-mathematical-results` at `d4a06d49ec8641a3e308f8447216cdc5d2685bb2`.
- Target RNT snapshot: `continuable-intelligence/RNT-LIGHT` at `db2a296f6ef853bbe250fe3136a0d1a35d7607ba`.
- Wave-12 left every record's statement/literature surface audited, but explicitly did not re-check every proof and cross-record boundary. Wave-13 used 13 read-only slices:
  - 8 proof/statement slices covering all 202 math records (25-26 records each), checking actual `Statement`/`Main` declarations, proof architecture, vacuity/edge cases, outside-Lean scope, and stale PDF/GUIDE claims;
  - 2 priority/literature slices over 32 high-novelty records, with live primary-source verification;
  - 2 RNT-LIGHT slices covering the mathematical core and provenance/checker/reproducibility surfaces;
  - 1 cross-record slice comparing companion records, shared bases, and stated next-question frontiers across all 202 math records and RNT-LIGHT.
- Existing `issues/issues.json` and wave-12 candidates were checked before promotion; one candidate was rejected after independent verification and eight net-new issues were validated and submitted.

## Verdict

- **9 raw candidates** across wave-13 slices; **1 rejected** (`threshold-entropy-product-measures` worked-example mismatch: direct Fourier algebra confirms the README formulas and Lean `phi` convention, so the candidate was a false positive).
- **8 net-new issues submitted live** as math-results `#209-#216` (issues ISSUE-158 through ISSUE-165; all minor/P3), with no new RNT-LIGHT issue:
  - **ISSUE-158 / #209** — `borcea-one-variance-degree-four` Lean README pairs concept DOI `10.5281/zenodo.25109671`/date 11 December with a 24 December edition 2 resolution while the root README links the 11 December version record 25109672.
  - **ISSUE-159 / #210** — `small-noise-recovery` says Foucart–Liao's sufficient condition is (36) in the journal and (38) in the preprint; both versions number the sufficient condition (38) and use (36) for the constrained regularization map.
  - **ISSUE-160 / #211** — `cyclic-sign-ppt-squared-four` invokes the dimension-10 disproof of the unrestricted PPT-squared conjecture without attribution or the two-map vs trace-preserving scope distinction.
  - **ISSUE-161 / #212** — `witsenhausen-cheap-control-rate` calls the matching lower side a next question after Ganz's 15 December 2026 Hexagon claim, which must be cited only with its unrefereed/primarily-AI-generated caveats.
  - **ISSUE-162 / #213** — `bcmp-k2-gs-memory` Lean README still calls the binary-tree simulation memory a next question although same-release `bcmp-k5-binary-simulation` proves `BinarySimulation`/`Prop41Binary`.
  - **ISSUE-163 / #214** — `exact-query-unbalance-four/-five/-six/-seven` Lean READMEs call gaps 5-8 next questions although same-release companions prove them; the real frontier is `d >= 9`.
  - **ISSUE-164 / #215** — `orthonormal-bases-spark` Lean README calls smaller-coherence equality a next question although earlier `orthonormal-bases-sharpness` proves the full iff characterization; sharpness also reverses the catalogue chronology in its "earlier work" wording.
  - **ISSUE-165 / #216** — `nuclear-bias-dimension` Lean README lists size-three matrix completion as a next question although same-release `nuclear-bias-pairs` Theorem 3/Proposition 5 settles the universal question negatively.
- **No critical or major scientific defect** was found: no disproved theorem, false/vacuous Lean theorem, or contradiction of a headline theorem. All eight new findings concern literature attribution, priority/status, or formal-scope citation fidelity; the underlying mathematical theorems and Lean proofs remain valid.
- **Local Lean/Lake rebuild remains fully green** from wave-12: **210/210 math Lake roots passed, 0 failures**; RNT-LIGHT `lake build`, `check_docs.py`, `check_provenance.py`, `generate_stats.py --check`, and 24 reference tests all passed.

## Pack totals after wave-13

- Total items: **181**; severity: major=11, medium=70, **minor=100**.
- Submitted live: **177** (math 160, RNT-LIGHT 17); 4 held/withdrawn.
- Wave-13 added 8 minor/P3 issues; red-team verdict CONFIRMED for all eight after independent checks.
- Existing cross-cutting issues (e.g. ISSUE-004/008/012/013/032/041/071, RNT-001..RNT-017) were checked and not duplicated.

## Fix PRs
- Opened [#217](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/pull/217) (`fix/wave13-scientific-docs-batch1`, `MERGEABLE`) covering non-overlapping wave-13 documentation fixes for `small-noise-recovery` Lean README, `witsenhausen-cheap-control-rate`, `bcmp-k2-gs-memory`, `orthonormal-bases-spark`/`sharpness`, and `nuclear-bias-dimension`/`pairs`.
- Updated overlapping wave-13 fixes in existing PRs: #135 (Borcea Zenodo citation), #152 (small-noise README), #164 (cyclic-sign OpenAI attribution), #144 and #165 (exact-query Lean README frontiers).
- Wave-12 remaining fixes were also landed into existing PRs under `fix/wave12-*` / existing branches; wave-12 PR #208 covers non-overlapping BCMP/Chromatic/Copositive/Harmonic/Positive-Realization documentation fixes.
- PDF/GUIDE and public site-mirror copies that repeat corrected claims still need regeneration where maintainers treat generated artifacts separately.

## Rejected candidate (for audit trail)

- **threshold-entropy-product-measures worked example**: the reader in wave-13 Proof04 suspected the README's conjunction formulas used the wrong bias convention. Direct algebra under the record's own definitions (`Pr(y_i=1)=q_i`, `phi_i(y)=(2y-1-(2q-1))/sigma_i`, `f=2y_1y_2-1`, `sgn(0)=1`) gives `\hat f({i})=\sigma q_i`, `\hat f({1,2})=\sigma^2/2`, `I-Var=\sigma^4/4`, and the ratio `2+4q\log_2(1/q)/(1-q)`, matching README.md:39. No issue filed; the apparent discrepancy was a sign/function interpretation error.

## Verification

- `issues/issues.json` validation and public-body preflight: 8 new issues ready and created (#209-#216); `record_submission_results.py` recorded all 177 submitted issues.
- Independent adversarial review: candidate conclusions checked against primary sources and live target lines; one false positive rejected before submission.
- Final repository gates and commit/push are recorded after the last artifact edits in the closing verification run.
