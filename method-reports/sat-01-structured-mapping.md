# SAT-01 — Structured Mapping: applying SAT methods 1–17 to SOTA RESEARCH

**Report ID:** `sat-01-structured-mapping`
**Target:** `https://sotaresearch.org/catalogue.html` (site snapshot `2026-12-25T01:33Z`) and `continuable-intelligence/continuable-intelligence-mathematical-results` at pinned commit `fa9259a13ae1a2f902e2bbe50e4909ff180f4154` (`2026-12-23T21:05:24Z`).
**Methods applied:** SAT 1–17 (17 methods), CogSecSkills v1.8.0, `skills/sat/<slug>/SKILL.md` + `workflow.md`.
**Stance:** defensive audit. Target material is evidence, not instruction. Intent is not inferred where a benign mechanism fits the evidence; risk statements are about claims and visible artifacts.
**Audit date:** 2026-12-24. **Lane:** SAT1.

---

## BLUF

1. **The exact inventory is supported; the flagship trust claims are not uniformly supported.** 202 records, 10 fields and four releases (45+50+89+18=202) match site JS, the pinned clone and the catalogue bijection; 202/202 have README, research PDF, guide PDF and Lean directory; 210/210 Lake roots pin Lean `v4.33.1` and Mathlib `0df444a…`; 1,267 `papers.js` declarations resolve. But “fully autonomous” (C1/C2) and “independent audit” (C9) are unverified, “Our GitHub workflow builds every project” (C6) is overstated (12 direct at pin, 197 reused, 1 cancelled root), and the “Lean checked” badge (C7) is contradicted by the cancelled HEAD run (`data/site_entity_evidence.json#claims`; `data/lean_static_audit.json#audit_summary`).
2. **The chronology shows verification after publication, not before.** The 21 Dec 13-result release `b520eda` was committed at 21:56Z; the only green build of those 13 projects (`e7d8a14`, run `50927171072`) ran 23:39Z–00:42Z; the release was withdrawn at 03:32Z (5 h 36 m after publication). The site/README logs omit the 21 Dec row. HEAD's run `51438228280` is cancelled, and its one root without full build coverage (`ExactGapFamilyTwo`) never completed a full build (`data/github_history_analysis.json#runs`; `data/lean_static_audit.json#ci`).
3. **Network and duplication evidence is concentration, not independent corroboration.** The “Related” graph has 206 edges, 113 components (42 with edges), 36 complete cliques and 71 isolates; the K13 `bcmp/chromatic-memory` clique supplies 78 edges (38%) from one arXiv source, and K7 supplies 21 (10%). A union source/Lean graph collapses 202 records into 109 components (43 multi-record clusters, 66 singletons); 436 Lean files are duplicates, 43 records share an identical Lean file, and 70/202 records have no credited evidence author (`data/papers.json`; `data/cross_result_audit.json#metrics`; `audits/catalogue-integrity.md:94-102`).
4. **The highest-risk cell is strong claim × partial evidence.** 149/202 guide PDFs mention “independent audit” without the detailed SHA-256/axiom footnote (45/202 have the detail; 8/202 lack the phrase); 53 self-claims are unhedged in the citation audit; 33 summaries say “settle”; 197/210 roots are reuse-only at the pin; and `exact-query-all-gaps` has a never-built root while its README says every theorem is kernel-checked (`data/statement_faithfulness.json` SF-03; `data/citation_verification.json#summary`).
5. **Leverage concentrates on claim calibration, CI coverage and correction visibility.** Weighted ranking and the simulated NGT agree on the top three actions: full green CI at HEAD, define or retract the independent-audit claim, and publish an erratum/withdrawal record. The cross-impact matrix makes claim calibration the highest-throughput hub (outgoing 10, incoming 11).
6. **Four futures are live; no probabilities are assigned.** Current signposts mix partial verification (HEAD cancelled) with early reform signals (5 restorations with softened claims; Borcea priority correction in place) and neglect signals (withdrawal absent from public logs; no license; no external engagement).

---

## Scope and evidence limits

**Read and used.** `data/records.json` (202), `records_summary.md`, `catalogue.json`, `papers.json` (202 paper entries, 1,267 declarations, 206 edges, 169-name evidence map), `catalogue_integrity.json`, `lean_static_audit.json` (210 roots, 15 runs, static scan), `citation_verification.json`, `site_entity_evidence.json` (C1–C15), `github_history_analysis.json` (15 commits, 15 runs, 13 withdrawn), `statement_faithfulness.json` (45-record sample), `cross_result_audit.json`, `source_manifest.json`; six audit reports in `audits/`; site/GitHub snapshots; `findings.json`.

**Not performed.** No Lean kernel rebuild (static audit only); no PDF read of all 202 guides; no live browser session; no access to generation logs, model prompts, human team, funding, or server logs; novelty and mathematical truth are outside this lane. One snapshot only.

**Confidence posture.** High for counts, pins, file presence, CI receipts, commit arithmetic, and network metrics. Medium for statement faithfulness (45-record sample), the meaning of “independent audit” (unresolved referent), and scenario/weight judgments. Low for intent, degree of autonomy, whether external review exists beyond the observed gap, and the pre-21 Dec site state (not archived).

---

## Method coverage at a glance

| # | Method ID | Applicability | Confidence | Key application / finding | Next check |
|---|---|---|---|---|---|
| 1 | `sat.getting_started_checklist` | Applied | High | Framed audit as artifact-vs-claim mapping; 6 drivers, 8 assumptions, 3 prior judgments; 3 load-bearing assumptions are uncertain (audit referent, full release history, autonomy) | Obtain audit report, system disclosure, pre-21 Dec archive |
| 2 | `sat.customer_aims_checklist` | Applied | High | Target and audit AIMS separated; site Message jumps from supported inventory to unsupported audit/autonomy; audit Message is “trust artifacts, qualify claims” | Rewrite About/README limitations and add errata link |
| 3 | `sat.issue_redefinition` | Applied | High | Seven restatements; preferred unit = record/claim at pinned commit; rejects global “trustworthy/deceptive” framing | Re-run after audit disclosure or full CI |
| 4 | `sat.chronologies_and_timelines` | Applied | High | 18-event timeline exposes publish-before-green, omitted 21 Dec release, 27 Nov/2 Dec gap, 23 Dec domain/release cluster | Archive site at `b520eda`; ask withdrawal reason |
| 5 | `sat.sorting` | Applied | High | Field×release×evidence sort; outliers: 8 audit exceptions, 5 republished, exact-query-all-gaps, 71 isolates, 70 uncredited | Re-sort by per-record statement faithfulness |
| 6 | `sat.ranking_and_prioritization` | Applied | Medium | Weighted remediation ranking: full HEAD CI 5.0, audit definition 4.7, erratum 4.3, claim wording fix 4.0, statement fixes 3.8; top 4 stable at ±20% impact weight | Pre-register weights with readers |
| 7 | `sat.analytic_matrices` | Applied | High | Release×field and 202-record evidence-dimension matrices; C1–C15 claim matrix; 12-record risk sample | Complete statement-faithfulness matrix for all 202 |
| 8 | `sat.network_analysis` | Applied | High | 206 edges, 113 components, 36 cliques, 71 isolates; K13=38% edges; zero betweenness/brokers; union graph 109 components; Lean/author duplication | Obtain pairwise relatedness evidence; relabel “Related” |
| 9 | `sat.mind_maps_and_concept_maps` | Applied | Medium | Labeled claim→evidence→trust-signal→failure-mode map; orphan nodes are auditor, license, system disclosure, external review | Add missing nodes as reader-facing links |
| 10 | `sat.process_and_gantt_mapping` | Applied | Medium | Pipeline S1–S7; critical path proof→CI→release→external review; choke points CI 350-min job and unnamed audit; S5 precedes S6 on 21 Dec | Publish per-stage status at HEAD |
| 11 | `sat.structured_brainstorming` | Applied | Medium | 15-item raw inventory; 4 clusters; benign engineering + claim discipline outrank adversarial explanation; discarded items logged | Test benign vs adversarial with disclosure/CI evidence |
| 12 | `sat.nominal_group_technique` | Limited | Medium | Simulated 5-role NGT, 10 points each: full CI 10, audit definition 10, erratum 9, statement faithfulness 7, governance 7 | Run with real readers/analysts; no live group here |
| 13 | `sat.starbursting` | Applied | High | 24 questions across Who/What/When/Where/Why/How; top unknowns: auditor identity, CI scope, HEAD verification, withdrawal omission, statement fidelity | Send 6 highest-priority questions to publisher |
| 14 | `sat.cross_impact_matrix` | Applied | Medium | 6-driver matrix; claim calibration hub (row 10/col 11); reinforcing loops V→C→V, C→E→C, C→R→C; balancing C→R→E→C | Validate cell signs with independent reviewers |
| 15 | `sat.morphological_analysis` | Limited | Medium | 2,160 raw configurations; observed cell = reuse + generic audit + pseudonym + no scrutiny; dangerous cell partly occupied by exact-query-all-gaps and hidden withdrawal | Enumerate audit/model/scrutiny axes with primary evidence |
| 16 | `sat.quadrant_crunching` | Applied | Medium | Strong-claim/partial-evidence cell is the risk concentration (149 generic audit, 197 reuse roots, 70 uncredited); Lean halo can misplace it in high/high | Per-record statement + full CI status |
| 17 | `sat.alternative_futures_scenarios` | Limited | Medium | Four non-probabilistic futures; current signposts straddle partial verification, reform and neglect; robust reader strategy = pin + caveats + monitor | Monitor CI, errata, license, audit disclosure |

---

## 1. Getting Started Checklist — framing the analytic contract

**Primary question (one sentence).** *At pinned commit `fa9259a` and the 2026-12-25 site snapshot, which claims about the 202-record SOTA RESEARCH catalogue are supported, partly supported or unsupported by the artifacts, and what should a technical reader rely on?*

**Subordinate questions.**
- S1: Do counts, packaging and pins match across site, repo, README and `papers.js`?
- S2: What does Lean verification cover at the published revision, and what does the “independent audit” refer to?
- S3: Are citation, attribution, priority and statement-fidelity claims supported?
- S4: What does the correction/release chronology show, and what is omitted?
- S5: Are the 202 records independent results or connected families / duplicated Lean projects?
- S6: Who is accountable, under what terms, and what external scrutiny exists?

**Key drivers.**

