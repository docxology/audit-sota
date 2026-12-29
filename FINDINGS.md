# Consolidated Findings Register

Target: SOTA RESEARCH catalogue (https://sotaresearch.org/catalogue.html) and `continuable-intelligence/continuable-intelligence-mathematical-results` at pinned commit `fa9259a13ae1a2f902e2bbe50e4909ff180f4154`.

Total findings: **250** · by severity: high=29, medium=102, low=52, info=67.

Findings below are the union of all technical audits, method reports, and high/critical per-record findings. Source IDs are preserved; overlapping findings across independent reports are left visible as convergence evidence rather than deduplicated. Machine-readable: `findings.json`.

## Guide claim correction

The [canonical census](red-team/live/guide_claims_canonical.json) found the independent-audit phrase in **195/202** GUIDE PDFs. **45** include the detailed footnote and **150** contain only the generic claim. `lieb-thirring-sum-three` contains the phrase.

**7** lack the phrase — `borcea-one-variance-degree-four`, `bordered-horn-copositive-six-parrilo`, `casas-alvero-support-f1`, `harmonic-interval-value-two-count`, `harmonic-valence-quadratic-pencils`, `pair-mortality-rational-parameters`, `ppt-squared-four-cptp-bridge`.

See [ERRATA.md](ERRATA.md) and [RT-SATINFO-01](red-team/CORRECTIONS.json) for the extraction difference. The [register edits](red-team/guide-register-edits.json) preserve the previous fields for OS-19, RM-11, RM-15, SAT1-08, SAT1-10, SAT1-11, SAT2-02, SAT2-17, SE-02. Other corrections remain in the errata.

## Findings by severity

### HIGH (29)

| ID | Source | Confidence | Finding | Evidence |
|---|---|---|---|---|
| CI-03 | catalogue-integrity | high | No successful Lean workflow run covers the pinned HEAD | sources/github/workflow_runs.json; README.md badge alt text 'Lean checked' |
| GH-01 | github-history-ci | high | Release log is written before verification; three of four release commits have red or cancelled runs | 99d5fe0 + run 47459124592 (cancelled, superseded by run 3); 13e636e + run 48856044837 (cancelled, groups 1/3 failure) |
| GH-02 | github-history-ci | high | ExactGapFamilyTwo has no successful build evidence at any commit, while its README claims kernel checking | run 51438228280 plan: 'group 1: problems/exact-query-all-gaps/lean/ExactGapFamilyTwo'; job 159134136944 cancelled at 350.1 min; BasePackG5 02:46:18-04:13:25 (87 min), BaseH4 04:13: |
| LV-02 | lean-verification | high | ExactGapFamilyTwo has no full-project successful build | sources/github/logs/run-51438228280.log; problems/exact-query-all-gaps/lean/ExactGapFamilyTwo |
| LV-06 | lean-verification | high | No independent checker and no axiom/native_decide gate in CI | sources/github/workflow_file_lean.yml:252-260; sources/github/logs/run-51438228280.log |
| CS01-01 | method:cogsec-01-narrative-and-trust | high | Withdrawn release invisible; withdrawn result URLs 404 | R5; R1 |
| CS01-02 | method:cogsec-01-narrative-and-trust | high | Verification claim contradicted by badge/CI at HEAD | L1; G3 |
| CS01-04 | method:cogsec-01-narrative-and-trust | high | Identity opacity and missing legal/licence metadata | G1; L5 |
| MS-CS2-06 | method:cogsec-02-techniques-and-resilience | high | The 21 Dec 2026 release (13 results, collection 197) was published and withdrawn within ~6h (commit e18ec6c), but neither the site log nor the README log records it; both show only 45/50/89/18 = 202. The correction is vi | sources/github/commits.json (b520eda 2026-12-21T21:56Z; e18ec6c 2026-12-22T03:32Z); source clone: git show --name-status e18ec6c (13 problem dirs deleted) |
| CR-01 | method:critical-review | high | Collection-level verification claim is false at the cited revision | site/about.html:56; sources/github/workflow_runs.json run 51438228280 conclusion=cancelled |
| CR-02 | method:critical-review | high | A green run can verify nothing | sources/github/workflow_runs.json run 50964215943 conclusion=success; sources/github/jobs/50964215943.json build job skipped |
| CR-03 | method:critical-review | high | 23 Dec publication sequence never had a fully green run | sources/github/logs/run-51430986641.log:1378 ConwayThrackle/RankParity.lean:148:100; sources/github/logs/run-51430986641.log:1388 CurveIndex/Jump.lean:357:100 |
| CR-04 | method:critical-review | high | Withdrawn release invisible; replacements silent | commit e18ec6c6 message 'Withdraw the publication of 21 December 2026: 13 results, 184 in the collection'; audits/github-history-and-ci.md §1.3 (13 withdrawn -> 9 returned entries; |
| CR-12 | method:critical-review | high | Summary layer drops the 'stated by us' novelty and attribution hedge | computed over site/assets/results.js summaries and 202 READMEs: 76 hedged, 8 kept, 68 dropped; problems/tetrablock-parrott-four-by-four/README.md:3 vs site summary |
| IE-PAR-01 | method:information-environment | high | Verification-signal concentration and failure: one badge; HEAD run group 1 hit its configured 350-min timeout at 5h50m; badge 'failing'; last substantive green at e7d8a14 (197 results) | E14; E19 |
| OS-04 | method:osint-integrity | high | “Builds every project” is not supported at the pinned commit; badge failing; one project never built | sources/site/about.html:56; sources/site/assets/publication.js:123 |
| RM-07 | method:research-methods | high | Statement fidelity and mathematical correctness are unverified; Lean verified cannot be read as prose theorem proved as stated | no fidelity audit; CE-08 |
| SAT1-01 | method:sat-01-structured-mapping | high | Exact inventory is supported (202 records/10 fields/45+50+89+18; 202 each README, research PDF, guide PDF and Lean dir; 210/210 pins; 1,267 declarations resolve) but flagship claims outrun evidence: C1/C2 autonomy and C9 | data/records_summary.md; data/catalogue_integrity.json#metrics |
| SAT1-04 | method:sat-01-structured-mapping | high | Publication precedes green verification: 21 Dec b520eda at 21:56Z; green build e7d8a14 (run 50927171072) at 23:39Z–00:42Z; withdrawal e18ec6c at 03:32Z (5h36m). 23 Dec releases/total at 20:28–21:05Z; HEAD run 51438228280 | data/github_history_analysis.json#runs,commits; data/lean_static_audit.json#ci |
| SAT1-09 | method:sat-01-structured-mapping | high | Weighted remediation ranking: A full HEAD CI 5.0; B audit definition/retraction 4.7; C erratum/withdrawal log 4.3; G workflow/autonomy wording 4.0; D statement repairs 3.8; E license/accountability 3.6; F network relabel | data/lean_static_audit.json#ci; data/site_entity_evidence.json#claims |
| SAT1-11 | method:sat-01-structured-mapping | high | Quadrant risk cell (strong claim × partial evidence) contains 150 generic-audit records, 53 unhedged self-claims, 33 'settle' summaries, 197 reused roots, 70 uncredited records, and exact-query-all-gaps (never-built root | red-team/live/guide_claims_canonical.json; data/statement_faithfulness.json#SF-03 |
| SAT2-01 | method:sat-02-hypotheses-and-critique | high | HEAD commit Lean CI run cancelled; 13/210 roots built, 197 reused; exact-query-all-gaps/lean/ExactGapFamilyTwo cancelled at 350-min limit. About page's 'workflow builds every project' false as stated at pinned commit. | sources/github/workflow_runs.json run 51438228280; sources/github/logs/run-51438228280.log:309-310,2690 |
| SAT2-02 | method:sat-02-hypotheses-and-critique | high | 195/202 GUIDE PDFs claim 'complete proof checked by the Lean proof assistant and by an independent audit'. Seven consolidated studies lack the phrase. The auditor and scope remain unclear. | red-team/live/guide_claims_canonical.json; problems/*/GUIDE.pdf |
| SAT2-03 | method:sat-02-hypotheses-and-critique | high | 21 Dec 13-result release withdrawn ~5.6 hours after the public commit (b520eda -> e18ec6c); no reader-facing erratum; site/README logs omit it. Five same-path restorations with softened claims (borcea, bordered-horn, cas | git b520eda 2026-12-21T21:56Z; git e18ec6c 2026-12-22T03:32Z |
| SE-01 | site-entity | high | Lean checked badge is failing; no successful CI run at the published revision | https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/actions/workflows/lean.yml/badge.svg?branch=main (observed '<title>Lean checked - failing< |
| CS01-03 | method:cogsec-01-narrative-and-trust | medium | Autonomy claim outruns disclosure | S2; S1 |
| OS-19 | method:osint-integrity | medium | The audit claim in 195/202 guides remains unverifiable from the supplied evidence. 45/202 include the detailed SHA-256 and axiom footnote. | red-team/live/guide_claims_canonical.json; affine-recovery-gap/GUIDE.pdf p.1 |
| SE-02 | site-entity | medium | 195/202 guides claim an independent audit. 45 carry the detailed SHA-256 and axiom footnote. | red-team/live/guide_claims_canonical.json; problems/affine-recovery-gap/GUIDE.pdf page 1 footnote |
| SE-03 | site-entity | medium | Core 'fully autonomous' claim lacks method, model, and oversight disclosure | sources/site/about.html:35; sources/site/about.html:36 |

### MEDIUM (102)

| ID | Source | Confidence | Finding | Evidence |
|---|---|---|---|---|
| CI-02 | catalogue-integrity | high | 23 December release count conflates new results with republication | git show --name-only 00d8007 fa9259a b520eda e18ec6c; sources/site/assets/results.js releases[3] |
| CI-04 | catalogue-integrity | high | Attribution coverage is 132/202; 49 uncredited results cite arXiv sources | sources/site/assets/papers.js evidence; sources/site/assets/results.js authors |
| CI-07 | catalogue-integrity | high | No repository license; reuse terms unstated | sources/github/repo.json; git ls-tree HEAD |
| CP-03 | citations-provenance | high | Failing or unresolvable external links | {"record": "binary-rota-basis-ranks-four-five", "link": "https://doi.org/10.5281/zenodo.24865975", "code": "unresolved", "detail": "HTTP 429"}; {"record": "borcea-one-variance-degr |
| XR-03 | cross-result | high | 23 December "18 results" release is 9 new + 9 re-releases covering 13 withdrawn entries; 21 December omitted from public log | source git commits b520eda, e18ec6c, 00d8007, fa9259a; source:README.md:7-16 |
| XR-04 | cross-result | high | 202 records are not 202 independent Lean projects: nested projects, copied support libraries and repeated declarations | source git ls-tree -r HEAD blob hashes; problems/exact-query-all-gaps/lean/ExactUnbalanceEight vs problems/exact-query-unbalance-eight/lean |
| XR-09 | cross-result | high | Lean/CI verification evidence is partial at the pinned commit: 12 direct roots, 197 hash-reused, 1 root only cancelled; "Lean checked" not uniformly demonstrated | data/lean_static_audit.json#ci.summary; data/lean_static_audit.json#ci.coverage |
| GH-03 | github-history-ci | high | Certificate swap silently disabled by invalid df flag at 00d8007 | run-51430986641.log group 1: 'df: invalid option -- M' at 2026-12-23T20:32:49Z; same log: 'Swap: 3.0Gi 0B 3.0Gi' (no 48 GiB file) |
| GH-04 | github-history-ci | high | The 21 December release and its withdrawal are erased from the public release log | README.md rows: 27 Nov 45, 4 Dec 50, 11 Dec 89, 23 Dec 18; e18ec6c README diff deletes the '21 December 2026 / 13 / 197' row |
| GH-05 | github-history-ci | high | '18 results published' counts 9 re-releases of withdrawn entries as new results | 00d8007 added 10 bundles: 9 new + tridisc-tetrablock (replacement); fa9259a added 8 bundles: 5 restorations + 3 consolidations of 8 withdrawn bundles |
| GH-06 | github-history-ci | high | Re-published READMEs drop explicit self-scoping caveats | borcea README b520eda: 'the restriction to degree four is ours' -> removed at fa9259a; bordered-horn README: 'The restriction to this family is ours; the rest of the quantifier pre |
| GH-07 | github-history-ci | high | A vacuous count=0 success can become the verification base | run 50964215943 (e18ec6c) success in 13 s; build job skipped; plan count=0; e18ec6c delta vs e7d8a14: removed 13, changed 0 |
| GH-10 | github-history-ci | high | No license file | repo.json license=null; top-level tree: .github, .gitignore, README.md, problems (no LICENSE) |
| LV-01 | lean-verification | high | Site claim 'builds every project' overstates the pinned run | sources/site/about.html:56; sources/github/logs/run-51438228280.log |
| LV-03 | lean-verification | high | Latest pinned run is cancelled; last success built nothing | sources/github/workflow_runs.json; sources/github/logs/run-50964215943.log |
| LV-04 | lean-verification | high | 197/210 roots verified only by ancestor reuse at the pin | sources/github/logs/run-51438228280.log; data/lean_static_audit.json ci.coverage |
| LV-07 | lean-verification | high | Extensive warning suppression and very high heartbeat limits | data/lean_static_audit.json static_scan.set_options; problems/exact-query-all-gaps/lean/ExactGapFamilyTwo/ExactGapFamilyTwo/BaseH4.lean:488 |
| LV-14 | lean-verification | high | Reproducibility is partial; no local kernel re-check | data/lean_static_audit.json ci.local; audits/lean-verification.md section 11 |
| CS01-06 | method:cogsec-01-narrative-and-trust | high | No external corroboration or durable release artifacts | G1; G7 |
| CS01-09 | method:cogsec-01-narrative-and-trust | high | Corrigibility channels are thin | S5; S13 |
| CS01-14 | method:cogsec-01-narrative-and-trust | high | Lean halo / statement-fidelity gap | S2; R2 |
| CS01-15 | method:cogsec-01-narrative-and-trust | high | Publication precedes verification | G3; G4 |
| MS-CS2-01 | method:cogsec-02-techniques-and-resilience | high | Site asserts 'Our GitHub workflow builds every project'; the workflow builds new and changed projects and reuses hash-verified results (197 of 210 at the pinned commit), and one selected group was cancelled. Universal qu | sources/site/about.html (Verify a result in Lean block); sources/github/logs/run-51438228280.log 'Building 13 of 210 Lake projects; reusing 197 verified projects' |
| MS-CS2-02 | method:cogsec-02-techniques-and-resilience | high | At published commit fa9259a, verification is incomplete for one Lake root: run 51438228280 group 1 (problems/exact-query-all-gaps/lean/ExactGapFamilyTwo) was cancelled after ~5h50m and the run concluded cancelled. 209/21 | sources/github/jobs/51438228280.json (group 1 cancelled, 2026-12-24T08:28:57Z); sources/github/workflow_runs.json run 15 conclusion cancelled |
| MS-CS2-06b | method:cogsec-02-techniques-and-resilience | high | Five withdrawn result slugs were reused verbatim for consolidated studies at fa9259a (borcea-one-variance-degree-four, bordered-horn-copositive-six-parrilo, casas-alvero-support-f1, harmonic-interval-value-two-count, ppt | source clone: git show --name-status e18ec6c vs fa9259a; sources/github/commits.json fa9259a 'Publish eight consolidated studies' |
| MS-CS2-07 | method:cogsec-02-techniques-and-resilience | high | No git tags and no GitHub Releases (tags.json = [], releases.json = []); release identity is commit-only. Partially mitigated: the site displays the exact catalogue revision and instructs readers to cite the checked comm | sources/github/tags.json; sources/github/releases.json |
| MS-CS2-08 | method:cogsec-02-techniques-and-resilience | high | Identity and durability are thin: no licence (license null), no named human author or institution (commits authored as 'SOTA PROJECT'), contact via web form only, and the offered public channel is empty (0 issues despite | sources/github/repo.json license null; sources/site/contact.html |
| MS-CS2-09 | method:cogsec-02-techniques-and-resilience | high | No disclosure that results are not peer reviewed and no AI-involvement/authorship statement, on site or README; a comparable independent Lean-formalization project states both explicitly. Absence, not falsehood. | sources/site/*.html (0 hits for peer review); README.md |
| MS-CS2-11 | method:cogsec-02-techniques-and-resilience | high | 'Proof you can check in Lean' is accurate but compression-prone: the site never claims per-result kernel verification (no verified field in papers.js), yet the README badge 'Lean checked' and the phrase invite the infere | sources/site/about.html; sources/site/index.html meta |
| CT-01 | method:counterintelligence | high | Verification claim exceeds mechanism | site/about.html:56; README.md:460 |
| CT-02 | method:counterintelligence | high | No green run at advertised revision; one newly published result never completed a build | sources/github/jobs/51438228280.json; sources/github/logs/run-51438228280.log |
| CT-05 | method:counterintelligence | high | Priority claim retracted in place without a public record | git:diff b520eda fa9259a -- problems/borcea-one-variance-degree-four/README.md; problems/borcea-one-variance-degree-four/README.md:7-11 |
| CR-06 | method:critical-review | high | No license on the published corpus | sources/github/repo.json license=null; clone root listing: no LICENSE |
| CR-07 | method:critical-review | high | 169 named mathematicians without a non-endorsement statement | site/invitation.html:34; site/invitation.html:44 (169) |
| CR-08 | method:critical-review | high | No CSP or framing protection on an innerHTML-rendering site | curl -sI https://sotaresearch.org/catalogue.html (no CSP, no XFO, no Permissions-Policy); curl -sI https://sotaresearch-org.web.app/catalogue.html (same ETag) |
| CR-11 | method:critical-review | high | Release provenance unverifiable from the repository | sources/github/releases.json []; sources/github/tags.json [] |
| CR-13 | method:critical-review | high | No peer review, no independent replication, no external engagement | sources/github/repo.json stargazers 0, forks 0, open_issues 0; sources/github/pulls.json [] |
| CR-14 | method:critical-review | high | Novelty claims lack a search protocol | 13 record READMEs with 'we did not find'; problems/barycenter-support-three/README.md:3 'search of 26 November 2026' |
| IE-CIB-02 | method:information-environment | high | Accountability asymmetry: corporate-plural voice operated from a 2011 personal account ('Artist 0.4'), no org, privacy domain, no named humans | E25; E26 |
| IE-IFN-02 | method:information-environment | high | Extreme concentration: 4 sources = 60.2% of edges; 97.6% same-field; Games field 38.3% of edges from one paper; 12 near-duplicate title pairs | E09; E10 |
| IE-NEM-03 | method:information-environment | high | Audience is the 169 cited authors (incl. high-profile names); zero observed responses; public scrutiny venue unused | E05; E23 |
| IE-PAR-02 | method:information-environment | high | Provenance immutability gap: no tags/releases, unprotected main, single admin, no license | E23; E15 |
| IE-PAR-03 | method:information-environment | high | Correction opacity: 13-result release withdrawn after 5h36m; no correction/changelog page; only git records it | E17; E03 |
| IE-TEM-03 | method:information-environment | high | Correction loop exists and is fast, but corrections are not surfaced: 5.6h withdrawal, 17min style fix, 3-push recovery on 11 Dec | E17; E20 |
| OS-01 | method:osint-integrity | high | Custom domain and TLS are 2 days old at capture; the domain cannot corroborate pre-23-Dec dates | sources/site/network.txt:87-101; live TLS notBefore 2026-12-24T01:08:50Z |
| OS-02 | method:osint-integrity | high | The 27 Nov 2026 first release has no Git-history evidence; guide timestamps are same-publisher artefacts | sources/github/commits.json dc2042a72 2026-12-02T22:01:36Z; git ls-tree dc2042a72 problems = 45 |
| OS-03 | method:osint-integrity | high | Note PDF CreationDate is synthetic for 184/202 | pdfinfo census of 404 PDFs; 139 notes + 6 guides x Mon Nov 24 08:00:00 2025 PST |
| OS-05 | method:osint-integrity | high | Catalogue generator absent; summaries editorial; author index from PDFs | sources/site/assets/results.js header; sources/site/assets/papers.js header |
| OS-06 | method:osint-integrity | high | No license or terms for code, papers, or catalogue data | sources/github/repo.json license=null; git ls-files no LICENSE |
| OS-07 | method:osint-integrity | high | Identity transparency thin: one 2011 personal account, role branding, no legal entity | sources/github/repo.json owner id 741586 type User; api.github.com/users/continuable-intelligence name Artist 0.4 created 2011-04-20 |
| OS-13 | method:osint-integrity | high | Citation ecosystem is heavily contemporaneous; citations corroborate existence, not correctness | 170 distinct arXiv IDs; 55/170 2026 |
| OS-22 | method:osint-integrity | high | 23 Dec “+18” is 9 new + 9 re-releases; 21 Dec withdrawal omitted from the public log | 00d8007 adds 10; fa9259a adds 8 |
| RM-02 | method:research-methods | high | Citation depth is thin and concentrated: 122/202 one external link; 149/202 one arXiv source; 14 sources support 3+ records; one source supports 13 records | README link extraction; 2611.10136 |
| RM-03 | method:research-methods | high | Prior-art method is transparent but not systematic: 47 cited-not-read records, no database search, no bibliography sections | README phrase counts; no MathSciNet/zbMATH/Scopus search |
| RM-05 | method:research-methods | high | Build provenance strong but incremental: pin run selected 13/210 and reused 197; 12 fully built; ExactGapFamilyTwo default target built but cancelled during BaseH4, with no successful ancestor at the same input tuple; no | run 51438228280 log:309,2668-2690; workflow_runs.json |
| RM-08 | method:research-methods | high | Unit-of-analysis ambiguity: 202 records, 210 roots, 7 multi-root records, 18 Dec records = 9 new + 9 re-published/consolidated covering 26 roots, 13 withdrawn results. Peer content diff shows the withdrawal did not conce | commit fa9259a; site records dates |
| RM-09 | method:research-methods | high | Identity and accountability thin: one GitHub user, one contributor, all commits SOTA PROJECT noreply, no license/affiliation/human author; account 2011, display Artist 0.4; domain created 2026-12-23; no impersonation evi | repo.json; commits.json |
| RM-11 | method:research-methods | high | Site claims mostly corroborated with omissions: 202/10/toolchain/Mathlib/pin confirmed; workflow claim true only under incremental reuse (12 direct + 197 reuse + 1 never fully built); withdrawn 21 Dec absent from public  | red-team/live/guide_claims_canonical.json; about.html:48,56,70 |
| RM-14 | method:research-methods | high | All evidence is common-origin; consistency is not independent corroboration; correctness, novelty, significance and intent capped at Low confidence | site/repo/CI same operator; no third-party review |
| RM-15 | method:research-methods | high | The research-methods review identified a verification gap. Of 195/202 GUIDE PDFs with independent-audit language, 45 carry the detailed footnote and 150 contain only the generic claim. | red-team/live/guide_claims_canonical.json; audits/site-and-entity.md section 3.2 |
| SAT1-02 | method:sat-01-structured-mapping | high | Baseline register: 6 drivers, 8 assumptions, 3 prior judgments. Load-bearing uncertain assumptions are A2 statement fidelity, A3 audit referent, A4 complete release history and A8 benign explanation; prior judgments are  | data/site_entity_evidence.json#claims; data/statement_faithfulness.json |
| SAT1-03 | method:sat-01-structured-mapping | high | AIMS misalignment: the target Message bundles supported counts/pins with unsupported audit/autonomy; its Storyline omits 119 outside-Lean records, 197 reused roots, the 21 Dec release omission and missing license/consent | data/site_entity_evidence.json#claims; sources/site/about.html:33-60 |
| SAT1-05 | method:sat-01-structured-mapping | high | Chronology gaps: the 27 Nov release has no repo artifact before 2 Dec; the 23 Dec domain cannot corroborate pre-23 Dec dates; 184/202 PDFs have fixed 2025 CreationDate values; the account dates from 2011 and commits are  | data/source_manifest.json; data/site_entity_evidence.json#identity |
| SAT1-07 | method:sat-01-structured-mapping | high | 202 records are not 202 independent projects: 210 roots, 7 multi-root records, 436 duplicate Lean files, 43 records share an identical Lean file (88 pairs), union graph 109 components/43 multi-record clusters (136 record | data/cross_result_audit.json#metrics; data/papers.json |
| SAT1-08 | method:sat-01-structured-mapping | high | Sort outliers: 7 guide-audit exceptions all on 23 Dec; 5 same-path republished IDs; 71 isolates; 70 uncredited records (49 cite arXiv); 119 outside-Lean records; 12 direct-pin records vs 190 reuse-only; ExactGapFamilyTwo | red-team/live/guide_claims_canonical.json; data/records_summary.md |
| SAT1-10 | method:sat-01-structured-mapping | high | Matrix pattern: release×field shows staged topic batching (fields 6–9 absent from 27 Nov; 13/24 number-theory records on 4 Dec; 23 Dec only fields 0,3,5,6,7,9); audit coverage 195 phrase / 45 detailed / 7 exceptions; cre | red-team/live/guide_claims_canonical.json; audits/catalogue-integrity.md:156-199 |
| SAT1-15 | method:sat-01-structured-mapping | high | Starbursting yields 24 questions. Top unanswered: who/what is the independent audit, exact scope of 'builds every project' (answerable: 12 direct/197 reused/1 cancelled), how a reader verifies at HEAD, why 21 Dec is omit | data/site_entity_evidence.json#claims; data/github_history_analysis.json |
| SAT1-17 | method:sat-01-structured-mapping | high | Structured brainstorming: 15-item raw inventory across benign engineering, production model, claim discipline and adversarial mimicry. After suspending the deception anchor, the best-supported composite is good-faith for | data/lean_static_audit.json#audit_summary; data/site_entity_evidence.json#trust_model |
| SAT2-04 | method:sat-02-hypotheses-and-critique | high | Borcea priority claim narrowed in place: 'We settle ... every p>=1' -> 'independent Lean proof for every complex quartic', now cites Schubr stronger bound and Sendov/Shen/Yuan/Li. No erratum. One confirmed priority overc | git show b520eda:problems/borcea-one-variance-degree-four/README.md; HEAD problems/borcea-one-variance-degree-four/README.md:7-9 |
| SAT2-09 | method:sat-02-hypotheses-and-critique | high | Governance/durability thin: no LICENSE, no tags/releases/DOIs, no named authors/affiliation, 0 stars/forks/issues/PRs, contact via Google Form, domain 2 days old. Durability/reuse risk, not bad math. | repo.json license null; 0/0/0; contact.html form action |
| SE-04 | site-entity | high | Project identity is a renamed individual-style GitHub User account with no legal entity or team disclosure | https://api.github.com/users/continuable-intelligence; sources/github/repo.json owner.type=User |
| SE-05 | site-entity | high | Privacy/legal transparency incomplete despite strong consent engineering | sources/site/assets/visits.js:98-114; https://sotaresearch.org/privacy.html (404) |
| SE-06 | site-entity | high | Security headers and hosting hygiene incomplete | sources/site/MANIFEST.json files[0].headers; live curl -sSI https://sotaresearch.org/ 2026-12-25 |
| SE-07 | site-entity | high | No license or terms for code, papers, or catalogue data | sources/github/repo.json license:null; repo tree has no LICENSE |
| SF-01 | statement-faithfulness | high | Main Statement props are weaker than README prose in several records | kalman-discrete-period-three: README:15-21 vs Statement.lean:74-81 and Main.lean:41; specific facts in Orbit.lean:19,31,46,51,94; barycenter-support-three: README:9-15 vs Statement |
| SF-02 | statement-faithfulness | high | Unproved Conway-conjecture def Statement is presented in the Theorem 1 proof table | problems/thrackle-pattern-laws-even-eight/README.md:59-67 ('Lean proves every numbered statement'; row 'Theorem 1 / Conway's conjecture as a proposition' -> Statement.lean:55); pro |
| SF-03 | statement-faithfulness | high | exact-query-all-gaps claims every theorem kernel-checked while ExactGapFamilyTwo never built | problems/exact-query-all-gaps/README.md:7 ('Theorems proved here, each checked by the Lean kernel'); problems/exact-query-all-gaps/README.md:47-65 (Formal verification table, Defin |
| SF-04 | statement-faithfulness | high | Self-attribution is disclosed for all 76 precise-form records, but 4 republished READMEs dropped ownership caveats | data/records.json: 76 records have 'precise form'/'stated by us' (66 'stated by us'; 10 'precise form that we state'); all 76 explicitly self-attribute; data/records.json: 58 of th |
| CP-09 | citations-provenance | medium | Bounded novelty search: no precedence established, related work surfaced | {"record": "alternating-projections-quadratic", "sample": "NS-01", "related": null}; {"record": "anderson-numerical-radius", "sample": "NS-02", "related": null} |
| LV-11 | lean-verification | medium | Residual CI trust boundaries | sources/github/workflow_file_lean.yml:14-21,227-260,296-298; sources/github/repo.json |
| CS01-05 | method:cogsec-01-narrative-and-trust | medium | 169-name index is partial and lacks a non-endorsement disclaimer | S4; L4 |
| MS-CS2-12 | method:cogsec-02-techniques-and-resilience | medium | Statement-faithfulness gap undisclosed at site level: Lean certifies the formal statement, not its fidelity to the informal claim. Repo partially mitigates with per-project formalization notes and one README records a st | README.md 'Verify a result' formalization-notes sentence; problems/dual-mean-value-two-critical/README.md (non-strict restatement) |
| MS-CS2-17 | method:cogsec-02-techniques-and-resilience | medium | Audience segmentation ranks journalists/communicators (S3) and AI evaluators/citation managers (S4) as highest exposure — high amplification leverage, low verification habit — while the only segment able to check (S1 cit | methods 3, 6, 8; sources/site/robots.txt |
| CR-05 | method:critical-review | medium | Autonomy claim is present-tense and unqualified | README.md:16; site/about.html:35 |
| CR-17 | method:critical-review | medium | No denominator of attempted or failed investigations | no registry of abandoned attempts in repo or site; sources/github/workflow_runs.json shows repair pushes, not abandonment |
| IE-NCA-01 | method:information-environment | medium | Sponsor master narrative holds its own space with zero external salience; frame advantage unclaimed externally; durability rests on Lean reproducibility, currently constrained by the badge | E02; E03 |
| IE-NCA-02 | method:information-environment | medium | Latent counter-narrative vulnerabilities are all artifact-grounded: count composition, no peer review, withdrawal opacity, no named accountability, 34.7% records without indexed cited author | E09; E17 |
| IE-NCA-04 | method:information-environment | medium | Brand-collision confusion competes for the brand's search space and attribution | E29 |
| IE-NEM-02 | method:information-environment | medium | Brand/query-space collision: 'SOTA research' resolves to SOTA2 Research and SOTA Lab; target not surfaced | E29 |
| IE-PAR-04 | method:information-environment | medium | Impersonation surface: 2-day-old generic domain, privacy registration, form-only contact, no MX/SPF, DMARC default quarantine with registrar-only reporting, duplicate web.app host, no CSP | E13; E14 |
| OS-18 | method:osint-integrity | medium | “Fully autonomous” is unverifiable from public artefacts | about.html; README.md |
| SAT1-12 | method:sat-01-structured-mapping | medium | Cross-impact: claim calibration (row 10/col 11) and CI coverage (row 9) are highest-leverage; correction visibility is sensitive (col 9) with low outgoing (5) under conditional R→E=−2; governance high incoming (col 9). R | data/site_entity_evidence.json#trust_model; data/github_history_analysis.json#withdrawn |
| SAT1-13 | method:sat-01-structured-mapping | medium | Morphological analysis: 2,160 raw configurations over 6 parameters; after P4/P6 evidence pruning ~480 (not fully enumerated). Most likely observed configuration = reuse-only + self-stated/outside-Lean + generic audit + p | data/records_summary.md; data/cross_result_audit.json#metrics |
| SAT1-14 | method:sat-01-structured-mapping | medium | Alternative futures on verification completeness × accountability trajectory: Verified & settled, Partially verified, Correction & reform, Neglect. Current signposts mix HEAD cancellation (no full verification), 5 restor | data/lean_static_audit.json#ci; data/github_history_analysis.json#withdrawn |
| SAT1-16 | method:sat-01-structured-mapping | medium | Simulated five-role NGT (10 points each, total 50): A full CI 10, B audit definition 10, C erratum 9, D statement 7, E governance 7, G wording 4, F network 2, H metadata 1. Top three match weighted ranking; votes rank D/ | data/lean_static_audit.json#ci; data/site_entity_evidence.json#claims |
| SAT2-07 | method:sat-02-hypotheses-and-critique | medium | 'Autonomously produces'/'Autonomous mathematical research' framing has no public system description, model disclosure, named human roles or AI-role statement; About frames 'fully autonomous' as a goal, README/meta assert | README.md:16; about.html:35-36 |
| SAT2-14 | method:sat-02-hypotheses-and-critique | medium | No external peer review/arXiv/DOI/journal acceptance found for SOTA's own results; one web search found no independent coverage. Project two days old, so absence weak, but H1 strong claims externally unvalidated. | one web search; papers.js |
| SE-08 | site-entity | medium | Publication chronology predates the public repo and omits a withdrawn release | sources/site/about.html:43-46; sources/github/repo.json created_at 2026-12-02T22:11:43Z |
| SE-09 | site-entity | medium | 169-author index risks implied endorsement and lacks consent/removal notice | sources/site/invitation.html:34-36; sources/site/invitation.html:44 |
| SE-10 | site-entity | medium | Citation and 'research paper' signals exceed the underlying peer-review status | sources/site/about.html:37; sources/site/about.html:69 |
| CS01-13 | method:cogsec-01-narrative-and-trust | low | Virality: high potential, low observed spread | S2; R1 |
| SAT2-17 | method:sat-02-hypotheses-and-critique | low | Seven consolidated studies lack the audit phrase. The reason for the variation is undetermined. The phrase appears in lieb-thirring-sum-three. | red-team/live/guide_claims_canonical.json; fa9259a |

### LOW (52)

| ID | Source | Confidence | Finding | Evidence |
|---|---|---|---|---|
| CI-05 | catalogue-integrity | high | Relatedness graph is clique-dominated and disconnected | sources/site/assets/papers.js edges; sources/site/assets/catalogue.js related map |
| CI-09 | catalogue-integrity | high | No duplicate records or PDFs; duplicated Lean support code and 3 repeated declaration names | sha256 over problems/**/*.pdf and *.lean; sources/site/assets/papers.js declarations |
| CI-10 | catalogue-integrity | high | Canonical URL split: README links the web.app mirror, site origin is sotaresearch.org | README.md line 19; sources/site/assets/results.js origin |
| CI-11 | catalogue-integrity | high | papers.js schema is heterogeneous (contribution present on 18/202) | sources/site/assets/papers.js; sources/site/assets/publication.js |
| CP-02 | citations-provenance | high | Citations to superseded arXiv versions | {"record": "golomb-ruler-distribution", "link": "https://arxiv.org/abs/2610.36207v1", "code": "outdated_version", "detail": "cited v1, latest v2"}; {"record": "tridisc-tetrablock-l |
| CP-06 | citations-provenance | high | Text-only journal references without an identifier | {"record": "b3-liminf-limsup-block-law", "refs": [{"raw": "J. Number Theory 58 (1996)", "journal": "J. Number Theory", "volume": "58", "year": "1996", "line": 65}, {"raw": "Math. 1 |
| XR-05 | cross-result | high | The 202 count is 202 distinct records but collapses to 109 connected research families / 43 multi-record clusters; 66 records are isolated | data/papers.json (edges, evidence); data/records.json external_citations/links/cited_author_mentions |
| XR-06 | cross-result | high | Superseded/companion records remain at equal standing; consolidated record lacks cross-links to existing overlapping records | source:problems/harmonic-interval-second-floor/README.md:13; source:problems/harmonic-interval-unit-fraction/README.md:15-17 |
| XR-07 | cross-result | high | Title/heading and release-date provenance inconsistencies are minor but real | data/records.json headings/files/publication_history/external_citations; data/papers.json#papers.*.result |
| GH-08 | github-history-ci | high | Recovery scans only failed runs, ignoring successful groups in cancelled runs | workflow: workflows/lean.yml/runs?event=push&status=failure; run 51434650475 conclusion=cancelled but groups 2-5 success |
| GH-11 | github-history-ci | high | Commit metadata anomalies | 13e636e author 2026-12-11T10:25:38-08:00, committer 11:11:19-08:00 (amend/rebase); dc2042a body contains 'skip-checks: true' |
| LV-08 | lean-verification | high | Two roots lack a per-root README | data/lean_static_audit.json inventory.root_readme_missing; problems/g1-stability-and-zames-falb/lean/G1Odd |
| LV-10 | lean-verification | high | Statement.lean is a specification; main-theorem discoverability varies | data/lean_static_audit.json inventory.statement_*; problems/qubit-mub-blocks/lean/QubitMubBlocks/Main.lean:189 |
| LV-12 | lean-verification | high | Metadata consistency is good but git metadata is unsigned | sources/github/pinned_commit.json; sources/site/assets/results.js:4 |
| CS01-07 | method:cogsec-01-narrative-and-trust | high | PDF metadata templated but release-discriminating | R4 |
| CS01-08 | method:cogsec-01-narrative-and-trust | high | Canonical-origin mismatch | R1; S8 |
| MS-CS2-03 | method:cogsec-02-techniques-and-resilience | high | Claim-strength mismatch between official channels: site 'Our goal is fully autonomous... We are building' (aspiration) vs README 'Continuable Intelligence autonomously produces mathematical proofs' (achievement). | sources/site/about.html; README.md intro |
| MS-CS2-04 | method:cogsec-02-techniques-and-resilience | high | The 169-name index could be misread as endorsement, but the site carries an explicit provenance caveat ('Names follow the printed credits. The same initials and surname may refer to different people.'); the README names  | sources/site/invitation.html (Index of names 169; 169 #author= links); README.md 'To the authors of the questions' |
| MS-CS2-14 | method:cogsec-02-techniques-and-resilience | high | Citation provenance is strong but uneven: 187/202 READMEs carry a URL (166 arXiv, 32 DOI, overlap), 3 carry full bibliographic references without URL, 12 cite non-arXiv/DOI URLs (personal pages) exposed to link rot; 169  | problems/*/README.md scan (187/3/12); sources/site/assets/papers.js evidence map |
| MS-CS2-15 | method:cogsec-02-techniques-and-resilience | high | robots.txt blocks AI training crawlers but explicitly invites AI search crawlers 'to find and cite the research', opening an AI-mediated citation pathway while providing no machine-readable verification status or correct | sources/site/robots.txt; sources/site/assets/papers.js |
| CT-03 | method:counterintelligence | high | Publication log omits the 21 Dec release and its withdrawal | site/about.html:41-48; README.md:9-14 |
| CT-04 | method:counterintelligence | high | No erratum or changelog mechanism | site/assets/results.js:releases; README.md |
| CT-06 | method:counterintelligence | high | Catalogue counts are non-additive and unreconciled | git:diff --diff-filter=A/D at b520eda, e18ec6c, 00d8007, fa9259a; README.md:9-14 |
| CT-07 | method:counterintelligence | high | Publisher identity split across three labels; no license | site/about.html:69; README.md:475 |
| CT-08 | method:counterintelligence | high | Publication step is not reproducible | site/assets/results.js:header; git:ls-files |
| CT-10 | method:counterintelligence | high | Governance gaps with strong CI hygiene | sources/github/branches.json; sources/github/pinned_commit.json |
| CT-11 | method:counterintelligence | high | Contact channel custody is undisclosed | site/contact.html:14,36; site/assets/visits.js |
| CR-10 | method:critical-review | high | PDF provenance timestamps inconsistent | strings CreationDate over problems/*/*.pdf: 139x20251124, 45x20261127, 10x20261222, 8x20261223; PDF /Author metadata: 202x SOTA PROJECT |
| CR-15 | method:critical-review | high | No security.txt, disclosure policy, or threat model | sources/site/MANIFEST.json 404 https://sotaresearch.org/.well-known/security.txt; clone root: no SECURITY.md |
| CR-16 | method:critical-review | high | Direct reproduction needs a non-default toolchain and a trusted cache | local 'elan toolchain list': 4.35.0, 4.36.0 only; 210/210 problems/*/lean/lean-toolchain = leanprover/lean4:v4.33.1 |
| IE-IFN-01 | method:information-environment | high | Relation graph is sparse/star-shaped: 71/202 isolates (35.1%), 113 components, giant 13 (6.4%), diameter 1, clustering 0.355; 23 edges (11.2%) link-less | E09 |
| IE-IFN-04 | method:information-environment | high | Publication-layer graph not mirrored in source: 2/202 READMEs cross-link siblings; relations exist only in generated JS | E28; E09 |
| IE-PAR-05 | method:information-environment | high | Privacy/governance gaps: Google Form processing without privacy notice; security.txt 404; community health 28% | E06; E01 |
| OS-14 | method:osint-integrity | high | Zenodo version drift: cited DOI lands on v5 (24 Dec) while README cites 13 Dec | doi.org/10.5281/zenodo.25162752 -> 25567425 v5 2026-12-24; versions: 25162753 v1 2026-12-13 |
| OS-17 | method:osint-integrity | high | Chain-of-custody gaps: 34 hashed files verified; clone/API/live probes lack capture manifests | sources/site/MANIFEST.json 27/27; sources/github/logs/MANIFEST.json 7/7 |
| OS-21 | method:osint-integrity | high | No independent external corroboration found | repo engagement 0 stars/forks; no third-party reviews |
| RM-10 | method:research-methods | high | 169-name index is credit not endorsement: 169 names, 368 associations, 132/202 records; printed-credits wording; covers 34.8 percent of paper surnames; intent ~2 percent, reader inference ~12 percent | invitation.html:34,44,49; authors object |
| SAT1-06 | method:sat-01-structured-mapping | high | The Related graph is clique-dominated and disconnected: 206 edges, 113 total components (42 with edges), 36 complete cliques, 71 isolates; K13 supplies 78 edges (38%) all from arXiv 2611.10136; K7 supplies 21 (10%); degr | data/papers.json#edges; data/cross_result_audit.json#metrics |
| SAT2-08 | method:sat-02-hypotheses-and-critique | high | Publication-log dates editorial, not public release history: repo created 2026-12-02; first release labelled 2026-11-27; domain registered 2026-12-23; 0 git tags/GitHub Releases; 11->23 Dec gap (12 days). 'Weekly' is an  | repo.json created_at; network.txt |
| SAT2-10 | method:sat-02-hypotheses-and-critique | high | Verification scope uneven: 45/202 lack Statement.lean; 27 have single linked theorem; 66 hedge 'precise form, stated by us'; 33 'settle'; 26 'answer'. Link integrity is not statement faithfulness. | papers.js counts; clone Statement.lean presence |
| SE-11 | site-entity | high | Metadata anomalies: fixed PDF timestamps, unsigned commits, no sitemap lastmod | pdfinfo scan 2026-12-25: 139/202 paper PDFs CreationDate=ModDate 'Mon Nov 24 08:00:00 2025 PST'; 45 'Thu Nov 26 16:xx 2025'; 18 Dec 22-23 2026; sources/site/assets/papers.js (no SH |
| SE-15 | site-entity | high | No independent external corroboration found | sources/github/repo.json (0 stars/forks/watchers, 0 issues, 0 pulls, 0 releases, 0 tags); Wayback CDX empty for sotaresearch.org and sotaresearch-org.web.app (2026-12-25) |
| SE-16 | site-entity | high | 'Workflow builds every project' overstates changed-only CI | sources/site/about.html:56; sources/site/assets/publication.js:123 |
| CI-12 | catalogue-integrity | medium | Escaping is sound for text; external() lacks a scheme allow-list and math() throws | sources/site/assets/publication.js:5-10,27; sources/site/assets/catalogue.js:170-180 |
| CT-12 | method:counterintelligence | medium | Outreach invites private disclosure of unpublished work with no terms | site/invitation.html:35-39,44,49; README.md:479 |
| CR-09 | method:critical-review | medium | Incremental-verification cache trusts log-parsed group lines | sources/github/workflow_file_lean.yml:139; sources/github/workflow_file_lean.yml:145 |
| OS-20 | method:osint-integrity | medium | 169-name invitation index risks implied association | invitation.html; SE-09 |
| SAT2-13 | method:sat-02-hypotheses-and-critique | medium | Collection broad but uneven: 106+ distinct source papers, 79 singleton sources, clusters (bcmp 10 from one arXiv paper; exact-query 6; fuglede 3; harmonic-interval 7). '202 results' accurate as record count, not 202 inde | papers.js source URLs; results.js records |
| SAT2-16 | method:sat-02-hypotheses-and-critique | medium | H4 systematic citation/priority misattribution not supported; one historical priority overclaim (Borcea) corrected toward accuracy. H4 survives only as targeted, corrected case. | b520eda vs HEAD Borcea; 5/5 arXiv checks |
| SE-12 | site-entity | medium | Public contact form and new brand create spam/impersonation surface | sources/site/contact.html:36-45; https://sotaresearch.org/assets/contact.js:35-38 |
| SE-13 | site-entity | medium | Brand collision with unrelated 'SOTA' research/benchmark sites | https://www.sota2.com/research/sota/formal-mathematics-on-lean-workbook-2-500-problem-test; https://sota.io/ |
| RM-04 | method:research-methods | moderate | Novelty framing is mixed: 15/202 records carry explicit reproof indicators (10 with a credits section), 53 use answer language, 66 stated by us; 202 is a record count not a new-theorem count | README phrase counts; README.md:16 |

### INFO (67)

| ID | Source | Confidence | Finding | Evidence |
|---|---|---|---|---|
| CI-01 | catalogue-integrity | high | Core identity and count claims verified | sources/site/assets/results.js; sources/github/pinned_commit.json |
| CI-06 | catalogue-integrity | high | Packaging claim verified: 202 guides, 202 notes, 202 Lean projects, 210 roots | problems/*/GUIDE.pdf; problems/*/<id>.pdf |
| CI-08 | catalogue-integrity | high | Site text provenance is verbatim from repo READMEs where sections exist | problems/*/README.md ## Result; sources/site/assets/papers.js |
| CI-13 | catalogue-integrity | high | Sitemap and robots are consistent; two site hygiene 404s | sources/site/sitemap.xml; sources/site/robots.txt |
| CI-14 | catalogue-integrity | high | Snapshot coverage is partial; live probes confirm representative pages | sources/site/MANIFEST.json; live HTTP probes (curl, 2026-12-24) |
| CP-01 | citations-provenance | high | Single-source reliance is the median case | adversarial-estimation-radius; affine-recovery-gap |
| CP-04 | citations-provenance | high | Explicitly secondary citations ('cited, not read') | adversarial-estimation-radius; aliquot-smooth-totients |
| CP-05 | citations-provenance | high | Repeated source URL mentions within a record | {"record": "atomic-dual-ternary-sextics", "url": "https://arxiv.org/abs/2411.06468"}; {"record": "bcmp-k10-reset-uniformisation", "url": "https://arxiv.org/abs/2611.10136v1"} |
| CP-07 | citations-provenance | high | Links to the project's own repository/site | {"record": "bordered-horn-copositive-six-parrilo", "url": "https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/tree/main/problems/circulant-co |
| CP-08 | citations-provenance | high | Priority/novelty language inventory | {"record": "alternating-projections-quadratic", "claim": "We answer the question of Borwein, Li and Yao on the right exponent for cyclic projections exactly as they posed it, readi |
| XR-01 | cross-result | high | No literal duplicate records, PDFs, READMEs or Result texts; 202 distinct records | data/records.json; git ls-tree -r HEAD (source clone, fa9259a) |
| XR-02 | cross-result | high | Near-duplicate similarity is concentrated in templated series; exact-query gaps 4-8 are near clones by text similarity | data/records.json (readme_text, title, summary); sources/site/assets/papers.js |
| XR-08 | cross-result | high | Cross-source text/catalogue/invitation/sitemap consistency passes; only fraction-format numeric artifacts | sources/site/assets/results.js; sources/site/assets/papers.js |
| GH-09 | github-history-ci | high | Single-account persona; account formerly alvovich; unsigned commits; no external review | 14 commits 741586+continuable-intelligence@users.noreply.github.com; 1 commit 741586+alvovich@users.noreply.github.com (dc2042a); contributors: one entry, id 741586 |
| GH-12 | github-history-ci | high | CI security posture is sound, with bounded residual risks | permissions: contents: read, actions: read; actions pinned by SHA (checkout 11bd719..., lean-action 38fbc41...) |
| GH-13 | github-history-ci | high | Verification depth is lake build only; no independent kernel re-check | lean-action inputs: leanchecker false, lean4checker false, nanoda false; native_decide in 44 .lean files |
| GH-14 | github-history-ci | high | No evidence that the withdrawal concealed a proof failure (negative finding) | g1: 73/73 .lean blobs identical across the 3 withdrawn bundles and g1-stability-and-zames-falb; casas and harmonic-interval: 0 Lean changes |
| GH-15 | github-history-ci | high | Reproducibility strengths: uniform pinning and independently reproducible plan | 210/210 lean-toolchain = leanprover/lean4:v4.33.1; 210/210 mathlib rev = 0df444a360eaa60ab8c11dca51a86af692955474 |
| LV-05 | lean-verification | high | No proof-escape constructs in code | data/lean_static_audit.json static_scan.patterns; problems/unitary-evolution-dilations/lean/UnitaryDilation.lean:12 |
| LV-09 | lean-verification | high | README declaration links are clean | data/lean_static_audit.json readme_links.totals; data/lean_static_audit.json readme_links.mismatches |
| LV-13 | lean-verification | high | Pin and layout are consistent | data/lean_static_audit.json inventory.toolchains; data/lean_static_audit.json inventory.mathlib_revs |
| CS01-10 | method:cogsec-01-narrative-and-trust | high | Positive: artifact-level integrity is unusually strong | R2; R3 |
| CS01-11 | method:cogsec-01-narrative-and-trust | high | Positive: sober, hedged language | R2 |
| MS-CS2-10 | method:cogsec-02-techniques-and-resilience | high | No emotional manipulation: 0 urgency/scarcity, 0 fear/threat, 0 hype superlatives across five pages and README; the only affective device is evidence-tracking recognition/belonging in the invitation (5 warmth tokens). | sources/site/index.html; sources/site/about.html |
| MS-CS2-18 | method:cogsec-02-techniques-and-resilience | high | Resilience baseline is strong on verification hygiene and weak on durability/identity, and failing on correction visibility: M1 92.6%, M2 5 reused slugs, M3 0/1 withdrawals surfaced, M4 209/210 roots, M5 no independent r | metrics_baseline in this report; all findings above |
| CT-09 | method:counterintelligence | high | Publication log is retroactive relative to site and repo creation | site/network.txt:WHOIS Creation Date 2026-12-23T18:46:42Z; sources/github/repo.json:created_at 2026-12-02T22:11:43Z |
| CT-13 | method:counterintelligence | high | Generated summary text drifts from source | site/assets/results.js; problems/casas-alvero-support-f1/README.md:7 |
| CT-14 | method:counterintelligence | high | Counter-indicators: AI-training crawlers disallowed, analytics opt-in | site/robots.txt; site/assets/visits.js |
| CR-18 | method:critical-review | high | Strengths to preserve | grep over 4232 .lean files: 0 sorry, 0 axiom decls, 0 native_decide, 583 decide +kernel, 230 #print axioms; 210/210 lean-toolchain and lake-manifest.json |
| IE-BAD-01 | method:information-environment | high | No bot surface on the site: no accounts/comments/UGC; analytics consent-gated; animation only | E07; E08 |
| IE-BAD-02 | method:information-environment | high | Repository automation is benign and disclosed: 0.71 commits/day, 6 active days, no schedule, one identity, templated messages, generated 300-file commit | E17; E18 |
| IE-BAD-04 | method:information-environment | high | Automation is disclosed in README and About; no misrepresentation of organised/automated nature | E28; E03 |
| IE-IFN-03 | method:information-environment | high | Inbound dependence on arXiv (79.6% of external links) and 103 unique evidence URLs; 3 problems carry no external link | E09; E28 |
| IE-NCA-03 | method:information-environment | high | Sponsor resilience assets are real: 210 Lake projects/4232 files, fast self-correction, commit-pinned citations, procedural credit to 169 authors | E28; E17 |
| IE-TEM-01 | method:information-environment | high | Cadence: +45/+50/+89/(+13 withdrawn)/+18; velocity 6.4->7.1->12.7->1.5 results/day; field breadth 6->9->10->6; first release predates its public artifact by 5 days | E03; E10 |
| IE-TEM-04 | method:information-environment | high | Ten signposts defined for future cycles (corrections page, badge state, external citation, issue activity, independent reproduction, peer review, cadence, domain/DNS, social/impersonation, count composition) | section 2.6 |
| OS-10 | method:osint-integrity | high | Media surface minimal: no raster images in sampled PDFs, generated preview cards, one SVG | pdfimages empty on 3 notes; pdffonts all embedded |
| OS-11 | method:osint-integrity | high | Geolocation verification not applicable; infrastructure metadata only | sources/site/network.txt; live dig/whois/openssl |
| OS-12 | method:osint-integrity | high | Structural consistency is strong across site, repo, sitemap, README and data | results.js 202/10/169/4; papers.js 202/206/368/1267 |
| OS-15 | method:osint-integrity | high | PDF Title/Author metadata inconsistent | 54/202 title similarity <0.9; 184/202 guides no Author |
| OS-16 | method:osint-integrity | high | Web timestamps are deployment-level only | MANIFEST.json all 27 Last-Modified 2026-12-25T01:01:48Z; sitemap no lastmod |
| RM-01 | method:research-methods | high | Citation base is genuine and machine-resolvable among tested identifiers; no fabricated, dead, or mismatched identifier found. Prose-only citations were not independently resolved | 198/198 arXiv; 26/26 DOI |
| RM-06 | method:research-methods | high | Lean artifacts structurally sound by token scan: 1482/1482 links to existing files; 1270 line-anchored (0 mismatches in peer audit), 904 explicitly named; 0 sorry, 0 axiom declarations, 0 admit tactics | 4232 Lean files; README link resolution |
| RM-13 | method:research-methods | high | Transparency strengths: pinned commit, formal-scope/build sections, cited-not-read disclosures, 15 reproof indicators (10 credited), public withdrawal, generated site from pin, external toolchain corroboration | README; about.html:70 |
| SAT2-05 | method:sat-02-hypotheses-and-critique | high | Artifact integrity strong: 202/202 guide+research PDF+Lean dir; results.js records, papers.js entries and problem dirs are a 1:1 202-set (no missing/extra/duplicate); 4,232 Lean files; 210/210 pins Lean 4.33.1 + same Mat | clone problems/**/*.lean; lake-manifest.json |
| SAT2-11 | method:sat-02-hypotheses-and-critique | high | Scope transparency strength: 97 records disclose 'outside Lean'; 166 'Formal verification' vs 25 'Formal scope'; many 'cited, not read'; no hidden sorry/axiom. Cuts against global overclaim; H3 targeted not global. | papers.js scopeLabel/scope; READMEs |
| SAT2-12 | method:sat-02-hypotheses-and-critique | high | Build engineering real/costly: 45.8 GiB RSS, 350-min timeout, 32 GiB swap, 27 'Build completed successfully' lines in 13-project green run. Strong evidence against crude fabrication (H6). | workflow_file_lean.yml:221,244,311; logs/run-50927171072.log |
| SAT2-15 | method:sat-02-hypotheses-and-critique | high | H6 deception/fabrication not supported: 0 sorry/axiom, 1,267 resolving links, 45.8 GiB certificates, clean citations, self-published contradictions. | problems/**/*.lean; papers.js |
| SAT2-18 | method:sat-02-hypotheses-and-critique | high | Audit limits: no Lean rebuild, no statement-faithfulness check, no peer review, no live monitoring, one snapshot, one web search. Mathematical correctness/novelty not established. | this report; clone |
| SE-14 | site-entity | high | Substantive reproducible artifacts and privacy-positive controls verified | sources/site/assets/results.js:2-19; problems/*/GUIDE.pdf (202) |
| SF-05 | statement-faithfulness | high | Outside-Lean dependencies are mostly disclosed; main residual gaps are literature use, tick cost model, and lower bounds | data/records.json: 119/202 records have outside-Lean notes; sample 32/45 have notes (45 notes total); problems/path-cover-route-search/README.md:17,29-31 (tick cost model outside L |
| SF-06 | statement-faithfulness | high | Static linkage checks are clean in the sample; two records use no Statement.lean and one macro flag | data/lean_static_audit.json: 1270 declaration links, 0 broken, 0 out-of-range; 0 sorry, 0 axiom declarations after code stripping; data/records.json: atomic-dual-ternary-sextics an |
| CS01-12 | method:cogsec-01-narrative-and-trust | medium | No evidence of influence operation or disinformation campaign | G1; G8 |
| MS-CS2-05 | method:cogsec-02-techniques-and-resilience | medium | No astroturfing or amplification: one contributor account, 15 commits, 0 stars/forks/watchers/subscribers, 0 issues, 0 PRs, 0 discussions, one unprotected branch; one web search found no third-party coverage. | sources/github/contributors.json; sources/github/repo.json |
| MS-CS2-13 | method:cogsec-02-techniques-and-resilience | medium | Provenance-age mismatch: sotaresearch.org was created 2026-12-23T18:46Z, ~2 days before the snapshot and ~4 weeks after the first publication (27 Nov); a benign migration explanation is supported (TXT hosting-site=sotare | sources/site/network.txt (WHOIS creation date; TXT record); README.md web.app link |
| MS-CS2-16 | method:cogsec-02-techniques-and-resilience | medium | No cognitive-attack kill chain is observable: no reconnaissance, weaponization or third-party delivery evidence; exploitation/installation/persistence are unknown rather than negative because no citation or traffic instr | methods 1–8; sources/github/workflow_runs.json |
| CT-15 | method:counterintelligence | medium | No evidence of coordinated deception found (bounded null) | method-reports/counterintelligence.md sections 4, 5, 11 |
| IE-BAD-03 | method:information-environment | medium | Burstiness is batch-shaped, not machine-regular: 4 commits/37 min on 23 Dec; 3 in 9 min on 5 Dec; 3-10 day gaps; run creation 3-95 s after push but HEAD job start 5h31m later | E17; E19 |
| IE-CIB-01 | method:information-environment | medium | No evidence of coordinated inauthentic behavior: 1 account, 1 contributor, 0 PRs/issues/forks/stars; 169 names are credits, not accounts | E16; E17 |
| IE-CIB-03 | method:information-environment | medium | Identity alias trace: one commit uses 741586+alvovich@ (same id, different login); benign rename most likely | E17; E14 |
| IE-NEM-01 | method:information-environment | medium | Ecosystem is single-carrier and owned-channel only; no earned carrier, link, star, archive capture or aggregator presence found | E15; E29 |
| IE-NEM-04 | method:information-environment | medium | Citation flow is inbound-only: 338 external links in READMEs, no observed inbound citation | E28; E29 |
| IE-TEM-02 | method:information-environment | medium | Emergence stage = seeding: owned carriers only, no independent instance, 2-day-old domain | E13; E15 |
| OS-08 | method:osint-integrity | medium | Commits are unsigned and self-asserted; two noreply local-parts share ID 741586 | sources/github/commits.json verification.verified=false x15; 741586+alvovich@users.noreply.github.com |
| OS-09 | method:osint-integrity | medium | No evidence of a sock-puppet or coordinated inauthentic network | sources/github/contributors.json; repo engagement 0 stars/forks |
| SAT2-06 | method:sat-02-hypotheses-and-critique | medium | Citation spot checks clean: 5/5 arXiv titles/authors match (1608.02374, 1712.05707, 2201.00788, 2611.01503, 2610.36207); 169 author keys, 368 links, 735 URL occurrences (277 distinct; 202 distinct arXiv IDs). No evidence | papers.js; arXiv abs pages |
| RM-12 | method:research-methods | moderate_no_evidence_low_intent | No evidence of disinformation, fabricated citations, or fake builds; probability of coordinated campaign ~4 percent; alternatives dominate | citation resolution; public history |

## Source counts

| source | findings |
|---|---|
| method:information-environment | 28 |
| method:osint-integrity | 22 |
| method:cogsec-02-techniques-and-resilience | 19 |
| method:critical-review | 18 |
| method:sat-02-hypotheses-and-critique | 18 |
| method:sat-01-structured-mapping | 17 |
| site-entity | 16 |
| github-history-ci | 15 |
| method:cogsec-01-narrative-and-trust | 15 |
| method:counterintelligence | 15 |
| method:research-methods | 15 |
| catalogue-integrity | 14 |
| lean-verification | 14 |
| citations-provenance | 9 |
| cross-result | 9 |
| statement-faithfulness | 6 |

## Reproduce

```sh
python3 scripts/consolidate_findings.py
```
