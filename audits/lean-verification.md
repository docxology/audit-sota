# Lean Formalization and Verification Audit — SOTA Research Catalogue

**Audit date:** 2026-12-24 (America/Los_Angeles) · **Snapshots:** 2026-12-25 UTC
**Target:** `continuable-intelligence/continuable-intelligence-mathematical-results` at pinned `fa9259a13ae1a2f902e2bbe50e4909ff180f4154`
**Public catalogue:** <https://sotaresearch.org/catalogue.html>
**Machine-readable data:** `data/lean_static_audit.json`

## BLUF

The 202-result catalogue is structurally complete and unusually clean at the proof-text level: 210 Lake roots, all on Lean `v4.33.1`, all pinning one Mathlib revision, with no `sorry`, `admit`, `axiom`, `native_decide`, `unsafe`, `opaque`, `extern`, or `implemented_by` in code. There are 4,232 Lean files and 1,270 README declaration links; no link is broken, out of range, or mismatched by declaration name or namespace.

The verification claim is narrower than the public wording. At the pinned commit the workflow ran 13 builds and reused 197 projects by exact content-addressed input match; 12 of the 13 builds succeeded and **one project — `ExactGapFamilyTwo` — never completed a full-project build** before the 350-minute job timeout. The latest run at the pinned SHA is **cancelled**, so the `Lean checked` badge does not certify the 202-result tree; the last overall successful run (`e18ec6c`) built zero projects and certified the then-184-result tree only by ancestor reuse. The last successful run that actually built proofs was `50927171072` at `e7d8a14`.

The CI design is defensible: inputs are compared by git mode + blob ID, the base is the last successful ancestor, and successful groups from failed pushes are recovered. The main residual gap is assurance depth, not honesty of the proof text: no independent proof checker (`nanoda`, `leanchecker`, `lean4checker` all disabled), no CI gate on `sorry`/axiom/`native_decide`, and binary Mathlib cache artifacts are a trust boundary.

## Scope and evidence

Read-only source clone at the pinned commit (15 commits, 202 problem directories, 210 Lake roots, 4,232 `.lean` files, 404 PDFs, 481-line README). GitHub evidence from `sources/github/` (`workflow_runs.json`, `jobs/*.json`, `logs/run-*.log`, `workflow_file_lean.yml`, `repo.json`, `pinned_commit.json`, `commits.json`). Site snapshot from `sources/site/` (fetched 2026-12-25 UTC).

No Lean toolchain was installed and no kernel re-check was performed. The local machine has `lean`, `lake`, and `elan`, but only toolchains `v4.35.0` and `v4.36.0`; the target requires `v4.33.1`. All conclusions below are source, metadata, and CI-log conclusions.

## 1. Project inventory

| Item | Result |
|---|---|
| Problem directories | 202 |
| Lake roots | 210 |
| Multi-root problems | 7 (one with 3 roots; six with 2) |
| `.lean` files | 4,232 |
| PDFs | 404 (exactly 2 per problem) |
| Problem READMEs | 202/202 |
| Problem `lean/` directories | 202/202 |
| Lakefile types | 208 `lakefile.toml`, 2 `lakefile.lean` (`isoholonomic-exact-minimum`, `unitary-evolution-dilations`) |
| `lean-toolchain` | 210/210 = `leanprover/lean4:v4.33.1` |
| `lake-manifest.json` parses | 210/210 |
| Mathlib revision | one revision, `0df444a360eaa60ab8c11dca51a86af692955474` (210/210) |
| Manifest package types | 1,890 git packages; 0 path dependencies |
| Direct `require` | Mathlib only (208 TOML + 2 Lean lakefiles) |
| `leanOptions` | `autoImplicit=false`, `relaxedAutoImplicit=false`, `warningAsError=true` on all roots (208 TOML; 2 Lean lakefiles carry the same entries) |
| Entry module | 210/210 found |
| Root `README.md` | 208/210; missing for `G1Odd` and `G1Window` (problem-level `lean/README.md` present) |
| `Statement.lean` | 192 files across 165 roots / 157 problems; 45 problems have none and prove directly |
| Layout exceptions | none: every problem has 2 PDFs, `README.md`, and `lean/` |

Multi-root problems (7): `exact-query-all-gaps` (3 roots), `g1-stability-and-zames-falb`, `hadwiger-matching-reduction-plane-seven`, `harmonic-valence-quadratic-pencils`, `lieb-thirring-sum-three`, `mub-ten-six-parity-classes`, `pair-mortality-rational-parameters` (2 each).

The 210 roots are individually recorded in `data/lean_static_audit.json` under `inventory.roots`, including toolchain, manifest fields, Mathlib revision, direct requires, lakefile targets, entry file, statement files, and README presence. The 202 problem records are under `inventory.problems`.

## 2. Static trust and loophole scan

Method: comment/string-aware Lean lexer (nested `/- -/`, line comments, strings, char literals), plus naive raw regex counts. Both are reported because the gap is itself evidence: 44 `native_decide` tokens and 20 `admit` tokens exist in comments, but **zero in code**.

| Pattern | Raw hits | Code hits | Files (code) | Assessment |
|---|---:|---:|---:|---|
| `sorry` | 0 | 0 | 0 | none |
| `admit` | 20 | 0 | 0 | all comment prose |
| `axiom` (token) | 6 | 0 | 0 | all comment prose |
| `axiom` declaration | 0 | 0 | 0 | none |
| `constant` declaration | 18 | 0 | 0 | none; 39 code hits are identifiers such as `QFDefinable.constant` |
| `opaque` declaration | 0 | 0 | 0 | none |
| `unsafe` | 8 | 0 | 0 | all comment prose |
| `implemented_by` | 0 | 0 | 0 | none |
| `@[extern]` / `extern` | 0 | 0 | 0 | none |
| `native_decide` | 44 | 0 | 0 | all comment prose, several explicitly saying “no native_decide” |
| `bv_decide` | 0 | 0 | 0 | none |
| `#exit` | 0 | 0 | 0 | none |
| `#eval` | 0 | 0 | 0 | none |
| `run_tac` | 0 | 0 | 0 | none |
| `elab` / `elab_rules` | 0 | 0 | 0 | none |
| `macro` / `macro_rules` | 1 | 1 | 1 | one benign tactic macro (`cyc` → `simp …; omega`) in `ConwayThrackle/RankParitySum.lean:228` |
| `initialize` | 0 | 0 | 0 | none |
| `IO` | 0 | 0 | 0 | none |
| `addDecl` / `axiomDecl` | 0 | 0 | 0 | none |
| `sorryAx` / `ofReduceBool` | 0 | 0 | 0 | none |
| `partial def` | 0 | 0 | 0 | none |
| `run_cmd` | 1 | 1 | 1 | one **positive** axiom self-audit in `UnitaryDilation.lean:12` |
| `decide` | 6,844 | 6,354 | 577 | kernel-trusted `decide`; acceptable |
| `#print axioms` | 230 | 230 | 68 | informational self-audits; not a CI gate |