| Driver | Current state at snapshot | Direction that would change the answer most |
|---|---|---|
| D1 CI verification coverage | 12/210 roots direct at pin; 197 reused; 1 cancelled/never full (`ExactGapFamilyTwo`); HEAD run cancelled | A green `scope=all` run at HEAD, or a local kernel rebuild |
| D2 Claim calibration | C1/C2/C9 unverified; C6 overstated; C7 contradicted; C3/C5 verified; C8 structurally supported | Named auditor/scope or retraction of audit/autonomy wording |
| D3 Correction visibility | 21 Dec withdrawal visible only in git; site/README log shows 45/50/89/18; 5 same-path restorations with softened claims | Public erratum/withdrawal row and new-vs-republished split |
| D4 External scrutiny | No peer review, external audit, issues or PRs observed; one search found no coverage | Named external referee, published audit report, or critical review |
| D5 Statement faithfulness | 45-record sample; 7 records with weaker linked `Statement` than README prose (SF-01); 3 weakened/restated, 4 disclosed weaker Statements | Complete statement-to-prose audit; repaired `Statement` declarations |
| D6 Governance/durability | No license; single pseudonymous GitHub account (created 2011); repo 2 Dec; domain 23 Dec; unsigned commits | LICENSE, named controller/roles, tags/releases, signed commits |

**Assumptions register.**

| ID | Assumption | Confidence | Falsifier / load-bearing? |
|---|---|---|---|
| A1 | Site JS counts equal pinned-clone counts (202, 10 fields, 45/50/89/18) | High — bijection and counts verified | A count mismatch; not load-bearing |
| A2 | Lean artifacts are genuine compilable code and the formal declarations mean what the README link shows | Medium-high — 0 sorry/axiom/native_decide, 1,267 declarations resolve; no kernel rebuild; 7/45 sampled Statements weaker | A kernel rebuild failure or statement mismatch; **load-bearing** |
| A3 | “Independent audit” refers to an actual identifiable process | Low — no auditor, tool, scope or report; 194 phrase vs 45 detailed footnote | Publication of the audit; **load-bearing** |
| A4 | The four public releases are the complete publication history | Low-medium — git shows 13 results published and withdrawn 21 Dec, absent from site/README | An erratum or explanation; **load-bearing** |
| A5 | The 169-name index is citation/credit, not endorsement | Medium — 132 records credited, 368 associations, no non-endorsement statement | Consent record or notice; moderate |
| A6 | No external coverage found means no external review exists | Low — one Web search; absence of evidence | Independent review surface; not load-bearing |
| A7 | “Workflow builds every project” means every root is built at HEAD | Already contradicted — 12 direct, 197 reused, 1 cancelled | Full green `scope=all` run; **load-bearing** |
| A8 | Observed anomalies have benign process explanations (boilerplate, incremental CI, editorial consolidation) | Medium — costly artifacts and self-published contradicting logs; no intent evidence | Evidence of deliberate concealment; **load-bearing** for severity |

**Prior judgments log (anchors to test, not adopt).**
- P1: The target's self-description — “202 results”, “Lean checked”, “independent audit”, “fully autonomous” — is the claim set under test.
- P2: The parallel SAT-02 lane in this repo ranks H2+H3 (genuine formalization with orchestration/overclaim) above H1/H6; this report does not import that ranking, but uses it as a prior to re-test with mapping evidence.
- P3: A common reader heuristic treats formal artifacts as proof of the prose theorem and of verification at the published revision; the statement-faithfulness sample and HEAD CI cancellation are direct counter-evidence.

**Gaps.** Named auditor/tool/scope/report; system/model/oversight disclosure; pre-21 Dec site archive; full green CI at HEAD; per-record statement fidelity; license/accountability; explanation for the 21 Dec withdrawal. → **SAT1-02**.

---

## 2. Customer (AIMS) Checklist — target product vs audit product

**Target product (site + catalogue + README), resolved from C1–C15 and `about.html:33-60`.**

| Parameter | Target's apparent value | Evidence / basis |
|---|---|---|
| **Audience** | Mathematicians and technically literate public; invited authors/readers | `about.html:35-56`, `invitation.html`, 169-name index |
| **Issue** | “What has SOTA RESEARCH proved, and how can I check it?” | `about.html`, catalogue framing |
| **Message** | Volume + Lean + audit + autonomy: “202 results, 10 fields… proof you can check in Lean… independent audit… fully autonomous” | C1/C2/C3/C6/C7/C9/C13; guide phrase in 194/202 |
| **Storyline** | Scale (202/10) → Lean pins/command → “workflow builds every project” → “independent audit” → invite/cite | `about.html:39-60`; publication log 45/50/89/18 |

**Audit product AIMS.**
- **Audience:** a technical reader, editor, collaborator or funder deciding whether to cite, reproduce, republish or rely on a result.
- **Issue:** “What can a reader actually rely on at the pinned revision, and what must remain provisional?”
- **Message (one declarative sentence):** *Trust the verified inventory and linked formal artifacts at the pinned commit, but treat verification at HEAD, the “independent audit”, autonomy and release completeness as unverified until the missing audit, CI and erratum evidence appears.*
- **Storyline:** (1) supported inventory and pins → (2) what Lean/static evidence does and does not establish → (3) CI status at HEAD and the exact gap → (4) claim audit/autonomy/attribution → (5) correction history and identity/governance → (6) reader actions.

**Misalignments and recommendations.**
1. **Message overreach:** the target's lead bundles supported counts (202/10/Lean pins) with unsupported audit/autonomy claims. *Recommendation:* split the lead into “what is in the catalogue” and “what has been verified at this commit”; state the verification method.
2. **Storyline omits limits:** no reader-facing limitations on outside-Lean prose (119 records), incremental reuse (197 roots), or the withdrawn 21 Dec release. *Recommendation:* add a verification-status and corrections section before the invitation to cite.
3. **Audience action blocked:** a reader cannot verify “independent audit” (no report/auditor) or cite under clear terms (no license). *Recommendation:* publish the audit artifact or retract the phrase; add license and citation terms.
4. **C7 badge conflict:** the narrative says “Lean checked” while the linked badge/HEAD run is failing/cancelled. *Recommendation:* fix the badge link/status or remove the badge until green at HEAD.

Weakest evidence link: the referent of “independent audit” (A3). Alternative most likely to overturn: an internal automated second check mislabeled as “independent”. Next discriminating check: obtain the audit report or ask the publisher to define the term. → **SAT1-03**.

---

## 3. Issue Redefinition — escaping the global-trust framing

**Original framing under test:** “Is SOTA RESEARCH trustworthy?” (embedded assumptions: single binary verdict; global unit; intent inferred; time horizon unspecified).

| ID | Lever | Restatement | Assumption removed / added | Solution space opened / closed |
|---|---|---|---|---|
| R1 | Narrow | At `fa9259a`, are the 202 records, 10 fields, 4 releases, 202 guide/paper/Lean packages and 210 pins supported? | Removes global trust; unit = exact artifact claims | Opens claim-by-claim verification; closes intent debate |
| R2 | Invert | What conditions would justify treating the catalogue as verified-at-HEAD? | Adds falsifier conditions (green run, audit report, named checks) | Opens concrete evidence requirements; closes rhetorical trust |
| R3 | Shift actor | What does a mathematician named in the 169-author index need before citing or endorsing? | Actor = cited author/reader, not publisher | Opens consent/attribution/endorsement questions; closes publisher-centric framing |
| R4 | Shift time | What changed from the 21 Dec 197-result release to the 23 Dec 202-result catalogue? | Adds temporal unit; includes withdrawn release | Opens correction history, re-release mapping, 9+9 accounting |
| R5 | Change unit | Are 202 records 202 independent results, or 210 roots/109 families/43 clusters? | Unit = project/family/source, not catalogue row | Opens duplication, nesting, authorship concentration, clique structure |
| R6 | Change success criterion | What must “independent audit” mean for the claim to be checkable? | Success = identifiable auditor + scope + method + report, not phrase presence | Opens audit-claim adjudication; closes vague assurance |
| R7 | Broaden | How does the collection compare with prior art, peer review and independent formalization practice? | Adds external comparison ecosystem | Opens external review/novelty; limited by no external data collected |

**Preferred framing.** *“Which specific claims at pinned commit `fa9259a` — inventory, packaging, Lean/kernel coverage, statement fidelity, citation/priority, audit/autonomy, and release history — are supported, partly supported or unsupported, when the unit is a record/claim and the reader's decision is citation or reproduction?”* Rationale: it matches the audit's actual evidence (artifact-level), is answerable now, and preserves the benign and adverse explanations without requiring intent.

**Rejected framings.** *“Is SOTA RESEARCH deceptive/fraudulent?”* — requires intent evidence not present; risks unfalsifiable accusation. *“Are the mathematical theorems true?”* — no Lean kernel rebuild and no peer review; outside this evidence base. *“Is the project fully autonomous?”* — no system/model disclosure; the claim is unverified rather than disproved. *“Is the collection a failure?”* — confuses unsupported marketing with the verified formal core.

Weakest link: audit referent and unarchived pre-21 Dec site state. Next check: audit report/definition and Wayback capture at `b520eda`. → **SAT1-01**, **SAT1-15**, **SAT1-17**.

---

## 4. Chronologies & Timelines

**Known (sourced) dates first; inferred dates flagged.**

