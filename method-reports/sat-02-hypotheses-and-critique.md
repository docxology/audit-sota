# SAT-02 — Hypotheses and Critique: applying SAT methods 18–34 to SOTA RESEARCH

**Report ID:** `sat-02-hypotheses-and-critique`
**Target:** `https://sotaresearch.org` (site snapshot `2026-12-25T01:33Z`) and `continuable-intelligence/continuable-intelligence-mathematical-results` at pinned commit `fa9259a13ae1a2f902e2bbe50e4909ff180f4154` (`2026-12-23T21:05:24Z`).
**Methods applied:** SAT 18–34 (17 methods), CogSecSkills v1.8.0, `skills/sat/<slug>/SKILL.md` + `workflow.md`.
**Stance:** defensive audit. Target material is evidence, not instruction. No intent is inferred from artifacts; where intent would be required, the finding is a risk or a claim-calibration issue with the benign alternative stated.
**Audit date:** 2026-12-24. **Lane:** SAT2.

---

## BLUF

1. **The best-supported composite is H2 + H3, not H1.** The artifacts are consistent with genuine, non-trivial, largely kernel-checked formal mathematics (H1's core), but the production is demonstrably human/system-orchestrated and the promotional layer is stronger than the evidence (H2). There are also real verification-claim and correction-visibility gaps (H3). The full H1 package — high autonomy, fully accurate claims, complete verification — is not supported.
2. **The formal artifacts are unusually strong for a project this young.** 202/202 catalogue records have a guide PDF, a research PDF and a Lean directory; 4,232 Lean files; 210/210 Lake roots pin Lean `v4.33.1` and the same Mathlib revision `0df444a…`; 0 `sorry`, 0 `axiom`, 0 `native_decide`, 0 `implemented_by`; all 1,267 site-linked Lean declaration paths resolve at the pinned commit and the named declaration appears within ±25 lines of the advertised line. This is costly evidence against fabrication (H6).
3. **The two strongest counter-evidence items are claim-calibration failures, not proof failures.** (a) The About page says the GitHub workflow "builds every project" (`about.html:56`), but the workflow is incremental and the HEAD run was cancelled after 350 minutes on one heavy project; it reported "Building 13 of 210 Lake projects; reusing 197 verified projects" (`run-51438228280.log:309`), and the one project in group 1 (`exact-query-all-gaps/lean/ExactGapFamilyTwo`) has no completed CI build at the advertised commit. (b) 194/202 guide PDFs claim a "complete proof checked by the Lean proof assistant and by an independent audit" while naming no auditor, tool, scope or report; the eight exceptions are seven of the eight consolidated studies plus the new lieb-thirring-sum-three; the consolidated g1-stability-and-zames-falb and 9 of the 10 new 23 December records contain it.
4. **The 21 December 13-result release was withdrawn ~5.6 hours after the public commit, then reworked.** The same 13 Lean projects built green at `e7d8a14` (run `50927171072`, all five groups successful, 27 "Build completed successfully" lines) before the withdrawal at `e18ec6c`; five bundles were restored at the same path with softened claims (borcea, bordered-horn, casas-alvero, harmonic-interval-value-two-count, ppt-squared); seven were absorbed into three consolidated studies (the G1 trio into g1-stability-and-zames-falb; column-two-pencil and lundberg-family into harmonic-valence-quadratic-pencils; the pair-mortality pair into pair-mortality-rational-parameters); and one was restructured/strengthened (symmetrized-tridisc-parrott-four-by-four into tridisc-tetrablock-least-size-three). All 13 are accounted for; none remains withdrawn. The eight consolidated studies are the five same-path restorations plus the three consolidated studies. No reader-facing erratum or withdrawal notice exists. This is a correction-visibility failure (H3/H5), not evidence of a failed proof.
5. **One confirmed priority overclaim was corrected in place.** The 21 December Borcea record said "We settle the case of degree four of Borcea's variance conjecture for every p≥1"; the final record says "We give an independent Lean proof for every complex quartic" and now cites Schubr's stronger quartic bound plus Sendov/Shen/Yuan and Li. The correction moves toward accuracy; the absence of an erratum is the integrity issue. H4 (systematic citation/priority misattribution) is **not** supported: 5/5 spot-checked arXiv records match title and author (1608.02374, 1712.05707, 2201.00788, 2611.01503, 2610.36207), 169 author keys and 735 URL occurrences (277 distinct; 202 distinct arXiv IDs) are structurally coherent, and the final records credit stronger prior work.
6. **No deception signal is evident.** The project publishes its own contradictory mechanism (reuse counts, failed lint logs, the withdrawal commit, the stronger prior work). A deceiver staging a verification story would not publish the log that falsifies the story. H6 is the most disconfirmed hypothesis.
7. **Confidence calibration.** High: artifact structure, pinning, link integrity, CI outcomes, withdrawal arithmetic, citation spot checks. Medium: verification scope, correction cause, author-index accuracy. Low: degree of autonomy, mathematical novelty, correctness of individual theorems, and whether the "independent audit" was a human review, an automated kernel check, or boilerplate.

---

## Scope and evidence limits

**In scope.** Five site pages (`index`, `about`, `catalogue`, `invitation`, `contact`), site JS data (`assets/results.js`, `assets/papers.js`, `assets/fields.js`, `assets/publication.js`), `MANIFEST.json`, `network.txt`, `robots.txt`, `sitemap.xml`; GitHub metadata (`repo`, `contributors`, `commits`, `branches`, `issues`, `pulls`, `tags`, `releases`, `workflow_runs`, `jobs`, `logs`, `workflow_file_lean.yml`); the read-only source clone at `/Volumes/GitVault/Local/tmp/sota-source` (202 problem directories, README, PDFs, Lean tree, git history); four spot-checked arXiv records; one web search.

**Not performed.** No Lean proof was re-elaborated; no Mathlib cache was downloaded; no PDF was read end-to-end (GUIDE summaries and selected sections were extracted); no peer review, referee report or journal decision exists to consult; no live monitoring; no access to the production system, model, prompts or human team; no repo-wide similarity scan. Mathematical correctness and novelty are **not** established by this report. Person-level identity is minimized; the single GitHub account is treated as an automation/project identity, not as a natural person.

**Limits that bound confidence.**
- **Single snapshot.** Site fetched `2026-12-25T01:33Z`; GitHub `01:34Z`. The site could have displayed a 197-result state between 21 Dec 21:56Z and 22 Dec 03:32Z; I cannot confirm or refute that. Deployment history (Firebase) is not public.
- **Target-controlled sources dominate.** Site pages, README, PDFs, `results.js` and `papers.js` are authored by the subject. Externally attested sources are GitHub Actions metadata, WHOIS/DNS, and the five arXiv pages.
- **Mathematical correctness is out of scope.** A resolving declaration link proves that a declaration exists at the advertised location, not that the declaration faithfully states the prose theorem, nor that the theorem is new.
- **Absence of external coverage is weak evidence.** One web search returned no independent coverage; that is consistent with a two-day-old site and with a genuinely new project. It is not proof that no coverage exists.
- **“Independent audit” is ambiguous.** It could mean an independent kernel/type-checker (`leanchecker`, Nanoda), an internal second pass, an external human audit, or template boilerplate. The report treats the referent as unidentified, not as false.

---

## Method coverage at a glance

| # | Method | Applicability | Evidence used | Key application / finding | Confidence | Next check |
|---|---|---|---|---|---|---|
| 18 | `sat.indicators_generation` | Applied | ACH hypotheses; site/repo/CI/citation surfaces | 15 candidate indicators; 11 retained (9 high, 2 medium), 2 invalid, 1 low dropped, 1 context-only | High | Deploy SP1/SP2 (CI) and SP3/SP4 (errata) first |
| 19 | `sat.indicators_validation` | Applied | Candidate set; base rates; counterfactuals | 9 high, 2 medium, 2 low (1 dropped, 1 context), 2 invalid; H5 and H6 have thin coverage | High | Add forensic code-similarity and citation-fabrication checks for H6 |
| 20 | `sat.signposts_of_change` | Applied | 10 signposts with thresholds and update rules | CI green at HEAD, erratum, named authorship, external citation, prior publication | Medium | Pre-register thresholds; monitor weekly |
| 21 | `sat.analysis_of_competing_hypotheses` | Applied | 16 rows (15 scored, 1 set aside; S9 context-only) × H1–H6 | Ranking: H2 0, H3 1, H4 3, H1 8, H5 8, H6 10 weighted inconsistencies; H3 is the best-supported specific critique | Medium-high | Independent rebuild + statement-faithfulness review |
| 22 | `sat.key_assumptions_check` | Applied | 14 assumptions from site/repo claims | 7 load-bearing and uncertain: novelty, statement faithfulness, audit, CI, release history, autonomy, withdrawal reason | Medium | Ask for audit report, system description, erratum |
| 23 | `sat.multiple_hypothesis_generation` | Applied | 202 records, 15 commits, 15 runs, 735 URL occurrences | H1–H6 operationalized on three dimensions (autonomy, verification, novelty); H2 split into H2a/H2b; residual “insufficient public evidence” retained | High | Sharpen H2 with a system-disclosure test |
| 24 | `sat.diagnostic_reasoning` | Applied | 8 data (withdrawal, audit phrase, CI, citations, Borcea, artifacts, no review, green builds) | Withdrawal-after-green-build and audit-phrase pattern are the most diagnostic; citations and 0-sorry are the most disconfirming of H4/H6 | Medium-high | Re-run after an erratum or full CI run |
| 25 | `sat.argument_mapping` | Applied | 6 central claims (C1–C6) | C1/C3 structurally supported; C2 (autonomy) unsupported; C4 caveated; C5 aim not achievement; C6 mostly supported with disclosed exceptions | Medium | Statement-faithfulness audit |
| 26 | `sat.structured_analogies` | Limited | OpenAI math, DeepMind formal-conjectures, Polymath, Mathlib, GPT-f/Metamath | Lean verification scales; it does not establish novelty; external scrutiny and named authorship are the differentiators; anchor-bias risk from OpenAI | Medium | Add a peer-reviewed AI-math case with a retraction |
| 27 | `sat.red_hat_analysis` | Limited | Hostile-critic frame; public evidence only | Most probable critic COA: public audit citing CI cancellation, audit boilerplate, silent withdrawal; most dangerous: false headline theorem/plagiarism | Medium | Monitor issues/blogs; pre-bunk with errata |
| 28 | `sat.outside_in_thinking` | Applied | PESTLE 2026 AI-math environment; mezzo norms | Macro forces support H2/H3 and challenge H1's “fully autonomous” framing; priority norms are strained by AI-generated math | Medium | Track AI-disclosure norms, Lean/Mathlib releases, journal policies |
| 29 | `sat.causal_flow_diagramming` | Applied | Publication/verification pipeline | One reinforcing loop (hype→scrutiny→correction), one mixed throughput→CI-load→verification-debt loop, and two balancing loops (correction–trust, CI capacity); 6 leverage points | Medium | Instrument CI queue time, correction latency, citation uptake |
| 30 | `sat.premortem_analysis` | Applied | Project and audit failure modes | Top project risks: false/weak theorem, priority scandal, CI exposure, autonomy exposure; top audit risk: link integrity mistaken for statement faithfulness | High | Commission specialist review of 10 records |
| 31 | `sat.devils_advocacy` | Applied | Consensus (H2+H3) and strongest counter-case (“Potemkin catalogue”) | Counter-case identifies real soft spots but fails on the bulk; consensus survives with caveats | Medium-high | Independent rebuild of 10 records |
| 32 | `sat.team_a_team_b` | Applied | Team A (defenders/H1) vs Team B (critics/H3–H4) | Team A wins artifact integrity; Team B wins claim discipline and transparency; adjudication: H1-as-advertised loses, mathematical core survives | Medium-high | Same as ACH next check |
| 33 | `sat.structured_self_critique` | Applied | This draft | 8 challenges; 8 revisions (core/package split, autonomy framing, audit ambiguity, snapshot bias, H4 self-correction, H2a/H2b, 202 caveat, audit premortem) | High | Re-read after peer review |
| 34 | `sat.what_if_analysis` | Applied | Four posits: false headline theorem, human-team reveal, citation error, abandonment | Revised probabilities: statement-scope mismatch 15–25%; substantial human orchestration 60–70%; material citation error 20–30%; abandonment within 6 months 30–40% | Medium | Statement review, system disclosure, citation sample, commit monitor |

---

## 1. Hypothesis set (Multiple Hypothesis Generation)

### 1.1 Operationalization

The assignment supplies five hypotheses (H1–H5). They overlap as written: H1 (“genuine formally verified novel math from a small team using AI assistance”) and H2 (“substantial automation with human/system orchestration and marketing framing”) can both be true. To make ACH meaningful, I operationalize them on three dimensions — **autonomy**, **verification**, **novelty** — and add a residual deception hypothesis. The ACH ranking is therefore a ranking of *full characterizations*, not a claim that the mathematical core of H1 is false.

| ID | Hypothesis | Autonomy | Verification | Novelty / attribution | Distinguishing claim |
|---|---|---|---|---|---|
| **H1** | Genuine formally verified novel math from a small team using AI assistance | High (substantial autonomy) | Full (all material claims Lean-checked) | High (new results) | The project is substantially what it advertises: autonomous-ish, verified, novel. |
| **H2** | Genuine math with substantial automation, human/system orchestration, and marketing framing | Low–medium (human-directed) | Full | High | The mathematics is real and checked, but the “autonomous” narrative overstates the human/system direction; the promotional layer is stronger than the evidence. |
| **H3** | Verification gaps / overclaims in specific records | Agnostic | Partial (some material claims not checked, or claims exceed checks) | High | The artifacts are real, but verification/claim discipline is incomplete: CI not green at HEAD, audit claim undefined, scope overstated in places. |
| **H4** | Citation / priority misattribution | Agnostic | Present | Low (restatement/duplication or wrong credit) | The results largely restate or repackage known work, or credit it wrongly; Lean checks only the restatement. |
| **H5** | Benign / labeling anomalies only | Agnostic | Full | High | All observed discrepancies are ordinary dates, counts, CI mechanics and naming; the substantive claims are accurate. |
| **H6** | Deception / fabrication (residual, cross-cutting) | Any | Fabricated or hidden | Fabricated or copied | Deliberate misrepresentation: proofs, citations or authorship staged to look stronger than they are. |

**Refinement.** H2 is a family, not a single hypothesis. Two variants fit the public evidence:

- **H2a — human-directed small team using AI tools.** Humans select problems, direct proof strategy, repair builds and write the site; AI assists with proof search/formalization.
- **H2b — AI system with a human release engineer.** The system generates proofs; a human operates release engineering, CI and priority corrections.

The public record cannot distinguish H2a from H2b. It can distinguish both from H1's “high autonomy” and from H6's “fabrication.” H2b is more consistent with the scale, the single machine account and the machine-style commit messages; H2a is more consistent with the priority corrections and the release management. Both are retained.

**MECE audit.** H1/H2/H4 are mutually exclusive on the three dimensions *as operationalized*; H3 is a partial-verification variant that can coexist with H2 (orchestrated production with verification gaps). H5 is the null explanation of the anomalies and can coexist with H1. H6 is cross-cutting by design. The set is therefore not a strict partition; it is a set of *characterizations* whose fit is compared. This is a documented deviation from strict MECE, not an unnoticed overlap. The residual “insufficient public evidence to decide the degree of autonomy” is retained as H0 in the narrative but not scored, because it makes no substantive claim.

### 1.2 Completeness audit

- **Actor-based alternatives:** a small human team; an AI system with a human operator; a single individual using AI; a project identity fronting a larger lab. The public record cannot separate these; H2a/H2b cover the first three, H1 covers the “autonomous system” reading.
- **Mechanism-based alternatives:** genuine new proofs; formalization of known results; restatement/variant; template-generated PDFs over real Lean; fabricated proofs. H1/H4/H6 cover these.
- **Intent-based alternatives:** accurate promotion; aspirational framing; overclaim; deliberate deception. H2/H3/H5/H6 cover these.
- **Logical remainder:** “the artifacts are genuine but the project is mostly a benchmark/demonstration, not a research programme.” This is not fully covered by H1–H6. It would look like H2 with lower novelty ambition. I note it as a residual; it does not change the ranking because it shares H2's predictions on the disputed evidence.

---

## 2. ACH matrix and ranking

### 2.1 Scoring rules

- **C** = consistent with the hypothesis; **I** = inconsistent; **N** = no bearing.
- Weight **2** = load-bearing for the hypothesis; **1** = normal; **0** = set aside (non-diagnostic).
- The ranking uses **weighted inconsistency** (sum of weights on I cells), not the count of C cells. The least-disconfirmed hypothesis is provisionally strongest. This is a ranking of characterizations, not a probability.
- Absence of evidence is scored only where collection had adequate coverage and detectability; otherwise N.

### 2.2 Matrix (16 rows; 15 scored, 1 set aside; S9 context-only)

| Row | Evidence (source) | W | H1 | H2 | H3 | H4 | H5 | H6 |
|---|---|---|---|---|---|---|---|---|
| **S1** | Lean artifact integrity: 4,232 files; 210 pins all `v4.33.1` + same Mathlib rev; 0 `sorry`/`axiom`/`native_decide`/`implemented_by` (`problems/**/*.lean`; manifests) | 1 | C | C | N | N | C | I |
| **S2** | 1,267/1,267 site-linked declaration paths resolve; named declaration within ±25 lines (`papers.js`; clone) | 1 | C | C | N | N | C | I |
| **S3** | Explicit scope disclosures: 97 records say “outside Lean”; 166 “Formal verification” vs 25 “Formal scope”; many “cited, not read” (`papers.js`) | 1 | C | C | I | C | C | I |
| **S4** | 194/202 GUIDE PDFs claim “complete proof checked by the Lean proof assistant and by an independent audit”; no auditor/tool/report named; 8 exceptions = 7 of the 8 consolidated studies + the new lieb-thirring-sum-three; the consolidated g1-stability-and-zames-falb and 9 of the 10 new 23 Dec records contain it | 2 | I | C | C | N | I | N |
| **S5** | HEAD CI run cancelled; 13/210 built, 197 reused; `ExactGapFamilyTwo` cancelled at 350 min; About says workflow “builds every project” (`run-51438228280.log:309-310,2690`; `about.html:56`) | 2 | I | C | C | N | I | N |
| **S6** | 21 Dec 13-result release withdrawn ~5.6 h after the public commit; no reader-facing erratum; 5 same-path restorations (softened), 7 absorbed into 3 consolidated studies (G1 trio → g1-stability-and-zames-falb; column-two-pencil + lundberg-family → harmonic-valence-quadratic-pencils; pair-mortality pair → pair-mortality-rational-parameters), 1 restructured/strengthened (symmetrized-tridisc → tridisc-tetrablock); 13/13 accounted, none remains withdrawn; 8 consolidated = 5 same-path + 3 consolidated (`b520eda`, `e18ec6c`, `fa9259a`) | 2 | N | C | C | C | I | N |
| **S7** | Borcea priority overclaim narrowed in place: “We settle … every p≥1” → “independent Lean proof for every complex quartic”; now cites Schubr stronger bound; no erratum (`b520eda` vs HEAD) | 2 | I | C | C | C | I | I |
| **S8** | Citation spot checks clean: 5/5 arXiv titles/authors match (1608.02374, 1712.05707, 2201.00788, 2611.01503, 2610.36207); 169 author keys, 368 links, 735 URL occurrences (277 distinct; 202 distinct arXiv IDs) (`papers.js`; arXiv) | 1 | C | C | N | I | C | I |
| **S9** | Single machine account, 15 commits, 0 stars/forks/issues/PRs/tags/releases, no LICENSE; repo created 2 Dec; first release labelled 27 Nov (`repo.json`, `commits.json`, clone) | 1 | C | C | N | N | C | N |
| **S10** | Domain `sotaresearch.org` created 23 Dec 18:46Z; no named humans, no system/model paper, no AI disclosure, no external coverage found (`network.txt`; site; one search) | 1 | I | C | N | N | C | N |
| **S11** | Heavy, costly builds: 45.8 GiB RSS, 350-min timeout, 32 GiB swap, complex certificates (`workflow_file_lean.yml:221,244,311`) | 1 | C | C | N | N | C | I |
| **S12** | 202/202 guide PDF + research PDF + Lean dir; 1,267 declarations; 202 records (`results.js`, `papers.js`, clone) | 1 | C | C | N | N | C | I |
| **S13** | 66 records “precise form, stated by us”; 33 “we settle”; 26 “answer”; 106+ source papers, 79 singletons, clusters (bcmp 10, exact-query 6) (`papers.js`) | 0 | C | C | C | C | C | N |
| **S14** | Project publishes its own contradictory mechanism: reuse counts, failed lint logs, withdrawal commit, stronger prior work (`run-51430986641.log:1378`; `e18ec6c`; HEAD Borcea) | 1 | C | C | N | I | C | I |
| **S15** | No external peer review/arXiv/DOI/journal acceptance found for SOTA results; unrefereed sources are labelled (`papers.js`; one search) | 1 | I | C | C | C | C | N |
| **S16** | Consolidated results are stronger/generalized and credit prior work: 3×3 tridisc all n not divisible by 6; harmonic sharp bounds; Schubr/Sendov/Shen/Yuan/Li cited (`fa9259a`, `00d8007`) | 1 | C | C | N | I | C | I |

**Set aside as non-diagnostic:** S13 (all hypotheses predict a mix of strong and hedged claims; no discriminating cell), and the “professional site”/“single account” surface (S9 retained only as context, weight 1; it does not separate H1 from H2).

**Audit-phrase exception list (S4).** The eight records whose GUIDE PDFs lack the “independent audit” sentence are: `borcea-one-variance-degree-four`, `bordered-horn-copositive-six-parrilo`, `casas-alvero-support-f1`, `harmonic-interval-value-two-count`, `harmonic-valence-quadratic-pencils`, `lieb-thirring-sum-three`, `pair-mortality-rational-parameters`, `ppt-squared-four-cptp-bridge`. Seven are consolidated studies; the eighth (`lieb-thirring-sum-three`) is one of the new 23 December results. The consolidated `g1-stability-and-zames-falb` and nine of the ten new 23 December records contain the sentence. The pattern is therefore **not** a clean audit-coverage marker; it is consistent with template/regeneration variation.

### 2.3 Weighted inconsistency and ranking

| Hypothesis | Weighted inconsistency | Main inconsistencies | Provisional rank |
|---|---:|---|---:|
| **H2** — orchestrated production + marketing framing | **0** | None; broad, unfalsified | 1 |
| **H3** — verification gaps / overclaims | **1** | S3 (explicit scope disclosure cuts against systematic overclaim); S14/S16 are mitigating context, not scored inconsistencies for a *targeted* H3 | 2 |
| **H4** — citation/priority misattribution | **3** | S8 (clean spot checks), S14, S16 | 3 |
| **H1** — high autonomy + full verification + novel | **8** | S4, S5, S7, S10, S15 | 4 (tie) |
| **H5** — benign anomalies only | **8** | S4, S5, S6, S7 | 4 (tie) |
| **H6** — deception/fabrication | **10** | S1, S2, S3, S7, S8, S11, S12, S14, S16 | 6 |

**Interpretation.** H2 wins because it accommodates the entire pattern with no contradiction: real checked math, human/system release engineering, promotional overstatement, and corrections. It is also the broadest hypothesis, which is a weakness: a hypothesis that predicts little can accumulate no inconsistencies. H3 is the best-supported *specific* critique: the audit phrase, the HEAD CI gap and the silent withdrawal are concrete, and H3 explains three high-diagnostic rows (S4–S6). H4 has three formal inconsistencies (S8, S14, S16) and one *distinctive* high-diagnostic supporting row (S7, Borcea); S6 (withdrawal) is also consistent with H4 but shared with H2/H3. It is a narrow, self-corrected case, not a broad characterization. H1's full package fails on the audit/CI/autonomy claims, while H1's **core** (genuine formal artifacts) is the best-supported part of the entire matrix. H5 fails because the anomalies are not merely labeling: they affect the verification claim and correction visibility. H6 fails badly.

**Do not read the ranking as “H2 is proven.”** H2's zero score reflects breadth, not evidential victory. The honest statement is: *the public evidence supports a deflationary reading of the autonomy/verification narrative and does not support the strong H1 package; it does not establish the exact production model.*

### 2.4 Sensitivity analysis

| Change | Effect on scores | Ranking effect |
|---|---|---|
| “Independent audit” is a genuine automated kernel check (leanchecker/Nanoda) documented elsewhere | H1 −2, H5 −2 (S4 becomes C) | H1 6, H5 6; H2/H3/H4 unchanged; ranking stable |
| Citation spot checks are unrepresentative (only 5/735) | H4 −1 (S8 weight 1→0 or C) | H4 2; H3 1 remains above on coverage |
| Withdrawal is purely benign consolidation | H5 −2 (S6 becomes C) | H5 6; still above H3; H2/H3 unchanged |
| Borcea is treated as a historical correction, not current evidence | H4 −2, H1 −2, H5 −2 | H4 1; H1 6; H5 6; H3 remains above on coverage |
| No external review is excluded (too young to expect) | H1 −1 (S15 N) | H1 7; still above H3; ranking stable |
| H2 is split into H2a/H2b | Neither is contradicted; the split cannot be resolved on public evidence | H2a/H2b tie; autonomy remains the key uncertainty |

**Load-bearing items.** S4 and S5 carry the H1/H5 inconsistencies; S6 and S7 carry the H5 inconsistency; S8 carries the H4 inconsistency; S3 carries the only H3 inconsistency (S14/S16 are mitigating context for a targeted H3). If S4/S5 are explained away, H1/H5 rise but do not overtake H3. If S6/S7 are explained away, H5 rises to 4 but remains above H3. The H2 > H3 > H4 ordering is robust to every single-row change tested.

### 2.5 Most diagnostic and most damaging

- **Most diagnostic row:** **S4** (the 194/202 “independent audit” claim, undefined, with an 8-record exception set). It separates “the claims are accurate” (H1/H5) from “the promotional/verification layer exceeds the evidence” (H2/H3), and it is repeated at scale, so it is not a one-off typo.
- **Most damaging to H1:** **S4 and S5** — the audit boilerplate and the HEAD CI/site contradiction. If H1 means “the site's claims are substantially accurate,” these are direct counterexamples.
- **Most damaging to H3:** **S3** — the records themselves disclose scope limits (97 “outside Lean”, 166 “Formal verification” vs 25 “Formal scope”). S14/S16 are mitigating context: the project publishes its own contradictions and the rework credits prior work, but those facts do not contradict a *targeted* claim that specific verification/claim gaps remain. H3 must be targeted, not global.
- **Most damaging to H4:** **S8** — five independent citation checks match, the author index is structurally specific, and the final records cite stronger prior work. H4 survives only as “one historical priority overclaim, corrected.”
- **Most damaging to H5:** **S6 and S7** — a silent withdrawal and an in-place priority narrowing are not merely labeling; they affect what a reader would believe about novelty and verification.
- **Most damaging to H6:** **S1, S2, S8, S11, S12** — zero sorries/axioms, perfect link integrity, clean citations, 45.8 GiB certificates, and 202/202 completeness. Fabricating this consistently would be far costlier than the likely benefit.

### 2.6 What ACH cannot determine

- Whether the 202 results are mathematically correct or new. ACH compares explanations of the *evidence pattern*; it does not verify theorems.
- The degree of autonomy. H2a and H2b are observationally equivalent on the public record.
- Whether the “independent audit” was human, automated or boilerplate. The phrase is undefined.
- Whether the 21 December withdrawal was caused by a mathematical error, a priority correction, a release-engineering decision, or all three. The commit message gives no reason.
- Whether the 5/5 citation spot checks generalize. A 735-URL corpus needs a larger sample.

---

## 3. Diagnostic reasoning

Qualitative likelihoods: **VL** = very likely, **L** = somewhat likely, **N** = roughly neutral, **U** = somewhat unlikely, **VU** = very unlikely. “If H is true, how likely is this datum?” The ratio across hypotheses is the update; no numeric posterior is asserted.

| Datum | H1 | H2 | H3 | H4 | H5 | H6 | Direction / magnitude | Diagnostic value |
|---|---|---|---|---|---|---|---|---|
| **D1** 13-result release withdrawn after a green build, then republished/consolidated with softened claims | U | L | L | L | VL | U | Strongly favors H2/H4/H5; against H1/H6 | High |
| **D2** “Independent audit” in 194/202 guides, undefined; absent in 7 of 8 consolidated studies + the new lieb-thirring-sum-three; present in the consolidated g1-stability study and 9 of the 10 new 23 Dec records | U | VL | VL | N | L | N | Favors H2/H3; against H1/H5 | High |
| **D3** CI failures are 100-char style lint, not proof errors; HEAD cancelled on one heavy project | U | VL | VL | N | VL | N | Favors H2/H3/H5; rules out “proof failure” as the CI cause | Medium |
| **D4** Five citation spot checks match title/author; 169 names structurally coherent | L | L | N | U | L | U | Against H4/H6; weakly supports H1/H2/H5 | High for H4/H6 |
| **D5** Borcea priority claim narrowed; stronger prior work now cited; no erratum | U | L | L | VL | N | U | Favors H4/H3/H2; against H1/H6 | High |
| **D6** 0 sorry/axiom; 1,267 links resolve; 45.8 GiB certificates; 202/202 completeness | L | L | N | N | L | VU | Strongly against H6; neutral for H1 vs H2 | Very high for H6 |
| **D7** No external peer review/arXiv/DOI; one search finds no coverage; domain 2 days old | U | L | L | L | L | N | Favors H2/H3/H5; against H1 | Medium |
| **D8** 89-result release and 13 withdrawn projects built green; HEAD cancellation is a heavy-project timeout | L | L | L | N | L | VU | Against H6; limits H3 to scope/claim gaps | High for H6 |

**Update narrative.**
1. **D6 + D8 collapse H6.** The formal artifacts are too costly and too internally consistent for a crude fabrication story. A sophisticated fabrication that proves only weak statements remains possible, but it is not the best explanation of 4,232 files and 1,267 resolving declarations.
2. **D1 + D5 shift weight to H2/H4.** The sequence “publish strongly worded 13-result release → build green → withdraw → soften five claims, merge two, subsume three” is the signature of a priority/claim-calibration correction, not of a proof failure. The Borcea diff is the clearest single instance.
3. **D2 + D3 shift weight to H2/H3.** The audit boilerplate and the HEAD CI gap are claim-calibration issues. They do not impeach the Lean artifacts; they impeach the promotional/verification narrative.
4. **D4 pulls H4 back.** The project is not systematically misattributing; it corrected the one confirmed priority overclaim and cites stronger work. H4 remains a *historical* event, not the current dominant characterization.
5. **D7 is weak but consistent.** No external validation is expected for a two-day-old project; its absence is not proof of low quality, but it means H1's strong claims are unvalidated.

**Most diagnostic datum:** D1 (withdrawal after a green build), because it is externally attested (GitHub commits/runs), costly to fake, and discriminates H1/H6 from H2/H3/H4/H5. **Most damaging to the leading H2:** none directly; the nearest is D4/D6, which support the “genuine math” half of H2. **Most damaging to H3:** D4/D6/D14 (scope disclosures, clean citations, self-published contradictions), which force H3 to be targeted rather than global.

---

## 4. Indicators generation

### 4.1 Candidate indicator matrix

| ID | Observable sign | Supports | Undermines | Diagnostic weight | Collection source | Collectable? |
|---|---|---|---|---|---|---|
| **I1** | Independent third-party rebuild of ≥10 random records at the pinned commit succeeds | H1, H2 | H3, H6 | High | GitHub forks, external replicators, issue reports | Yes |
| **I2** | Full `scope=all` CI run at HEAD concludes success for 210/210 Lake roots | H1, H2 | H3 | High | GitHub Actions | Yes |
| **I3** | Named human authors, affiliation, system/model paper, or AI-role disclosure | H2a/H2b; H1 if the system is described as autonomous | H6 | High | Site, repo, arXiv, press | Yes |
| **I4** | Audit report naming auditor/tool, scope, method, date, and findings | H1 if clean; H3 if gaps | H3 if clean | High | Author/repo | Yes |
| **I5** | Erratum/retraction notice for the 21 Dec release and the Borcea priority change | H3, H5 | H5 (benign) | High | Site, repo, changelog | Yes |
| **I6** | Independent mathematician cites, referees, teaches or builds on a SOTA result | H1, H2 | H4 | High (lagging) | Google Scholar, arXiv, journals | Yes, delayed |
| **I7** | A SOTA headline theorem is found in a prior arXiv/journal publication | H4 | H1 | High | Literature search | Yes |
| **I8** | A cited author complains of misattribution or priority capture | H4 | H1, H5 | High | Public/private correspondence | Yes, opportunistic |
| **I9** | Statement-faithfulness review finds a prose/Lean mismatch, vacuity, or weakened hypothesis | H3 | H1, H2 | High | Specialist review | Yes |
| **I10** | CI logs show repeated style failures, 350-min timeouts, or heavy-project cancellations | H2, H3 | H1, H5 | Medium | GitHub Actions | Yes |
| **I11** | Site/repo claim language softens after critique (e.g., “settle” → “independent proof”) | H2, H3 | H1 | Medium | Diff of site/repo | Yes |
| **I12** | License, git tags, GitHub Releases, DOIs, institutional affiliation added | Durability, not H-discriminating | — | Low | Repo/site | Yes |
| **I13** | Traffic, star count, social-media mentions | Not H-discriminating | — | Invalid | Analytics/social | Partially |
| **I14** | Professional design, confident tone, large name index | Not H-discriminating | — | Invalid | Site | Yes |
| **I15** | Single machine account, no human contributors | H2b | H1? (not really; an autonomous system also uses one account) | Low | GitHub | Yes |

### 4.2 Generation logic

Indicators were derived from **necessary preconditions** of each hypothesis, not from hoped-for observations:
- If H1 is true, the system must be describable and a full build must be achievable; otherwise the autonomy/verification claims have no observable basis.
- If H2 is true, human/system direction should leave traces in commit patterns, priority corrections, release management, or named roles.
- If H3 is true, at least one material claim should fail a statement-faithfulness or full-CI check, and the failing record should be identifiable.
- If H4 is true, at least one headline theorem should have a prior source, or a cited author should be miscredited.
- If H5 is true, corrections should be documented and the claim set should survive a full-CI/statement check.
- If H6 is true, there should be sorries/axioms, broken links, copied text without attribution, or impossible provenance. None is present.

**Dropped as aspirational/uncollectable:** “internal model logs” (not public), “prompt history” (not public), “referee reports” (none exist publicly), “audit working papers” (not published). These inform future collection but cannot serve as active tripwires.

---

## 5. Indicators validation

### 5.1 Diagnosticity test

| Indicator | Counterfactual: would it appear if the target hypothesis were false? | Rating | Disposition | Rationale |
|---|---|---|---|---|
| I1 | If H1/H3 false, a third-party rebuild could still succeed on the subset that is correct; but a 10/10 green sample would strongly cut against H3's “material gap” reading | High | Retain | Direct test of the verification claim; independent of the project's self-report |
| I2 | If H1 false (human-directed), a full CI run could still be green; it tests verification, not autonomy | High for H3, medium for H1 | Retain | Separates “verified” from “not verified,” not “autonomous” from “orchestrated” |
| I3 | If H2 false (full autonomy), there would be no named humans; if H6 true, names could be fake | High | Retain | The single best autonomy discriminator; requires identity verification |
| I4 | If H3 false, an audit report would still exist and be clean; if H1 false, it could still exist | High | Retain | Resolves the “independent audit” ambiguity directly |
| I5 | If H5 true, an erratum should exist; if H3 true, its absence is evidence of correction invisibility | High | Retain | Absence is informative because a correction event is known |
| I6 | If H1 false, external citations could still appear later | High but lagging | Retain as strategic | Not a short-term tripwire; citation latency 1–2 years |
| I7 | If H1 true, a prior source could still exist for a subset | High | Retain | The core novelty test; requires per-record literature search |
| I8 | If H4 false, complaints could still arise from misunderstanding | High | Retain | Needs corroboration; not a standalone verdict |
| I9 | If H3 false, a statement review would be clean | High | Retain | The most direct test of “proof you can check” |
| I10 | If H1 true, CI could still have style failures | Medium | Retain | Supports H2/H3 engineering, not proof failure |
| I11 | If H2 false, language could still change for style | Medium | Retain | Weak alone; strong with D1/D5 |
| I12 | Appears under all hypotheses | Low | Drop from active matrix | Durability indicator, not hypothesis-discriminating |
| I13 | Appears under all hypotheses (a bad project can get traffic; a good one can be ignored) | Invalid | Drop | Base-rate trap |
| I14 | Appears under all hypotheses | Invalid | Drop | Confirmation-only surface |
| I15 | Appears under H1 and H2b | Low | Context only | Do not treat a single account as deception |

### 5.2 Coverage check

| Hypothesis | High/medium indicators | Coverage | Gap |
|---|---|---|---|
| H1 | I1, I2, I3, I4, I6 | Adequate | Autonomy-specific indicator (I3) is the weakest link; external citation is lagging |
| H2 | I3, I10, I11 | **Thin** | No direct indicator of human problem selection/proof direction; add “named roles/system paper” and “commit/release decision traces” |
| H3 | I1, I2, I4, I5, I9, I10, I11 | Strong | Statement-faithfulness review (I9) is not yet performed |
| H4 | I7, I8 | **Thin** | Only two high indicators, one lagging; add “systematic prior-art search” and “citation-version mismatch” |
| H5 | I5 | **Very thin** | Only one high indicator; add “erratum/changelog completeness” and “claim-language stability” |
| H6 | I1, I9 | Thin | Add “forensic code-similarity scan,” “citation-fabrication check,” “statement-vacuity check” |

**Validation verdict.** The set is usable for monitoring H1/H2/H3, but **H4/H5/H6 are under-covered**. A monitoring regime built only on CI and citations would miss a priority misattribution (H4) or a benign-labeling failure (H5) until an external complaint. The highest-value additions are I9 (statement faithfulness) and I7 (prior-art search); both are expensive but directly discriminating.

---

## 6. Signposts of change

### 6.1 Signpost matrix

| ID | Signpost | Confirms | Disconfirms | Observation threshold | Source | Check frequency |
|---|---|---|---|---|---|---|
| **SP1** | Full `scope=all` run at HEAD is green for 210/210 Lake roots | H1, H2 | H3 | One green run covering all roots, with logs | GitHub Actions | Weekly |
| **SP2** | Full run fails/cancels again, especially `ExactGapFamilyTwo` | H3, H2 | H1 | Two consecutive failures/cancellations, or one >350-min timeout | GitHub Actions | Weekly |
| **SP3** | An erratum/withdrawal/changelog notice appears for 21 Dec or Borcea | H3, H5 | H5 (benign) | Any notice naming the record and reason | Site, repo | Daily/weekly |
| **SP4** | No erratum appears within 30 days of the Borcea change | H3 | H5 | 30 days from 2026-12-23 | Site, repo | Once at 2027-01-22 |
| **SP5** | Named human authors, system/model paper, or AI-role disclosure appears | H1 or H2a/b | H6 | Any verifiable disclosure | Site, repo, arXiv, press | Monthly |
| **SP6** | Independent citation/referee/teaching use appears | H1, H2 | H4 | One independent citation or course use | Scholar, arXiv, web | Quarterly |
| **SP7** | A prior publication of a SOTA headline theorem appears | H4 | H1 | One credible prior source with overlapping statement | Literature search | Quarterly |
| **SP8** | A cited author complains of misattribution, or a correction credits them | H4 | H1, H5 | One public complaint/correction | Web, issues | Ongoing |
| **SP9** | Third-party rebuild of ≥10 random records succeeds | H1, H2 | H3 | 10/10 green at pinned commit | External replicators | Quarterly |
| **SP10** | Site/repo claim language materially softens or expands audit details | H2, H3 | H1 | Any material diff in the autonomy/verification claims | Site/repo diff | Monthly |

### 6.2 Update protocol

Priors (illustrative, not measured): H1 0.25, H2 0.30, H3 0.20, H4 0.10, H5 0.10, H6 0.05.

| Event | Update |
|---|---|
| SP1 fires | H1 +0.15, H3 −0.10, H2 +0.03; normalize |
| SP2 fires | H1 −0.10, H3 +0.10, H2 +0.03; normalize |
| SP3 fires | H3 +0.05, H5 −0.05; normalize |
| SP4 fires (absence) | H3 +0.05, H5 −0.05; normalize |
| SP5 fires (autonomous system described) | H1 +0.10; if human team named, H2a +0.10, H1 −0.05 |
| SP6 fires | H1 +0.10, H4 −0.05 |
| SP7 fires | H4 +0.15, H1 −0.10 |
| SP8 fires | H4 +0.10, H1 −0.05, H5 −0.05 |
| SP9 fires | H1 +0.10, H3 −0.10 |
| SP10 fires | H2 +0.05, H3 +0.05, H1 −0.05 |

**Absence rule.** A signpost that was expected and did not appear is a probabilistic signal, not a null. SP4 is the clearest example: the Borcea change is known, so the absence of an erratum after 30 days is evidence of correction invisibility, not “no news.” SP1's absence after 30 days is evidence against the “builds every project” reading. Thresholds are set now, before the events, to avoid post-hoc adjustment.

**Monitorability.** Ten signposts are manageable. SP6/SP7/SP9 are quarterly, not weekly; they are strategic, not tripwires. Do not add more than 12; the regime would become unmaintainable.

---

## 7. Key assumptions check

### 7.1 Assumptions table

| ID | Assumption | Stated? | Basis (why believed) | Contrary conditions | Class | Load-bearing? | Collapse test |
|---|---|---|---|---|---|---|---|
| **A1** | The 202 records are mathematically new relative to the cited literature | Stated (README “new results”; site “new theorems”) | Source citations, explicit “settle/answer/precise form” language, 106+ source papers | A prior proof of a headline theorem; a “new” result that is a restatement; a source the record did not read | **Key uncertainty** | Yes | If false for a few records: those records lose novelty, the catalogue's value drops; the Lean artifacts remain. If false for many: H1 collapses to H4. |
| **A2** | Lean declarations faithfully formalize the prose claims | Stated in scope notes (“Lean proves every numbered statement”) | 1,267 resolving links; 192 `Statement.lean` files (157 records; 45 lack any); formalization notes | A weakened hypothesis; a vacuous statement; a definition mismatch; a theorem that proves a special case | **Caveated** | Yes | If false: “proof you can check” becomes “a proof of something”; the verification claim loses its object. The Lean kernel result remains true but irrelevant to the prose. |
| **A3** | The “independent audit” exists, is independent, and is competent | Stated in 194 guides; undefined | Boilerplate only; no auditor/tool/report named | No audit; an internal second pass; an automated kernel check; a template artifact | **Unsupported** | Yes (for the audit claim) | If false: the audit claim falls; the Lean kernel claim survives; H3 gains. |
| **A4** | The GitHub workflow “builds every project” at the pinned commit | Stated on About (`about.html:56`) | Workflow exists; historical green runs for 45/50/89/13; a full run at HEAD is cancelled | Incremental reuse; 13/210 built; one heavy project cancelled; style failures | **Unsupported as stated** | Yes | If false: the claim narrows to “most projects verified at some ancestor”; the badge/claim is misleading; H3/H5 gain. |
| **A5** | The 169 names are correctly attributed | Stated, with homonym caveat | 169 keys, 368 links, 735 URL occurrences; 5 spot checks | Homonyms; initials; a name mapped to the wrong paper; a record citing a secondary description | **Caveated** | Moderate | If false: the index loses authority; individual corrections; not a global collapse. |
| **A6** | The publication-log dates are public release dates | Stated (site/README log) | Four dates, counts | Repo created 2 Dec; first release labelled 27 Nov; domain 23 Dec; no tags/GitHub releases; Firebase history unavailable | **Unsupported as literal history** | Moderate | If false: the timeline is editorial; the “weekly” and “4 releases” claims weaken; the math is unaffected. |
| **A7** | “We aim to publish weekly” is being met | Stated as aim | 4 dates | 11→23 Dec gap (12 days); withdrawn 21 Dec; no release on 18 Dec | **Caveated** | Low | If false: cadence claim weakens; low impact. |
| **A8** | No third-party code is copied or adapted | Stated in 12 records | Imports/manifests; attribution notes | Borsuk copies OpenAI comparator definitions (Apache-2.0, disclosed); internal module copies; no repo-wide similarity scan | **Solid for bulk; caveated for specific** | Low | If false: license/attribution issue for affected records; not a global collapse. |
| **A9** | “Continuable Intelligence” is substantially autonomous | Stated in README (“autonomously produces”); site frames “fully autonomous” as a goal | No public system description, model disclosure, or named human roles; human-style release engineering and priority corrections | A human team using AI; an AI system with a human release engineer; a conventional research group under a project identity | **Key uncertainty** | Yes (for the brand) | If false: the autonomy claim falls; H2 confirmed; the mathematics is unaffected. |
| **A10** | The snapshot is representative of the live site/repo | Assumed by the audit design | One fetch + sha256 manifest; GitHub snapshot | Site changed after 01:33Z; HEAD run continued/changed; deployment history unavailable | **Caveated** | Yes (for all findings) | If false: findings are time-bound; re-fetch required. |
| **A11** | Lean 4.33.1 + the pinned Mathlib revision are sound and the proofs use only standard axioms | Stated/implied | 210/210 pins; 0 axiom/sorry; 230 `#print axioms` lines across 68 files, all in one record (`isoholonomic-exact-minimum`); one additional record (`unitary-evolution-dilations`) runs a `run_cmd` transitive-axiom audit | A Mathlib bug; a kernel trust issue; a statement that depends on `Classical.choice` in a way the prose does not disclose | **Solid for pinning; caveated for soundness** | Yes (for “checked”) | If false: the kernel claim weakens; an independent kernel check is needed. |
| **A12** | The audit-phrase exceptions may indicate the reworked/new records were not audited | Inference | The phrase is present in 194/202; the 8 exceptions are 7 consolidated studies + the new lieb-thirring-sum-three; g1-stability and 9 of the 10 new records have it | Template change; different guide generator; deliberate removal because the audit did not cover the reworked statements | **Key uncertainty (low confidence)** | Moderate (for H3) | If false: the audit-phrase finding weakens; the rest of H3 stands. |
| **A13** | The 202 count is accurate | Stated | 202 records in `results.js`; 202 problem dirs; 45+50+89+18 = 202 | A hidden duplicate; a record counted twice; a withdrawn record still counted | **Solid** | Low | If false: a counting error; minor. |
| **A14** | The 21 Dec withdrawal was not caused by a mathematical error | Inference | The 13 projects built green at `e7d8a14`; the rework softened claims and cited stronger work; no errata | A proof error found after the build; a statement-faithfulness issue; a priority problem | **Key uncertainty** | Yes (for H3 severity) | If false: H3 severity rises; the withdrawal is a correction of a mathematical error, not just priority/release. |

### 7.2 Key assumptions (load-bearing × uncertain)

**A1 novelty**, **A2 statement faithfulness**, **A3 audit**, **A4 CI claim**, **A6 release history**, **A9 autonomy**, **A14 withdrawal reason**. A12 is also load-bearing for one H3 sub-finding but lower confidence.

**Collapse analysis.**
- If **A2** fails for a headline record, the site's central promise (“a proof you can check in Lean”) is technically true but substantively misleading: the checked object is not the advertised theorem. This is the most consequential single failure mode.
- If **A1** fails for a cluster (e.g., the Borcea case before correction), H1 collapses for that cluster to H4; the formal artifacts remain.
- If **A3** fails (no audit), H3 gains a specific overclaim; the Lean kernel claim survives.
- If **A4** fails (as stated), the verification claim narrows from “every project at HEAD” to “most projects at some ancestor”; the badge is misleading but the archive is still largely verified.
- If **A9** fails (human-directed), H2 is confirmed; the mathematics is unaffected.
- If **A14** fails (a mathematical error), H3 severity rises; the rework becomes a correction, not a consolidation.

### 7.3 Revised judgment

> The catalogue very likely contains genuine, non-trivial formal mathematics, most of it kernel-checked at some verified ancestor, with a substantial minority of records that are formalizations or precise variants of previously stated results. The “fully autonomous”/“autonomously produces” framing is unverified and probably overstated; the production is human/system-orchestrated to an unknown degree. The claim that the workflow “builds every project” is false as stated at the pinned commit. The “independent audit” claim is undefined and cannot be relied on. There is no evidence of fabrication or systematic misattribution; one priority overclaim (Borcea) was corrected in place without an erratum. **Provided** A2 (statement faithfulness) holds for the headline records, the mathematical core is credible; **if A2 fails**, the verification claim collapses for the affected records. **Provided** A14 (no mathematical error) holds, the withdrawal is a correction-visibility issue; **if A14 fails**, H3 severity rises.

Confidence: **high** on the artifacts and the CI/withdrawal facts; **medium** on verification scope and citation accuracy; **low** on autonomy, novelty and individual correctness.

---

## 8. Argument mapping

### 8.1 C1 — “The catalogue contains 202 new, Lean-checked results”

```
C1 (202 new Lean-checked results)
├── P1: 202 records, each with guide PDF, research PDF, Lean dir  [verified: 202/202]
├── P2: 1,267 declaration links resolve; 0 sorry/axiom          [verified]
├── P3: 210 Lake roots pin Lean 4.33.1 + same Mathlib rev        [verified]
├── P4: The Lean kernel checks the declarations                  [standard Lean semantics; not independently re-run]
├── Implicit A2: declarations faithfully state the prose claims [not independently checked]
├── Implicit A1: the results are new relative to the literature [not independently checked]
└── Implicit A4: the projects build at the pinned commit        [partly false: HEAD CI cancelled; 197 reused]
```

**Gaps.** P4 is a claim about the kernel, not a re-elaboration. A2 and A1 are the load-bearing unverified premises. A4 is false as a universal claim but true for most records at some ancestor. **Verdict:** structural claim supported; “new” and “faithful” caveated; “at the pinned commit” not fully demonstrated.

### 8.2 C2 — “Fully autonomous mathematical research”

```
C2 (autonomy)
├── P1: README: “Continuable Intelligence autonomously produces mathematical proofs”  [assertion]
├── P2: single machine account; automated commits                                    [observation]
├── Implicit A9: no human problem selection, proof direction, or repair              [no public evidence]
├── Counter-evidence: human-style release engineering, priority corrections,       [observation]
│   consolidated renames, no system/model paper
└── Gap: “fully autonomous” is a stated goal on About, not a present-tense claim;   [fairness nuance]
    the present-tense claim is the README sentence.
```

**Verdict:** unsupported/overclaim. The site is careful in one place (“Our goal is fully autonomous…”), but the meta title and README assert autonomy in the present. No public system description, model disclosure or named human roles exist to test it. This is the weakest link in the promotional layer.

### 8.3 C3 — “Each entry includes a proof you can check in Lean”

```
C3 (checkable proof)
├── P1: 202/202 Lean dirs; 210 roots; 4,232 files                  [verified]
├── P2: build instructions in README; pinned toolchain             [verified]
├── P3: 1,267 declaration links resolve                            [verified]
├── Implicit A2: the declaration states the prose theorem          [not checked]
├── Implicit A4: the project builds at the pinned commit           [HEAD cancelled; one heavy project not green]
└── Gap: 45/202 lack Statement.lean; 27 records have a single linked theorem [observation]
```

**Verdict:** locally checkable in principle; end-to-end at HEAD not demonstrated; statement faithfulness is the unexamined premise.

### 8.4 C4 — “169 cited author names / provenance”

```
C4 (author index)
├── P1: 169 author keys; 368 record links; 735 URL occurrences       [verified]
├── P2: names follow printed credits; homonym caveat                [stated]
├── P3: 5/5 spot-checked citations match title/author               [verified]
└── Gap: no per-name verification; initials/surnames; 5/735 sample  [coverage gap]
```

**Verdict:** structurally supported; accuracy caveated. The homonym disclaimer is a good control. No evidence of systematic misattribution.

### 8.5 C5 — “We aim to publish weekly”

```
C5 (weekly cadence)
├── P1: release dates 27 Nov, 4 Dec, 11 Dec, 23 Dec                [site/README]
├── P2: 21 Dec 13-result release was withdrawn                     [git]
├── Gap: 11→23 Dec = 12 days; no 18 Dec release; first release predates repo [observation]
└── Status: “aim,” not “achieved”                                  [fairness nuance]
```

**Verdict:** aim, not achievement; low severity. The 21 Dec release nearly met the cadence but was withdrawn.

### 8.6 C6 — “No third-party code is copied”

```
C6 (no third-party code)
├── P1: 12 records explicitly claim no third-party code           [READMEs]
├── P2: manifests list only Mathlib + its standard dependencies   [verified: 9 packages, all Mathlib deps]
├── P3: imports are Mathlib or local modules                      [static scan]
├── Exception: borsuk copies OpenAI comparator definitions under Apache-2.0, disclosed [README]
└── Gap: no repo-wide similarity scan                             [not performed]
```

**Verdict:** mostly supported; the exception is disclosed and licensed. Not a global integrity issue.

### 8.7 Load-bearing assumptions and vulnerability ranking

| Assumption | Basis | Falsifiable? | Impact if false | Priority |
|---|---|---|---|---|
| A2 statement faithfulness | Links + self-description | Yes (independent review) | Very high: verification claim loses its object | **1** |
| A1 novelty | Citations + claims | Yes (literature search) | High: H1→H4 for affected records | **2** |
| A9 autonomy | No public system description | Yes (system paper/roles) | High for brand, low for math | **3** |
| A3 audit | Boilerplate only | Yes (audit report) | Medium-high for verification claim | **4** |
| A4 CI claim | Site text + workflow | Yes (full run) | Medium: claim narrows | **5** |
| A14 withdrawal reason | Green build + rework | Yes (author statement) | Medium: H3 severity | **6** |

**Synthesis.** The strongest part of the argument is the formal artifact chain (202/202 completeness, 1,267 links, 0 sorry, heavy builds). The most vulnerable part is the jump from “a Lean declaration exists” to “the advertised theorem is verified and new.” That jump is carried by A2 and A1, and neither is publicly documented at the level needed for the site's strongest claims.

---

## 9. Structured analogies

**Selection criteria (stated before examining outcomes):** (a) AI-assisted or AI-generated mathematical proofs; (b) Lean/formal verification; (c) small team or project identity; (d) public repository/preprint; (e) no traditional peer review at the time of release. Cases were selected to include one widely cited anchor (OpenAI), one institutional benchmark (DeepMind), one human-crowdsourced model (Polymath), one formal-library model (Mathlib), and one early automated-prover model (GPT-f).

| Case | Similarities | Dissimilarities | Lesson | Confidence in analogy |
|---|---|---|---|---|
| **OpenAI math preprints (Sep 2026)** — Borsuk, Hadwiger, plane colouring; Lean formalization; public `openai/math` repo | AI-generated math; Lean; GitHub; rapid release; no traditional peer review at release | Named human authors; OpenAI brand; external scrutiny; multiple independent follow-ups; formal-conjectures comparator | Lean verification plus named authorship attracts scrutiny; a brand can absorb skepticism that an anonymous project cannot | High (closest) |
| **Google DeepMind formal-conjectures / formal-papers (2023–2026)** | Lean; AI theorem proving; public repo; benchmark culture | Institutional review; peer-reviewed papers; explicit authorship; long-term maintenance | Institutional context and peer review are the trust multipliers; volume alone is not | Medium-high |
| **Polymath / crowdsourced mathematics** | Public; rapid; many contributors; open problems | Human contributors; named participants; blog-based review; no AI | Open collaboration produces trust through visible human accountability; anonymity removes that signal | Medium |
| **Mathlib community** | Lean; CI; pinned toolchains; large corpus; review process | Many contributors; explicit review; no novelty claim; library, not research | CI and review scale, but they verify library correctness, not new-theorem novelty; release engineering is a known failure mode | High for formal practice |
| **GPT-f / Metamath (2020)** | Automated theorem proving; published; formal proofs | Narrow domain; peer-reviewed; no large research corpus; no autonomy claim | Automated provers can produce checkable proofs without producing novel mathematics; checkability ≠ significance | Medium |

**Lessons supported by multiple cases.**
1. **Lean verification scales; it does not establish novelty or statement faithfulness.** All five cases separate “the proof checks” from “the theorem is new/interesting.”
2. **External scrutiny is the missing trust multiplier.** OpenAI/DeepMind/Polymath/Mathlib all have visible review or named accountability; SOTA has neither.
3. **Small teams can produce large formal corpora with AI.** Volume is not evidence of quality; the GPT-f and AlphaProof cases show checkable proofs of limited significance.
4. **Release engineering is a common failure mode at scale.** Mathlib and DeepMind both invest in CI/review; SOTA's CI failures are ordinary, not exceptional.
5. **Anonymity reduces accountability and citation durability.** Every analogue has named authors or an institution; SOTA has only a project identity and a two-day-old domain.

**Most relied-upon analogy and anchor-bias risk.** The OpenAI case is the closest and the most likely to anchor the judgment. It may inflate the perceived quality/autonomy of SOTA (“if OpenAI can do it, this probably can too”) and may underweight the importance of OpenAI's named authors and external scrutiny. The Mathlib/Polymath cases are the counterweight: they show that formal correctness and public collaboration are separate from novelty and trust.

**Limits.** The analogies differ in scale, institution, review and time. They support qualitative lessons, not predictions. No case is a controlled comparison; selection was criteria-based but the field is young and small. Case details are taken from the target's own citations and public knowledge; they were not independently audited for this report.

---

## 10. Red hat analysis

**Adversary frame.** The relevant adversary is not a state actor; it is a **hostile critic** — a skeptical mathematician, blogger, journal referee, or AI-hype critic. Their goals: protect mathematical priority and rigor; prevent AI hype from distorting the field; defend the cited authors from misattribution; gain professional standing by exposing error. Their constraints: public evidence only; reputation cost of a false accusation; no access to the project's internals; high tolerance for public critique, low tolerance for defamation. Their information environment: 2026 AI-math hype, many “AI proves theorem” claims, journals and arXiv struggling with AI-generated submissions. Their decision culture: individual, reputation-driven, often blog/Twitter-first.

**Courses of action.**

| COA | Internal logic | Most probable? | Most dangerous? | Indicators |
|---|---|---|---|---|
| **COA-1: Public skeptical audit** citing HEAD CI cancellation, the “independent audit” boilerplate, the silent withdrawal, and the autonomy claim | High reputational payoff, low legal risk; all evidence is public; fits the critic's audience | **Yes** | No | Blog/issue/thread citing run `51438228280`, `about.html:56`, `e18ec6c` |
| **COA-2: Find a false headline theorem or a statement-faithfulness gap and amplify** | Highest payoff; would discredit the project; requires specialist review | Less probable | **Yes** | A specific record, a counterexample, a Lean/prose mismatch, a journal complaint |
| **COA-3: Contact cited authors to check attribution/priority** | Moderate payoff; protects authors; may produce a correction | Somewhat probable | Medium | Author complaints, corrections, priority disputes |
| **COA-4: Demand a full rebuild and an audit report** | Procedural, hard to ignore; lower emotional payoff | Probable | Low | Issue/email requesting `scope=all`, audit identity |
| **COA-5: Dismiss the project as “AI slop” without specifics** | Low effort, high audience fit; low evidentiary value | Probable | Low (but reputational for critic) | Generic dismissal, no record-level evidence |

**Most probable vs most dangerous.** COA-1 is most probable; COA-2 is most dangerous. They diverge: the critic's daily incentive is a broad skeptical post, but the project's real vulnerability is a single statement-faithfulness or priority error in a headline record. The project should prepare for COA-2, not just COA-1.

**Mirror-imaging flags.**
- **“Anonymous = fraudulent.”** This is mirror imaging from a human academic norm. A project identity is ordinary for an AI lab or a small team; the first commit's different noreply alias is consistent with an account rename, not a second actor. Evidence for/against: single account, 15 commits, no human names; no evidence of a second actor.
- **“A lone researcher cannot produce 202 results in four weeks.”** This is a human-productivity mirror. AI-assisted production can; the question is quality, not plausibility. Evidence for/against: 4,232 Lean files, 1,267 declarations, heavy builds; no external review.
- **“Lean = truth.”** This is a formalist mirror. Lean checks the declaration, not the prose or novelty. Evidence for/against: 0 sorry, but 45 no `Statement.lean`, 66 “precise form” hedges.
- **“A red badge means the proofs fail.”** The HEAD CI cancellation is a verification *claim* failure, not a proof failure; the 89-result release built green, and the 13 withdrawn projects built green. Evidence for/against: run `48877345746` success; run `50927171072` success; HEAD cancellation on a heavy project.

**Alternative adversary logic.** A critic may be motivated by priority defensiveness or AI hype backlash, not truth-seeking. That does not make the critique wrong; it means the project should respond with evidence (full CI, audit report, errata), not with motive attribution.

---

## 11. Outside-in thinking

### 11.1 PESTLE macro layer

| Factor | Active force | Direction / velocity | Causal path to SOTA | Implication for hypotheses |
|---|---|---|---|---|
| **Political** | AI governance, research-integrity norms, disclosure expectations | Increasing, medium velocity | Funders/journals demand AI-role disclosure → anonymous “autonomously produces” claim becomes a liability | Supports H2 (framing risk); challenges H1 (autonomy without disclosure) |
| **Economic** | AI lab funding, compute costs, attention economy | High, fast | Compute enables large Lean builds; attention rewards bold claims; no revenue model → marketing pressure | Supports H2; explains the promotional layer |
| **Social** | AI hype, trust in formal proofs, preprint culture, anonymity norms | High, fast | Audience overreads “Lean-checked” as “true and new”; anonymity reduces accountability | Supports H3/H2; explains why claim discipline matters |
| **Technological** | Lean 4/Mathlib maturity, AI proof agents, CI limits, 45.8 GiB certificates | Fast | AI generates proofs; Lean checks; CI becomes the bottleneck; heavy projects time out | Supports H2/H3; explains the HEAD CI gap |
| **Legal** | No license, attribution norms, AI disclosure rules, copyright of AI outputs | Uncertain, medium | Reuse is legally unclear; priority/attribution disputes are likely; no license blocks adaptation | Supports H4 risk and durability risk; not evidence of wrongdoing |
| **Environmental** | Energy/compute for large builds | Low/medium | 45.8 GiB, 350-min builds consume resources; cost pressures favor incremental CI | Explains CI design; minor |

### 11.2 Mezzo-level constraints

- **GitHub/open-source norms:** named maintainers, LICENSE, releases/tags, issue responsiveness, CI badges. SOTA meets the CI-badge form but not the governance form (no license, no releases/tags, 0 issues).
- **arXiv/preprint norms:** endorsement, versioning, author lists, peer review. SOTA has no arXiv/DOI for its own results; it cites arXiv heavily.
- **Journal/referee norms:** AI disclosure, novelty, priority, reproducibility. SOTA is outside this system; its “independent audit” claim substitutes for peer review but is undefined.
- **Mathlib review norms:** pinned toolchains, CI, code review, naming. SOTA's Lean side is closer to Mathlib practice than its prose side is to journal practice.
- **AI-math benchmark culture:** formal-conjectures, miniF2F, AlphaProof. SOTA's “202 results” invites comparison with benchmark claims; the absence of a benchmark protocol is a gap.

### 11.3 Revisiting the focal hypotheses

- **H1 (high autonomy/full verification/novel):** macro forces make AI-assisted production plausible but do not support *full autonomy*; the disclosure environment is moving against anonymous autonomy claims; the CI/compute environment makes full verification expensive. H1's core is supported; its strong package is challenged.
- **H2 (orchestration/marketing):** macro forces strongly support a human/system-orchestrated production with a promotional layer: attention economy, no revenue, AI hype, thin governance.
- **H3 (verification gaps):** the technological environment (CI bottlenecks, heavy certificates) and the social environment (audience overreads Lean) make verification gaps likely and consequential.
- **H4 (priority):** the legal/social environment (AI-generated math, preprint churn, unrefereed sources) strains priority norms; the Borcea case is an instance, but the final citation behavior is better than the macro baseline.
- **H5 (benign):** the macro environment does not support “benign only”: the disclosure and correction norms are too weak for silent withdrawal/audit boilerplate to be harmless.

### 11.4 Exposed assumptions

| Assumption from inside-out framing | Outside-in verdict | Implication |
|---|---|---|
| “The site's claims are the right unit of analysis” | **Challenged**: the repo README is more accurate than the site; the guides are a third layer; the Lean scope notes are a fourth | Analyze claim layers separately (site vs README vs guide vs scope) |
| “A two-day-old domain is a red flag” | **Uncertain**: new projects launch domains late; the repo predates the domain by three weeks | Domain age is weak evidence; use it for durability, not deception |
| “No peer review means low quality” | **Challenged**: much new math is unrefereed; AI-math norms are still forming | Use peer review as a lagging trust signal, not a verdict |
| “Lean verification is the hard part” | **Challenged**: the hard part is statement faithfulness and novelty; Lean is necessary but not sufficient | Prioritize A1/A2 checks |
| “The project is either autonomous or fake” | **Challenged**: H2a/H2b are live; the degree of autonomy is a spectrum | Ask for system disclosure, not a binary verdict |

---

## 12. Causal flow diagramming

### 12.1 Boundary and behavior-over-time

**Behavior to explain:** a burst of 202 formal results in four release waves, followed by a withdrawn release, a consolidation, and a HEAD CI cancellation. **Boundary:** source-question selection → proof generation → Lean formalization → CI → guide/PDF generation → publication → external scrutiny → correction/citation. Time horizon: Nov 2026–Dec 2027.

### 12.2 Variables and links

```
Source-question availability (+) → problem selection (+)
Problem selection (+) → proof generation (+)
AI/human proof generation (+) → Lean formalization (+)
Lean formalization (+) → kernel-checkable artifacts (+)
Kernel-checkable artifacts (+) → verification confidence (+)
Verification confidence (+) → publication rate (+)
Publication rate (+) → CI load (+)
CI load (+) → queue time / cancellation (+)
Queue time / cancellation (+) → verification debt (+)
Verification debt (+) → correction/retraction risk (+)
Correction/retraction risk (+) → trust (−)   [if silent]
Correction/retraction risk (+) → trust (+)   [if transparent]
Marketing claims (+) → attention (+)
Attention (+) → external scrutiny (+)
External scrutiny (+) → corrections (+)
Corrections (+) → accuracy (+)
Accuracy (+) → trust (+)
Trust (+) → adoption/citation (+)
Adoption/citation (+) → external scrutiny (+)   [reinforcing]
```

### 12.3 Loops

| Loop | Path | Polarity count | Type | Behavior tendency |
|---|---|---|---|---|
| **R1 — Throughput–verification debt** | publication rate ↑ → CI load ↑ → cancellations ↑ → verification debt ↑ → corrections ↑ → (if silent) trust ↓ → adoption ↓ → scrutiny ↓ → less correction pressure ↑ | 4 negatives? Count: publication→CI (+), CI→cancel (+), cancel→debt (+), debt→correction (+), correction→trust (− if silent), trust→adoption (+), adoption→scrutiny (+), scrutiny→correction (+). One negative → **balancing** if transparent; if silent, trust− feeds back to less scrutiny, which is a second negative → **reinforcing** decline. | B/R | Oscillation or decline |
| **R2 — Hype–scrutiny** | marketing ↑ → attention ↑ → scrutiny ↑ → corrections ↑ → accuracy ↑ → trust ↑ → attention ↑ | All positive except correction→trust (+); no negative in the loop as written → **reinforcing** growth if corrections are visible | R | Growth (virtuous) or backlash if corrections are hidden |
| **B1 — Correction–trust** | correction ↑ → accuracy ↑ → trust ↑ → adoption ↑ → scrutiny ↑ → correction ↑ | All positive; no negative → reinforcing, not balancing. Need a negative: trust ↑ → willingness to forgive errors ↑ → correction pressure ↓ (−) → **balancing** | B | Goal-seeking trust equilibrium |
| **B2 — CI capacity** | CI load ↑ → queue time ↑ → cancellations ↑ → effective verification ↓ → publication pressure ↓ → CI load ↓ | One negative (publication pressure→CI load) → **balancing** | B | Goal-seeking, with delay |

### 12.4 Delays

- Proof generation → Lean formalization: days to weeks.
- Lean formalization → CI green: hours to 350 minutes per heavy project; queue delay hours.
- Publication → external scrutiny: weeks to months.
- Scrutiny → citation/referee: 6–18 months.
- Correction → trust repair: months; silent correction → indefinite.

### 12.5 Leverage points (Meadows hierarchy)

| Rank | Leverage point | Type | Impact | Feasibility | Unintended consequence |
|---|---|---|---|---|---|
| 1 | Publish a full `scope=all` CI run at HEAD, including the heavy project | Feedback structure | High (restores the verification claim) | Medium (compute/time) | Cost, queue delay; may expose a real failure |
| 2 | Publish an audit report and errata/changelog | Information/feedback | High (repairs correction visibility) | High | Admits error; may invite more scrutiny |
| 3 | Name the system/human roles and disclose the model/AI role | Paradigm/goal | High (resolves H2) | Medium (identity/privacy) | Harassment/privacy risk |
| 4 | Independent statement-faithfulness review of 10 random records | Feedback | High (tests A2) | Medium (specialist time) | May find a mismatch; must be handled transparently |
| 5 | Add LICENSE, tags, releases, DOIs, institutional affiliation | Rules/parameters | Medium (durability) | High | Low |
| 6 | External peer review / arXiv posting | Paradigm | High (trust) | Low–medium (time, endorsement) | Slows release; may reject |

**Unintended consequences.** Full CI may be slow/expensive and could reveal a real failure; naming authors may expose individuals to harassment; external review may slow the project and reduce the “autonomous” narrative. These are governance trade-offs, not reasons to avoid the fixes.

---

## 13. Premortem analysis

### 13.1 Project premortem: “It is December 2027 and the SOTA catalogue has failed badly.”

| # | Failure cause | P (1–5) | I (1–5) | Score | Leading indicator | Mitigation / contingency | Plan revision? |
|---|---|---:|---:|---:|---|---|---|
| 1 | A headline theorem is found false or a prose/Lean statement mismatch is exposed | 4 | 5 | **20** | External issue, errata request, specialist review finding | Independent statement-faithfulness review; publish corrections with reasons | **Yes** |
| 2 | Priority/plagiarism scandal: a headline result is found in prior work or a cited author complains | 3 | 5 | **15** | Prior-art search hit; author complaint; priority dispute | Systematic prior-art search; credit stronger work; erratum | **Yes** |
| 3 | CI never green at HEAD; “builds every project” exposed; badge red | 4 | 3 | **12** | Repeated cancellations; heavy-project timeout; issue citing run | Full `scope=all` run; fix/split heavy project; correct site text | **Yes** |
| 4 | Autonomy claim exposed as marketing; credibility collapse | 4 | 3 | **12** | No system paper; human roles revealed; skeptical blog | Disclose system/human roles; separate “goal” from “current” claims | **Yes** |
| 5 | No external adoption/citations; project ignored | 4 | 2 | **8** | Zero citations/issues after 6 months | Outreach to cited authors; arXiv posting; peer review | Monitoring |
| 6 | Key person unavailable; repo stagnant | 3 | 3 | **9** | No commits for 60 days; CI disabled | Governance/bus factor; archive; license | Monitoring |
| 7 | License/legal issue blocks reuse | 3 | 2 | **6** | No LICENSE; reuse requests unanswered | Add license; clarify attribution | **Yes** |
| 8 | Mathlib/toolchain drift breaks builds | 3 | 2 | **6** | Pin rot; build failures on new runners | CI matrix; periodic rebuild | Monitoring |
| 9 | AI model drift/quality regression | 3 | 2 | **6** | Error rate rises; corrections cluster | Regression tests; frozen model versions | Monitoring |
| 10 | Silent retraction cited as bad faith | 2 | 3 | **6** | No erratum; critic cites `e18ec6c` | Retraction policy; changelog | **Yes** |

**Top 4 (plan revision):** statement faithfulness, priority, CI claim, autonomy disclosure. These are not “monitoring” items; they require changes to the publication process.

### 13.2 Audit premortem: “This SAT-02 report is later shown wrong.”

| # | Failure cause | P | I | Score | Leading indicator | Mitigation |
|---|---|---:|---:|---:|---|---|
| 1 | We treated link integrity as statement faithfulness | 4 | 4 | **16** | Specialist review finds a mismatch | Commission independent statement review; soften claims |
| 2 | We underweighted unrefereed/AI-generated sources | 3 | 3 | **9** | Citation error found | Source audit; mark “cited, not read” |
| 3 | We over-relied on README self-descriptions | 4 | 3 | **12** | External evidence contradicts README | Triangulate with independent sources |
| 4 | Snapshot bias (site changed after 01:33Z) | 3 | 3 | **9** | Diff on re-fetch | Re-fetch; version findings |
| 5 | We mis-scored ACH weights | 3 | 3 | **9** | Sensitivity changes ranking | Transparent weights; publish sensitivity |
| 6 | We missed a false theorem | 2 | 5 | **10** | Specialist counterexample | Commission review of 10 records |
| 7 | We conflated “no evidence” with “evidence of absence” | 4 | 2 | **8** | New evidence appears | Confidence labels; absence caveats |
| 8 | We violated privacy/minimized person-level data | 2 | 3 | **6** | Complaint | Redact identifiers; aggregate |

**Audit revision.** The report already separates observations from inferences, states limits, and avoids person-level detail. The remaining risk is A2: link integrity is not statement faithfulness. The report should (and does) label that as the top unverified premise.

---

## 14. Devil's advocacy

**Consensus (from this audit).** The catalogue very likely contains genuine, non-trivial, largely kernel-checked formal mathematics; the autonomy/marketing layer overstates the evidence; there are real verification-claim and correction-visibility gaps; there is no evidence of fabrication or systematic misattribution.

**Strongest principled counter-case (“Potemkin catalogue”).**
1. The Lean proofs may check only weak, vacuous or restated lemmas. 45/202 records lack `Statement.lean`; 27 have a single linked theorem; 66 hedge “precise form, stated by us.” A declaration link proves existence, not significance.
2. The PDFs and guides are template-generated; 194/202 share the same “independent audit” sentence. The “research paper” may be a generated narrative around a Lean artifact, not an independently conceived paper.
3. The “independent audit” may be fabricated or meaningless; no auditor, tool, scope or report is named. The eight exceptions (seven consolidated studies plus one new record) suggest the phrase is boilerplate that can be removed or retained at will.
4. The CI is theater: the HEAD run is cancelled, one project never completes, and the site says “builds every project” while the log says “13 of 210; reusing 197.” The badge is red.
5. The 202 count is inflated by series: 10 bcmp records from one arXiv paper, 6 exact-query records from one paper, 5 fuglede variants, 7 harmonic-interval variants. “202 results” is not 202 independent breakthroughs.
6. The withdrawal/consolidation is a silent correction: 13 results published, then removed; five claims softened; no erratum. A reader cannot tell what changed.

**Assessment of the counter-case.**

| Counter-claim | Evidence for | Evidence against | Verdict |
|---|---|---|---|
| Weak/vacuous lemmas | 45 no `Statement.lean`; 27 single-declaration; 66 “precise form” | 1,267 declarations; 192 `Statement.lean` files (157 records); complex constants; heavy certificates; explicit scope | **Partially true for a substantial minority (27 single-declaration records + 45 without Statement.lean, with overlap); false as a global characterization** |
| Template PDFs | 194/202 audit sentence; uniform guide structure | Distinct mathematical content; 202 distinct titles/abstracts; PDFs vary in length | **True as a production method; not evidence of false content** |
| Fabricated audit | No auditor named; phrase removable | Impossible to prove a negative; the phrase may mean an automated kernel check; the project publishes its own contradictions | **Unresolved; no evidence of fabrication** |
| CI theater | HEAD cancelled; 13/210; red badge | CI is real; 89-result run green; 13-result run green; logs are public | **Claim overstated; CI not theater** |
| Inflated 202 | Clusters/series; 79 singletons | 106+ distinct source papers; 202 records; 1,267 declarations; clusters are disclosed | **Count accurate; “202 breakthroughs” would be inflated, but the site does not say that** |
| Silent correction | No erratum; 5 claims softened | The final text cites stronger work; the correction moves toward accuracy | **Real transparency failure; not concealment of a known falsehood** |

**Verdict.** The counter-case identifies real soft spots (A2, audit ambiguity, CI claim, silent correction, series counting), but it fails on the bulk: the formal artifacts are too extensive, too link-consistent and too costly to be a Potemkin village. The consensus survives with caveats. The single check that would most damage the consensus is an independent statement-faithfulness review finding a headline mismatch; the single check that would most damage the counter-case is a 10/10 third-party rebuild plus a clean statement review.

---

## 15. Team A / Team B

**Shared evidence base.** The same 202 records, 4,232 Lean files, 15 commits, 15 CI runs, 735 URL occurrences, site pages, PDFs and git history. Neither team gets private evidence.

**Team A — project defenders (H1: genuine, high-autonomy, fully verified, novel).**

*Strongest case.*
- 202/202 records have a guide, a research PDF and a Lean project; 4,232 Lean files; 210/210 roots pin Lean 4.33.1 and the same Mathlib revision.
- 0 `sorry`, 0 `axiom`, 0 `native_decide`, 0 `implemented_by`; 230 `#print axioms` lines across 68 files (one record) plus a `run_cmd` axiom audit in another record; that build script explicitly allows only `propext`, `Classical.choice`, `Quot.sound`.
- 1,267/1,267 site-linked declaration paths resolve; the named declaration appears within ±25 lines of the advertised line.
- 45.8 GiB certificates, 350-minute builds, 32 GiB swap: this is real, expensive formal work, not a template.
- The project publishes its own contradictions: the reuse count, the failed lint logs, the withdrawal commit, and the stronger prior work. A deceiver would not.
- The 89-result and 13-result releases built green; the HEAD cancellation is a heavy-project timeout, not a proof failure.

*Concessions.* The “independent audit” claim is undefined; the HEAD CI run is cancelled; the 21 Dec withdrawal has no erratum; the Borcea priority claim was narrowed; 45 records lack `Statement.lean`; the site says “builds every project” while the workflow is incremental.

**Team B — hostile critics (H3/H4: verification gaps and priority overclaims).**

*Strongest case.*
- The site's “builds every project” is false at the pinned commit: 13/210 built, 197 reused, one group cancelled at 350 minutes. A reader who clicks the badge sees a cancelled run.
- 194/202 guides claim an “independent audit” with no auditor, tool, scope or report; seven of the eight consolidated records and one new record lack the phrase, while one consolidated and nine new records have it. This is either an unsubstantiated claim or a template.
- The 21 Dec 13-result release was withdrawn ~5.6 hours after the public commit; the site/README logs omit it; five republished records softened their claims. A reader cannot tell what changed or why.
- The Borcea record initially said “We settle … for every p≥1”; the final says “independent Lean proof for every complex quartic” and cites a stronger prior bound. That is a priority overclaim, corrected in place without an erratum.
- 66 records hedge “precise form, stated by us”; 45 lack `Statement.lean`; 27 have a single linked theorem. Link integrity is not statement faithfulness.
- No external peer review, no arXiv/DOI, no named authors, no license, 0 stars/forks/issues; the domain is two days old.

*Concessions.* No fabrication evidence; the Lean artifacts are real and costly; citations spot-check clean; the final records credit stronger prior work; the project publishes its own failed logs and withdrawal commit; the mathematical core may be genuine.

**Key diagnostic evidence.** The HEAD CI log (`13 of 210; reusing 197`) and the audit-phrase pattern (194/202, with the 8-record exception) are the strongest discriminators. They are externally attested or mechanically countable, and they cut against H1/H5 without impeaching the Lean proofs.

**Adjudication.**
- **Artifact integrity:** Team A wins. The formal corpus is real, link-consistent, pinned and costly.
- **Claim discipline and transparency:** Team B wins. The site's “builds every project” is false as stated; the audit phrase is undefined; the withdrawal is silent; the Borcea claim was narrowed without an erratum.
- **Overall:** H1-as-advertised loses; the mathematical core survives; H2/H3 gain. Confidence: **medium-high** on artifact integrity; **medium** on claim discipline; **low** on autonomy/novelty.

**What would most shift the balance.** A full `scope=all` green run at HEAD plus an audit report would shift toward Team A. A statement-faithfulness mismatch in a headline record would shift toward Team B. A named human team/system paper would shift toward H2 and resolve the autonomy question.

---

## 16. Structured self-critique

| # | Challenge | Answer | Weakness / revision |
|---|---|---|---|
| 1 | What are my key assumptions and could they be wrong? | A2 (statement faithfulness) and A1 (novelty) carry the strongest claims; both are unverified. A9 (autonomy) is unverified. | Add explicit “not established” labels; do not let link integrity imply correctness. |
| 2 | Is the evidence reliable, current and source-diverse? | GitHub/WHOIS/arXiv are externally attested; site/README/PDFs are target-controlled; the snapshot is one day old. | Add source-reliability column; mark target-controlled claims. |
| 3 | What alternative explanations exist and why were they rejected? | H2a/H2b, H4, H5, H6. H6 is rejected on costly artifacts; H4 is partially retained (Borcea) but not systematic; H5 is rejected on the audit/CI/withdrawal. | H2a/H2b remain unresolved; do not collapse them. |
| 4 | Could the evidence be explained by deception or manipulation? | Yes, in principle: a sophisticated fabrication could prove weak statements and template the PDFs. But it would not publish the reuse count, the failed lint logs, the withdrawal commit and the stronger prior work. | Deception is not impossible; it is the least likely explanation. Keep H6 as residual. |
| 5 | Is my confidence language calibrated? | “Very likely” = 80–95%; “likely” = 60–80%; “roughly even” = 40–60%; “unlikely” = 10–30%; “remote” <5%. | Replace ambiguous “significant” with calibrated ranges where possible. |
| 6 | What would change my judgment — and is that indicator monitored? | SP1/SP2 (CI), SP3/SP4 (errata), SP5 (system disclosure), SP7 (prior publication), SP9 (third-party rebuild). | Add them to the monitoring regime; currently not monitored. |
| 7 | What has been left out because it was inconvenient or hard to collect? | Mathematical correctness, statement faithfulness, peer review, author identity, internal model logs, full PDF reading, a 735-URL citation census. | Add as explicit limits; do not infer from absence. |
| 8 | Did I separate observations from inferences? | Mostly: counts/logs are observations; “marketing framing,” “priority correction,” “autonomy overstatement” are inferences. | Label each finding with observation/inference; keep the distinction in the JSON. |

**Revisions made.**
1. Separated the **mathematical core** of H1 from the **full H1 package**; the core is supported, the package is not.
2. Treated “fully autonomous” as partly aspirational (About) and partly present-tense (README/meta); did not accuse the site of a single false claim.
3. Treated “independent audit” as ambiguous (human/automated/boilerplate), not as false.
4. Added snapshot bias and target-controlled-source bias to every confidence statement.
5. Moved H4 from “not supported” to “partially instantiated and self-corrected,” because the Borcea case is real.
6. Kept H2 as a family (H2a/H2b) rather than pretending to resolve the autonomy degree.
7. Added the “202 ≠ 202 breakthroughs” caveat, while noting the site does not literally claim 202 breakthroughs.
8. Added the audit-failure premortem (link integrity ≠ statement faithfulness).

---

## 17. What-if analysis

### W1 — “A headline theorem is found false, or its Lean statement does not match the prose.”

**Posit:** It is 2027; a specialist reviews a headline record and finds that the Lean declaration proves a weaker special case, or the proof relies on a misformalized definition, or the theorem is false.

**Preconditions.** A2 fails; a statement was weakened to make the proof go through; a definition (spectral set, variance, entropy) was formalized differently from the source; a `Statement.lean` is absent or the linked declaration is a special case; the CI does not rebuild the project at HEAD.

**Pathways.** (a) Prose/Lean mismatch in a record with no `Statement.lean`; (b) a vacuous hypothesis; (c) a Mathlib lemma used outside its assumptions; (d) a certificate error that the kernel accepts because the statement is weaker; (e) a proof of a known result presented as new.

**Indicators.** External issue/errata request; specialist review finding; a record whose declaration is a special case; a `#print axioms` anomaly; a failed independent rebuild; a correction commit.

**Revised probability.** A false *headline* theorem: **low (5–10%)**. A statement-scope mismatch in at least one of 202: **medium (15–25%)**, given 45 records without `Statement.lean`, 27 single-declaration records, and 66 “precise form” hedges. A priority error in at least one record: **medium (20–30%)**.

**Implications.** Trust damage disproportionate to the number of records; citations of the affected record must be corrected; the site's “proof you can check” claim needs a statement-faithfulness note; the audit's H1 core weakens for the affected record, not globally.

**Next check.** Independent statement-faithfulness review of 10 random records, stratified by `Statement.lean` presence, declaration count and “precise form” language.

### W2 — “The autonomous system is revealed to be a human team using an LLM.”

**Posit:** A named researcher, a former collaborator, or a system paper reveals that humans selected problems, directed proofs, repaired Lean code and wrote the PDFs, with AI as a tool.

**Preconditions.** No system/model paper; human-style release engineering; priority corrections; a single project account; a domain registered late; no AI disclosure.

**Pathways.** (a) A named human team publishes a paper; (b) a job posting/model card appears; (c) a former member speaks; (d) writing-style/commit analysis shows human direction; (e) the project itself discloses.

**Indicators.** Named authors/affiliation; system paper; model disclosure; human commit accounts; acknowledgments; a change in the “autonomously produces” sentence.

**Revised probability.** Substantial human/system orchestration: **high (60–70%)**. A conventional human team with no autonomous component: **low–medium (10–20%)**. A fully autonomous system with only a release engineer: **medium (20–30%)**. These sum to more than 100% because H2a/H2b overlap; the point is that the autonomy degree is unresolved.

**Implications.** H2 confirmed; H1's brand claim falls; the mathematics is unaffected; the project should reframe “autonomous” as a goal/degree, not a binary.

**Next check.** Ask for a system description/model card; search for named humans; monitor the site/repo for a disclosure.

### W3 — “A citation/priority error is found in a heavily cited record.”

**Posit:** A cited author or a literature search shows that a SOTA headline theorem was proved earlier, or that the record credits the wrong person/paper.

**Preconditions.** A record relies on an unread source; a source changed between versions; a homonym; an AI-generated citation; a preprint published before the SOTA release.

**Pathways.** (a) Prior arXiv/journal proof; (b) wrong version of a cited theorem; (c) a name/initial mismatch; (d) a “precise form” that is actually a known result; (e) a citation to a secondary description.

**Indicators.** Author complaint; prior-art search hit; arXiv version mismatch; DOI dead; a correction that credits a stronger prior result.

**Revised probability.** At least one material citation/priority error among 202: **medium (20–30%)**. A headline record: **low (5–10%)**. The Borcea case is a confirmed instance of a priority overclaim, corrected; the base rate for the corpus is therefore not zero.

**Implications.** H4 gains for the affected record; the project needs a prior-art search and an erratum; the author index needs a correction.

**Next check.** Sample 20 citations stratified by field; check the cited theorem's version and the record's claim; ask the cited authors.

### W4 — “The project is abandoned within six months.”

**Posit:** By June 2027, the site is stale, the repo has no commits, CI is disabled, and the domain is unrenewed.

**Preconditions.** Single maintainer; no funding; CI/compute costs; no audience; model/toolchain drift; burnout.

**Pathways.** (a) Maintainer moves on; (b) compute costs; (c) no external adoption; (d) a legal/priority dispute; (e) model deprecation.

**Indicators.** No commits for 60 days; site stale; CI disabled; domain expiry; no issue responses.

**Revised probability.** **Medium (30–40%)** within six months, given the single account, no license, no institutional affiliation, and a two-day-old domain. This is a durability risk, not a quality verdict.

**Implications.** Archive the site/repo; add a license; mirror the Lean artifacts; cite the pinned commit, not the live site.

**Next check.** Monitor commits, CI, domain expiry, and site `Last-Modified`.

---

## 18. Findings

Severity: **critical** = proven fabrication/false headline theorem; **high** = material false or unsupported claim about verification/priority; **medium** = material transparency/claim-calibration gap; **low** = labeling/counting/convention; **info** = strength or limitation. No critical finding.

| ID | Finding | Severity | Confidence | Method IDs | Evidence refs |
|---|---|---|---|---|---|
| **SAT2-01** | The HEAD commit's Lean CI run is cancelled; 13/210 Lake roots were built, 197 reused; `exact-query-all-gaps/lean/ExactGapFamilyTwo` was cancelled at the 350-minute job limit. The About page's “workflow builds every project” is false as stated at the pinned commit. | **High** | High | sat.analysis_of_competing_hypotheses; sat.diagnostic_reasoning; sat.key_assumptions_check; sat.argument_mapping; sat.signposts_of_change | `workflow_runs.json` run `51438228280`; `logs/run-51438228280.log:309-310,2690`; `about.html:56`; `workflow_file_lean.yml:221` |
| **SAT2-02** | 194/202 GUIDE PDFs claim “a complete proof checked by the Lean proof assistant and by an independent audit.” No auditor, tool, scope, method or report is named. The eight exceptions are seven consolidated studies plus the new lieb-thirring-sum-three; the consolidated g1-stability study and nine other new 23 Dec records have it. The claim is undefined and cannot be relied on as evidence of external review. | **High** | High on presence; medium on meaning | sat.indicators_generation; sat.analysis_of_competing_hypotheses; sat.key_assumptions_check; sat.argument_mapping; sat.red_hat_analysis | GUIDE PDFs (`pdftotext`, 194/202); `problems/*/GUIDE.pdf`; 8-exception list in §2; other 9 new records |
| **SAT2-03** | The 21 Dec 13-result release was withdrawn ~5.6 hours after the public commit (`b520eda` → `e18ec6c`); no reader-facing erratum/notice exists; the site/README logs omit it. Five bundles were restored at the same path with softened claims (borcea, bordered-horn, casas-alvero, harmonic-interval-value-two-count, ppt-squared); seven were absorbed into three consolidated studies (the G1 trio into g1-stability-and-zames-falb; column-two-pencil and lundberg-family into harmonic-valence-quadratic-pencils; the pair-mortality pair into pair-mortality-rational-parameters); and one was restructured/strengthened (symmetrized-tridisc-parrott-four-by-four into tridisc-tetrablock-least-size-three). All 13 are accounted for; none remains withdrawn. The eight consolidated studies are the five same-path restorations plus the three consolidated studies. This is a correction-visibility failure. | **High** | High | sat.diagnostic_reasoning; sat.analysis_of_competing_hypotheses; sat.signposts_of_change; sat.premortem_analysis; sat.team_a_team_b | `b520eda` 2026-12-21T21:56Z; `e18ec6c` 2026-12-22T03:32Z; `00d8007`; `fa9259a`; site/README logs |
| **SAT2-04** | The Borcea record's priority claim was narrowed in place: “We settle … for every p≥1” → “independent Lean proof for every complex quartic,” now citing Schubr's stronger quartic bound and Sendov/Shen/Yuan/Li. No erratum records the change. One confirmed priority overclaim, corrected. | **Medium** | High | sat.analysis_of_competing_hypotheses; sat.argument_mapping; sat.devils_advocacy; sat.what_if_analysis | `git show b520eda:problems/borcea-one-variance-degree-four/README.md`; HEAD `problems/borcea-one-variance-degree-four/README.md:7-9` |
| **SAT2-05** | Artifact integrity is strong: 202/202 guide + research PDF + Lean dir; `results.js` records, `papers.js` entries and problem directories are a 1:1 202-set (no missing/extra/duplicate); 4,232 Lean files; 210/210 pins Lean 4.33.1 + same Mathlib rev; 0 `sorry`/`axiom`/`native_decide`/`implemented_by`; 1,267/1,267 declaration links resolve; 230 `#print axioms` lines across 68 files in one record plus a `run_cmd` axiom audit in another. | **Info** (strength) | High | sat.indicators_validation; sat.analysis_of_competing_hypotheses; sat.key_assumptions_check; sat.structured_self_critique | Clone `problems/**/*.lean`; `lake-manifest.json`; `papers.js`; `results.js` |
| **SAT2-06** | Citation spot checks are clean: 5/5 arXiv titles/authors match (`1608.02374`, `1712.05707`, `2201.00788`, `2611.01503`, `2610.36207`); 169 author keys, 368 links, 735 URL occurrences (277 distinct; 202 distinct arXiv IDs; 580 arXiv occurrences, 80 DOI occurrences). No evidence of systematic citation/priority misattribution. | **Info** | Medium (sample) | sat.analysis_of_competing_hypotheses; sat.key_assumptions_check; sat.signposts_of_change | `papers.js`; arXiv abs pages; `results.js` `authors`; `invitation.html:49` |
| **SAT2-07** | The “autonomously produces”/“Autonomous mathematical research” framing has no public system description, model disclosure, named human roles or AI-role statement; the About page carefully frames “fully autonomous” as a goal, but the README/meta assert it in the present. Human-style release engineering and priority corrections are visible. | **Medium** | Medium | sat.key_assumptions_check; sat.argument_mapping; sat.outside_in_thinking; sat.red_hat_analysis; sat.team_a_team_b | `README.md:16`; `about.html:35-36`; `index.html:13-14`; `commits.json`; `repo.json` |
| **SAT2-08** | Publication-log dates are editorial, not public release history: repo created 2026-12-02; first release labelled 2026-11-27; domain registered 2026-12-23; 0 git tags/GitHub Releases; 11→23 Dec gap (12 days). “Weekly” is an aim, not an achieved cadence. | **Low–medium** | High | sat.key_assumptions_check; sat.signposts_of_change; sat.causal_flow_diagramming | `repo.json` `created_at`; `network.txt`; `releases.json`/`tags.json` empty; `about.html:48-49`; `README.md:8-14` |
| **SAT2-09** | Governance/durability is thin: no LICENSE, no tags/releases/DOIs, no named authors/affiliation, 0 stars/forks/issues/PRs, contact via Google Form, domain 2 days old. This is a durability and reuse risk, not evidence of bad math. | **Medium** | High | sat.outside_in_thinking; sat.premortem_analysis; sat.key_assumptions_check | `repo.json` (license null; 0/0/0); `contact.html` form action; `network.txt`; `contributors.json` |
| **SAT2-10** | Verification scope is uneven: 45/202 records lack `Statement.lean`; 27 have a single linked theorem; 66 hedge “precise form, stated by us”; 33 say “settle”; 26 “answer.” Link integrity is not statement faithfulness. | **Low** | High | sat.indicators_generation; sat.diagnostic_reasoning; sat.argument_mapping; sat.structured_self_critique | `papers.js` counts; clone `Statement.lean` presence; `results.js` |
| **SAT2-11** | Scope transparency is a genuine strength: 97 records explicitly disclose “outside Lean”; 166 “Formal verification” vs 25 “Formal scope”; many “cited, not read”; no hidden `sorry`/`axiom`. This cuts against a global overclaim reading (H3 is targeted, not global). | **Info** (strength) | High | sat.indicators_validation; sat.analysis_of_competing_hypotheses; sat.devils_advocacy | `papers.js` `scopeLabel`/`scope`; READMEs; Lean scan |
| **SAT2-12** | The build engineering is real and costly: 45.8 GiB RSS, 350-min timeout, 32 GiB swap, 27 “Build completed successfully” lines in the 13-project green run. This is strong evidence against a crude fabrication story (H6). | **Info** (strength) | High | sat.analysis_of_competing_hypotheses; sat.structured_analogies; sat.red_hat_analysis | `workflow_file_lean.yml:221,244,311`; `logs/run-50927171072.log` |
| **SAT2-13** | The collection is broad but uneven: 106+ distinct source papers, 79 singleton sources, clusters (bcmp 10 from one arXiv paper; exact-query 6; fuglede 3; harmonic-interval family 7). “202 results” is accurate as a record count but not 202 independent breakthroughs. | **Low** | Medium–high | sat.key_assumptions_check; sat.argument_mapping; sat.outside_in_thinking | `papers.js` source URLs; `results.js` records; counts in §1/§9 |
| **SAT2-14** | No external peer review, arXiv/DOI or journal acceptance was found for SOTA's own results; one web search found no independent coverage. The project is two days old, so absence is weak evidence, but H1's strong claims remain externally unvalidated. | **Medium** (validation gap) | Medium | sat.signposts_of_change; sat.indicators_generation; sat.outside_in_thinking; sat.premortem_analysis | One web search; `papers.js`; `network.txt`; no SOTA arXiv/DOI entries in the corpus |
| **SAT2-15** | H6 (deception/fabrication) is not supported: 0 `sorry`/`axiom`, 1,267 resolving links, 45.8 GiB certificates, clean citations, and self-published contradictions (reuse count, failed lint logs, withdrawal commit, stronger prior work). | **Info** | High | sat.analysis_of_competing_hypotheses; sat.devils_advocacy; sat.red_hat_analysis; sat.team_a_team_b | `problems/**/*.lean`; `papers.js`; `logs/run-51430986641.log:1378`; `e18ec6c` |
| **SAT2-16** | H4 (systematic citation/priority misattribution) is not supported; one historical priority overclaim (Borcea) was corrected toward accuracy. H4 survives only as a targeted, corrected case, not a global characterization. | **Low** | Medium | sat.analysis_of_competing_hypotheses; sat.diagnostic_reasoning; sat.structured_analogies; sat.devils_advocacy | `b520eda` vs HEAD Borcea; 5/5 arXiv checks; `papers.js` |
| **SAT2-17** | The eight audit-phrase exceptions (seven consolidated studies plus the new lieb-thirring-sum-three) may be a truthfulness improvement (the reworked/new statements may not have been audited), a template change, or an oversight. The cause cannot be determined from public evidence; the effect is that the audit claim is not uniform. | **Medium** | Low on cause; high on pattern | sat.diagnostic_reasoning; sat.indicators_validation; sat.what_if_analysis | GUIDE PDFs 194/202; 8-exception list; other 9 new 23 Dec records; `fa9259a` |
| **SAT2-18** | Audit limits: no Lean rebuild, no statement-faithfulness check, no peer review, no live monitoring, one snapshot, one web search. Mathematical correctness and novelty are not established. | **Info** (limitation) | High | sat.structured_self_critique; sat.premortem_analysis; sat.what_if_analysis | This report; clone; site/GitHub snapshots |

### 18.1 Finding-to-hypothesis map

| Finding | H1 | H2 | H3 | H4 | H5 | H6 |
|---|---|---|---|---|---|---|
| SAT2-01 CI claim | − | + | + | 0 | − | 0 |
| SAT2-02 audit phrase | − | + | + | 0 | − | 0 |
| SAT2-03 silent withdrawal | 0 | + | + | + | − | 0 |
| SAT2-04 Borcea priority | − | + | + | + (corrected) | − | 0 |
| SAT2-05 artifact integrity | + | + | − | 0 | + | − |
| SAT2-06 clean citations | + | + | 0 | − | + | − |
| SAT2-07 autonomy framing | − | + | 0 | 0 | 0 | 0 |
| SAT2-08 release history | 0 | + | 0 | 0 | + | 0 |
| SAT2-09 governance | 0 | + | 0 | 0 | 0 | 0 |
| SAT2-10 uneven scope | 0 | 0 | + | 0 | 0 | 0 |
| SAT2-11 scope transparency | + | + | − | 0 | + | − |
| SAT2-12 heavy builds | + | + | 0 | 0 | + | − |
| SAT2-13 uneven breadth | 0 | + | 0 | + | 0 | 0 |
| SAT2-14 no external review | − | + | + | + | 0 | 0 |
| SAT2-15 no deception | + | + | 0 | 0 | + | − |
| SAT2-16 H4 not systematic | + | + | 0 | − | + | 0 |
| SAT2-17 audit-phrase cause | 0 | + | + | 0 | − | 0 |
| SAT2-18 limits | 0 | 0 | 0 | 0 | 0 | 0 |

(`+` = supports, `−` = undermines, `0` = neutral.)

---

## 19. Bottom line for the audit

1. **The mathematical core is credible.** The formal artifacts are real, extensive, pinned, link-consistent and expensive to produce. A crude fabrication story does not fit.
2. **The autonomy/verification narrative is stronger than the evidence.** The site's “builds every project” is false as stated at HEAD; the “independent audit” is undefined; the autonomy claim has no public system description.
3. **The correction process is the weakest link.** A 13-result release was withdrawn after a green build, five claims were softened, and no erratum was published. The Borcea priority narrowing is the clearest single case. This is a transparency failure, not proof of bad faith.
4. **No evidence of fabrication or systematic misattribution.** The project publishes its own contradictions and cites stronger prior work. H6 is the most disconfirmed hypothesis; H4 is a corrected exception, not a pattern.
5. **The highest-value next checks** are: (a) a full `scope=all` CI run at HEAD; (b) an independent statement-faithfulness review of 10 records; (c) an audit report or a retraction of the audit claim; (d) a 20-citation prior-art sample; (e) a system/model disclosure. Any one of these would materially separate H1/H2/H3.

---

*Machine-readable mirror: `method-reports/sat-02-hypotheses-and-critique.json`.*
