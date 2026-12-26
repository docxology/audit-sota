# Fresh wave-2 audit: summary fidelity and RNT-LIGHT (2026-12-26)

**Targets:** `continuable-intelligence/continuable-intelligence-mathematical-results` at
`d4a06d49ec8641a3e308f8447216cdc5d2685bb2`; `continuable-intelligence/RNT-LIGHT` at
`db2a296f6ef853bbe250fe3136a0d1a35d7607ba`; live site `https://sotaresearch.org/`.
**Mode:** read-only audits plus bounded validation; 7 newly validated issues submitted live;
11 new docs/governance PRs opened (10 math-results, 1 RNT-LIGHT).

## Verdict

- **No new critical finding and no false/vacuous Lean theorem verified.**
- **202/202 root catalogue summaries** were compared against their record README openings and
  theorem statements. Four high-confidence statement-fidelity findings were validated:
  - `ISSUE-088` (medium): aliquot-smooth-totients summary bounds prime factors of `phi(M)` rather than `M`;
  - `ISSUE-089` (minor): cone-filtrations-general summary omits residual-Gram nonnegativity and the iff condition;
  - `ISSUE-090` (minor): orthonormal-bases-sharpness summary says `m` instead of `Lm` prescribed vectors;
  - `ISSUE-091` (minor): bipartite-three-moves summary names a "greatest-feasible-set test" instead of interval, roof and zigzag tests.
- **RNT-LIGHT read-only audit** found no new mathematical error in the Lean core; three minor verification/docs findings were validated:
  - `RNT-010`: exact-oracle scope for the `n=6..11` binary64 sweep is ambiguous (numbers sound);
  - `RNT-011`: the star artifact's permutation-orientation negative control is a tautology and its canary tests only a helper;
  - `RNT-012`: README says the release gate "regenerates statistics" while it only runs `--check`.
- **Post-pin re-audit** of `fa9259a..d4a06d4` and the live site found no new high-confidence critical/scientific/priority issue. The three previously uncurated minor candidates resolve as:
  - `POSTPIN-OPTION-INFLATION` — duplicate of `ISSUE-054`;
  - `POSTPIN-ESD17-GEN-ARTIFACTS` — corrected: `%d` comments pre-exist; stale docstring folds into `ISSUE-054`;
  - `POSTPIN-RECOVERY-PAGINATION` — confirmed latent minor; already noted under fixed `ISSUE-056`.

## Parallel audit and validation slices

| Slice | Scope | Output |
|---|---|---|
| Post-pin / live site | `d4a06d4` vs `fa9259a`, run 51859224068, live badge, site snapshot byte comparison (27 files) | `red-team/candidates/fresh-wave2-postpin.json` |
| Root-summary comparison | all 202 root README summaries vs record READMEs/theorem/Lean statements | `red-team/candidates/fresh-summary-wave2.json` |
| RNT-LIGHT read-only audit | Lean core, docs, manifests, scripts, artifacts, live metadata | `red-team/candidates/fresh-rnt-wave2.json` |
| Summary validation | independent validation of 4 candidates; corrected FRESH-SUM-W2-03 ("every shortest dependence" rejected) | `red-team/candidates/validation-summary-wave2.json` |
| RNT validation | independent validation of 3 candidates and PR feasibility/hash implications | `red-team/candidates/validation-rnt-wave2.json` |

## Live submissions

- **Math-results:** 4 new issues live as `#96` (ISSUE-088), `#97` (ISSUE-089), `#98` (ISSUE-090), `#99` (ISSUE-091). Total math-results live: **86**.
- **RNT-LIGHT:** 3 new issues live as `#11` (RNT-010), `#12` (RNT-011), `#13` (RNT-012). Total RNT-LIGHT live: **12**.
- **Total live:** **98** validated issues (`issues/submission-result.json`; per-issue `submission_url` in `issues/issues.json`).
- Four resolved/withdrawn drafts remain private and not submitted (`ISSUE-005`, `ISSUE-006`, `ISSUE-056`, `ISSUE-037`).

## Open PRs (docs/governance only)

Existing from prior waves:
- [#36](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/pull/36) — `orthonormal-bases-dimensions` `d=2` wording
- [#84](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/pull/84) — binary-rota rank-five summary
- [#85](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/pull/85) — thrackle statement table
- [#86](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/pull/86) — Goel version DOI

New in this wave (all mergeable at open):
- [#87](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/pull/87) — Credit Bado and Cintioli (ISSUE-059 / #7)
- [#88](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/pull/88) — Credit Pokutta prior theorem (ISSUE-060 / #8)
- [#89](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/pull/89) — Credit Majchrzak prior answer (ISSUE-061 / #9)
- [#90](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/pull/90) — Hadwiger/Zaremba hypotheses, status and paper-chain fixes (ISSUE-062/073/076 / #10, #21, #24)
- [#91](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/pull/91) — catalogue summary corrections (ISSUE-065/067/075/083/084/086)
- [#92](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/pull/92) — Left to Solve / Holden / erdosproblemaday attribution (ISSUE-063/069/070)
- [#93](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/pull/93) — cite Zixuan He parallel posting (ISSUE-064)
- [#94](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/pull/94) — security policy, contributing guide, issue templates (ISSUE-018)
- [#95](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/pull/95) — Dependabot config for SHA-pinned Actions (ISSUE-078)
- [#100](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/pull/100) — four root-summary corrections (ISSUE-088–091 / #96–99)
- RNT-LIGHT [#14](https://github.com/continuable-intelligence/RNT-LIGHT/pull/14) — canonical repository badge/docs checker (RNT-008 / #8)

## Residual gaps

1. **No local Lean rebuild** for either repository (math host lacks v4.33.1/.lake Mathlib caches; RNT-LIGHT check_docs invokes `lake env lean` and was stopped after timeout). All Lean/CI conclusions remain static source, artifact, and workflow-log based.
2. **Generated site data and PDFs** are not in the target repository; summary/priority PRs update Markdown sources and explicitly do not close issues requiring site/PDF regeneration. PRs use "Addresses" links rather than closing keywords.
3. **RNT-LIGHT docs edits are digest-bound**: README and Technical Validation Note changes require refreshing hashes in `artifacts/provenance-manifest-v2.json` and `artifacts/release-stats-v1.json`. RNT-010/011 need more than a Markdown edit (checker-pinned prose or artifact/source changes); RNT-012 has a clean docs-only path but was not opened in this wave.
4. **Custom GitHub labels** were skipped on the submitting account's READ permission; issue bodies are complete and public-safe. Two RNT/maths issue submissions used only existing labels where matched.
5. **Priority evidence remains live and time-sensitive**; several cited sources are unrefereed preprints or public notes.
6. **Open PRs await maintainer review/merge**; no CI checks were reported on the fork PRs at inspection time.