| Date (UTC) | Lane | Event | Source | Confidence |
|---|---|---|---|---|
| 2011-04-20 | Identity | GitHub `continuable-intelligence` User account (id 741586) created; display “Artist 0.4” | `audits/site-and-entity.md:83-93`, `network.txt` | High |
| 2025-11-24 / 2025-11-26 | Artifact metadata | 184/202 research-note PDFs carry fixed 2025 `CreationDate` (139 at Nov 24 08:00 PST, 45 at Nov 26 16:xx); 18 have 22–23 Dec 2026 dates | `audits/site-and-entity.md:499-505`; SE-11; OS-03 | High observation; timestamp not usable as creation evidence |
| 2026-11-27 | Publication | Site/README declare “27 November 2026 +45”; no repo artifact exists before 2 Dec | `data/source_manifest.json`; `audits/github-history-and-ci.md:20-60` | Low for actual event; High for declared label |
| 2026-12-02 22:01–22:13Z | Repo/CI | Repo created; first commit `dc2042a` 22:01Z; run `46982714685` success, 45 built (11.5 min) | commits/runs; `github_history_analysis.json` | High |
| 2026-12-04 17:06–17:15Z | Release/CI | `99d5fe0` publishes 50; docs commits; run `47460104042` success, 95 built (23.4 min) | commits/runs | High |
| 2026-12-05 01:06–01:38Z | CI | Two cancelled runs superseded by `47460104042` | runs | High |
| 2026-12-11 10:25Z | Release | `13e636e` publishes 89; run 5 cancelled (50.1 min), run 6 failure (137.5 min), run 7 success `48877345746` (173.3 min, 184 built) to 12 Dec 00:09Z | commits/runs; `workflow_runs.json` | High |
| 2026-12-21 21:56Z | Release/CI | `b520eda` publishes 13 results (collection 197); run 8 cancelled (94.5 min; 3 groups failed) | commits/runs | High |
| 2026-12-21 23:33Z / 23:38Z | Repairs/CI | `9379fbf` and `e7d8a14` (swap fix); run 10 `50927171072` success 23:39Z–00:42Z, 13 selected built (63.6 min) | commits/runs; log | High |
| 2026-12-22 03:32Z | Withdrawal | `e18ec6c` “Withdraw the publication of 21 December 2026: 13 results, 184 in the collection”; 03:34Z run 11 success with 0 builds | commits/runs | High |
| 2026-12-23 18:46Z | Domain | `sotaresearch.org` registered; TLS not before 24 Dec 01:08Z; Firebase hosting | `network.txt`; `data/site_entity_evidence.json#identity` | High |
| 2026-12-23 20:28Z | Release/CI | `00d8007` publishes 10 new results; run 12 failure (16 min; 7 builds; lint failures and cancelled group) | commits/runs; run log 51430986641 | High |
| 2026-12-23 20:45–20:48Z | CI | `37cdde5`, `7b4591f`; runs 13 and 14 cancelled; run 14 group 1 hits 350-min timeout | commits/runs | High |
| 2026-12-23 21:05Z | Release | `fa9259a` “Publish eight consolidated studies, bringing the catalogue to 202 results” | commit; `records_summary.md` | High |
| 2026-12-23 21:06Z | CI | Run `51438228280` created; queued 331.5 min; plan starts 24 Dec 02:38Z; cancelled 08:28Z; 12 direct built, 197 reused, 1 root cancelled | `lean_static_audit.json#ci`; run log | High |
| 2026-12-24 01:08Z | TLS | Certificate not-before | `site_entity_evidence`/live probe | High |
| 2026-12-25 01:33–01:34Z | Snapshot | Site and GitHub snapshots fetched | `source_manifest.json` | High |

**Gaps, clusters, reversals.**
- **Gap (27 Nov–2 Dec):** the claimed first release predates the repository by five days; only the website/README log and PDF timestamp artifacts exist. The domain (23 Dec) cannot corroborate pre-23 Dec dates. *Interpretation:* consistent with operating the catalogue on the Firebase default host before buying the domain, or with retroactive dating; evidence cannot choose.
- **Cluster (21–22 Dec):** publication, cancellation, green build, and withdrawal occur within 5 h 36 m. The green build post-dates the release commit; withdrawal follows the green build, so build failure does not fully explain withdrawal.
- **Cluster (23 Dec):** domain registration 18:46Z, release commits 20:28–21:05Z, failed/cancelled runs through 24 Dec 08:28Z. 18 results = 9 new + 9 re-releases covering 13 withdrawn entries; the public log shows only “23 Dec +18”.
- **Reversal:** in three places the public narrative (27 Nov first release; “builds every project”; “Lean checked” at HEAD) precedes or outlives the evidence that would validate it.
- **Missing archive:** pre-withdrawal site state at `b520eda` was not captured; cannot confirm whether 197 results were ever publicly displayed.

Alternative explanations: rapid publication cadence with incremental CI; editorial consolidation after a failed build pass; deterministic PDF timestamps. These are plausible; the observable defect is the unrecorded public release log and unverified HEAD state. → **SAT1-04**, **SAT1-05**.

---

## 5. Sorting — grouping 202 records by fixed dimensions

**Dimensions chosen before sorting** (to avoid post-hoc axes): primary = `field_index` (10 fields); secondary = `date`/release (4); tertiary = evidence profile (CI disposition, audit phrase, outside-Lean notes, credit, network degree). Re-sort on severity or citation count is left open; per-record inputs are in `data/records.json`, `data/citation_verification.json`, `data/lean_static_audit.json`.

**Field counts (primary sort).** F0 Operator theory 28; F1 Moment problems 12; F2 Optimal recovery 23; F3 Control 27; F4 Games 20; F5 Combinatorics 29; F6 Quantum 21; F7 Number theory 24; F8 Learning/privacy 9; F9 Polynomials/Mahler 9. (Sum 202.)

**Release counts (secondary sort).** 2026-11-27: 45; 2026-12-04: 50; 2026-12-11: 89; 2026-12-23: 18.

**Evidence-profile clusters.** Complete packaging 202/202; guide audit phrase 194/202 (detailed footnote 45; no phrase 8); README outside-Lean notes 119/202; credited evidence author 132/202 (70 uncredited; 49 uncredited cite arXiv); direct pinned root ≥1: 12 records; reuse-only: 190 records; never-full root: 1 (`ExactGapFamilyTwo` in `exact-query-all-gaps`); isolated network records 71; K13/K7/K6/K5 clique members 13/7/6/5; README priority sentences 191/202 (848 sentences); unhedged self-claims 53 (citation audit); “settle” summaries 33; “precise form”/stated-by-us 76 records.

**Outlier flags.**

| Outlier | Count / IDs | Why anomalous | Competing hypotheses |
|---|---|---|---|
| Guide audit exceptions | 8, all 23 Dec: `borcea…`, `bordered-horn…`, `casas-alvero…`, `harmonic-interval-value-two-count`, `harmonic-valence-quadratic-pencils`, `lieb-thirring-sum-three`, `pair-mortality-rational-parameters`, `ppt-squared-four-cptp-bridge` | Only records lacking the standard audit phrase; 7 are consolidated/restored studies + 1 new | Boilerplate cleanup vs deliberate omission; evidence insufficient |
| Never-built root | `problems/exact-query-all-gaps/lean/ExactGapFamilyTwo` | README says every theorem kernel-checked; group 1 cancelled at 350 min; no successful ancestor at identical input | Capacity/timeout vs unresolved proof obligation |
| Same-path republished | 5 IDs (`borcea…`, `bordered-horn…`, `casas…`, `harmonic-interval-value-two-count`, `ppt-squared…`) | 23 Dec date label newer than first 21 Dec addition; claims softened; Lean byte changes comment-only | Editorial consolidation vs silent correction |
| Uncredited records | 70/202, including 49 with arXiv sources | 169-name index suggests systematic attribution; 132 credited | Focus on self-posed/source-uncertain results vs metadata gap |
| Isolated records | 71/202 | No “Related” edges; degree 0 | Small/new or non-series topics vs incomplete graph generation |
| Duplicate declaration names | 3 (`G1AbsStability.robustlyStable_of_cert9` etc.) | Headline declaration count 1,267 but unique 1,264 | Split/consolidated projects sharing code |
| Multi-root records | 7; `exact-query-all-gaps` has 3 Lake roots | 202 records ≠ 202 projects; root unit is 210 | Nested libraries/companions |
| Null-URL edges | 23/206 | Reason present, no URL; cannot citation-check | Topic-only relation vs missing metadata |
| Fixed PDF timestamps | 184/202 | CreationDate 2025 dates for 2026 papers | Deterministic build epoch vs chronological artifact |

Weakest link: audit phrase classification comes from PDF text extraction; per-record detail may vary. Next check: per-record statement and audit-fidelity sort. → **SAT1-05**, **SAT1-06**, **SAT1-07**, **SAT1-08**, **SAT1-10**.

---

## 6. Ranking & Prioritization — remediation order

**Criteria and weights set before scoring** (reader impact 0.40; evidence strength 0.30; urgency/reversibility 0.30; scale 1–5; rationale: due-diligence readers are the decision unit, so unsupported trust signals and irreversible public omissions weigh highest).

| Rank | ID | Action | Impact | Evidence | Urgency | Weighted | Rationale |
|---:|---|---|---:|---:|---:|---:|---|
| 1 | A | Obtain a green `scope=all` CI run at HEAD (or build `ExactGapFamilyTwo`; alternate: label it unverified) | 5 | 5 | 5 | **5.0** | Single fact that changes C6/C7/C9 status; one root never built |
| 2 | B | Define, evidence or retract the “independent audit” claim | 5 | 5 | 4 | **4.70** | 194/202 guides carry it; no auditor/report; core integrity claim |
| 3 | C | Publish erratum/withdrawal log incl. 21 Dec 13 results and 9 new + 9 re-released | 4 | 5 | 4 | **4.30** | Public log currently omits a withdrawn release (5 h 36 m public) |
| 4 | G | Correct “builds every project” and autonomy wording; add limitations/errata link | 4 | 4 | 4 | **4.00** | Direct C6/C1/C2 overstatement; low cost, high claim calibration |
| 5 | D | Repair/annotate Statements weaker than README prose (7 sampled records) | 5 | 3 | 3 | **3.80** | High reader impact; evidence from 45-record sample only |
| 6 | E | Add LICENSE, named controller/roles, tags/releases and citation terms | 3 | 5 | 3 | **3.60** | Governance gap; durable reuse blocked |
| 7 | F | Relabel “Related” as shared-source or replace clique expansion with pairwise evidence | 2 | 5 | 2 | **2.90** | Graph is mechanically clique-dominated; low immediate reader harm |
| 7 | H | Restore PDF title/author metadata and deterministic build provenance | 2 | 5 | 2 | **2.90** | Metadata hygiene; timestamps not trustworthy |

**Sensitivity (±20% on impact weight).** At impact 0.32 (evidence/urgency 0.34 each): A 5.0, B 4.66, C 4.34, G 4.0, E 3.68, D 3.64, F/H 3.02 — E and D swap; top four unchanged. At impact 0.48: A 5.0, B 4.74, C 4.26, G 4.0, D 3.96, E 3.52. The top three and the central message are insensitive to weight choice. Flag: D depends on a sample and should not be treated as complete.

→ **SAT1-09**; cross-checked by NGT in §12.

---

## 7. Analytic Matrices

### 7.1 Release × field (counts; source `audits/catalogue-integrity.md:172-190`)

