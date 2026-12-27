# Wave-14 exhaustive scientific audit (2026-12-27)

## Scope and method

- Target math snapshot: `continuable-intelligence/continuable-intelligence-mathematical-results` at `d4a06d49ec8641a3e308f8447216cdc5d2685bb2`.
- Target RNT snapshot: `continuable-intelligence/RNT-LIGHT` at `db2a296f6ef853bbe250fe3136a0d1a35d7607ba`.
- Seven parallel read-only audit slices:
  - four priority/literature slices over 50 records with no existing issue (12+12+13+13), using live arXiv/Hexagon/Zenodo/journal/repo sources;
  - one formal-trust audit over all 210 Lake roots, 4,232 Lean files, 210 local build logs, and 1,270 README declaration links;
  - one cross-record/RNT audit over companion clusters and RNT-LIGHT;
  - one statement-fidelity audit over 14 high-risk records.
- Two independent adversarial validators checked every raw candidate against target lines, note PDFs/Lean declarations, primary-source evidence, and the existing 181-issue manifest. Six candidates were revised before promotion; no candidate was rejected.
- Current local Lean/Lake rebuild remains complete from wave-12: **210/210 math Lake roots succeeded, 0 failures**; RNT-LIGHT build/docs/provenance/tests passed.

## Verdict

- **11 net-new issues validated and submitted live** as math-results `#218–#228` (ISSUE-166 through ISSUE-176):
  - **1 medium/P2**: ISSUE-170 / `#222` (Masoudi thesis prior credit for the one-operator-layer Corollary 2).
  - **10 minor/P3**: literature/attribution, citations, statement-fidelity, duplication, and companion cross-link corrections.
- **No critical or major scientific defect** was confirmed: no disproved theorem, false/vacuous Lean theorem, or contradiction of a headline theorem. The medium finding is a priority/attribution defect; the underlying theorem and Lean proof remain valid.
- Formal-trust audit found **0 net-new candidates**: comment/string-stripped scan found no `sorry`, `admit`, custom axiom/constant/opaque, `unsafe`, `partial`, `extern`, `implemented_by`, `native_decide`, `ofReduceBool`, `bv_decide`, `sorryAx`, `mkSorry`, `trustCompiler`, `addDecl`, `addCompile`, `skipKernelTC`, `#eval`, `initialize`, or `elab` code hits; all 210 build logs have zero warnings/errors; 230 `depends on axioms` outputs are standard `[propext, Classical.choice, Quot.sound]`; all 1,270 README declaration links resolve.
- Pack totals: **192 issues** (11 major, 71 medium, 110 minor); **188 submitted live** (171 math-results, 17 RNT-LIGHT); 4 held/withdrawn.

## New validated issues