The single `run_cmd` (`problems/unitary-evolution-dilations/lean/UnitaryDilation.lean:12`) imports `Lean.Util.CollectAxioms` and checks that nine main declarations depend only on `propext`, `Classical.choice`, and `Quot.sound`; it throws on any other axiom. This is a strong local control, not a loophole. The single `macro` expands to `simp` and `omega`; it does not produce `sorry` and does not add declarations.

### Performance / warning-suppression settings

- `set_option autoImplicit false`: 2,650 code occurrences; no `autoImplicit true`.
- `set_option warningAsError false`: 0; all lakefiles set `warningAsError=true`.
- `linter.* false`: 444 suppressions in 282+ files. The largest is `linter.style.longLine false` in **282 files** (235 with `in`, 47 standalone). This is precisely the linter that failed the `00d8007` run; the three failing lines were shortened, but the check remains disabled in many files.
- `maxHeartbeats`: 442 occurrences in 134 files. Maximum **40,000,000** in `exact-query-all-gaps/lean/ExactGapFamilyTwo/ExactGapFamilyTwo/BaseH4.lean:488` — the same module that ran out of the 350-minute job budget.
- `maxRecDepth`: maximum 100,000 in `BorceaDegreeFour/CertL.lean:35`.
- `synthInstance.maxSize`: maximum 1,000,000 in `ExactUnbalanceFive/DataDenominators.lean:158`.
- No `moreLeanArgs`, `weakLeanArgs`, `precompileModules`, `script`, `buildType`, `srcDir`, or `extraDepTargets` in any lakefile. The only custom lakefile field is module `globs` (module selection, not code execution).

## 3. README declaration links

Parsed all 1,270 `](lean/<path>#L<n> "Namespace.symbol")` links in the 202 problem READMEs; resolved each target against the pinned tree; matched the declaration at the linked line (tolerance ±4 lines), including dotted declaration names and the enclosing namespace.

| Result | Count |
|---|---:|
| Total links | 1,270 |
| Problems with ≥1 link | 202/202 |
| Titled / untitled | 904 / 366 |
| Broken path | 0 |
| Line out of range | 0 |
| Declaration not found | 0 |
| Title/name mismatch | 0 |
| Namespace mismatch | 0 |
| Theorem/lemma target | 1,208 |
| `def` target | 61 |
| `abbrev` target | 1 |
| `example` target | 0 |
| Main link is theorem/lemma | 202/202 |
| Main link has `sorry`/`admit` in body span | 0 |

Non-theorem links are dominated by `Statement` specifications and helper definitions in “Formal scope” tables; they are not presented as proof links. Three READMEs lead with a `Statement` definition before the first theorem (`exact-query-all-gaps`, `thrackle-pattern-laws-even-eight`, `zaremba-bound-five-powers-of-seven`); the main-link check therefore falls back to the first theorem, not the first link. 134 problems have an explicit `.main` title link; the remaining 68 use declaration-level links, and in a 10-project sample the first theorem is sometimes a component (`main_eight`, `Shaped.isZaremba`, `DEmb.condK_comap`, `three_mem`) rather than the single top-level theorem. This is a discoverability/precision issue, not a broken citation.

`Statement.lean` defines a `Prop` (usually `def Statement : Prop := …`), not a theorem. The proof is elsewhere, e.g. `QubitMubBlocks/Main.lean:189` (`theorem main : Statement`), `RationalPlateauGap/Main.lean:156` (`theorem main : Statement`), `ExactUnbalanceEight/Main.lean:79` (`theorem main : Statement`), and `ZarembaSeven/Doubling.lean:222` (`theorem statement_of_odd_shaped … : Statement`). 45 problems have no `Statement.lean`; their README links target the proof declarations directly. In the sample, main declarations exist, are theorem/lemma, and are non-sorry.

## 4. CI verification coverage

### 4.1 Run history

15 workflow runs observed (all `lean.yml`, all on `main`). The decisive runs:

| Run | Commit | Conclusion | Builds | Notes |
|---|---|---|---|---|
| 46982714685 | `dc2042a` | success | 45 | initial 45-result tree; all groups built |
| 48877345746 | `7ee92fc` | success | 186 build successes / 184 projects | anchor for 185 of the 197 reused projects |
| 50927171072 | `e7d8a14` | success | 27 build successes / 13 projects | last successful run that built proofs |
| 50964215943 | `e18ec6c` | success | 0 | plan-only: 13 withdrawn projects, build job skipped; 184-result tree certified by reuse |
| 51430986641 | `00d8007` | failure | 7 build successes | groups 2/4 success (6 projects); groups 1/3/5 failed |
| **51438228280** | **`fa9259a`** | **cancelled** | 15 build successes / 13 projects | groups 2–5 success (12 projects); group 1 cancelled at 350 min |

### 4.2 Pinned-SHA disposition (210/210)

| Disposition | Count | Meaning |
|---|---:|---|
| Direct success at pinned SHA | **12** | built and succeeded in run `51438228280` groups 2–5 |
| Recovered from failed run `00d8007` | **6** | successful in groups 2/4 of run `51430986641`; reused at pinned |
| Direct at `e7d8a14` / run `50927171072` | **6** | exact input match to a project built successfully then; reused at pinned |
| Direct at `7ee92fc` / run `48877345746` | **185** | exact input match to the large successful run; reused at pinned |
| **Never a full successful project build** | **1** | `ExactGapFamilyTwo`; cancelled at pinned; no successful ancestor with the same input tuple |
| **Total** | **210** | |

So: **12 direct at the pinned SHA, 197 reused by exact content match, 1 never fully built**. 209/210 roots have direct build evidence at some observed successful or partially successful run; the missing one is a sub-project of `exact-query-all-gaps`.