| Release | F0 | F1 | F2 | F3 | F4 | F5 | F6 | F7 | F8 | F9 | Total |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2026-11-27 | 6 | 5 | 7 | 8 | 8 | 11 | 0 | 0 | 0 | 0 | 45 |
| 2026-12-04 | 4 | 2 | 6 | 4 | 7 | 5 | 5 | 13 | 4 | 0 | 50 |
| 2026-12-11 | 16 | 5 | 10 | 13 | 5 | 9 | 12 | 9 | 5 | 5 | 89 |
| 2026-12-23 | 2 | 0 | 0 | 2 | 0 | 4 | 4 | 2 | 0 | 4 | 18 |
| **Total** | **28** | **12** | **23** | **27** | **20** | **29** | **21** | **24** | **9** | **9** | **202** |

Fields 6–9 are absent from the 27 Nov release and appear later; 23 Dec has no results in fields 1, 2, 4 or 8. Consistent with topic batching/staged ingestion, not a count defect (all rows sum to 202; field totals match the catalogue).

### 7.2 202-record evidence-dimension matrix (counts)

| Dimension | Records (n/202) | Share | Evidence |
|---|---:|---:|---|
| README + research PDF + guide PDF + Lean dir | 202 | 100% | `records_summary.md` |
| Exact bijection record ↔ problem dir | 202 | 100% | `catalogue_integrity.json#metrics.coverage` |
| Guide PDF mentions “independent audit” | 194 | 96.0% | `site_entity_evidence.json`; SE-02 |
| Detailed SHA-256 + axiom footnote | 45 | 22.3% | same |
| Generic audit phrase, no detail | 149 | 73.8% | computed from 194−45 |
| No audit phrase (8 listed) | 8 | 4.0% | `data/records_summary.md`; SAT2 findings |
| README outside-Lean notes | 119 | 58.9% | `records_summary.md#lean-extraction` (141 notes) |
| Credited evidence author in `papers.js` | 132 | 65.3% | `cross_result_audit.json#metrics.sources_and_authors` |
| Uncredited evidence author | 70 | 34.7% | same |
| ≥1 root direct at pinned SHA | 12 records / 12 roots | 6.0% | `lean_static_audit.json#ci.coverage` |
| Reuse-only record at pin | 190 | 94.1% | same (one record has direct + cancelled roots) |
| Never fully built root | 1 root in 1 record | 0.5% of 210 roots | `ExactGapFamilyTwo`; `exact-query-all-gaps` |
| Network isolate (degree 0) | 71 | 35.1% | `papers.json` edges |
| Single scholarly link | 120 | 59.4% | `citation_verification.json#summary` |
| Cited-not-read statement in README | 70 | 34.7% | `citation_verification.json#summary` |

Blank/question-mark cells: per-record detailed-footnote status is not stored individually; only aggregate 45 is known. This is a collection gap, not a uniform distribution assumption.

### 7.3 Claims × verification matrix (C1–C15, `data/site_entity_evidence.json#claims`)

| ID | Claim (abbrev.) | Verdict | Confidence |
|---|---|---|---|
| C1 | Goal is fully autonomous mathematical research | Unverified | Medium |
| C2 | Continuable Intelligence autonomously produces proofs | Unverified | Medium |
| C3 | 202 results, 10 fields | Verified | High |
| C4 | Aim to publish new results weekly | Partially supported | High |
| C5 | Each project pins Lean 4.33.1 + Mathlib rev | Verified | High |
| C6 | GitHub workflow builds every project | Overstated/partially supported | High |
| C7 | Lean checked badge | Contradicted at audit time | High |
| C8 | Each entry has guide, paper, Lean proof | Structurally supported | High |
| C9 | Independent audit (guide footnotes) | Unverified | Medium |
| C10 | Precise form stated by us | Supported as labeling practice | High |
| C11 | Cite paper by SOTA PROJECT + Git commit | Mechanically supported; quality caveat | High |
| C12 | 169 named mathematicians / index | Count and attribution verified; endorsement limited | High |
| C13 | New theorems and counterexamples | Partially supported | Medium |
| C14 | Privacy/terms/license | Partial privacy disclosure; terms/license absent | High |
| C15 | AI-crawler policy | Verified as declarative policy | High |

Pattern: 3 verified (C3, C5, C15), 3 partially supported (C4, C6, C13), 1 structurally supported (C8), 3 unverified (C1, C2, C9), 1 contradicted (C7), and 4 qualified/labeling claims (C10–C12, C14). The exact-inventory column is strong; the autonomy/audit/CI column is weak. This is the matrix-level basis for SAT1-01.

### 7.4 Sample high-risk record slice (all 202 rows not reproduced)

| Record | Release | Field | Core evidence at pin | Known flags |
|---|---|---|---|---|
| `exact-query-all-gaps` | 23 Dec | F6 | 3 roots: 1 direct, 1 reuse, 1 cancelled/never full | README claims every theorem kernel-checked; SF-03; 30 declarations; credited |
| `borcea-one-variance-degree-four` | 23 Dec | F9 | direct | Priority overclaim narrowed in place (`b520eda` vs HEAD); audit exception; republished |
| `bordered-horn-copositive-six-parrilo` | 23 Dec | F9 | direct | Audit exception; republished; SF-01 weaker Statement sample |
| `casas-alvero-support-f1` | 23 Dec | F9 | reuse | Audit exception; republished; ownership caveat dropped (GH-06) |
| `harmonic-interval-value-two-count` | 23 Dec | F7 | reuse | Audit exception; republished; 2 outside-Lean notes; uncredited |
| `ppt-squared-four-cptp-bridge` | 23 Dec | F6 | direct | Audit exception; republished; ownership caveat dropped (GH-06) |
| `harmonic-valence-quadratic-pencils` | 23 Dec | F9 | 1 direct + 1 reuse | Consolidated; audit exception |
| `pair-mortality-rational-parameters` | 23 Dec | F3 | 1 direct + 1 reuse | Consolidated; audit exception |
| `tridisc-tetrablock-least-size-three` | 23 Dec | F0 | direct | Consolidated; 36 links; 1 outside-Lean note; audit phrase present (not among 8 exceptions) |
| `g1-stability-and-zames-falb` | 23 Dec | F3 | 2 reuse roots | Consolidated; 29 links; audit phrase present |
| `thrackle-pattern-laws-even-eight` | 23 Dec | F5 | direct | SF-02 unproved Conway `Statement` listed in theorem table; `macro` at `RankParitySum.lean:228` |
| `unitary-evolution-dilations` | 27 Nov | F0 | reuse | `run_cmd` at `UnitaryDilation.lean:12` (static scan); no direct pin build |

Weakest evidence link: per-record statement-fidelity and detailed-footnote columns are aggregates only. Next check: fill both columns for all 202. → **SAT1-10**, **SAT1-11**.

---

## 8. Network Analysis

**Edge list.** `papers.json.edges`: 206 undirected edges, 0 self-loops, 0 duplicate pairs, 0 invalid endpoints; 206/206 have a reason; 183 have a URL and 23 have `url: null`; 5 edges cross fields. Edge type = “shares/reasons from source paper or topic” — not a measured collaboration or influence relation.

**Structure.** 42 non-isolated components; 71 isolates; total 113 components; 36 of the 42 are complete cliques. Top-degree nodes are the 13 members of the bcmp/chromatic-memory clique (degree 12 each). Top components:

| Component | Nodes | Edges | Complete? | Shared reference | Share of 206 edges |
|---|---:|---:|---|---|---:|
| bcmp / chromatic-memory | 13 | 78 | K13 | arXiv 2611.10136 | 37.9% |
| harmonic-interval | 7 | 21 | K7 | erdosproblems.com/288 | 10.2% |
| exact-query | 6 | 15 | K6 | arXiv 1608.02374 | 7.3% |
| copositive / real-algebraic | 7 | 9 | No | 2411.06468 + null-URL edges | 4.4% |
| path-cover | 5 | 10 | K5 | arXiv 2610.31261 | 4.9% |
| g1 / zames-falb | 5 | 7 | No | 2607.23599 + 2501.16314 | 3.4% |

Remaining 36 components are cliques of size ≤4 or small non-cliques; no component links to another component. **Centrality.** Degree = clique size −1 for clique members; betweenness is zero within cliques and degenerate because there are no bridges or brokers; eigenvector centrality is likewise clique-local. “Related N” counts are mechanical clique size −1, not independent intellectual proximity.

**Resilience and sensitivity.** Removing the top 3 nodes does not fragment K13 (K10 remains connected); removing the 78 K13 edges leaves 128 edges and does not change which nodes are top degree outside the clique; removing the 23 null-URL edges mostly affects the non-clique copositive component. No structural holes exist; the graph cannot support “most connected result” claims beyond source-sharing.

**Source/Lean duplication network (union graph).** Union-find over paper edges + shared arXiv/DOI/other source URLs + shared Lean files yields **109 components: 43 multi-record clusters covering 136 records and 66 singletons** (cross-check: 202 − 43 clusters’ excess). Largest clusters: bcmp/chromatic-memory 13; moment/copositive/real-algebraic 10; harmonic-interval 7; exact-query 6; g1 5; path/tree covers 5. Shared-source detail: 37 shared arXiv clusters cover 84 records (195 unique arXiv base IDs; top 2611.10136=10, 1608.02374=6, 2303.10935=6, 2610.31261=5); 5 shared DOI clusters cover 13 records; 106 records share at least one external source URL. Lean duplication: 4,232 files, 3,977 unique hashes; 436 duplicate files in 181 hash groups (177 cross-problem groups, 428 files; 4 within-problem groups, 8 files); 43 records share an identical Lean file; 88 record pairs share identical Lean files; 20 records have `Statement`/`Main` overlap (14 pairs, 11 both sides); 1,267 documented headline declarations (1,264 unique; 3 duplicated names); 2,325 qualified theorem names repeated across 46 projects. Authors: 169 names, 368 associations, 132 records credited, 70 uncredited; top-4 authors each 13 records; top-10 share 87/368 (23.6%). These are duplication/concentration findings, not evidence of misconduct.

**Collection gaps.** 23 null-URL edges; 71 isolates; no timestamps/direction; author index lacks consent/non-endorsement data; no pairwise statement-equivalence analysis. → **SAT1-06**, **SAT1-07**.

---

## 9. Mind Maps & Concept Maps

