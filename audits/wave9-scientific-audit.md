# Wave-9 scientific audit (2026-12-26)

Target: `continuable-intelligence/continuable-intelligence-mathematical-results` at
`d4a06d49ec8641a3e308f8447216cdc5d2685bb2`; RNT-LIGHT at `db2a296`.

## Method

- Five read-only priority/literature scouts audited 25 high-risk or weakly
  mentioned records in five disjoint slices; each inspected record and Lean
  README claims and searched live primary sources (arXiv, Zenodo, Hexagon,
  alphaXiv, GitHub, journals/OpenAlex) for newer or contemporaneous results.
- One statement-fidelity scout compared README theorem statements against
  `lean/*Statement*.lean` and linked main declarations for eight records.
- One scientific scout audited RNT-LIGHT README claims, checked Lean
  definitions/statements, finite numeric claims, and prior-art citations.
- One read-only feasibility scout reviewed the remaining unaddressed issues and
  open-PR overlap to select disjoint, repository-contained fixes.

No new critical defect, false/vacuous Lean theorem, or new RNT-LIGHT scientific
defect was confirmed. The statement-fidelity slice returned 0 net-new defects.
Eight net-new math-results attribution/literature/citation issues were
confirmed and submitted live.

## New validated issues

| Issue | Live | Severity | Record | Finding |
|---|---|---:|---|---|
| ISSUE-113 | [#154](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/issues/154) | medium | `threshold-entropy-product-measures` | Record (first commit 5 Dec 2026) says its `C <= 1300` answers Shmalo exactly and a 24 Nov search found no uniform constant; omits Ali Uyar's 12 Dec 2026 Zenodo v2 preprint (`10.5281/zenodo.25126903`) answering the same §9.2 question with constant `35/4` (unrefereed, proof not independently checked). |
| ISSUE-114 | [#155](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/issues/155) | medium | `ternary-cone-filtrations` | Record (11 Dec 2026) presents the Example 3.2 exact count of ten strict inclusions as its answer; Keito Takeyama's GitHub repository (9 Dec) and Zenodo record (11 Dec, `10.5281/zenodo.25076097`) already determined the same filtration/count; the record's broader Theorem 1 for all monomial orders and `d >= 3` remains distinct. |
| ISSUE-115 | [#156](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/issues/156) | medium | `dual-mean-value-two-critical` | Record calls full dual Smale and strict two-critical inequality "further/next questions"; omits Teng Zhang's 19 Dec 2026 Hexagon preprint (`hexagon:2612.03671v1`, 332 pages) claiming a proof of the full dual Smale conjecture and all equality cases, including strict inequality when `p'` has at least two distinct zeros (unrefereed; proof not independently verified). |
| ISSUE-116 | [#157](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/issues/157) | medium | `zaremba-powers-of-ten` | Record (11 Dec 2026) presents bound 5 for `10^n` and `2*10^n` and cites only Shulga's bound 9; omits Toru Tanaka's 21 Dec 2026 Hexagon preprint (`hexagon:2612.05671v1`) claiming bound 4 for both families while explicitly citing this record (unrefereed, primarily AI-generated, proof not independently verified). |
| ISSUE-117 | [#158](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/issues/158) | minor | `ridge-depth-separation` | Record (11 Dec 2026) gives support radius `Cd^3`; omits Zhu–Ren arXiv:2612.41251v1 (24 Dec 2026), which credits this record and determines optimal support radius `Theta(sqrt d)` over product distributions and `Theta(d)` over uniform cubes. |
| ISSUE-118 | [#159](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/issues/159) | minor | `cyclic-sign-ppt-squared-four` | Record (23 Dec 2026) presents Singh–Nechita DOC Conjecture 5.1 in present tense and `d=4` DOC as next question; omits Gulati–Nechita–Park arXiv:2612.34631 and Hexagon `2612.04934v2` (20–21 Dec 2026) claiming a negative answer for two PPT DOC maps on `M_{22,950}`, while leaving the `d=4` DOC case open and not treating the cyclic-sign subclass. |
| ISSUE-119 | [#160](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/issues/160) | minor | `equiangular-seventh-triangle-free` | Record (23 Dec 2026) says it proves part of Ge–Liu/Balla odd-reciprocal Conjecture 5.1; omits an unrefereed AI-assisted alphaXiv preprint (17/20 Dec 2026) claiming refutation for infinitely many `k=2^{m+1}`, `m>=2` (starting `k=8`), explicitly with no conclusion for other `k`; the `k=3` theorem and open status are unaffected. |
| ISSUE-120 | [#161](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/issues/161) | minor | `exact-query-unbalance-four`, `-six`, `-seven`, `-eight` | The four record READMEs (and gap-four Lean README) refer to an "anonymous note" without identifying its Zenodo record; the primary record is DOI `10.5281/zenodo.23509172`, creator Anonymous, 20 Oct 2026. Gap-five is covered separately by ISSUE-106; six/seven/eight Lean READMEs already contain the DOI but their root READMEs do not. |

## Rejected / no-issue verdicts

- Priority scouts found no net-new issue in 17 of the 25 audited records,
  including `matrix-completion-threshold`, `ssm-one-family`,
  `ssm-one-family-explicit`, `ssm-function-composition`,
  `gaussian-line-coprime-mappings`, `subdivided-trees-e-positivity`,
  `partition-polytope-distances`, `partition-polytope-diameter`,
  `two-colour-rado-numbers`, `triangular-two-paving-limit`,
  `fixed-signal-realization`, `bcmp-k12-segment-coherence`,
  `kippenhahn-seven-irreducible-pair`, and `nuclear-bias-pairs`.
- The statement-fidelity scout found all eight sampled records aligned and no
  net-new Lean/README mismatch or counterexample.
- The RNT-LIGHT scout found no net-new scientific, numeric, statement, or
  prior-art defect beyond existing RNT-010–RNT-015.

## PRs opened

- [#152](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/pull/152) — add missing `lake exe cache get` before `lake build` in 54 record/nested READMEs (partial ISSUE-013/#41; three files defer to open PR #103).
- [#153](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/pull/153) — label existential main declarations and link stronger witnesses/uniqueness declarations in six record READMEs (ISSUE-028/#56).
- [#162](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/pull/162) — cite Uyar and Takeyama in `threshold-entropy-product-measures` and `ternary-cone-filtrations` (#154, #155).
- [#163](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/pull/163) — cite Zhang and Tanaka in `dual-mean-value-two-critical` and `zaremba-powers-of-ten` (#156, #157).
- [#164](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/pull/164) — update literature status for `ridge-depth-separation`, `cyclic-sign-ppt-squared-four`, and `equiangular-seventh-triangle-free` (#158–#160).
- [#165](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/pull/165) — identify the Zenodo anonymous certificate note in the four exact-query-unbalance records (#161).

All are docs-only; no theorem statements or Lean sources changed.

## Verification

- `scripts/collect_candidates_v2.py`: `files=23 all=108 wave2=16 deep=20 errors=0`.
- `scripts/render_candidates_v2.py`: no missing markdown mirrors.
- `checks/validate_audit.py`: 108/108 passed.
- `checks/validate_dataset.py`: 45/45 passed.
- `checks/validate_dataset.py --deep --source /Volumes/GitVault/Local/tmp/sota-live`: 54/54 passed.
- `scripts/submit_issues.py --preflight`: eight new issues preflighted; `--execute` created live #154–#161.
- PR worktrees: `git diff --check`, changed-file relative-link scans, and added-link/declaration checks passed; no private paths or internal issue IDs in added lines.
- Live issue-body scan: no private paths/internal IDs in the eight new bodies.

## Residual gaps

- No local Lean/Lake kernel rebuild for either repository; conclusions remain
  source/static/CI-evidence based.
- `data/source_manifest.json` remains pinned to target commit `fa9259a`; the
  deep dataset check passes against that pinned snapshot, while the wave-9 PR
  and issue validation target live HEAD `d4a06d4` (which changed three
  post-pin files).
- Full RNT `check_docs` still needs a Lean/Lake environment; `check_citations.py`
  needs the unavailable `sota-source` mount.
- Site issues (#14/#28/#29/#33/#35) and generated site data/PDFs remain outside
  the audited source repositories.
- RNT-014/#17 and RNT-015/#18 remain unaddressed because their files are already
  touched by open RNT-LIGHT PR #15; broader ISSUE-013 cache step remains partial
  for three open-PR-overlapping READMEs, and ISSUE-034 bare-citation sweeps
  remain open.
- The two Hexagon preprints and the alphaXiv preprint are unrefereed; their
  proofs were not independently verified. The record theorems and Lean proofs
  were not changed or refuted.