### 4.3 The cancelled group and the one missing project

Run `51438228280` group 1 contained only `problems/exact-query-all-gaps/lean/ExactGapFamilyTwo`; the job ran 350 minutes and was cancelled at `2026-12-24T08:28:57Z`. Its log shows `ExactGapFamilyTwo.BasePackG5` completed in **5,096 s** (~85 min), then `BaseH4` started and was interrupted (`KeyboardInterrupt`; `##[error]The operation was canceled`). `BaseH4` carries `set_option maxHeartbeats 40000000` and the workflow comment records 45.8 GiB RSS for that module.

The project's exact input tuple (`ca29b87046ca7be9`) exists only at `fa9259a`, `7b4591f`, and `37cdde5` — none of which has a successful workflow run. It was never reused, and no earlier successful run built the same inputs. Its modules that did compile (including `BasePackG5`) are not a full-project success.

### 4.4 The 00d8007 failures and repairs

Run `51430986641` at `00d8007` failed three groups:

- **Group 1** (`ExactGapFamilyTwo`): exit code 143 / “runner has received a shutdown signal” after 27 modules; the failure was infrastructure, not a Lean error.
- **Group 3**: style linter errors `ConwayThrackle/RankParity.lean:148:100` and `CurveIndex/Jump.lean:357:100` (“This line exceeds the 100 character limit”).
- **Group 5**: `ZarembaSeven/Glue.lean:176:100`, same style linter.

All three lines are repaired at the pinned commit: `RankParity.lean:148` is 96 chars, `Jump.lean:357` is 70, `Glue.lean:176` is 86. The repairs are consistent with the pin, and the affected projects then built successfully at the pinned SHA (groups 3/4/5). The pinned build did **not** fail on these style errors.

### 4.5 Workflow recovery logic

The workflow (`sources/github/workflow_file_lean.yml`) is content-addressed:

1. `inventory(ref)` reads `git ls-tree -rz` and hashes every file under each Lake root by git mode + blob ID; `README.md` is excluded; `lean-toolchain` and `lake-manifest.json` are mandatory (`:81–111`).
2. The base is the newest successful `push`/`workflow_dispatch` run that is an ancestor of `HEAD` (`:43–63`).
3. Projects whose complete input tuple matches a base/ancestor project are skipped and reported as reused (`:149–194`).
4. Failed pushes between the previous push and `HEAD` are mined for successful build groups; the plan log's `group N: paths` lines are crossed with successful jobs, and matching inputs are marked verified (`:113–171`).
5. Only selected projects are built; dependency signature is toolchain + manifest packages minus `inputRev`, so a tag and a commit resolving to the same revision group together (`:173–194`).

This is a sound design **if** the ancestor run itself was sound: reuse is transitive. The pinned plan trusted `e18ec6c`, whose run built nothing and trusted `e7d8a14`; `e7d8a14` built 13 and trusted `7ee92fc`; `7ee92fc` built the 184-project tree. The log explicitly records 197 reuses, 7 recovered projects at `00d8007`, and 7 “identical to verified” moves. The one input tuple with no successful ancestor is `ExactGapFamilyTwo`.

## 5. Claim check: site, README, badge

- **Site claim** (`sources/site/about.html:56`): “Our GitHub workflow builds every project.” At the pinned SHA the workflow built **13** and reused **197**; one was cancelled. The sentence is not literally true per run.
- **README claim** (`README.md:460`): “builds new and changed Lean projects … reuses a successful check when the project sources, build configuration, toolchain and lock file match a verified project.” This is accurate and matches the workflow.
- **Badge** (`README.md:3`) points at `lean.yml?branch=main`. The latest run at `fa9259a` is **cancelled**, so the badge is not a green check for the 202-result tree. The last successful run (`e18ec6c`) is a **zero-build** plan-only run over the 184-result tree; the last successful run with builds (`e7d8a14`) is older than the 202-result catalogue.
- **Site revision**: `sources/site/assets/results.js:4` and `about.html:70` both name `fa9259a…`, matching the pinned commit. The site snapshot is internally consistent with the source pin.
- **Site result count**: 202 results in the source; the site’s “202 results” label is consistent.

## 6. CI security and trust boundaries

| Control / boundary | Observation | Assessment |
|---|---|---|
| Action pinning | `actions/checkout@11bd719…` (twice), `leanprover/lean-action@38fbc41…` | Pinned by full SHA; good |
| Permissions | `contents: read`, `actions: read` | Read-only; good |
| Triggers | `push`, `pull_request`, `workflow_dispatch` | No `pull_request_target`; good |
| PR code execution | `pull_request` runs `lake build` on PR content | Arbitrary Lean/lakefile code on hosted runner with read token; residual, standard for proof CI |
| Checkout credentials | `persist-credentials: false` on both checkouts (`:33`, `:229`) | Good |
| Independent checking | `nanoda: false`, `leanchecker: false`, `lean4checker: false` in lean-action | No independent kernel/proof checker; only Lean's kernel |
| `sorry`/axiom gate | No grep/assertion for `sorry`, `axiom`, `native_decide`, `ofReduceBool` | A future contributor could add an axiom or `native_decide`; `warningAsError=true` catches `sorry` warnings but not `native_decide` |
| Mathlib cache | `lake exe cache get` / `cache clean!` (`:296–298`); `use-mathlib-cache: false` only disables lean-action's own cache | Precompiled Mathlib `.olean` binaries are a binary trust boundary; pinned Mathlib revision mitigates version drift, not a compromised cache |
| Toolchain | `lean-action` installs the `lean-toolchain` pin | Standard; toolchain download is a trust boundary |
| Shell injection | Plan/build Python uses `subprocess` argument lists, not `shell=True`; project paths are resolved from git | No obvious injection; `bash -e -c` for swap uses a fixed script |
| Token handling | `GH_TOKEN` only in plan; build jobs do not receive it; `actions: read` needed for run history | Reasonable; a PR that modifies the workflow can still run with the token on `pull_request` |
| Repository hygiene | `repo.json` license `null`; no `LICENSE`, `SECURITY.md`, `CODEOWNERS` | Missing license/security policy; public repo |