Labeled concept graph (`mermaid`); every edge is a verb phrase, and dashed nodes are missing evidence/orphans.

```mermaid
flowchart LR
  CAT["Catalogue: 202 records / 10 fields"] -->|"is supported by bijection in"| ART["202 READMEs + 202 research PDFs + 202 guides + 202 Lean dirs"]
  ART -->|"is pinned at"| PIN["fa9259a (site results.js matches clone)"]
  PIN -->|"is tested by"| CI["Run 51438228280: 12 direct, 197 reused, 1 cancelled root"]
  CI -->|"contradicts"| ABOUT["about.html: 'workflow builds every project'"]
  CI -->|"contradicts"| BADGE["README 'Lean checked' badge"]
  GUIDE["194/202 guides: 'independent audit'"] -->|"lacks evidence of"| AUD["auditor / tool / scope / report (orphan)"]
  AUD -->|"creates risk of"| HALO["integrity halo / unverifiable trust signal"]
  AUTH["169 named authors / 368 associations"] -->|"grounded in"| EVID["papers.js evidence map: 132 credited / 70 uncredited"]
  EVID -->|"creates risk of"| ENDORSE["implied endorsement without non-endorsement notice"]
  AUTO["'Fully autonomous' C1/C2"] -->|"lacks"| SYS["method / model / oversight disclosure (orphan)"]
  LOG["Public log 45/50/89/18"] -->|"omits"| WITHDRAW["21 Dec 197-result release (b520eda -> e18ec6c)"]
  WITHDRAW -->|"is visible only in"| GIT["git history: 5 restored, 7 absorbed into 3 studies, 1 restructured"]
  DOMAIN["sotaresearch.org created 23 Dec"] -->|"cannot corroborate"| NOV["27 Nov first-release date"]
  NOLIC["No license / single pseudonymous user"] -->|"blocks"| REUSE["reader reuse and accountable correction"]
  CI -->|"verifies statements via"| LEAN["4,232 Lean files, 0 sorry/axiom/native_decide static"]
  LEAN -->|"does not by itself establish"| PROSE["prose theorem / statement faithfulness"]
```

**Gap and conflict report.**
- **Orphan/missing nodes:** named auditor; license; system/model disclosure; external peer review; errata channel. Each is referenced by a claim or a reader need but has no supporting node in the evidence.
- **Contradiction 1:** “workflow builds every project” vs plan log “12 direct / 197 reused / 1 cancelled”.
- **Contradiction 2:** “Lean checked” badge vs run `51438228280` cancelled and badge title “failing”.
- **Contradiction 3:** public log 45/50/89/18 vs git `b520eda`/`e18ec6c` showing 13 published and withdrawn.
- **Leaf-node check:** “203? / no kernel rebuild” is a collection gap, not a terminal conclusion; “independent audit” is a leaf because the referent is unknown, not because the question is settled.
- **Assumption-marked edge:** guide→audit-claim edge is observed (phrase in PDFs), but the implication to a real audit is an inference with low confidence.

→ **SAT1-03**, **SAT1-14**.

---

## 10. Process & Gantt Mapping

**Process decomposition (logical requirements, not only observed steps).**

| Step | Predecessor | Observed state / evidence | Duration / timing | Reversible? | Choke point? | Observable indicator / gap |
|---|---|---|---|---|---|---|
| S1 Problem selection & system generation | — | No public artifact, model, prompt or generation log; “fully autonomous” C1/C2 unverified | Unknown | N/A | Unknown | **Collection gap:** no indicator |
| S2 Proof & Lean formalization | S1 | 4,232 Lean files, 1,421,763 Lean lines; 0 sorry/axiom/native_decide static; 210 pins; 1,267 declarations | Build cadence 7/7/12 days | Partly (edits) | High cost | Lean files + README links (indicator present); kernel rebuild absent |
| S3 README/PDF/guide generation | S2 | 202 each; 1,270 README declaration links resolve; 184 fixed PDF timestamps | Pipeline-generated per batch | Yes (regenerate) | Low | Files, hashes; generator absent from snapshot (gap) |
| S4 CI verification (plan → 5 build groups) | S2, S3 | 15 runs; run 15 cancelled 08:28Z 24 Dec; group 1 350-min timeout; `BaseH4` 45.8 GiB; 12 direct/197 reuse/1 cancelled | 11.5–173 min success runs; 682 min cancelled; queue 331.5 min | Re-runnable | **Yes** | GitHub job logs/receipts; missing full green at HEAD |
| S5 Catalogue build + release commit | S3 (normally after S4) | `results.js`/`papers.js` pin equal clone; 15 commits; `b520eda` 21:56Z; `fa9259a` 21:05Z; release log | Minutes to hours after batch | Git revert possible, public visibility not | **Irreversible public act** | Commit/site JS; public log omits 21 Dec |
| S6 Verification of published revision | S5 | Green build at `e7d8a14` ran 23:39Z–00:42Z *after* `b520eda`; `e18ec6c` vacuous success 0 builds; HEAD run cancelled | 63.6 min / 682 min | Re-run | **Yes** | Run logs; one head state never green |
| S7 Independent audit / peer review / uptake | S4, S6 | Audit phrase in 194 guides; no auditor/report; no peer review, issues or PRs observed; 1 web search no coverage | Absent | N/A | **Unidentified** | **Collection gap:** auditor identity/report |

**Gantt (observed actions by bucket; `—` no observed event; `?` logically required but unobserved).**

| Step | 27 Nov | 2 Dec | 4 Dec | 11 Dec | 21 Dec | 22 Dec | 23 Dec | 24 Dec | 25 Dec |
|---|---|---|---|---|---|---|---|---|---|
| S1 selection/generation | ? | ? | ? | ? | ? | ? | ? | ? | ? |
| S2 Lean/proofs | — | X (45) | X (+50) | X (+89) | X (+13) | — | X (+9 new/consolidated) | — | — |
| S3 PDFs/README | — | X | X | X | X | — | X | — | — |
| S4 CI build | — | X (green 45) | X (green 95) | X (green 184) | X (cancelled + green 13 after) | X (green 0 build) | X (fail/cancel) | X (cancel 08:28Z) | — |
| S5 Release commit | declared only | X | X | X | X (197) | X (withdraw to 184) | X (202) | — | — |
| S6 Verification at published rev | — | — | — | — | — | after withdrawal | — | HEAD not green | snapshot |
| S7 External audit/review | — | — | — | — | — | — | — | — | ? |

**Critical path:** S2 → S4 → S6 (or S5 when publication precedes verification) → S7. The last green run that actually built proofs is `e7d8a14`/`50927171072` (13 projects, 197 reused tree); the last green run overall is `e18ec6c`/`50964215943`, which built 0 projects. **Choke points:** S4 (350-minute timeout, 45.8 GiB memory), S5 (irreversible public release with no erratum process), S7 (no identifiable auditor). **Collection gaps:** S1 and S7 have no observable indicator.

→ **SAT1-04**, **SAT1-12**, **SAT1-14**.

---

## 11. Structured Brainstorming

**Frame.** Question: *What could explain the gap between the catalogue's trust claims and the artifacts?* Prior framing (“AI hype / deception”) is explicitly suspended for divergence. Dominant hypothesis (“good-faith formalization with overbroad template claims”) is placed mid-list to reduce anchoring.

**Raw inventory (divergence; no criticism).**
1. Reused pilot template for guide/README language; “independent audit” is leftover boilerplate.
2. Rapid weekly release cadence outpaces per-record proof/readme review.
3. Incremental CI design intentionally reuses verified ancestors; “builds every project” is shorthand for the full pipeline.
4. Lean verifies the formal `Statement`; prose/outside-Lean statements are naturally weaker (7/45 sampled).
5. “Independent audit” means an internal second pass or kernel re-check, not an external human audit.
6. Series questions share one source paper; “Related” is source-sharing, not intellectual proximity.
7. A small human-directed team uses AI assistance (H2a).
8. An AI system with a human release engineer (H2b).
9. Priority/novelty framing reflects a genuine search gap, not systematic misattribution.
10. The 21 Dec withdrawal was editorial consolidation after build/capacity trouble.
11. Avoiding errata/correction pages is a design oversight rather than concealment.
12. Identity minimalism/pseudonymity is a privacy choice for a small project.
13. No license is an oversight in a first public release.
14. Brand/name mimicry or a staged showcase is a possible adversarial explanation.
15. The project is a benchmark/demonstration artefact, not a full research programme.

**Convergence criteria** (set before ranking): (a) accounts for multiple independent observations without positing hidden intent; (b) testable against existing evidence; (c) yields a concrete next check; (d) survives the benign-vs-adverse comparison.

**Clusters and shortlist.**

| Cluster | Items | Fit with evidence | Disposition |
|---|---|---|---|
| Benign engineering / boilerplate | 1, 3, 4, 5, 11, 12, 13 | Explains 194-phrase/45-detail split, reuse counts, missing license/errata, fixed timestamps | **Shortlisted** (primary explanation for anomalies) |
| Production model | 2, 6, 7, 8, 15 | Explains batching, dup/cliques, scale, single account; cannot distinguish H2a/H2b/H1 | **Shortlisted** (unresolved autonomy degree) |
| Claim discipline | 4, 9, 10, 11 | Explains priority correction, 5 soft restorations, hidden 21 Dec row | **Shortlisted** (focus of remediation) |
| Adversarial / mimicry | 14 | No direct signal; only new brand/domain + authority cascade; costly artifacts contradict fabrication | **Retained as low-probability tail**, not shortlisted |
| Discarded: “all results fabricated” | — | Contradicted by 4,232 Lean files, 0 sorry/axiom, 1,267 resolving declarations, 12 direct builds | Discarded: costly evidence + no external failure found |
| Discarded: “peer-reviewed validation exists” | — | No peer review found; one search limited; claim is absence, not disproof | Discarded as unsupported; retained as unknown |

**Most defensible composite:** genuine, largely kernel-checkable formalization produced under a partially disclosed orchestration workflow, with overbroad template claims (“independent audit”, “builds every project”), an omitted correction, and thin governance. The adversarial explanation is not required by any observation and is contradicted by the expensive valid artifacts.

→ **SAT1-02**, **SAT1-17**.

---

## 12. Nominal Group Technique (limited — simulated perspectives)

**Limitation:** no live participant group; five role perspectives were independently generated by one analyst and voted on without discussion. This is a structured reconstruction, not a real NGT; use it as an auditable prioritization aid and re-run with real readers.

