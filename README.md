# audit-sota — comprehensive CogSecSkills audit of the SOTA RESEARCH catalogue

**Audit date** 2026-12-24 (America/Los_Angeles, snapshots 2026-12-25 UTC)
**Target:** <https://sotaresearch.org/catalogue.html> and `continuable-intelligence/continuable-intelligence-mathematical-results` at pinned commit `fa9259a13ae1a2f902e2bbe50e4909ff180f4154`
**Method library:** [CogSecSkills](https://github.com/docxology/CogSecSkills) v1.8.0 — **100/100 methods applied** across 7 groups
**Public repository** [docxology/audit-sota](https://github.com/docxology/audit-sota). The [manuscript may be published](docs/manuscript/README.md#publication) subject to third-party rights.
**Errata:** this README reflects the 2026-12-25 red-team corrections; see [`ERRATA.md`](ERRATA.md) for all 63 errors, canonical figures, and the superseded stale values retained in original source reports.

---

## BLUF

The catalogue is a **real, structurally complete, unusually clean Lean-formalized collection** (202 records, 210 Lake roots, 4,232 Lean files across all 10 fields) whose **publication, verification, and identity trust signals are weaker than presented**. The strongest evidence is local to the formal artifacts; the weakest is the collection-level assurance narrative (badge, CI coverage, independent-audit claim, autonomy claim, release history, and identity/durability).

**What holds up**
- **202/202 records complete:** README, research note PDF, GUIDE PDF, Lean project all present; 404 unique PDFs; 202 distinct ids/titles/summaries; 0 duplicate PDF hashes; `papers.js` ↔ catalogue ↔ sitemap ↔ invitation counts reconcile.
- **Lean source is clean by static and CI evidence:** 210 Lake roots all pin Lean `4.33.1` and one Mathlib revision (`0df444a360eaa60ab8c11dca51a86af692955474`); 1,270 README declaration links (1,267 unique declarations: 1,207 theorem, 1 lemma, 61 def, 1 abbrev) resolve to existing Lean declaration lines with 0 broken paths, 0 out-of-range lines, 0 name/namespace mismatches; **0 `sorry`, 0 `admit`, 0 `axiom` declarations, 0 `native_decide`, 0 `unsafe`** in code (44 `native_decide`/20 `admit` raw hits are prose comments). One benign `run_cmd` is an axiom self-audit; one benign `macro` is a tactic abbreviation. 230 `#print axioms` lines and 6,354 code-stripped `decide` occurrences (583 explicit `decide +kernel`).
- **Citations are real and largely traceable:** 352/360 arXiv/DOI mentions resolved (97.8%) at the 2026-12-25 snapshot; the 6 failures were 4 Zenodo DOIs rate-limited (HTTP 429, not dead/fabricated) and those resolved on a later live recheck (all 187 linked arXiv IDs, 26 DOIs and 9 Zenodo records resolve live); 41/42 other URLs 2xx and 1 redirect; 70 record READMEs explicitly disclose “cited, not read” (121 explicit statements; 79 records / 133 statements under the broader regex); no fabricated or dead identifier, no link-text author mismatch, and no DOI metadata gap found; site/README source-link parity clean.
- **Privacy engineering is comparatively strong:** GA4 opt-in only, default denied; GPC/DNT honored; ad features off; cookies deleted on decline; contact form posts with no-referrer and credentials omitted.
- **No evidence of malicious intent, fabricated data, astroturfing, coordinated inauthentic behavior, or a concealed proof failure.** The 13-result withdrawal returned all content (5 restorations, 7 absorbed into 3 consolidated studies, 1 restructured/strengthened). Analytic estimate of coordinated campaign: ~0.04 [0.01–0.10].

**Highest-severity findings**
1. **Lean verification is incomplete at the published commit — `Lean checked` badge is failing.** Run `51438228280` at `fa9259a` is **cancelled**. Across 210 Lake roots: **12 direct build successes** (groups 2–5), **197 content-addressed ancestor-reused**, and **1 never built — `problems/exact-query-all-gaps/lean/ExactGapFamilyTwo`** (group 1 hit the 350-minute timeout after `BasePackG5` completed and `BaseH4` was interrupted). The latest overall successful run (`e18ec6c`, the withdrawal commit) built **zero** projects; the last substantive green build was `e7d8a14` at 197 results (run `50927171072`). About says “Our GitHub workflow builds every project”; the pinned run selected 13 and built 12, while the root README describes incremental reuse accurately. (`GH-01`, `GH-02`, `LV-02`, `LV-03`, `CI-03`, `SE-01`, `CR-01`)
2. **An “independent audit” is claimed widely but no audit artifact is public.** **195/202** guide PDFs contain “independent audit” and the claim “complete proof checked by the Lean proof assistant”; **45/202** carry the detailed footnote (extracted, built with pinned deps, only axioms `propext`/`Classical.choice`/`Quot.sound`, SHA-256 binding, note comparison); **150/202** mention the audit without that detail; **7/202** lack the phrase (`borcea-one-variance-degree-four`, `bordered-horn-copositive-six-parrilo`, `casas-alvero-support-f1`, `harmonic-interval-value-two-count`, `harmonic-valence-quadratic-pencils`, `pair-mortality-rational-parameters`, `ppt-squared-four-cptp-bridge`). `lieb-thirring-sum-three` does contain the phrase; strict contiguous-string matching yields 193 phrase / 45 detailed / 148 generic / 9 exceptions only because `golomb-ruler-distribution/GUIDE.pdf` extracts a stray glyph (robust scan/rendered page: 195/45/150/7). No auditor, report, SHA-256 list, or axiom-check output exists in the repo, and the public workflow implements none of those checks. (`SE-02`, `OS-19`)
3. **“Fully autonomous” / “autonomously produces mathematical proofs” is unsubstantiated.** No method, model/provider, human-oversight, autonomy boundary, failure-rate, or evaluation page exists; the site never mentions AI/LLM/model/agent. The first public README said humans “assembled and reviewed” the first 45 results; commit `99d5fe0` replaced that with “Every result… was obtained autonomously” on 4 Dec. (`SE-03`, `CS01-03`, `OS-18`)
4. **The 21 Dec 2026 release was withdrawn; the README row was deleted and the current site list omits it.** 13 results were published at `b520eda` (collection 197), withdrawn 5h36m later at `e18ec6c` (back to 184). The README row was deleted in git; the current site releases array has no 21 Dec row (no pre-withdrawal site capture exists, so site-row removal is unverified). 23 Dec’s “18 results” = **9 genuinely new + 9 re-releases** covering the 13 withdrawn entries (5 same-path restorations, 7 absorbed into 3 consolidated studies, 1 restructured); 5 restored entries reset their date to 23 Dec; seven re-published entries (five restored + two consolidated) dropped explicit first-paragraph ownership/“precise form” caveats present in their withdrawn versions (two were in `lean/README.md`; prior 4-of-5 estimate superseded by fresh diff). Nothing remains withdrawn; public git history retains the withdrawal and the 21 Dec row. (`GH-04`, `GH-05`, `GH-06`, `CS01-01`, `MS-CS2-06`, `CR-04`)
5. **Catalogue summaries drop the self-attribution hedge.** 76 READMEs say “a precise form, stated by us” (or equivalent); only 8 catalogue summaries keep it — **68 drop the qualifier**. Example: `tetrablock-parrott-four-by-four` loses the Mandal–Ray attribution. (`CR-12`)
6. **Identity and durability are thin.** Three brands (SOTA RESEARCH, Continuable Intelligence, SOTA PROJECT) resolve to one renamed personal-style GitHub **User** (id 741586, created 2011-04-20, display “Artist 0.4”, formerly `alvovich`), one contributor, 15 unsigned commits, 0 stars/forks, 0 open issues/PRs, 0 tags/releases; no license, no legal entity/team/funding, no named human, Google Form contact with no MX. Domain created **2026-12-23T18:46Z** (TLS 24 Dec; ~31 h / ~25 h old at capture); repo created **2026-12-02**; the claimed 27 Nov first release predates both and is supported only by same-publisher PDF timestamps. (`SE-04`, `SE-05`, `SE-06`, `SE-07`, `SE-08`, `OS-01`, `OS-02`)
7. **Provenance artifacts are partly fixed/placeholder or missing.** 184/202 note PDFs have fixed/placeholder `CreationDate` values (139 share a 2025-11-24 08:00 PST placeholder + 6 guides = 145 PDFs; 45 share 2026-11-26 16:00 PST; only 18 newest vary) — consistent with a deterministic build epoch, not evidence of falsification. `build-catalogue.cjs` (named in both generated site files) is absent; catalogue summaries are editorial paraphrases; the 169-name index derives from PDF bibliographies, not READMEs; attribution map covers 132/202 records, leaving 70 uncredited (55 cite arXiv: 52 via URL + 3 text-only). (`OS-03`, `OS-05`, `CI-04`)
8. **The catalogue is not 202 independent projects.** No literal duplicates, but 177 cross-problem Lean hash groups duplicate 428 files (10.1%; all groups: 181 groups / 436 files, with 255 redundant copies beyond 3,977 unique hashes); nested/embedded projects include `exact-query-all-gaps` embedding all 25 files of `exact-query-unbalance-eight`, `qubit-mub-blocks`/`qubit-mub-incompatibility` sharing a 21-file base, and `g1-stability-and-zames-falb` embedding 18 files of `g1-absolute-stability-interval` (14 nested/related pairs listed in `data/cross_result_audit.json`). With source/Lean links, 202 records collapse to **109 research-family components** (43 multi-record clusters covering 136 records; 66 isolated). Relation graph: 206 edges, 113 total components (42 with edges, 36 complete cliques, 71 isolates), 5 cross-field edges. (`XR-01`–`XR-05`, `CI-05`, `CI-09`)
9. **Statement-faithfulness is sampled, not established.** 45-record stratified sample: 32 aligned, 10 aligned with caveat, 3 verdict-level `weakened_or_restated`, 0 direct contradictions. SF-01 flags **7** records whose main/Statement proposition is strictly weaker than README prose (the 3 verdict-level cases plus 4 disclosed weaker-Statement caveats). One record (`thrackle-pattern-laws-even-eight`) lists an unproved `def Statement : Prop` (Conway conjecture) among theorem-table rows; two further records use no `Statement.lean` (SF-06). `exact-query-all-gaps` says “each checked by the Lean kernel” though `ExactGapFamilyTwo` never built. (`SF-01`–`SF-04`)

**Per-result audit (202/202):** 28 `supported`, 158 `supported_with_caveats`, 16 `minor_issues`; 0 `material_issues`, 0 high/critical record-level findings. Severity: 52 info, 142 low, 8 medium. Summary accuracy: 191 match, 11 partial. 764 claims: 403 well-supported, 254 hedged-adequately, 104 not-assessable, 2 overclaim, 1 unsupported. 787 findings: 489 info, 289 low, 9 medium (raw chunk counts). See [`results/result-audits.md`](results/result-audits.md). The chunks retain stale per-result citation/CI narratives (114 of 117 citation ‘not attempted’ records; 29 CI records) and an old medium-severity set; the red-team corrections and corrected medium membership are in [`ERRATA.md`](ERRATA.md) and [`red-team/CORRECTIONS.json`](red-team/CORRECTIONS.json).

**Bottom line for readers and citers:** use the catalogue as a **source of checkable formal artifacts at a pinned commit**, not as a peer-reviewed corpus, an independently audited collection, or an all-green verification. Verify each record’s README/Lean linkage and build, check citations and statement packaging, cite the exact commit, and note the absence of a license. Analytic estimate of at least one material prose/formal mismatch across the corpus: **0.65 [0.45–0.82]**; estimate that the 169-name index is intended as endorsement: **0.02** (site says “Names follow the printed credits”; README lacks the caveat).

---

## Scope and method

| Dimension | Coverage |
|---|---|
| Catalogue records | **202/202** individually audited (`results/chunks/chunk-01…20.json`, `results/result-audits.json`) |
| CogSecSkills | **100/100 methods** across SAT (34), cognitive_security (24), critical_review (12), osint_integrity (10), counterintelligence (8), information_environment (7), research_methods (5) — see [`METHOD_MATRIX.md`](METHOD_MATRIX.md) |
| Technical audits | site/entity, GitHub history & CI, Lean formalization, citations/provenance, catalogue integrity, cross-result consistency, statement faithfulness (`audits/`) |
| Evidence snapshot | pinned source clone (15 commits, 5,684 blobs, 187 MB), site pages/assets (27 hashed), GitHub API runs/jobs/7 logs, WHOIS/DNS/TLS, live citation probes |
| Validation | `python3 checks/validate_dataset.py` (45 default checks), `python3 checks/validate_audit.py` (final gate), 202/202 per-result schema + coverage validation |

**Method and limitations** are detailed in [`METHODOLOGY.md`](METHODOLOGY.md). Key limits: no local Lean 4.33.1 kernel rebuild (host has 4.35/4.36); citation resolution is metadata-level and time-stamped; novelty search was a bounded 15-claim sample; no internal records (generation logs, audit artifacts, funding, intent). The audit is **defensive and evidence-first**; intent is not inferred where benign explanations exist. Two candidate anomalies dissolved under testing: the withdrawal was editorial consolidation (content preserved), and the 23 Dec CI failures were three 100-character lint errors, not suppression.

---

## Findings and reports

- **[`ERRATA.md`](ERRATA.md)** — authoritative red-team errata: all 63 corrections organized by impact, canonical corrected figures, 16 numeric conflicts, dropped/duplicate/plausible/refuted claims. Machine-readable [`red-team/CORRECTIONS.json`](red-team/CORRECTIONS.json); method and verdict table in [`red-team/README.md`](red-team/README.md).
- **[`FINDINGS.md`](FINDINGS.md) / [`findings.json`](findings.json)** — consolidated register: **250 findings** (29 high, 102 medium, 52 low, 67 info; no critical) from **16 sources**, with source IDs preserved; cross-report overlaps remain visible but are **not independent corroboration** (the red-team pass found repeated cogsec restatements; see [`ERRATA.md`](ERRATA.md)).
- **Technical audits**
  - [`audits/github-history-and-ci.md`](audits/github-history-and-ci.md) — commits, release arithmetic, withdrawal mapping, 15 CI runs, verification coverage, workflow recovery logic, attribution.
  - [`audits/lean-verification.md`](audits/lean-verification.md) — 210-root inventory, static trust scan, 1,270 declaration-link verification, CI coverage, workflow/security review.
  - [`audits/citations-and-provenance.md`](audits/citations-and-provenance.md) — citation extraction/resolution, author/title/version checks, cited-not-read, priority language, novelty sample.
  - [`audits/catalogue-integrity.md`](audits/catalogue-integrity.md) — counts, bijections, matrices, graph metrics, claim-vs-artifact checks.
  - [`audits/site-and-entity.md`](audits/site-and-entity.md) — identity, domain/hosting, claims matrix, privacy/security, ethics, trust signals.
  - [`audits/cross-result-consistency.md`](audits/cross-result-consistency.md) — duplication, nested projects, near-duplicates, family collapse, cross-source consistency.
  - [`audits/statement-faithfulness.md`](audits/statement-faithfulness.md) — 45-record stratified informal-to-formal comparison.
  - [`audits/deep-scientific-audit.md`](audits/deep-scientific-audit.md) — 202-record deep statement/definition/priority/axiom-claim follow-up (20 candidates: 4 major, 14 medium, 2 minor; 0 critical) with failed-slice closure and residual gaps.
  - [`audits/continuation-audit.md`](audits/continuation-audit.md) — 2026-12-26 continuation wave: post-pin `d4a06d4` delta, deep candidate validation, remaining 159 PDFs + 151 definitions (202/202 total coverage), live site/security/CI, 38 new validated issue drafts (3 new major; 23 medium; 12 minor).
  - [`audits/remaining-issues-audit.md`](audits/remaining-issues-audit.md) — 2026-12-26 remaining-issue sanitization/submission wave: 47 public-sanitized submissions (total 91 live), 4 resolved/withdrawn drafts, and docs-only PRs #36, #84, #85, #86.
  - [`audits/fresh-wave2-audit.md`](audits/fresh-wave2-audit.md) — 2026-12-26 fresh wave-2 audit: 202 summary comparisons and RNT-LIGHT read-only audit produced 7 validated issues (total 98 live) and 11 new docs/governance PRs (#87–#95, #100, RNT-LIGHT #14; #14 later superseded by #15).
  - [`audits/wave3-continuation-audit.md`](audits/wave3-continuation-audit.md) — 2026-12-26 wave-3 continuation: adversarial review of 15 open PRs, corrections to #89/#90, RNT digest/governance replacement PR #15, and eight new docs/workflow PRs #101–#108.
  - [`audits/wave4-continuation-audit.md`](audits/wave4-continuation-audit.md) — 2026-12-26 wave-4 continuation: five feasibility scouts, five new docs/config PRs #109–#113, PR #93 removed-record disclosure, and RNT PR #15 oracle/canary documentation.
  - [`audits/wave5-scientific-audit.md`](audits/wave5-scientific-audit.md) — 2026-12-26 wave-5 scientific audit: six parallel scouts and failed-slice recovery produced 10 new validated issues (7 math priority/citation, 3 RNT verification/citation), live #115–#121 and RNT-LIGHT #16–#18, plus PRs #114 and #122–#125 and RNT PR #15 / PR #102 updates.
  - [`audits/wave6-scientific-audit.md`](audits/wave6-scientific-audit.md) — 2026-12-26 wave-6 scientific audit: seven read-only scouts across the 12 newest math records and RNT-LIGHT produced 4 new validated math issues (1 medium, 3 minor; live #129–#132), with PRs #126–#128 and #133–#135 and an updated PR #112; open PRs are 38 math-results PRs (all MERGEABLE) plus RNT-LIGHT #15.
  - [`audits/wave7-scientific-audit.md`](audits/wave7-scientific-audit.md) — 2026-12-26 wave-7 scientific audit: five new validated math attribution/citation issues (3 medium, 2 minor; live #136–#140), with issue-fix PRs #141–#145 and updates to PRs #90, #101, and #126.
  - [`audits/wave8-scientific-audit.md`](audits/wave8-scientific-audit.md) — 2026-12-26 wave-8 scientific audit: five new validated math attribution/literature issues (4 medium, 1 minor; live #146–#150), with PR #151 and updates to #90, #101, #108, #112, and RNT-LIGHT #15.
  - [`audits/wave9-scientific-audit.md`](audits/wave9-scientific-audit.md) — 2026-12-26 wave-9 scientific audit: eight new validated math attribution/citation issues (4 medium, 4 minor; live #154–#161), with new PRs #152–#153 and #162–#165; statement-fidelity and RNT-LIGHT scouts found no new defect.
  - [`audits/wave10-scientific-audit.md`](audits/wave10-scientific-audit.md) — 2026-12-26 wave-10 scientific audit: eleven new validated math attribution/literature/statement issues (6 medium, 5 minor; live #169–#179), with docs PRs #166–#168 and updated PR #103; independent validation confirmed every candidate.
  - [`audits/wave11-scientific-audit.md`](audits/wave11-scientific-audit.md) — 2026-12-26/27 wave-11 scientific audit and local Lean/Lake rebuild: six math priority/literature issues (#180–#185) and one RNT-LIGHT provenance issue (#19), with PRs #90/#152/#153/#166/#168 updated and PR #186 opened; RNT-LIGHT local build passed and math-results rebuild results are recorded in the report.
  - [`audits/wave12-scientific-audit.md`](audits/wave12-scientific-audit.md) — 2026-12-27 wave-12 exhaustive 202-record + RNT-LIGHT scientific audit: 13 parallel slices and independent validation produced 21 live issues (#187–#206, RNT-LIGHT #20; 2 medium, 19 minor), with PR #207 opened for nine non-overlapping documentation fixes; no critical/major scientific defect or false/vacuous Lean theorem confirmed.
  - [`audits/wave13-scientific-audit.md`](audits/wave13-scientific-audit.md) — 2026-12-27 wave-13 deep scientific audit: 13 slices (proof, priority, cross-record, RNT) produced 9 raw candidates; one threshold-entropy candidate was rejected by Fourier algebra and eight net-new minor attribution/citation issues were submitted live as #209–#216 (ISSUE-158 through ISSUE-165); no major/critical defect.
  - [`audits/wave14-scientific-audit.md`](audits/wave14-scientific-audit.md) — 2026-12-27 wave-14 audit: 50-record priority/literature sweep, formal-trust scan of 210 Lake roots and build logs, cross-record/RNT and statement-fidelity slices; 11 net-new issues submitted live as #218–#228 (1 medium, 10 minor); no formal-trust faults; PR #229/#230 opened and #124/#143/#166/#167 updated.
  - [`audits/wave15-scientific-audit.md`](audits/wave15-scientific-audit.md) — 2026-12-27 wave-15 audit: zero-issue record pass, all-record frontier scan, shared-Lean disclosure audit, and RNT re-audit; six net-new minor issues submitted live as #231–#236 (ISSUE-177 through ISSUE-182); PR #237 opened and #153/#168 updated; RNT clean.
  - [`audits/wave16-scientific-audit.md`](audits/wave16-scientific-audit.md) — 2026-12-27 wave-16 critical semantic audit: 20 low-coverage records, all 202 Statement/formal-scope checks, semantic triviality and cross-record contradiction probes; no critical/major false theorem; four net-new issues submitted live as #238–#241 (one medium, three minor); PR #242 opened and #152/#217 updated.
- **CogSecSkills method reports** (`method-reports/`)
  - [`sat-01-structured-mapping.md`](method-reports/sat-01-structured-mapping.md) · [`sat-02-hypotheses-and-critique.md`](method-reports/sat-02-hypotheses-and-critique.md)
  - [`cogsec-01-narrative-and-trust.md`](method-reports/cogsec-01-narrative-and-trust.md) · [`cogsec-02-techniques-and-resilience.md`](method-reports/cogsec-02-techniques-and-resilience.md)
  - [`critical-review.md`](method-reports/critical-review.md) · [`osint-integrity.md`](method-reports/osint-integrity.md)
  - [`counterintelligence.md`](method-reports/counterintelligence.md) · [`information-environment.md`](method-reports/information-environment.md) · [`research-methods.md`](method-reports/research-methods.md)
- **Per-result audits:** [`results/result-audits.md`](results/result-audits.md), [`results/result-audits.json`](results/result-audits.json), [`results/result-flags.json`](results/result-flags.json), schema in [`results/AUDIT_SCHEMA.md`](results/AUDIT_SCHEMA.md).
- **Red-team errata and issue pack:** [`ERRATA.md`](ERRATA.md) · [`red-team/`](red-team/) · [`issues/README.md`](issues/README.md) — **215 itemized issue drafts** (12 major, 73 medium, 130 minor; **211 submitted live**, 4 resolved/withdrawn; ISSUE-043 merged into ISSUE-024) after independent adversarial review, the continuation wave, fresh wave-2, and the wave-5 through wave-21 scientific audits, plus 11 wave-14 issues (ISSUE-166 through ISSUE-176; 1 medium, 10 minor), 6 wave-15 issues (ISSUE-177 through ISSUE-182; all minor), 4 wave-16 issues (ISSUE-183 through ISSUE-186; 1 medium, 3 minor), 7 wave-17 issues (ISSUE-187 through ISSUE-193; all minor), 1 wave-18 issue (ISSUE-194; minor), 2 wave-19 issues (ISSUE-195 and ISSUE-196; both minor), and 2 wave-20 issues (ISSUE-197 major/P1 workflow-check integrity; ISSUE-198 minor README trigger wording), and 1 wave-21 issue (ISSUE-199 minor CORRECTIONS paper-change scope), including **10 new validated drafts** from wave-5 (7 math-results, 3 RNT-LIGHT; 2 medium, 8 minor), **4 new validated drafts** from wave-6 (4 math-results; 1 medium, 3 minor), **5 new validated drafts** from wave-7 (5 math-results; 3 medium, 2 minor), **5 new validated drafts** from wave-8 (5 math-results; 4 medium, 1 minor), **8 new validated drafts** from wave-9 (8 math-results; 4 medium, 4 minor), **11 new validated drafts** from wave-10 (11 math-results; 6 medium, 5 minor), and **6 new validated math drafts plus 1 RNT-LIGHT draft** from wave-11 (3 medium math, 3 minor math, 1 minor RNT), **20 new validated math drafts plus 1 RNT-LIGHT draft** from wave-12 (2 medium math, 18 minor math, 1 minor RNT), **16 schema-v2 wave-2 candidates** in `issues/candidates-wave2.json`, and **20 deep scientific/priority candidates** in `issues/candidates-deep.json`. **211 validated issues were submitted live** (194 math-results and 17 RNT-LIGHT) with results in [`issues/submission-result.json`](issues/submission-result.json); **4 drafts are resolved/withdrawn** (ISSUE-005/006/056 fixed at d4a06d4; ISSUE-037 withdrawn false positive). Open docs/governance PRs include math-results #36, #84–#95, #100–#114, #122–#128, #133–#135, #141–#145, #151–#153, #162–#168, #186, #207, #208, #217, #229, #230, #237, #242, #243, #250, #254, #258; RNT-LIGHT #15 (tracked in `issues/issues.json` and `audits/wave5-scientific-audit.md` through `audits/wave20-scientific-audit.md`). `scripts/submit_issues.py` remains dry-run by default unless `--submit --confirm-submit --execute` is passed.

### Medium-severity records (per-result layer)

| Record | Issue summary |
|---|---|
| `binary-rota-basis-ranks-four-five` | Summary says two occupancy conditions “suffice to settle the remaining frames and hence the binary rank-five case”; README states the conditions are open hypotheses and rank five is a reduction, not proved (overclaim, the remaining basis for medium severity). Has a successful direct group-2 build at `00d8007` on identical inputs; no pinned-HEAD direct build and no overall green run. |
| `exact-query-all-gaps` | Core root `ExactGapFamilyTwo` has no successful build at any commit; README says “each checked by the Lean kernel.” |
| `harmonic-valence-quadratic-pencils` | Attribution placeholder “SOTA PROJECT” for constructions (unsupported provenance); CI note corrected: `ColumnTwoPencil` direct group-4 success at `fa9259a`. |
| `borcea-one-variance-degree-four`, `casas-alvero-support-f1`, `bordered-horn-copositive-six-parrilo`, `harmonic-interval-value-two-count`, `ppt-squared-four-cptp-bridge` | Undisclosed 21 Dec withdrawal/republication; explicit ownership/“precise form” caveats dropped in seven re-published entries (these five plus g1-stability-and-zames-falb and pair-mortality-rational-parameters). |

*Red-team corrections: `lieb-thirring-sum-three` and `depolarizing-threshold-bracket` are downgraded to low (both have successful CI builds, including direct group builds at the pin and/or identical-input recovery at `00d8007`); `harmonic-interval-value-two-count` and `ppt-squared-four-cptp-bridge` are raised to medium for the missing/under-rated withdrawal-provenance finding; `binary-rota` remains medium solely for the summary overclaim. The consolidated JSON/Markdown retain raw chunk severities with an errata pointer.*

Additional cross-record issues: `graph-complement-nu` overclaims “We settle” when the README discloses a prior derivation; 70 records lack author-index attribution; several records have title/heading drift; 11 records have partial catalogue summaries (see per-result JSON).

### Analytic confidence summary (from `method-reports/research-methods.md`)

| Area | Confidence | Basis |
|---|---|---|
| Structural completeness and catalogue/site consistency | **High** | Exact recomputation across site, repo, README, sitemap, invitation; 0 mismatches |
| Lean source cleanliness and README declaration linkage | **High** | 4,232-file comment/string-aware scan; 1,270 links verified; 0 forbidden constructs in code |
| CI verification coverage at pin | **High** | Job logs + offline reproduction: 12 direct, 197 reused, 1 never built; badge failing |
| Citation existence and metadata accuracy | **High** | 352/360 resolved; spot checks pass; failures are rate limits/parser gaps |
| Statement faithfulness / mathematical correctness | **Low–Medium** | 45/202 sampled; SF-01 flags 7 records with weaker main/Statement propositions (3 verdict-level + 4 disclosed caveats), 0 contradictions; no proof checking |
| Novelty / priority | **Low** | Bounded 15-claim sample; no precedence established, but no systematic literature search |
| Intent / autonomy / audit provenance | **Unknown** | No internal records; artifacts are compatible with benign self-published project or overclaiming |

---

## Repository layout

```
audit-sota/
├── README.md, METHODOLOGY.md, FINDINGS.md, METHOD_MATRIX.md, findings.json
├── audits/                 7 technical audit reports + JSON mirrors in data/
├── method-reports/         9 CogSecSkills reports (MD + JSON), 100 methods
├── results/                per-result schema, 20 chunks (JSON+MD), consolidated audits/flags
├── data/                   normalized catalogue/papers/records, source manifest, inventories,
│                           Lean/citation/CI/cross-result/statement-faithfulness JSON
├── sources/                immutable site snapshot + GitHub API/jobs/log snapshots
├── scripts/                snapshot, dataset, Lean/catalogue/citation/history/consolidation scripts
└── checks/                 validate_dataset.py, validate_audit.py
```

### Reproduce and verify

```sh
# From the repository root, using the tracked evidence
python3 checks/validate_dataset.py
python3 checks/validate_audit.py
python3 scripts/consolidate_findings.py --check
python3 scripts/render_issue_pack.py --check-index
```

The default dataset validator checks the tracked JSON, record and chunk consistency,
inventory and manifest totals. Its final summary reports passes, failures and file
exceptions. Deep validation adds nine checks (54 total on a complete successful run).
It needs the target source tree at `fa9259a13ae1a2f902e2bbe50e4909ff180f4154`.
Set `SOTA_SOURCE` to that read-only checkout before running the optional command.

```sh
python3 checks/validate_dataset.py --deep --source "${SOTA_SOURCE:?set SOTA_SOURCE to the pinned checkout}"
```

To regenerate derived artifacts, see [verification](docs/verification.md).
`scripts/build_dataset.py` rebuilds `data/` from the pinned checkout and site snapshot.

Network-dependent live checks (citations, live probes, search samples) are cached in `data/citation_cache.json`; reruns vary with live state. Snapshot provenance and SHA-256 manifests are in `sources/site/MANIFEST.json`, `sources/github/SNAPSHOT.json`, and `data/source_manifest.json`.

### Recommended next checks / remediation

**Publisher-side:** (1) run `workflow_dispatch(scope=all)` at `fa9259a` or rebuild `ExactGapFamilyTwo` and the 197 reused roots locally and publish the receipts; (2) publish or withdraw the independent-audit claim and manifest (auditor, SHA-256 list, axiom output, note comparison); (3) restore the 21 Dec withdrawal row and add a correction log/tombstones; restore removed self-scoping caveats; (4) add license, operator identity, and autonomy/oversight statement; publish `build-catalogue.cjs`; (5) add CI gates for `sorry`/axiom/`native_decide` and independent kernel checking; (6) correct the 11 partial summaries and the 68 dropped “stated by us” hedges.

**Reader-side:** verify the specific record’s README→Lean declaration at the cited commit; require a green build (or build locally) for `ExactGapFamilyTwo` and any reused-only result before relying on “checked”; read the Formal verification/outside-Lean section; confirm citation and statement fidelity; do not treat the 169-name index as endorsement or the badge/audit footnote as attested without operator-supplied provenance.

---

*Audit conducted with CogSecSkills v1.8.0 (100 methods) by a multi-agent orchestration (36 report artifacts: 5 collection-level + 2 cross-cutting audits, 9 method reports, 20 per-result chunks; 37-agent process count including the orchestrator), with a red-team re-verification pass on 2026-12-25; read-only on target systems; no contact with the operator; evidence snapshots 2026-12-25 UTC. This is a defensive quality/provenance audit, not an allegation of fraud or bad faith.*