The CI is not a security boundary against a malicious contributor: `pull_request` executes project code on a hosted runner with a read-only token. The practical impact is limited by read-only permissions, ephemeral runners, and the public repository. The bigger integrity risk is **silent verification weakening** (axioms, `native_decide`, disabled linters, cache substitution), not token theft.

## 7. Findings

Severity = impact on the verification claim; confidence = evidence strength. Observation vs inference is stated where relevant.

| ID | Severity | Confidence | Finding | Evidence |
|---|---|---|---|---|
| **LV-01** | Medium | High | The public claim “workflow builds every project” overstates the pinned run: 13 selected, 12 succeeded, 1 cancelled, 197 reused. | `sources/site/about.html:56`; `run-51438228280.log` (“Building 13 of 210 … reusing 197”); `jobs/51438228280.json` |
| **LV-02** | High | High | `ExactGapFamilyTwo` has no full-project successful build in any observed run. Group 1 timed out at 350 min after `BasePackG5` (5,096 s); `BaseH4` was interrupted. No successful ancestor has the same input tuple. | `run-51438228280.log`; `exact-query-all-gaps/lean/ExactGapFamilyTwo`; input hash `ca29b87046ca7be9`; `ci.coverage` |
| **LV-03** | Medium | High | The latest pinned run is cancelled; the last overall success (`e18ec6c`) built zero projects and certified 184 results only by reuse. The last successful run with builds (`e7d8a14`) predates the 202-result catalogue. | `workflow_runs.json`; `run-50964215943.log`; `run-50927171072.log`; `ci.summary` |
| **LV-04** | Medium | High | 197/210 roots at the pin are verified only by ancestor reuse; 12 are direct. The chain is transitive and ultimately anchors at `7ee92fc` (185), `e7d8a14` (6), `00d8007` (6). | `ci.coverage`; `run-51438228280.log`; `run-48877345746.log` |
| **LV-05** | Info (positive) | High | No `sorry`, `admit`, `axiom`, `native_decide`, `unsafe`, `opaque`, `extern`, `implemented_by`, `#exit`, `#eval`, `initialize`, `addDecl`, or `partial def` in code. Raw tokens are comments; 6,354 `decide` hits are kernel-trusted. | `data/lean_static_audit.json` `static_scan.patterns`; `UnitaryDilation.lean:12`; `RankParitySum.lean:228` |
| **LV-06** | High | High | No independent proof checker and no CI gate on axioms/`sorry`/`native_decide`. `#print axioms` (230 occurrences) is informational; only one project's `run_cmd` asserts allowed axioms. | `workflow_file_lean.yml:252–260`; logs `nanoda: false`, `leanchecker: false`, `lean4checker: false`; `static_scan.print_axioms_count` |
| **LV-07** | Medium | High | Warning suppression is widespread: 282 files disable `linter.style.longLine`, 444 linter suppressions total; `maxHeartbeats` reaches 40,000,000 in `BaseH4.lean:488`. This does not make proofs unsound but weakens the checks that caught `00d8007`. | `static_scan.set_options`; `BaseH4.lean:488`; `RankParity.lean:148` etc. |
| **LV-08** | Low | High | Two multi-root projects (`G1Odd`, `G1Window`) lack a per-root `README.md`; the problem-level `lean/README.md` exists. The “each project's formalization notes” wording is slightly broad. | `inventory.root_readme_missing`; `problems/g1-stability-and-zames-falb/lean/{G1Odd,G1Window}` |
| **LV-09** | Info (positive) | High | README links are clean: 1,270 links, 0 broken/out-of-range/name/namespace mismatches; 1,208 theorem/lemma targets; 202/202 main links are theorem links. 62 non-theorem links are definitions/`Statement` specs. | `readme_links.totals`; `readme_links.mismatches`; `readme_links.main_links` |
| **LV-10** | Low | High | `Statement.lean` defines a `Prop` in 157 problems; 45 prove directly. 134 problems have an explicit `.main` README link; 68 use declaration-level links, sometimes to a component rather than the top-level theorem. No semantic statement/proof disconnect was found in the sample; all targets are non-sorry. | `inventory.statement_*`; `readme_links.main_links`; `QubitMubBlocks/Main.lean:189`; `RationalPlateauGap/Main.lean:156`; `ZarembaSeven/Doubling.lean:222` |
| **LV-11** | Medium | Medium | Residual CI trust: `pull_request` executes project Lean/lake code with a read token; Mathlib olean cache and toolchain downloads are binary trust boundaries; repository has no license/security policy; no independent checker. SHA pinning and read-only permissions are good. | `workflow_file_lean.yml:14–21,227–260,296–298`; `repo.json`; logs |
| **LV-12** | Low | High | Metadata: commit is unsigned; no tags/releases; no `LICENSE`/`SECURITY.md`/`CODEOWNERS`; site snapshot is hash/ETag-bearing and the site commit matches the pin. Git metadata alone is editable; tree/run SHAs and exact input hashes are the stronger evidence. | `pinned_commit.json`; `commits.json`; `repo.json`; `sources/site/MANIFEST.json`; `results.js:4` |
| **LV-13** | Info (positive) | High | All 210 roots are on `v4.33.1` with one Mathlib revision; 1,890 git packages, no path deps; 202/202 problems have exactly 2 PDFs, README, and `lean/`; 7 multi-root problems. | `inventory.toolchains`, `inventory.mathlib_revs`, `inventory.layout_exceptions` |
| **LV-14** | Medium | High | Reproducibility is partial: source and build inputs are pinned, but no local kernel build or independent replication was performed. Direct reproduction tier is not assessed; the audit establishes source/CI consistency, not mathematical truth. | This audit; `ci.local`; no `v4.33.1` locally |

## 8. Coverage table (210 Lake roots)

The table below enumerates every root at the pinned SHA. “Direct” means a successful build of the exact input tuple at that run; “reuse” means the pinned plan skipped it because the exact input tuple matched a verified project.

### Full 210-row coverage table

Counts: **12 direct at pinned** · **197 reused** (6 recovered at `00d8007`, 6 direct at `e7d8a14`, 185 direct at `7ee92fc`) · **1 never fully built** (`ExactGapFamilyTwo`).

<details><summary>Expand the 210-root table</summary>