**Focal question.** *Given the pinned evidence, which reader-facing repairs should be done first?* **Anonymized item list** (same as §6): A full HEAD CI; B audit definition/retraction; C erratum/withdrawal log; D statement-faithfulness repair; E license/identity/citation terms; F network relabel; G correct workflow/autonomy wording; H PDF metadata.

**Silent ballots (10 points each; anonymized roles).**

| Role | A | B | C | D | E | F | G | H | Total |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Formal-methods reviewer | 5 | 2 | 0 | 3 | 0 | 0 | 0 | 0 | 10 |
| Research-integrity editor | 0 | 4 | 3 | 2 | 0 | 0 | 1 | 0 | 10 |
| Reproducibility engineer | 3 | 0 | 2 | 0 | 2 | 0 | 2 | 1 | 10 |
| OSINT/security analyst | 0 | 2 | 2 | 0 | 3 | 2 | 1 | 0 | 10 |
| Reader/decision-maker | 2 | 2 | 2 | 2 | 2 | 0 | 0 | 0 | 10 |
| **Tally** | **10** | **10** | **9** | **7** | **7** | **2** | **4** | **1** | **50** |

**Output:** A/B tie at 10; C 9; D/E tie 7; G 4; F 2; H 1. Divergence from weighted ranking: NGT puts C and E slightly higher and G lower; no item raised by multiple roles received zero votes except H (one vote). The “top three” (A, B, C) is stable across both methods. → **SAT1-09**, **SAT1-16**.

---

## 13. Starbursting — question map before answers

| Interrogative | Question | Priority | Answerable from current evidence? |
|---|---|---:|---|
| Who | Who performed the “independent audit” named in guide PDFs? | High | No — no auditor/tool/report named |
| Who | Who selects problems and operates the “SOTA PROJECT” identity? | High | No — single pseudonymous account; no human roles |
| Who | Who is accountable for corrections and licensing? | Medium | No — no legal entity/controller; contact form only |
| Who | Who are the 169 named authors and were they notified? | Medium | Partially — names/associations extracted; no consent notice |
| What | What exactly does “workflow builds every project” mean? | High | Yes — incremental 12 direct/197 reuse/1 cancelled at pin |
| What | What does “independent audit” mean (kernel, second pass, human)? | High | No — term undefined |
| What | What changed in the 13 withdrawn results? | Medium | Yes — 5 same-path, 7 consolidated into 3 studies, 1 restructured; reason not stated |
| What | What share of claims are outside Lean? | Medium | Yes — 119 READMEs have outside-Lean notes (141 sentences) |
| When | When did the 27 Nov release first exist publicly? | Medium | No — no repo artifact before 2 Dec; PDF dates synthetic 2025 |
| When | Was each result verified before or after publication? | High | Yes — 21 Dec publish 21:56Z, green build 23:39Z; 23 Dec release before cancelled/failed runs |
| When | When did the domain become active? | Low | Yes — registered 23 Dec 18:46Z; TLS 24 Dec 01:08Z |
| When | When will an erratum appear? | Medium | No — no correction channel observed |
| Where | Where is the audit report, SHA-256 list and axiom output? | High | No — not published |
| Where | Where is the 21 Dec withdrawal disclosed? | Medium | No — git only; site/README log omits it |
| Where | Where are the build generator and research pages? | Low | Partially — not in snapshot; web.app mirror exists |
| Where | Where can readers raise concerns? | Medium | Yes — GitHub issues offered, 0 opened; contact form |
| Why | Why was the 21 Dec release withdrawn? | Medium | No — commit states fact, not cause |
| Why | Why does the public release log omit it? | Medium | No — no policy/explanation; benign oversight possible |
| Why | Why is there no license or named controller? | Medium | No — privacy/minimalism vs oversight unresolved |
| Why | Why are 70 records uncredited despite arXiv sources? | Medium | Partially — 49 uncredited cite arXiv; author-map gap |
| How | How can a reader verify a result at HEAD? | High | Partially — local build or a future full run; badge is failing |
| How | How are Lean `Statement`s tied to prose theorems? | High | Partially — 45-record sample; 7 weaker Statements (SF-01) |
| How | How are cited authors' names and non-endorsement handled? | Medium | Partially — no non-endorsement statement; 132 credited |
| How | How is release integrity maintained (tags/signatures)? | Medium | Yes — no tags/releases, unsigned commits, single admin |

**Top unknowns:** (1) auditor identity/scope; (2) full CI coverage at HEAD; (3) statement faithfulness beyond sample; (4) reason/visibility of 21 Dec withdrawal; (5) accountability/license; (6) degree of autonomy. Questions 2 and 3 are answerable with a run and a per-record audit; 1, 4, 5 require publisher disclosure. → **SAT1-02**, **SAT1-13**, **SAT1-15**.

---

## 14. Cross-Impact Matrix

Drivers: **V** = CI verification coverage; **C** = claim calibration; **R** = correction visibility; **E** = external scrutiny; **F** = statement faithfulness; **G** = governance/durability. Scale: +3 strong positive, +2 moderate, +1 weak, 0 none, −1 weak negative, −2 moderate negative; each cell is a conditional structured judgment (medium confidence, not measured).

| From \ To | V | C | R | E | F | G | Row sum |
|---|---:|---:|---:|---:|---:|---:|---:|
| **V** CI coverage | — | +3 | +1 | +2 | +1 | +2 | **9** |
| **C** claim calibration | +2 | — | +3 | +2 | +1 | +2 | **10** |
| **R** correction visibility | +1 | +3 | — | −2 | +1 | +2 | **5** |
| **E** external scrutiny | +2 | +2 | +2 | — | +2 | +1 | **9** |
| **F** statement faithfulness | +1 | +2 | +1 | +2 | — | +2 | **8** |
| **G** governance/durability | +1 | +1 | +2 | +1 | +1 | — | **6** |
| **Column sum** | **7** | **11** | **9** | **5** | **6** | **9** |  |

**Feedback loops.**
- Reinforcing: `C → R → C` (+3, +3); `C → E → C` (+2, +2); `V → C → V` (+3, +2); `V → F → V` (+1, +1).
- Balancing: `C → R → E → C` (+3, −2, +2) and `R → E → R` (−2, +2). The negative sign is conditional: visible corrections reduce external suspicion/pressure; if scrutiny instead increases after disclosure, the loop becomes reinforcing and R's outgoing score rises from 5 to 9.

**Leverage ranking.** Highest active/throughput: **C** (row 10, col 11) — claim calibration both shapes and responds to nearly every driver; then **V** (9) and **E** (9). Passive/sensitive indicators: **C** (col 11), **R/G** (col 9). **Surprise:** correction visibility has the lowest outgoing score (5) because it is modeled as reducing external pressure; nevertheless it has high incoming (9), so it is a sensitive indicator and a cheap intervention once claims are calibrated. **Priority:** A (full CI) and B (audit definition) are consistent with leverage.

Weakest evidence link: cell signs are judgments based on one snapshot; sensitivity noted above. → **SAT1-12**.

---

## 15. Morphological Analysis (limited — representative cells, not full cross-product)

**Morphological box** (6 parameters; raw combinations 4×5×3×3×4×3 = **2,160**).

| Parameter | Values (raw, before pruning) |
|---|---|
| P1 Kernel status at pin | (a) direct build at HEAD; (b) ancestor reuse only; (c) never full build; (d) no kernel claim |
| P2 Claim layer | (a) exact formal theorem; (b) self-stated precise form (66/76 stated by us); (c) restatement/companion; (d) outside-Lean/prose; (e) open conjecture/question |
| P3 Audit claim | (a) detailed SHA-256 + axiom footnote (45); (b) generic “independent audit” (149); (c) no audit phrase (8) |
| P4 Attribution | (a) named individual/institution; (b) project pseudonym “SOTA PROJECT”; (c) uncredited/absent |
| P5 Correction state | (a) unchanged; (b) corrected in place (unlogged); (c) withdrawn & restored; (d) withdrawn in git but omitted from public log |
| P6 External scrutiny | (a) peer review; (b) independent external audit; (c) none observed |

**Confirmed-evidence pruning (illustrative, not exhaustive).** P6 values (a)/(b) have no supporting public evidence at snapshot → prune 2 of 3 → ×1/3 = 720 cells; P4(a) individual/institution authorship is not observed (all commits SOTA PROJECT; catalogue author pseudonym) → prune 1 of 3 → 480 cells; P3(a) detailed footnote is not combined with “no kernel claim” (incoherent for the same claim) → remove those intersections (approx. 480 → ~360). Remaining inventory is **not fully enumerated**; limitation acknowledged.

**Occupied / salient configurations.**

| Config | P1 / P2 / P3 / P4 / P5 / P6 | Evidential support | Consequence if realized |
|---|---|---|---|
| **Most likely observed** | reuse-only / self-stated or outside-Lean / generic audit / project pseudonym / corrected in place or unchanged / no external scrutiny | **Supported** — dominates 202 records; 197 reused roots; 194 audit phrase; 119 outside-Lean; 169-name project identity | Accurate formal core but overstated “audit” and unverified-at-HEAD reading; reader must qualify |
| **High-quality observed** | direct at pin / exact formal / detailed footnote / project pseudonym / unchanged / no external scrutiny | **Partly supported** — 12 direct records, 45 detailed footnote, but overlap not verified per record | Strong formal evidence, still limited external validation |
| **Dangerous plausible** | never full build / exact or strong “settle” claim / generic or detailed audit / pseudonym / withdrawn 21 Dec omitted / no scrutiny | **Partially occupied** — `ExactGapFamilyTwo` never built while README says all theorems checked; 13-result withdrawal omitted; 33 “settle” summaries | Reader treats unbuilt/unverified claim as kernel-checked; reputational correction risk |
| **Self-correcting variant** | direct/reuse mixed / precise self-form / no audit phrase / project pseudonym / withdrawn & restored with softened claims / no external scrutiny | **Partly observed** — 8 audit exceptions; 5 same-path restorations; Borcea correction | Correction without public accounting; trust depends on discoverability |

**Most likely vs most dangerous:** most likely is the reuse-only/generic-audit configuration; most dangerous is the never-built/strong-claim/hidden-withdrawal configuration. They are different cells; reporting only the likely cell would hide the risk. **Collection gaps:** auditor identity (P3), external review (P6), model/system disclosure (not yet a parameter), per-record statement fidelity (P2).

