# Wave-12 exhaustive scientific audit (2026-12-27)

## Scope and method

- Target math snapshot: `continuable-intelligence/continuable-intelligence-mathematical-results` at `d4a06d49ec8641a3e308f8447216cdc5d2685bb2`.
- Target RNT snapshot: `continuable-intelligence/RNT-LIGHT` at `db2a296f6ef853bbe250fe3136a0d1a35d7607ba`.
- Built a 202-record + RNT coverage matrix against all prior audit reports and the 152-issue manifest (`audits/wave12-record-coverage.tsv`); identified 38 math records with no prior scientific-audit mention and 100 with only one prior scientific-audit mention.
- Dispatched **13 parallel read-only audit slices** covering all 202 math records (12 disjoint slices of 15–17 records) plus RNT-LIGHT. Each slice checked README/Lean/catalogue statements, proof and formal-verification disclosures, priority/state-of-question claims, attribution, and edge cases, and checked the existing issue manifest for duplicates.
- Dispatched **four independent adversarial validators** over the 23 raw candidates. One candidate was rejected, six required revisions, and all retained findings were submitted only after revision.
- Local Lean/Lake rebuild and reproduction evidence are tracked separately in this report; the audit slices did not run builds or modify target files.

## Verdict

- **23 raw candidates** from the 13 slices.
- **1 rejected** (`W12-S04-03`, fixed-signal-realization; source PDF actually supports the README).
- **21 validated issues submitted live**: 20 math-results issues `#187–#206` (2 medium/P2, 18 minor/P3) and one RNT-LIGHT issue `#20` (minor/P3); two sibling harmonic records were grouped into one issue.
- **No critical or major scientific defect**; no disproved theorem, false/vacuous Lean theorem, or new contradiction of a headline theorem was confirmed. Several validated issues correct concrete README/statement or literature-status defects, including two false-without-qualification statements (MUB `m≥3`; tree-cover component inequality; Toeplitz item (v)) and one omitted published priority source (Fathi).
- Pack now: **173 issues** total — 11 major, 70 medium, 92 minor; **169 submitted live** (152 math-results, 17 RNT-LIGHT); 4 resolved/withdrawn.

## New validated issues