| # | Lake root | Disposition | Evidence |
|---:|---|---|---|
| 1 | `problems/borcea-one-variance-degree-four/lean` | `direct_pinned_success` | direct @ 51438228280 (fa9259a), group 2 |
| 2 | `problems/bordered-horn-copositive-six-parrilo/lean` | `direct_pinned_success` | direct @ 51438228280 (fa9259a), group 5 |
| 3 | `problems/exact-query-all-gaps/lean/ExactQueryAllGaps` | `direct_pinned_success` | direct @ 51438228280 (fa9259a), group 4 |
| 4 | `problems/hadwiger-matching-reduction-plane-seven/lean/HadwigerAndPlane` | `direct_pinned_success` | direct @ 51438228280 (fa9259a), group 5 |
| 5 | `problems/harmonic-valence-quadratic-pencils/lean/ColumnTwoPencil` | `direct_pinned_success` | direct @ 51438228280 (fa9259a), group 4 |
| 6 | `problems/lieb-thirring-sum-three/lean/LiebThirringPair` | `direct_pinned_success` | direct @ 51438228280 (fa9259a), group 4 |
| 7 | `problems/mub-ten-six-parity-classes/lean/MubTenMaximum` | `direct_pinned_success` | direct @ 51438228280 (fa9259a), group 4 |
| 8 | `problems/pair-mortality-rational-parameters/lean/PairMortalityFinite` | `direct_pinned_success` | direct @ 51438228280 (fa9259a), group 5 |
| 9 | `problems/ppt-squared-four-cptp-bridge/lean` | `direct_pinned_success` | direct @ 51438228280 (fa9259a), group 5 |
| 10 | `problems/thrackle-pattern-laws-even-eight/lean` | `direct_pinned_success` | direct @ 51438228280 (fa9259a), group 3 |
| 11 | `problems/tridisc-tetrablock-least-size-three/lean` | `direct_pinned_success` | direct @ 51438228280 (fa9259a), group 5 |
| 12 | `problems/zaremba-bound-five-powers-of-seven/lean` | `direct_pinned_success` | direct @ 51438228280 (fa9259a), group 4 |
| 13 | `problems/binary-rota-basis-ranks-four-five/lean` | `reuse_recovered_00d8007` | recovered @ 51430986641 (00d8007), group 2 |
| 14 | `problems/depolarizing-threshold-bracket/lean` | `reuse_recovered_00d8007` | recovered @ 51430986641 (00d8007), group 2 |
| 15 | `problems/hadwiger-matching-reduction-plane-seven/lean/HadwigerNelsonSeven` | `reuse_recovered_00d8007` | recovered @ 51430986641 (00d8007), group 4 |
| 16 | `problems/hamiltonian-cayley-p-times-two/lean` | `reuse_recovered_00d8007` | recovered @ 51430986641 (00d8007), group 4 |
| 17 | `problems/lieb-thirring-sum-three/lean/LiebThirringSum` | `reuse_recovered_00d8007` | recovered @ 51430986641 (00d8007), group 4 |
| 18 | `problems/mub-ten-six-parity-classes/lean/MubSixMaximum` | `reuse_recovered_00d8007` | recovered @ 51430986641 (00d8007), group 2 |
| 19 | `problems/adversarial-estimation-radius/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 3 |
| 20 | `problems/affine-recovery-gap/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 4 |
| 21 | `problems/aliquot-smooth-totients/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 2 |
| 22 | `problems/almost-periodic-cesaro/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 5 |
| 23 | `problems/alternating-projections-quadratic/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 4 |
| 24 | `problems/anderson-numerical-radius/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 5 |
| 25 | `problems/arborescence-exchange-distances/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 5 |
| 26 | `problems/arborescence-packing-distances/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 4 |
| 27 | `problems/atomic-dual-ternary-sextics/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 4 |
| 28 | `problems/b3-liminf-limsup-block-law/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 3 |
| 29 | `problems/b3-lower-limit/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 4 |
| 30 | `problems/balanced-nyman-positive-gain/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 4 |
| 31 | `problems/barrier-degree-margin/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 2 |
| 32 | `problems/barycenter-support-three/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 3 |
| 33 | `problems/bcmp-k1-h1/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 2 |
| 34 | `problems/bcmp-k10-reset-uniformisation/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 3 |
| 35 | `problems/bcmp-k11-landing-ambiguity/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 3 |
| 36 | `problems/bcmp-k12-segment-coherence/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 3 |
| 37 | `problems/bcmp-k14-public-bound/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 5 |
| 38 | `problems/bcmp-k2-gs-memory/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 2 |
| 39 | `problems/bcmp-k3-theorem-r/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 2 |
| 40 | `problems/bcmp-k4-compressed-gs/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 4 |
| 41 | `problems/bcmp-k5-binary-simulation/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 5 |
| 42 | `problems/bcmp-k6-profile-tower/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 3 |
| 43 | `problems/bcmp-k7-hs-memory/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 5 |
| 44 | `problems/bcmp-k8-residual-index/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 2 |
| 45 | `problems/big-match-two-horizons/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 2 |
| 46 | `problems/binary-tree-minors-in-bipartite-doubles/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 3 |
| 47 | `problems/bipartite-three-moves/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 4 |
| 48 | `problems/bipyramid-fuglede/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 4 |
| 49 | `problems/block-jacobi-lieb-thirring/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 4 |
| 50 | `problems/borsuk-projectors-eleven/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 4 |
| 51 | `problems/casas-alvero-support-f1/lean` | `reuse_ancestor_direct` | reuse; direct @ 50927171072 (e7d8a14), group 4 |
| 52 | `problems/cell-gramian-output-control/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 3 |
| 53 | `problems/chebyshev-center-location/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 5 |
| 54 | `problems/chebyshev-center-regularization/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 2 |
| 55 | `problems/chowla-cosine-doubling/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 4 |
| 56 | `problems/chromatic-memory-borel-games/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 5 |
| 57 | `problems/circulant-copositive-six-parrilo/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 5 |
| 58 | `problems/coatom-fiber-certificates/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 2 |
| 59 | `problems/common-compact-support/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 2 |
| 60 | `problems/commuting-dilation-lower-bound/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 3 |
| 61 | `problems/cone-filtrations-general/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 4 |
| 62 | `problems/copositive-hierarchy-strictness/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 2 |
| 63 | `problems/coprime-density-bound/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 3 |
| 64 | `problems/cyclic-sign-ppt-squared-four/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 4 |
| 65 | `problems/direct-lifts-of-flow-moves/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 2 |
| 66 | `problems/divisible-cptp-intrinsic-time/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 5 |
| 67 | `problems/dominated-competitive-spectral-radius/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 5 |
| 68 | `problems/drift-p-minimum-time/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 4 |
| 69 | `problems/dual-mean-value-two-critical/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 4 |
| 70 | `problems/e8-classical-bound/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 5 |
| 71 | `problems/equiangular-seventh-triangle-free/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 5 |
| 72 | `problems/evolution-dilations/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 3 |
| 73 | `problems/exact-detours/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 4 |
| 74 | `problems/exact-mass-closure/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 3 |
| 75 | `problems/exact-query-all-gaps/lean/ExactUnbalanceEight` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 1; built as `problems/exact-query-unbalance-eight/lean` |
| 76 | `problems/exact-query-unbalance-eight/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 1 |
| 77 | `problems/exact-query-unbalance-five/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 4 |
| 78 | `problems/exact-query-unbalance-four/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 3 |
| 79 | `problems/exact-query-unbalance-seven/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 2 |
| 80 | `problems/exact-query-unbalance-six/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 5 |
| 81 | `problems/five-point-fuglede/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 2 |
| 82 | `problems/fixed-signal-realization/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 4 |
| 83 | `problems/foguel-hankel-car-bound/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 3 |
| 84 | `problems/four-point-fuglede/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 5 |
| 85 | `problems/frozen-semigroup-products/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 3 |
| 86 | `problems/g1-absolute-stability-interval/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 4 |
| 87 | `problems/g1-stability-and-zames-falb/lean/G1Odd` | `reuse_ancestor_direct` | reuse; direct @ 50927171072 (e7d8a14), group 4; built as `problems/g1-odd-zames-falb-threshold/lean` |
| 88 | `problems/g1-stability-and-zames-falb/lean/G1Window` | `reuse_ancestor_direct` | reuse; direct @ 50927171072 (e7d8a14), group 2; built as `problems/g1-window-hierarchy-reaches-margin/lean` |
| 89 | `problems/gaussian-line-coprime-mappings/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 3 |
| 90 | `problems/gaussian-ridge-approximation/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 3 |
| 91 | `problems/golomb-ruler-distribution/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 4 |
| 92 | `problems/graph-complement-nu/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 5 |
| 93 | `problems/guarded-forest-certificates/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 5 |
| 94 | `problems/harmonic-cubic-chebyshev-four/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 5 |
| 95 | `problems/harmonic-cubic-chebyshev-ratio/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 3 |
| 96 | `problems/harmonic-interval-comparable/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 5 |
| 97 | `problems/harmonic-interval-connected/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 4 |
| 98 | `problems/harmonic-interval-region/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 4 |
| 99 | `problems/harmonic-interval-second-floor/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 3 |
| 100 | `problems/harmonic-interval-unit-fraction/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 3 |
| 101 | `problems/harmonic-interval-value-two-count/lean` | `reuse_ancestor_direct` | reuse; direct @ 50927171072 (e7d8a14), group 5 |
| 102 | `problems/harmonic-interval-value-two/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 5 |
| 103 | `problems/harmonic-valence-column-two/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 5 |
| 104 | `problems/harmonic-valence-quadratic-pencils/lean/LundbergFamilyCap` | `reuse_ancestor_direct` | reuse; direct @ 50927171072 (e7d8a14), group 4; built as `problems/lundberg-family-column-two-cap/lean` |
| 105 | `problems/hyperplane-cells-circumradius/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 2 |
| 106 | `problems/inexact-gradient-worst-case/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 2 |
| 107 | `problems/isoholonomic-exact-minimum/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 4 |
| 108 | `problems/isoholonomic-mixed-tightness/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 5 |
| 109 | `problems/kalman-discrete-period-three/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 5 |
| 110 | `problems/kippenhahn-seven-irreducible-pair/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 3 |
| 111 | `problems/kochen-specker-measure/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 5 |
| 112 | `problems/kuramoto-four-cluster-saddle/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 3 |
| 113 | `problems/laplacian-signed-forts/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 4 |
| 114 | `problems/lattice-irreducible-transference/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 4 |
| 115 | `problems/lipsdp-exactness/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 4 |
| 116 | `problems/low-rank-kalman-bucy/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 5 |
| 117 | `problems/matrix-completion-threshold/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 3 |
| 118 | `problems/matrix-moments-crossed-lines/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 4 |
| 119 | `problems/matrix-moments-least-rank/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 3 |
| 120 | `problems/metzler-reachable-reduction/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 5 |
| 121 | `problems/nuclear-bias-dimension/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 3 |
| 122 | `problems/nuclear-bias-pairs/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 5 |
| 123 | `problems/odd-coefficient-lehmer-constant/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 5 |
| 124 | `problems/oja-subspace-tracking/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 3 |
| 125 | `problems/order-convexity-of-exact-masses/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 5 |
| 126 | `problems/orthonormal-bases-dimensions/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 2 |
| 127 | `problems/orthonormal-bases-sharpness/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 4 |
| 128 | `problems/orthonormal-bases-spark/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 5 |
| 129 | `problems/pair-mortality-rational-parameters/lean/PairMortalityOrbit` | `reuse_ancestor_direct` | reuse; direct @ 50927171072 (e7d8a14), group 4; built as `problems/pair-mortality-orbit-padic-trap/lean` |
| 130 | `problems/partition-polytope-diameter/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 4 |
| 131 | `problems/partition-polytope-distances/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 3 |
| 132 | `problems/passive-projection-products/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 2 |
| 133 | `problems/path-cover-route-search/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 3 |
| 134 | `problems/pauli-layer-t-count/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 5 |
| 135 | `problems/pentablock-rational-dilation/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 5 |
| 136 | `problems/pointwise-noise-multipliers/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 3 |
| 137 | `problems/polyak-target-misspecification/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 3 |
| 138 | `problems/positive-polynomial-adiabatic-reductions/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 5 |
| 139 | `problems/positive-realization-order/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 5 |
| 140 | `problems/posterior-compression-regret/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 3 |
| 141 | `problems/power-domination-reconstruction/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 4 |
| 142 | `problems/prescribed-rates-range/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 2 |
| 143 | `problems/prescribed-unobservable-kernel/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 4 |
| 144 | `problems/projected-competitive-spectral-radius/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 5 |
| 145 | `problems/psd-tar-hamilton-cycle/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 3 |
| 146 | `problems/quadratic-line-coprime-mappings/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 5 |
| 147 | `problems/quantum-reset-speed-limit/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 4 |
| 148 | `problems/qubit-mub-blocks/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 4 |
| 149 | `problems/qubit-mub-incompatibility/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 3 |
| 150 | `problems/qubit-ppt-no-symmetric-extension/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 4 |
| 151 | `problems/qutrit-superactivation-certificate/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 5 |
| 152 | `problems/rational-plateau-gap/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 5 |
| 153 | `problems/reachable-predecessors/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 3 |
| 154 | `problems/real-complex-output-feedback/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 2 |
| 155 | `problems/ridge-depth-separation/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 3 |
| 156 | `problems/root-lines-grothendieck/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 4 |
| 157 | `problems/scalar-target-sdp/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 3 |
| 158 | `problems/sector-three-by-three-excess/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 3 |
| 159 | `problems/sector-two-by-two-constant/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 2 |
| 160 | `problems/sectorial-product-eigenvalues/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 4 |
| 161 | `problems/seidel-volume-sampling/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 5 |
| 162 | `problems/sharp-sdp-regularizer/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 4 |
| 163 | `problems/sinkhorn-uniform-contraction/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 2 |
| 164 | `problems/small-maximal-sidon-sets/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 4 |
| 165 | `problems/small-noise-recovery/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 2 |
| 166 | `problems/sparse-moment-extensions/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 4 |
| 167 | `problems/spider-path-covers/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 4 |
| 168 | `problems/ssm-function-composition/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 3 |
| 169 | `problems/ssm-one-family-explicit/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 3 |
| 170 | `problems/ssm-one-family/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 4 |
| 171 | `problems/stabilizer-rank-galois/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 5 |
| 172 | `problems/subdivided-trees-e-positivity/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 2 |
| 173 | `problems/subsampled-gaussian-privacy/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 3 |
| 174 | `problems/switched-lyapunov-pieces/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 4 |
| 175 | `problems/switched-lyapunov-ratio/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 4 |
| 176 | `problems/switched-minimal-generic/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 4 |
| 177 | `problems/switched-minimal-realization/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 3 |
| 178 | `problems/switched-observability-conjecture/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 4 |
| 179 | `problems/ternary-cone-filtrations/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 3 |
| 180 | `problems/tetrablock-parrott-four-by-four/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 5 |
| 181 | `problems/three-position-memory/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 5 |
| 182 | `problems/threshold-entropy-product-measures/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 5 |
| 183 | `problems/toeplitz-splitting-explicit/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 3 |
| 184 | `problems/token-sliding-distances/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 3 |
| 185 | `problems/totient-pair-omega/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 4 |
| 186 | `problems/tree-cover-degeneracy/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 3 |
| 187 | `problems/tree-path-covers/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 4 |
| 188 | `problems/tree-slides-not-quadratic/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 5 |
| 189 | `problems/triangular-two-paving-limit/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 5 |
| 190 | `problems/triangular-two-paving/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 2 |
| 191 | `problems/two-colour-rado-numbers/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 2 |
| 192 | `problems/two-column-equality/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 4 |
| 193 | `problems/two-moves-on-bipartite-polytopes/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 5 |
| 194 | `problems/unitary-evolution-dilations/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 5 |
| 195 | `problems/varopoulos-quadratic-constant/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 5 |
| 196 | `problems/vertex-cover-reconfiguration-kernel/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 4 |
| 197 | `problems/vicinal-prefix-counting/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 5 |
| 198 | `problems/volume-sampling-gap/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 3 |
| 199 | `problems/weyl-divisible-not-generated/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 5 |
| 200 | `problems/wigner-dilation-bounds/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 3 |
| 201 | `problems/wilmshurst-column-two-excess/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 3 |
| 202 | `problems/witsenhausen-cheap-control-rate/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 5 |
| 203 | `problems/witte-pgroup-hamiltonian/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 3 |
| 204 | `problems/word-hankel-rank-one/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 2 |
| 205 | `problems/zames-falb-discrete-no-multiplier/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 4 |
| 206 | `problems/zames-falb-two-frequencies/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 3 |
| 207 | `problems/zaremba-powers-of-ten/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 2 |
| 208 | `problems/zaremba-two-seven-family/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 5 |
| 209 | `problems/zero-diagonal-two-paving/lean` | `reuse_ancestor_direct` | reuse; direct @ 48877345746 (7ee92fc), group 2 |
| 210 | `problems/exact-query-all-gaps/lean/ExactGapFamilyTwo` | `pinned_attempt_cancelled` | cancelled @ 51438228280 group 1; no successful ancestor with identical inputs |

</details>


## 9. Method application log

Every assigned method was applied; “limited” states where evidence could not carry the method to its full standard.

| Method | Application | Outcome / limit |
|---|---|---|
| `critical_review.code_security_review` | Reviewed workflow trust boundaries, permissions, token handling, shell construction, cache/toolchain supply chain, and silent-failure patterns in the plan/build Python (`sources/github/workflow_file_lean.yml`). | Found no shell-injection sink; found read-only permissions and SHA-pinned actions; residual PR code execution and binary cache trust. No dynamic exploit testing. |
| `critical_review.reproducibility_assessment` | Inventoried source, pins, toolchain, manifest, CI runs, and coverage; assessed direct/replication tiers. | Partial reproducibility: inputs and CI commands are pinned; no independent execution or kernel re-check. Direct tier not assessable locally; result match is based on CI logs, not a local build. |
| `critical_review.red_team_review` | Enumerated adversarial bypasses: `sorry`/axiom/`native_decide`, warning suppression, metaprogramming, cache substitution, reuse-logic abuse, badge/claim overstatement. Scored exploitability × impact. | Highest-priority paths are silent verification weakening (no axiom/`native_decide` gate) and timeout-driven coverage gaps; no evidence of exploitation. Recommendations in §10. |
| `critical_review.threat_model_review` | Independently derived actors/surfaces: contributor, compromised dependency/cache, runner, workflow author, site publisher, reader. Compared to present controls. | Missing controls: independent checker, axiom/`sorry` gate, license/security policy, explicit cache verification. Reuse logic is a strength, not a missing control. |
| `osint_integrity.metadata_integrity_check` | Checked git commit/tree/run SHAs, site commit, snapshot hashes/ETags, timestamps, toolchain/manifest fields. | Internal consistency high: site commit matches pin; run head SHAs match commits; tree SHA present. Git metadata is unsigned/editable; no embedded PDF metadata check. |
| `counterintelligence.indicators_of_deception_analysis` | Applied MOM/POP/MOSES/EVE to the claim-evidence mismatch (“builds every project” vs 13 direct/197 reuse/1 cancelled). | **Deception likelihood: low/inconclusive.** No motive/means evidence; README is precise; no proof loopholes. The mismatch is better explained by stale marketing copy and incremental CI semantics. Alternative (deliberate overstatement) is not supported but cannot be excluded without author intent evidence. |
| `research_methods.evidence_grading` | Graded source clone, git history, CI logs/jobs, site snapshot, README links, static scan. | Source/git and CI logs: high quality/high relevance. Site copy: medium quality (public claim, no independent execution). Static scan: high for textual presence, medium for semantic completeness. Gaps: no local kernel run, missing logs for some old runs, no PDF metadata. |
| `research_methods.analytic_confidence_assessment` | Scored source quality, corroboration, assumption load; applied weakest-dimension rule. | Core inventory/static/link findings: **high**. CI coverage counts: **high** (logs/jobs). CI trust/security implications: **medium** (static review, no dynamic test). Deception: **low/inconclusive**. Overall: high for factual coverage, medium for trust conclusions; no claim exceeds its weakest evidence. |

## 10. Red-team / threat-model recommendations

1. **Add a CI gate** that greps code (comment-aware) for `sorry`, `admit`, `axiom`, `constant`, `opaque`, `unsafe`, `implemented_by`, `@[extern]`, `native_decide`, `ofReduceBool`, and `partial def`; fail on any hit. This is cheap and closes the silent-weakening path.
2. **Assert `#print axioms`**: run a small `run_cmd`/script over every `main`/`Statement` declaration and fail on anything outside `propext`, `Classical.choice`, `Quot.sound`. The existing `UnitaryDilation` audit is a template.
3. **Enable an independent checker for a sample** (`nanoda` or `lean4checker`) on the 12 direct builds, or at least on the new/changed projects; keep the kernel as the primary checker.
4. **Resolve the `ExactGapFamilyTwo` gap**: either raise the job timeout / split `BaseH4`, or verify the exact input tuple at a successful ancestor and record the anchor. Until then, do not claim the 202-result tree is fully built.
5. **Align the site copy** with the README: “builds new and changed projects; reuses exact verified inputs; the run log lists selected projects.” Avoid “builds every project” unless a `scope=all` run succeeds.
6. **Pin/verify the Mathlib cache** (hash manifest) or document it as a trust boundary; keep `use-mathlib-cache: false` for lean-action but note the manual `cache get`.
7. **Add a license and security policy**; decide whether `pull_request` from forks needs approval before running project code.
8. **Reduce blanket `linter.style.longLine false`** where feasible; it is not a soundness control, but it is the check that caught the `00d8007` failures.