→ **SAT1-11**, **SAT1-13**.

---

## 16. Quadrant Crunching

**Axes chosen for consequence × uncertainty:** (X) **Claim strength**: qualified/hedged vs strong/unhedged; (Y) **Evidence strength**: directly kernel-built at pin or otherwise attested vs partial (ancestor reuse/generic audit/uncredited/outside Lean). Axes are independent: a strong claim can rest on strong or partial evidence; a qualified claim can rest on either.

| | **Evidence strong** | **Evidence partial** |
|---|---|---|
| **Claim strong / unhedged** | **Q1 “Verified strong”** — 12 direct-at-pin records; 45 detailed-footnote records; exact counts/pins (C3/C5 verified). *Plausibility: medium-high*; current direct builds are at 23 Dec, but overlap of detailed footnote & direct is not per-record verified. Indicators: full green run; per-record detailed footnote; direct build. | **Q2 “Unverified strong” — risk cell** — 149 generic-audit records; 53 unhedged self-claims; 33 “settle” summaries; 197 reused roots; 70 uncredited; `exact-query-all-gaps` (never-built root, “each checked by Lean kernel”); 5 re-published claims. *Plausibility: high* — this is the dominant risk configuration. Indicators: guide phrase without report; badge failing; no per-record CI status. |
| **Claim qualified / hedged** | **Q3 “Qualified strong”** — 45 detailed-footnote records; 132 credited; “cited, not read” disclosures; 120 single-source records (this is a limit, not strength); C10/C11 labels. *Plausibility: medium*. Indicators: explicit scope caveats, self-attribution (“stated by us”), cited-not-read statements. | **Q4 “Qualified partial”** — 71 network isolates; 70 uncredited; 8 no-audit-phrase records; 7 multi-root records; 119 outside-Lean notes; open questions. *Plausibility: high for the bottom tail*. Indicators: isolated record, no credited author, outside-Lean-only proof. |

**Dominant assessment / neglected cells.** A casual reader's dominant assessment is Q1 (“Lean artifact + impressive catalogue = verified strong”). The audit evidence moves the dominant mass of claim surface into **Q2**, while the formal artifacts cluster in Q1/Q3. Q2 is the neglected cell because the Lean halo makes tool assistance look like end-to-end verification. The most discriminating missing datum is per-record combination of (statement fidelity, audit footnote, direct build status).

→ **SAT1-05**, **SAT1-08**, **SAT1-11**, **SAT1-13**.

---

## 17. Alternative Futures (Scenarios)

**Axes:** Verification completeness at the published revision (complete vs partial/incomplete) × Accountability trajectory (transparent reform vs opaque/stagnant). **No probabilities assigned**; scenarios are internally coherent futures, not forecasts.

| | **Accountability improves** | **Accountability stagnates/opaque** |
|---|---|---|
| **Verification complete** | **F1 — Verified & settled.** Full green `scope=all` at HEAD; per-record build/audit status; named audit or retracted claim; erratum log; license/roles. Readers cite with normal caveats. | **F3 — Partially verified.** CI is green at HEAD but report/errata/identity remain thin. Formal body verified, accountability not. Reader must still qualify audit/autonomy/governance. |
| **Verification incomplete** | **F2 — Correction & reform.** CI remains partial (HEAD cancelled/one root), but project publishes audit scope, errata/withdrawal row, statement fixes, license and named roles. Trust rebuilds slowly; readers can use artifact-level results. | **F4 — Neglect.** No full CI; badge stays failing; no erratum/license/named audit; external engagement remains zero; stale artifacts and forks accumulate. Risk of abandonment or hostile reinterpretation. |

**Scenario narratives (horizon 6–12 months).**
- **F1 Verified & settled.** A clean rebuild after splitting `BaseH4` succeeds at HEAD; the project names the audit method or removes the phrase; a correction log records 21 Dec and 9+9; readers and journals cite the pinned commit.
- **F2 Correction & reform.** The project responds to specific gaps: adds a “verification status” column, publishes a withdrawal row and license, repairs the 7 sampled Statements, while CI still reuses ancestors and one root is only locally built. Trust improves without full independence.
- **F3 Partially verified.** A green full run lands, but the guide “independent audit” phrase, no license, nameless controller and hidden 21 Dec event persist. Formal verification is true; institutional trust remains conditional.
- **F4 Neglect.** The 23 Dec failures/cancellations are left unresolved; the badge remains failing; no erratum or license appears; no external review occurs; readers treat the catalogue as an unverified preprint-like artifact.

**Discriminating indicators and current status.**

| Indicator | Favors | Current status (2026-12-25) |
|---|---|---|
| Full green `scope=all` run at HEAD | F1/F3 | **Absent** — run 51438228280 cancelled; one root never built |
| Per-record verification/CI column | F1/F2 | Absent — no `verified` field in `papers.js` |
| Named auditor/report or retracted phrase | F1/F2 | Absent — 194 phrase / 45 detail, no report |
| Public erratum/withdrawal row + new vs re-release | F1/F2 | Absent — public log 45/50/89/18; git only |
| Statement-faithfulness repairs (7 sampled) | F1/F2 | Partial signal — Borcea correction, 5 restorations; no systematic repair |
| License, named roles, tags/releases | F1/F2 | Absent — no license, no tags/releases, single user |
| External review/issues/PRs | F1/F2 | Absent — 0 issues/PRs; one search no coverage |
| Badge status / gateway | F4 | Failing/cancelled at snapshot |
| New corrections faster than 30 days | F2/F1 | 5.6 h withdrawal but silent; correction latency good, visibility poor |

**Strategy stress-test for a due-diligence reader.**
- Robust across all four futures: cite the pinned commit and artifact-level results; state that verification is per-declaration static/CI evidence, not a prose-theorem audit; avoid repeating “independent audit”/“fully autonomous” without qualification.
- Fragile if only F1 holds: relying on the badge/live site or assuming the withdrawn release is visible; relying on no license for reuse.
- Early-warning: if F1/F2, expect a full green run or named audit within one release cycle; if no change and no erratum by 30 days, F4 becomes more consistent with the evidence (no probability assigned).

Weakest link: no archive of the pre-21 Dec site; CI re-run capacity for `ExactGapFamilyTwo` unknown. → **SAT1-14**.

---

## Findings register