| Issue | Live | Severity | Target | Finding |
|---|---|---:|---|---|
| ISSUE-166 / W14-LITA-01 | [#218](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/issues/218) | minor | `commuting-dilation-lower-bound` | Omits Dhang–Mukherjee arXiv:2612.30405v1 (18 Dec 2026) `C_2 ≤ π/2`, `C_3 ≤ 2.0243`, and still calls upper bounds beyond `2d` open; Thompson already gives `√d < C_d < √(2d)`. |
| ISSUE-167 / W14-LITA-02 | [#219](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/issues/219) | minor | `inexact-gradient-worst-case` | Lean README calls more than one step a further question without noting the anonymous, unrefereed, AI-assisted 20 Dec 2026 Zenodo candidate claiming exact every-horizon worst cases; qualification and confidence medium. |
| ISSUE-168 / W14-LITA-03 | [#220](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/issues/220) | minor | `arborescence-packing-distances` | Lean README calls polynomial-time sequence finding open although arXiv:2304.13217v2 Theorem 1.1/1.2 gives one; only shortest sequences remain open. |
| ISSUE-169 / W14-LITB-01 | [#221](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/issues/221) | minor | `matrix-moments-crossed-lines` | Lean README/note/GUIDE still call singular least total rank a next question although same-release companion `matrix-moments-least-rank` Theorem 1 proves it. |
| ISSUE-170 / W14-LIT-C-01 | [#222](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/issues/222) | **medium** | `pauli-layer-t-count` | Omits Masoudi's 2026 SFU thesis Lemma 4.2/Theorem 4.3, which proves the one-operator-layer consecutive-anticommutation Corollary 2 for all `n` and signs; general multi-operator Theorem 1/T-depth remain distinct. |
| ISSUE-171 / W14-LIT-C-02 | [#223](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/issues/223) | minor | `rational-plateau-gap` | Presents degree-at-most-two endpoint algebraicity in Theorem 1(i) without crediting Morris–Sidorov arXiv:1107.3506v3 p. 8 observation (record makes it effective and extends data). |
| ISSUE-172 / W14-LITD-01 | [#224](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/issues/224) | minor | `zames-falb-discrete-no-multiplier` | Conflates arXiv:2210.14992v1 `κ > 1.86` with IEEE TAC 69(7) (2024), whose published threshold is `κ > 1.8408`; published citation/attribution needs correction. |
| ISSUE-173 / W14-STAT-01 | [#225](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/issues/225) | minor | `mub-ten-six-parity-classes` | README Theorem 4 (Gaussian class) omits the hypothesis that middle matrix `H_2` is unitary; note Theorem 4(b) and Lean `no_three_gaussRational` require it. |
| ISSUE-174 / W14-STAT-02 | [#226](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/issues/226) | minor | `harmonic-interval-value-two-count` | Lean README still calls fixed-total finiteness merely claimed and omits Gao–Yuan v0.3.0/v0.3.1 Lean proof and v0.4.0/v0.5.0 classification; expands ISSUE-100. |
| ISSUE-175 / W14-CROSS-01 | [#227](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/issues/227) | minor | `harmonic-interval-comparable` | Lean project contains a namespace-renamed copy of connected Theorem 1 (Connected/Bound/Valuation/Transfer) lacking companion disclosure in root/record/catalogue summaries; extends the shared-project disclosure concern. |
| ISSUE-176 / W14-CROSS-02 | [#228](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/issues/228) | minor | `harmonic-interval-connected` / `-comparable` | Both records state the same Erdős 288 frontier without cross-linking the companion localization/`Q_K` equivalence; cross-link missing in both README/Lean READMEs. |

## Validation notes

- W14-LIT-C-01 (Masoudi) was independently verified against the SFU Summit thesis PDF (posted 6 Nov 2026, record search 24 Nov 2026) and scoped to Corollary 2, not the distinct general layered Theorem 1/T-depth contribution.
- W14-LITA-02 (inexact-gradient) was explicitly qualified in the public draft as an anonymous/unrefereed/AI-assisted research candidate with no priority claim; confidence lowered to medium.
- W14-LITB-01 evidence was revised to the exact companion Theorem 1/abstract wording and singular example; W14-CROSS-01 was qualified to record-level missing companion disclosure (Lean headers/README expose the copied files at file level).
- W14-STAT-02 and W14-CROSS-01 are manifest relationships `expands`/`extends` of existing public issues; they were submitted as separate live issues because both add unlisted affected files and standalone acceptance criteria.
- Formal-trust slice had zero net-new candidates and zero unverified trust findings.

## Fix PRs

- Opened [#229](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/pull/229) (`fix/wave14-scientific-docs-batchA`): ISSUE-166, ISSUE-168, ISSUE-169.
- Opened [#230](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/pull/230) (`fix/wave14-scientific-docs-batchB`): ISSUE-170, ISSUE-171, ISSUE-172.
- Updated existing PRs:
  - [#124](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/pull/124): ISSUE-173 (MUB Theorem 4 H2 unitary).
  - [#143](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/pull/143): ISSUE-175 and ISSUE-176 (harmonic copy disclosure and frontier cross-links).
  - [#166](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/pull/166): ISSUE-174 (harmonic value-two Lean README).
  - [#167](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/pull/167): ISSUE-167 (inexact-gradient caveat).
- All six PRs report `MERGEABLE` after the push. Root README/site catalogue and PDF/GUIDE regeneration remain maintainer follow-up where represented separately from record READMEs.

## Verification

- Issue preflight: 11 ready; live create succeeded (`#218–#228`); all live bodies passed private-path/internal-ID hygiene checks; `submission-result.json` records 188 submitted.
- `checks/validate_audit.py`: **108/108 PASS**.
- `checks/validate_dataset.py`: **45/45 PASS**; deep validator **54/54 PASS**.
- Local rebuild status: `audits/wave12-lean-rebuild-summary.json` and results show **210/210 math roots success, 0 failures**; RNT-LIGHT checks remain green.