## 11. Limitations and unknowns

- No local Lean 4.33.1 build or kernel re-check; no independent proof checker. The audit cannot confirm mathematical truth, only source/CI consistency.
- Comment/string stripping is best-effort. Lean string interpolation and unusual syntax could hide code from the scanner; raw counts are reported alongside code counts.
- Some old workflow runs have no logs (`47460104042`, `47459124592`, `47459951637`, `50908627515`, `50926237645`, `51434246709`, `51434650475`); coverage for their projects is inferred from later successful runs and content-addressed matches, not from their own logs.
- The 185 “direct at 48877345746” anchors come from parsed group/matrix lines; the run reports 186 build successes, and one extra root shares an identical input tuple. The exact per-project job-to-project mapping for heavy modules is not needed for coverage but is not independently re-executed.
- PDF metadata (author/date/producer) was not extracted; the audit covers git/CI/site metadata, not the 404 PDFs.
- The `Statement.lean`/main-theorem mapping is sampled, not semantically proved for every problem. The static scan shows no `sorry`, but it cannot prove that a `Statement` definition faithfully encodes the prose claim.
- The deception assessment is low-confidence by design: it evaluates evidence and plausible mechanisms, not author intent.

## 12. Next checks (discriminating)

1. Install Lean 4.33.1 + Mathlib cache and build 3 samples: one direct-at-pinned (`borcea-one-variance-degree-four`), one reused-at-`7ee92fc` (`affine-recovery-gap`), and `ExactGapFamilyTwo` (expect the timeout). Compare `#print axioms` and build success.
2. Run a comment-aware `grep` gate over the pinned tree and confirm zero code hits for the high-risk set; compare to this report.
3. Re-run `ExactGapFamilyTwo` with a larger timeout/split `BaseH4`; if it succeeds, the one coverage gap closes.
4. Ask the authors to confirm whether the site sentence is intended literally; compare site commit history to see whether it predates the incremental workflow.
5. Verify the Mathlib cache artifact hashes against the Mathlib release manifest for `0df444a…`; if no hash manifest exists, treat the cache as trusted infrastructure.
6. Extract PDF metadata for a sample of 10 notes and compare author/date/producer fields to the git commit dates; this is the remaining metadata-integrity check.

## 13. Evidence grading (summary)

| Evidence | Quality | Relevance | Weight |
|---|---|---|---|
| Pinned source clone (git tree, 4,232 Lean files) | High (direct, versioned) | High | Primary |
| Git history / exact input hashes | High (content-addressed) | High for reuse claims | Primary |
| Workflow runs/jobs/logs | High for observed runs; medium for missing logs | High | Primary for CI coverage |
| Site snapshot | Medium (public claim; snapshot hashes/ETags) | High for claim check | Corroborating |
| README links | High (exact lines/names) | High for declaration mapping | Primary |
| Static scan | High for textual presence; medium for semantic coverage | High | Primary with caveat |
| Local execution | Absent | — | Gap |

**Analytic confidence:** high for inventory, static no-loophole result, README-link integrity, and the 12/197/1 coverage split; medium for the trust/security implications and the transitive-reuse assurance; low/inconclusive for deception. The weakest link is the absence of an independent kernel/proof check and the single unbuilt project; the next discriminating check is a local build of `ExactGapFamilyTwo` and a sample of reused projects.