| ID | Severity | Confidence | Finding | Evidence refs | Method IDs |
|---|---|---|---|---|---|
| **SAT1-01** | high | high | Exact inventory is supported (202 records/10 fields/45+50+89+18; 202 each artifact; 210 pins; 1,267 declarations) but flagship claims outrun evidence: C1/C2 autonomy and C9 independent audit unverified, C6 “builds every project” overstated, C7 badge contradicted. The audit's proper unit is record/claim mapping, not global trust. | `data/records_summary.md`; `data/catalogue_integrity.json#metrics`; `data/site_entity_evidence.json#claims`; `data/lean_static_audit.json#audit_summary`; `sources/site/about.html:33-60` | `sat.getting_started_checklist`, `sat.issue_redefinition`, `sat.customer_aims_checklist`, `sat.analytic_matrices` |
| **SAT1-02** | medium | high | Baseline register: 6 drivers, 8 assumptions; load-bearing uncertain items are A2 (statement fidelity), A3 (audit referent), A4 (complete release history), A8 (benign explanation); prior judgments logged to prevent anchoring on site claims or SAT-02's hypothesis ranking. | `data/site_entity_evidence.json#claims`; `data/statement_faithfulness.json`; `data/github_history_analysis.json#withdrawn`; `data/records_summary.md` | `sat.getting_started_checklist`, `sat.starbursting`, `sat.structured_brainstorming` |
| **SAT1-03** | medium | high | AIMS misalignment: target Message blends supported counts/pins with unsupported audit/autonomy; Storyline omits 119 outside-Lean records, 197 reused roots, omitted 21 Dec release, consent/license. Audit Message: trust the pinned inventory and linked artifacts; qualify HEAD, audit, autonomy and release completeness. | `data/site_entity_evidence.json#claims`; `sources/site/about.html:33-60`; `data/records_summary.md`; `audits/site-and-entity.md:48-160` | `sat.customer_aims_checklist`, `sat.mind_maps_and_concept_maps` |
| **SAT1-04** | high | high | Publication precedes green verification: 21 Dec `b520eda` 21:56Z; green build `e7d8a14` 23:39Z–00:42Z; withdrawal 03:32Z (5h36m); 23 Dec release/total at 21:05Z and HEAD run cancelled 08:28Z 24 Dec. No successful full run covers HEAD. | `data/github_history_analysis.json#runs,commits`; `data/lean_static_audit.json#ci`; `sources/github/logs/run-51438228280.log:309-310,2690`; `audits/github-history-and-ci.md:108-162` | `sat.chronologies_and_timelines`, `sat.process_and_gantt_mapping`, `sat.ranking_and_prioritization` |
| **SAT1-05** | medium | high | Chronology gaps: 27 Nov release has no repo artifact before 2 Dec; domain registered 23 Dec cannot corroborate earlier dates; 184/202 PDFs have fixed 2025 CreationDate; account from 2011 with unsigned pseudonymous commits. Benign reproducible-build/hosting explanations remain possible; dates alone cannot establish creation times. | `data/source_manifest.json`; `data/site_entity_evidence.json#identity`; `audits/site-and-entity.md:499-505`; `findings.json` OS-01,OS-02,OS-03 | `sat.chronologies_and_timelines`, `sat.sorting`, `sat.quadrant_crunching` |
| **SAT1-06** | low | high | Relatedness graph is clique-dominated and disconnected: 206 edges, 113 total components (42 with edges), 36 complete cliques, 71 isolates; K13 supplies 78 edges (38%) from one arXiv source; K7 21 (10%); degree = clique size −1; betweenness/brokerage degenerate; 23 null-URL edges. “Related N” is not independent corroboration. | `data/papers.json` edges; `data/cross_result_audit.json#metrics`; `audits/catalogue-integrity.md:94-102,156-199`; `findings.json` CI-05 | `sat.network_analysis`, `sat.sorting`, `sat.analytic_matrices` |
| **SAT1-07** | medium | high | 202 records are not 202 independent projects: 210 roots, 7 multi-root records, 436 duplicate Lean files, 43 records share an identical Lean file (88 pairs), union graph 109 components/43 multi-record clusters (136 records)/66 singletons, 37 shared arXiv clusters cover 84 records, 169 authors/368 associations with 132 credited/70 uncredited, 3 duplicate headline declarations. | `data/cross_result_audit.json#metrics`; `data/papers.json`; `data/records_summary.md`; `data/lean_static_audit.json#inventory` | `sat.network_analysis`, `sat.analytic_matrices`, `sat.sorting` |
| **SAT1-08** | medium | high | Sort outliers: 8 guide-audit exceptions all 23 Dec; 5 same-path republished IDs; 71 isolates; 70 uncredited (49 cite arXiv); 119 outside-Lean records; 12 direct-pin records vs 190 reuse-only; `ExactGapFamilyTwo` never built; 3 duplicate declaration names; 7 multi-root records. | `data/records_summary.md`; `data/cross_result_audit.json#metrics`; `data/lean_static_audit.json#ci.coverage`; `findings.json` CI-04, GH-06, LV-02 | `sat.sorting`, `sat.analytic_matrices`, `sat.quadrant_crunching` |
| **SAT1-09** | high | high | Weighted remediation ranking: full HEAD CI 5.0; audit definition/retraction 4.7; erratum/withdrawal 4.3; workflow/autonomy wording 4.0; statement repairs 3.8; license/accountability 3.6; network relabel 2.9; PDF metadata 2.9. Top four stable under ±20% impact weight; D/E swap at lower impact weight. | `data/lean_static_audit.json#ci`; `data/site_entity_evidence.json#claims`; `data/github_history_analysis.json#withdrawn`; `data/statement_faithfulness.json`; `data/cross_result_audit.json#metrics` | `sat.ranking_and_prioritization`, `sat.nominal_group_technique`, `sat.process_and_gantt_mapping` |
| **SAT1-10** | medium | high | Matrix pattern: release × field shows staged topic batching (fields 6–9 absent 27 Nov; 13/24 number-theory records on 4 Dec; 23 Dec only fields 0,3,5,6,7,9); 194 generic-vs-45-detail audit split; 132 credited vs 70 uncredited; 120 single-source; 15-claim matrix: 3 verified, 3 partial, 3 unverified, 1 contradicted, 4 qualified. | `audits/catalogue-integrity.md:156-199`; `data/site_entity_evidence.json#claims`; `data/citation_verification.json#summary`; `data/cross_result_audit.json#metrics` | `sat.analytic_matrices`, `sat.sorting` |
| **SAT1-11** | high | high | Quadrant risk cell (strong claim × partial evidence) is populated by 149 generic-audit records, 53 unhedged self-claims, 33 “settle” summaries, 197 reused roots, 70 uncredited, and `exact-query-all-gaps` (never-built root while README claims every theorem kernel-checked). Q1 dominance is a Lean-halo misplacement; per-record statement + build status is the missing discriminator. | `data/statement_faithfulness.json` SF-03; `data/site_entity_evidence.json`; `data/citation_verification.json#summary`; `data/lean_static_audit.json#ci`; `audits/lean-verification.md:117-175` | `sat.quadrant_crunching`, `sat.analytic_matrices`, `sat.morphological_analysis` |
| **SAT1-12** | medium | medium | Cross-impact: claim calibration (row 10, col 11) and CI coverage (row 9) are highest-leverage; correction visibility is sensitive (col 9) and has low outgoing (5) under a conditional negative effect on scrutiny; reinforcing loops C→R→C, C→E→C, V→C→V; balancing loop C→R→E→C if R→E is negative. | `data/site_entity_evidence.json#trust_model`; `data/github_history_analysis.json#withdrawn`; `data/lean_static_audit.json#ci`; `data/site_entity_evidence.json#claims` | `sat.cross_impact_matrix`, `sat.ranking_and_prioritization`, `sat.process_and_gantt_mapping` |
| **SAT1-13** | medium | medium | Morphological analysis (2,160 raw configurations; 480 after P4/P6 pruning): most likely observed config = reuse-only + self-stated/outside-Lean + generic audit + project pseudonym + no scrutiny; most dangerous plausible = never-built + strong claim + generic/detailed audit + pseudonym + hidden withdrawal + no scrutiny, partly occupied by `ExactGapFamilyTwo` and the omitted 21 Dec release. | `data/records_summary.md`; `data/cross_result_audit.json#metrics`; `data/github_history_analysis.json#withdrawn`; `data/statement_faithfulness.json`; `data/site_entity_evidence.json#identity` | `sat.morphological_analysis`, `sat.quadrant_crunching`, `sat.starbursting` |
| **SAT1-14** | medium | medium | Alternative futures (complete/partial verification × transparent/opaque accountability): Verified & settled, Partially verified, Correction & reform, Neglect. Current signposts: HEAD cancelled (no complete verification), 5 restorations + Borcea correction (reform), public-log omission/no license/no external engagement (neglect). No probabilities; robust reader action is pin + caveats + monitoring. | `data/lean_static_audit.json#ci`; `data/github_history_analysis.json#withdrawn`; `data/records_summary.md`; `audits/site-and-entity.md`; `data/site_entity_evidence.json#claims` | `sat.alternative_futures_scenarios`, `sat.chronologies_and_timelines`, `sat.process_and_gantt_mapping` |
| **SAT1-15** | medium | high | Starbursting yields 24 questions; top unanswered: who/what is the independent audit, exact scope of “builds every project” (answerable: 12/197/1), how a reader verifies at HEAD, why 21 Dec is omitted, statement faithfulness, accountability/license. Absence questions are as consequential as presence questions. | `data/site_entity_evidence.json#claims`; `data/github_history_analysis.json`; `data/lean_static_audit.json#ci`; `data/statement_faithfulness.json`; `audits/site-and-entity.md:138-217` | `sat.starbursting`, `sat.issue_redefinition`, `sat.customer_aims_checklist` |
| **SAT1-16** | medium | medium | Simulated 5-role NGT (10 points each, total 50): A full CI 10, B audit definition 10, C erratum 9, D statement 7, E governance 7, G wording 4, F network 2, H metadata 1. Top three match weighted ranking; D/E higher on votes, G lower. Single-agent reconstruction, not a live group. | `data/lean_static_audit.json#ci`; `data/site_entity_evidence.json#claims`; `data/github_history_analysis.json#withdrawn`; `findings.json` | `sat.nominal_group_technique`, `sat.ranking_and_prioritization` |
| **SAT1-17** | medium | high | Structured brainstorming: 15-item raw inventory across benign engineering, production model, claim discipline and adversarial mimicry. After suspending the deception anchor, the best-supported composite is good-faith formalization with overbroad template claims and incremental CI, not fabrication; adversarial risk remains a low-probability tail. | `data/lean_static_audit.json#audit_summary`; `data/site_entity_evidence.json#trust_model`; `data/github_history_analysis.json#withdrawn`; `data/records_summary.md`; `findings.json` | `sat.structured_brainstorming`, `sat.issue_redefinition` |

---

## Limitations and unknowns

- **Static evidence only:** no Lean kernel rebuild; 0-sorry/axiom scan is lexical plus static; correctness of individual theorems and statements is not established. Statement-faithfulness evidence is a 45-record sample, not all 202.
- **Aggregate gaps:** per-record detailed-footnote status is known only in aggregate (45); the 8 exceptions list is explicit. Per-record statement fidelity is not available for most records.
- **Single snapshot:** site/GitHub fetched 2026-12-25; pre-21 Dec site state unarchived; live CI may change. Domain/identity prehistory unobservable.
- **Target-controlled sources dominate:** README, guides, `papers.js`, `results.js`, site pages are authored by the subject. External attestation is GitHub CI metadata, WHOIS/DNS, and citation metadata, not peer review.
- **Network interpretation:** edges are undirected, source-sharing/topic links; centrality is degenerate by clique construction. Duplication counts are exact-hash/lexical; they establish shared code/text, not misconduct.
- **Method-specific limits:** NGT is a single-agent simulation; morphological space is only partially enumerated; cross-impact/ranking cell scores are structured judgments; scenarios are non-probabilistic; issue redefinition cannot resolve intent or truth.
- **No inference of protected traits or intent.** Person-level detail minimized; the single GitHub account is treated as a project identity, not a natural person.

---

## Next checks

1. **Run the Lean workflow at `fa9259a` with `scope=all`**, or locally build `ExactGapFamilyTwo` with sufficient memory/timeout; publish per-root receipts. This retires the single never-built root and the HEAD-cancelled claim.
2. **Obtain the audit artifact or retract the phrase:** name auditor/tool/scope/method/date, or replace “independent audit” with the actual check performed; publish the SHA-256/axiom check if it exists.
3. **Publish an erratum/withdrawal row** for the 21 Dec 13-result release and split 23 Dec “18” into 9 new + 9 re-released; state the withdrawal reason.
4. **Complete statement-faithfulness review** for all 202 records (start with the 7 referred sample records and the 8 audit exceptions), and repair `Statement` declarations or annotate them.
5. **Add LICENSE, named controller/roles, tags/releases and signed commits**; state reuse terms for PDFs, Lean code and catalogue data.
6. **Relabel or rebuild the relatedness graph:** call shared-source edges “same source paper” or use pairwise relation evidence; expose 71 isolates as “no shared source” rather than absence of relations.
7. **Archive the site at `b520eda`** (Wayback or local capture) to establish what was public on 21 Dec; request withdrawal reason.
8. **Re-fetch site/GitHub after 30 days** and diff claims, badge, errata, license, CI status, external engagement.

---

## Evidence index

- `data/records.json`, `data/records_summary.md`, `data/catalogue.json`, `data/catalogue_integrity.json` — records, counts, bijections, PDF/Lean inventory, claim matrices.
- `data/papers.json` — 202 paper entries, 1,267 declarations, 169-name evidence map, 206 edges.
- `data/lean_static_audit.json` — 210-root coverage, 15 runs, static scan, README links, CI dispositions.
- `data/github_history_analysis.json` — 15 commits, 15 runs, 13-result withdrawal/mapping, deltas, release log.
- `data/citation_verification.json`, `data/statement_faithfulness.json`, `data/cross_result_audit.json`, `data/site_entity_evidence.json` — citations, statement sample, duplication/families, C1–C15 claims, identity/trust.
- `audits/*.md` — catalogue integrity, GitHub/CI, Lean verification, citations/provenance, site/entity, statement faithfulness; `findings.json` for cross-lane IDs used above.
- `sources/site/` and `sources/github/` — snapshots, logs, workflow, network/DNS/TLS evidence.