| Issue | Live | Severity | Target | Finding |
|---|---|---:|---|---|
| 138 | [#187](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/issues/187) | minor | `bcmp-k1-h1` | Lacks reciprocal companion cross-link to earlier `bcmp-k7-hs-memory`, whose `s=1` specialization covers the two-state game (LICS 2026 remains prior for both). |
| 139 | [#188](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/issues/188) | minor | `b3-lower-limit` | Parobek comparison and Lean literature list omit Voskresenskii's post-record 21 Dec 2026 Zenodo `53/46` bound and coupling law. |
| 140 | [#189](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/issues/189) | minor | seven `bcmp-*` records | Seven more BCMP READMEs/lean READMEs omit the published LICS 2026 DOI and arXiv v1 correction provenance (Remark 25, Proposition 26, Proposition 41/Lemma 42). |
| 141 | [#190](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/issues/190) | minor | `binary-rota-basis-ranks-four-five` | README Theorem 8(a) drops the `a_i = 2i` qualification for a good placement; Lean `cofactorSum_blind` proves only that marked case. |
| 142 | [#191](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/issues/191) | minor | `chebyshev-center-location` | Root proof links omit existence (`exists_center`, `counterexample`) and prior-separation declarations; linked exclusion theorem is conditional on an existing center. |
| 143 | [#192](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/issues/192) | minor | `chebyshev-center-regularization` | Theorem 1's equal-tolerance `η=1` counterexample clause is outside linked `Statement`/`main` and unlinked in root README. |
| 144 | [#193](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/issues/193) | minor | `copositive-hierarchy-strictness` | Theorem 1(c)'s `r=0` strictness is absent from linked `StatementAll`/`main_all` (which require `r≥1`); `ssubset_all` proves it. |
| 145 | [#194](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/issues/194) | minor | `chromatic-memory-borel-games` | Root “positional strategy wins” link points to a conditional path theorem, not the completed positional-strategy policy/legality/winning declarations. |
| 146 | [#195](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/issues/195) | minor | `five-point-fuglede` | Lean README keeps the bipyramid constant as a next question although companion `bipyramid-fuglede` proves the exact constant. |
| 147 | [#196](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/issues/196) | minor | `exact-query-all-gaps` | Credits only the gap-eight companion while four earlier same-collection records already settle gaps four through seven. |
| 148 | [#197](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/issues/197) | minor | two harmonic-chebyshev records | Lean READMEs still present Hsiang attainment/Tkachev Problem 11.2 as a next question after Del Gobbo's 21 Dec 2026 unrefereed GPT-assisted dimension-ten counterexample claim; postdates records and relies on an outside-Lean classification. |
| 149 | [#198](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/issues/198) | **medium** | `mub-ten-six-parity-classes` | README Theorem 9 omits both `m≥3` and balanced-vector hypotheses in the conference-matrix clause; the `m=1` (`d=2`) case is an explicit counterexample formalized in `Turyn.lean`. |
| 150 | [#199](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/issues/199) | **medium** | `positive-realization-order` | Omits Fathi's earlier public Zenodo working paper (v1 8 Nov, v8 19 Nov) containing the same boundary three-state criterion, 2/9 threshold, and `(I+2P)/3` construction; record's Lean/all-block/Sperner/Markov-companion contributions remain distinct. |
| 151 | [#200](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/issues/200) | minor | `sinkhorn-uniform-contraction` | Headline strict Birkhoff comparison exceeds Lean/note scope: only `n=3` (`κ>1`) is checked, `κ=1` has `t=T=0`, and general odd `n≥5` is not proved in Lean or note. |
| 152 | [#201](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/issues/201) | minor | `real-complex-output-feedback` | Catalogue summary drops the existential quantifier (“some”), creating a false universal statement; record README wording is ambiguous against Theorem 1. |
| 153 | [#202](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/issues/202) | minor | `quantum-reset-speed-limit` | Omits the 18 Dec 2026 arXiv:2612.31474v1 by the same four authors of its cited paper, which gives the replacer-Lindbladian max-relative-entropy minimum time (a subclass; unrefereed). |
| 154 | [#203](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/issues/203) | minor | `tree-cover-degeneracy` | README component chain `2T(G) ≤ n+κ ≤ 2M_+(G)` is false for connected graphs (`C4`: `n=4`, `κ=1`, `T=M_+=2`); note/Lean use a case split. |
| 155 | [#204](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/issues/204) | minor | `toeplitz-splitting-explicit` | README item (v) omits `κγ≤0`; with `κ=1, c=1+z^{-1}, γ=1` the claim fails. |
| 156 | [#205](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/issues/205) | minor | `two-colour-rado-numbers` | README omits Banerjee's `a≥2` hypothesis from the `a^3-a^2` upper bound; at `a=1` the bound gives 0 while `R(x+y=z)=5`. |
| 157 | [#206](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/issues/206) | minor | `zaremba-bound-five-powers-of-seven` | Theorem 14 summary says “five obstructions” although the note/Lean have six; README line 24 credits the classical-fold part to Hughes, so the fix is framing plus the missing pure-suffix exclusion/conditions, not silent credit. |
| RNT-017 | [#20](https://github.com/continuable-intelligence/RNT-LIGHT/issues/20) | minor | `equivariant-star-compliance` | Manifest and provenance checker lock eight theorem anchors while the README claim-ledger row names five; three equivariance anchors are absent from the row and `liftedStarLoad_fixed` is absent from the README/#check surface. |

## Rejected and no-issue results

- **Rejected W12-S04-03 (`fixed-signal-realization`)**: validation against Hossain–Trenn PDF p. 7 showed Example 19 actually prints `N_2^σ = span{e_3}` and mode dimensions `(1,3,2)`; the `(1,2,1)` profile belongs to Example 22 p. 8, so both READMEs are accurate.
- **No-issue slices**: slice-06 (17 records) and slice-10 (17 records) produced no net-new candidates; all remaining slices recorded checked-clean/no-issue records in their JSON files.
- **Limitations**: the audit is source/statement/literature based and did not re-prove every proof line; some priority sources are unrefereed preprints/AI-assisted notes and are explicitly qualified; local build coverage is reported separately below.

## PR fix batch

- Opened [#207](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/pull/207) (`fix/wave12-scientific-docs-batch1`, `MERGEABLE`) addressing nine non-overlapping documentation issues: #187, #188, #195, #200–#205.
- Updated existing overlapping PRs with focused wave-12 fixes: #90 (ISSUE-157/#206), #101 (ISSUE-141/#190), #124 (ISSUE-149/#198), and #125 (ISSUE-147/#196).
- Overlapping records remain for maintainers/other open PRs (e.g. BCMP/Chebyshev/Zaremba PRs); PDF/GUIDE and public site-mirror copies still need regeneration where applicable.
- RNT-LIGHT existing PR #15 already covers the overlapping provenance/documentation files; RNT-017 is filed for its manifest/ledger reconciliation.

## Local Lean/Lake rebuild

- Resume-aware service `lean-rebuild-all` completed the comprehensive local build over the Mathlib-cached snapshot with `LEAN_IMPORT_WORKERS=8`, bounded concurrency, and persisted per-project results.
- **Final local math-results rebuild: 210/210 Lake roots passed, 210 successes, 0 failures.** This includes all 202 normal roots and all 8 heavy roots (`ExactGapFamilyTwo`, `ExactUnbalanceEight`, `G1Window`, `binary-rota-basis-ranks-four-five`, `borcea-one-variance-degree-four`, `circulant-copositive-six-parrilo`, `exact-query-unbalance-eight`, `exact-query-unbalance-seven`). The identical-source `exact-query-unbalance-eight` companion reused the verified `ExactUnbalanceEight` build artifacts and completed in 18.8s; `ExactGapFamilyTwo` completed after parallel prebuilds in 212.6s final build time. The slowest roots were `ExactUnbalanceEight` (5634s), `borcea-one-variance-degree-four` (1904.8s), and `G1Window` (1478.3s).
- Results archived at `audits/wave12-lean-rebuild-results.jsonl` and `audits/wave12-lean-rebuild-summary.json`; raw logs at `/Volumes/GitVault/Local/caches/lean-rebuild-logs/`.
- No Lean/build defect was found in this comprehensive math-results run; RNT-LIGHT's independent local build, docs, provenance, stats, and 24 reference tests passed as recorded above.

## Verification

- `submit_issues.py --preflight`: 20 math + 1 RNT ready; live create returned #187–#206 and RNT #20.
- Independent adversarial validation: 4 validators over 23 raw candidates; 1 rejected, 6 revised, 16 accepted.
- Every new draft passed public-body sanitization; no private paths/internal IDs in code blocks or issue bodies.
- `validate_audit.py` and dataset gates are run after the final artifact edit.
