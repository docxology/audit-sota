# Wave-10 scientific audit (2026-12-26)

Target: `continuable-intelligence/continuable-intelligence-mathematical-results` at
`d4a06d49ec8641a3e308f8447216cdc5d2685bb2`. Audit worktree based on
`audit-sota` `fe54f56`.

## Method

- Five read-only priority/literature scouts audited 25 uncovered or weakly
  checked records in disjoint five-record slices against READMEs, linked Lean
  READMEs, and live primary sources (arXiv, Zenodo, Hexagon, LIPIcs/Dagstuhl,
  HAL, public Lean repositories, journal DOI pages).
- Two statement-fidelity scouts compared ten records' README theorems,
  definitions, constants and formal-scope claims against linked `Statement`/
  `Main` declarations and supporting Lean files.
- Two independent validation scouts rechecked every candidate against primary
  sources, exact target lines, and the existing issue inventory; all eleven
  reported candidates were confirmed (some with explicit scope qualifications
  recorded in the drafts).
- One feasibility scout reviewed the 50 open math-results PR file scopes and
  remaining ISSUE-013/034/071 work; its candidates were checked for disjointness
  before edits.
- No local Lean rebuild was run; conclusions are source, statement, and live
  primary-source evidence based.

## New validated issues

| Issue | Live | Severity | Record(s) | Finding |
|---|---|---:|---|---|
| ISSUE-121 | [#169](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/issues/169) | medium | `b3-liminf-limsup-block-law` | Record (11 Dec 2026) gives older liminf bounds and calls an explicit `φ` coupling the next question; omits Voskresenskii, Zenodo DOI `10.5281/zenodo.25465347` (21 Dec 2026), Theorem 2 `liminf < 53/46` and Theorem 1(a) explicit liminf–limsup coupling (unrefereed; Lean not rebuilt here). |
| ISSUE-122 | [#170](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/issues/170) | minor | `balanced-nyman-positive-gain` | README line 21 says Burnol's sum equals `S/2`; Burnol arXiv:math/0103058v2 Theorem 1.3 (Adv. Math. 170 (2002) 56–70) sums over all nontrivial zeros and equals `S = 2Σ_{τ>0} m²/|ρ|²`, consistent with the record's own `S` definition and lines 16/25. |
| ISSUE-123 | [#171](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/issues/171) | minor | `adversarial-estimation-radius` | README line 3 says Mo–Murray introduced the bounded-noise corrupted-sensor model; Pajic et al., ICCPS 2014 (`10.1109/ICCPS.2014.6843720`) and CDC 2015 (`10.1109/CDC.2015.7403135`) introduced it, and Mo–Murray CCC 2015 (`10.1109/ChiCC.2015.7260376`) cite Pajic for that model while owning the static minimax two-sided bound. |
| ISSUE-124 | [#172](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/issues/172) | medium | `direct-lifts-of-flow-moves` | README lines 8/20 and lean README lines 53/58 omit Goel, Hexagon `2611.00521v1` (first version 23 Oct; v1 16 Nov 2026), Lemma 3.3 arbitrary-`c` direct-lift criterion and `k=6` component/connectivity theorem; line 8 family is not contradicted, but the novelty and `k≥6` next-question framing are stale. |
| ISSUE-125 | [#173](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/issues/173) | medium | `copositive-hierarchy-strictness` | README lines 3/44 and lean README lines 68–69 omit Omega Institute `trureturing` blueprint/Lean `HornOrbitLevels` (merge `cc976ad6…`, 1 Dec 2026), which states the same three-part theorem before the record's 4 Dec 2026 date; public unrefereed Lean, not rebuilt here. |
| ISSUE-126 | [#174](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/issues/174) | minor | `borsuk-projectors-eleven` | README lines 3/32 and lean README lines 3–6/65–66 mention Kalai only for the Damásdi comment; Kalai arXiv:1505.04952v1 §2.4 conditionally proposed the projector set as a Borsuk counterexample, and the cited erdosproblemaday day 505 says so. Qualification: earlier conditional high-dimensional proposal, not the unconditional result. |
| ISSUE-127 | [#175](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/issues/175) | medium | `bcmp-k1-h1` | README line 3 and lean README line 73 describe `H_1` as a two-state variant of `G_1`; published LICS 2026 paper DOI `10.4230/LIPIcs.LICS.2026.21` (9 Jul 2026), §5.3.2, has `G_1 = H_1` and Proposition 28/Lemma 29 already give the 2-vs-1 memory theorem; Manthe thesis `hdl:20.500.11811/14650` §3.6.2 gives the analogous `d=1` case. |
| ISSUE-128 | [#176](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/issues/176) | minor | five `bcmp-*` records | `bcmp-k1-h1`, `bcmp-k2-gs-memory`, `bcmp-k10-reset-uniformisation`, `bcmp-k11-landing-ambiguity`, `bcmp-k14-public-bound` cite only `arXiv:2611.10136v1`, omitting the published LICS DOI and arXiv v1’s “Changes from the conference version” correction: Proposition 28/Lemma 29 became Proposition 41/Lemma 42 and `G_s` gained states. |
| ISSUE-129 | [#177](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/issues/177) | medium | `exact-detours` | README line 21 and lean README line 47 call the general quadratic upper-bound question open, but companion records `tree-slides-not-quadratic` (cubic lower bounds and `18n³` upper bound; least exponent 3 for every fixed `k≥3`) and `tree-path-covers` line 15 answer Hoang arXiv:2610.31261v1 §6 negatively. |
| ISSUE-130 | [#178](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/issues/178) | medium | `foguel-hankel-car-bound` | README lines 3/34 and lean README lines 25/30/40 call the formulation ours and Ricard unread; Ricard JFA 192 (2002) 283–294 DOI `10.1006/jfan.2001.3899`, Proposition 1 and following remark, give the explicit weighted-Hankel `B₂^{1/2}` bound and ℓ²-contractive extension. Constant/lower-bound novelty may remain; the class-formulation claim is contradicted. Publisher PDF was blocked; author thesis/HAL copy checked. |
| ISSUE-131 | [#179](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/issues/179) | minor | `common-compact-support` | Root README line 21 links `CommonMomentSupport.lean#L278` as the “Uniform scalar support theorem”, but `common_support_of_nonmeagre_complex` (L278–283) bounds only the preselected family `μ`; the every-representing-measure theorem `all_representing_measures_supported` is at L172–177 and is unlinked in the root README and lean README. |

## No-issue verdicts

- Statement-fidelity slice 1 (`atomic-dual-ternary-sextics`, `bordered-horn-copositive-six-parrilo`, `cell-gramian-output-control`, `chebyshev-center-location`, `chromatic-memory-borel-games`): all five matched the linked Lean statements/definitions; no net-new defect (the existing statement-packaging issue for bordered-horn remains separately filed).
- Statement-fidelity slice 2: `commuting-dilation-lower-bound`, `frozen-semigroup-products`, `gaussian-ridge-approximation`, and `guarded-forest-certificates` matched; only `common-compact-support` produced ISSUE-131.
- Priority/literature no-issue records: `affine-recovery-gap`, `aliquot-smooth-totients`, `casas-alvero-support-f1`, `circulant-copositive-six-parrilo`, `coatom-fiber-certificates`, `cone-filtrations-general`, `divisible-cptp-intrinsic-time`, `dominated-competitive-spectral-radius`, `drift-p-minimum-time`, `exact-mass-closure`, `evolution-dilations`, `five-point-fuglede`, and others in the scout reports were checked and not promoted.
- No new false or vacuous Lean theorem and no new critical mathematical defect were confirmed.

## PRs opened or updated

- [#166](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/pull/166) — hyperlink bare arXiv/DOI identifiers in seven nested Lean READMEs (ISSUE-034/#62 remainder).
- [#167](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/pull/167) — hyperlink bare arXiv/DOI identifiers in ten root/Lean READMEs (ISSUE-034/#62 remainder).
- [#168](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/pull/168) — add shared-Lean provenance disclosures to seven record READMEs (ISSUE-071/#19 record-level complement to the catalogue map in #127).
- [#103](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/pull/103) — updated to add `lake exe cache get` to its three README build blocks, completing the cache-step remainder deferred from #152 (ISSUE-013/#41).

All are docs-only; no theorem statements or Lean sources changed.

## Verification

- `scripts/submit_issues.py --preflight --only ISSUE-121..ISSUE-131` → 11 ready, 0 errors; live submission created #169–#179.
- Issue bodies: no private paths, audit references, or internal candidate IDs; `record_submission_results.py` recorded 141 total submissions.
- PR branch checks: `git diff --check`; changed-file relative-link scan; no private-path/internal-ID additions.
- Wave-10 audit manifests and repo gates are recorded in the final wave-10 verification run.

## Residual gaps

- No local Lean/Lake kernel rebuild for either repository; no Lean theorem proof was independently rechecked here.
- Several sources are unrefereed preprints or public formalization repositories (Voskresenskii, Goel Hexagon, Omega `trureturing`, Zhang/Tanaka/alphaXiv from earlier waves); the issue drafts explicitly mark these and do not claim independent proof verification.
- The Ricard 2002 publisher PDF was not directly accessible; validation used the author thesis/HAL copy.
- Prior pinned dataset and source-environment gaps from waves 8–9 remain (dataset pin `fa9259a`; unavailable `sota-source` mount; full RNT `check_docs` requires Lean/Lake).
- Open PRs remain unmerged awaiting maintainer review/approval; site assets remain outside the audited repositories.
