# Cognitive-Security Audit — SOTA RESEARCH / Continuable Intelligence

**Report:** `cogsec-01-narrative-and-trust`
**Methods:** cognitive_security 1–12 (narrative threat, source credibility, manipulation technique, prebunking, cognitive bias, influence-operation mapping, disinformation campaign, rumor/virality, epistemic posture, trust modelling, provenance tracing, synthetic-media triage)
**Target:** `https://sotaresearch.org` (site snapshot 2026-12-25T01:33Z) and `continuable-intelligence/continuable-intelligence-mathematical-results` at pinned commit `fa9259a13ae1a2f902e2bbe50e4909ff180f4154`
**Date:** 2026-12-24/25 · **Analyst:** CogSec1 · **Status:** defensive audit; no offensive content

> **Quotation protocol.** Every quoted sentence below is the *object of study*, not an endorsement and not a restatement as fact. Labels: **[OBS]** directly observed in an artifact; **[INF]** inference; **[ALT]** credible alternative; **[GAP]** evidence unavailable or unexamined. All counts are from the pinned snapshot unless stated.

---

## 1. BLUF

1. **The artifact is real and unusually self-verifying; the narrative around it is not yet verifiable.** At `fa9259a1` the repository contains 202 entries, each with a README, two LaTeX PDFs and a `lean/` project (404 PDFs, 202 Lean directories, 4,232 `.lean` files, zero `sorry`, zero `axiom`). Of 1,482 internal Lean file links, **0 are broken**, and all **904** line-anchored declaration links resolve to a line containing the named declaration. This is a materially stronger integrity posture than most research websites. `[OBS]`
2. **Three headline claims are contradicted or unsupported at the snapshot.** (a) The README badge publicly renders **"Lean checked - failing"**, and the run on the release commit is **cancelled** with one build group (`ExactGapFamilyTwo`) terminated after 5 h 50 min; the last green run is on the *withdrawal* commit (184 results; that commit only deleted projects, so it built cleanly). (b) The site says "Our GitHub workflow **builds every project**" — at the pinned commit it did not. (c) "**Fully autonomous** mathematical research" is asserted in present tense but never defined; the project's own first public README says humans "assembled and reviewed" the first 45 results, and that sentence was later removed. `[OBS]`/`[INF]`
3. **The 21 December release (13 results, 197 total) was withdrawn by deletion, not by notice.** The publication-log row was removed from the README, the site shows only four releases (45/50/89/18), and all five tested withdrawn result URLs return **404** with no tombstone or redirect. The content was largely *preserved*, not retracted: 5 of the 13 were republished under the same identifier, 7 were absorbed into 3 consolidated studies (12 of 13 accounted for), and the remaining 4×4 Parrott example appears superseded by a stronger "least size three" theorem **[INF]**. The defect is disclosure and citation durability, not (on available evidence) falsification. `[OBS]`/`[ALT]`
4. **Identity is the weakest trust link.** The project has no legal entity, no named humans, no funding disclosure, no licence, no `CITATION.cff`, no `SECURITY.md`, and no `security.txt`. The GitHub owner is a **User** account (not an Organization) created 2011-04-20, display name "Artist 0.4", 3 followers, 2 public repos; the `sotaresearch.org` domain was created **2026-12-23**, two days before the snapshot, has **no MX** and **unsigned DNSSEC**. Pseudonymity is legitimate; the audit does not treat it as deception. `[OBS]`/`[ALT]`
5. **The persuasion pattern is prestige framing plus one material omission, not a manipulation campaign.** No fear appeal, no scarcity/urgency, no name-calling, no false dilemma, no testimonial, no astroturfing. The corpus avoids hype ("unprecedented", "breakthrough", "to our knowledge" = **0** occurrences) and is explicitly hedged ("a precise form, stated by us"; "which it does not answer"). The one technique that crosses from framing into material omission is **card stacking**: the publication log omits the withdrawn release. `[OBS]`
6. **No evidence of an influence operation or disinformation campaign.** One account, one domain, one contact form, zero stars/forks/watchers, zero issues, no social accounts, no press coverage found. Reach is dormant; virality *potential* of the "autonomous AI produced 202 results in four weeks" claim is high, but observed spread is ~zero. `[OBS]`/`[GAP]`
7. **Highest-value reader defences:** cite the commit and run the provided `git rev-parse HEAD` guard + `lake build`; read the per-result "Formal scope" section before trusting a theorem name; check the CI run at the cited commit, not the badge alone; check `git log` for withdrawn releases; and treat the 169-name index as *cited authors*, not endorsers. `[INF]`

---

## 2. Scope, evidence and limits

**In scope.** Public site (5 pages, 207 sitemap URLs, assets), the pinned GitHub repository and its 15-run CI history, the public GitHub account/domain metadata, the 404 PDFs' document metadata, one live result page, one live badge, one cited arXiv paper, and a web search for third-party coverage.

**Out of scope / not assessed.** Mathematical correctness or novelty of the 202 results (assigned to Lean/verification and citation agents); full citation-to-source checking (only a 3-item spot check here); social-platform telemetry (no accounts, no analytics access); legal identity beyond public WHOIS/GitHub metadata; private infrastructure; the maintainer's intent.

**Evidence limits that bound confidence.**
- The site snapshot is a single time slice (2026-12-25T01:33Z); the CI state is a moving target and may have changed after the snapshot.
- "No press coverage" is a search-result observation, not proof of absence.
- The PDF metadata check is a triage, not forensics; absence of anomalies cannot establish authenticity.
- No internal documents, no stakeholder interviews, no response from the maintainer.
- The report deliberately does **not** infer who the maintainer is, and minimises person-level detail.

---

## 3. Evidence register

| ID | Artifact | Key content used |
|---|---|---|
| S1 | `sources/site/index.html` | OG title "Autonomous mathematical research"; "proofs you can check in Lean"; GA4 `G-7WGT85SC13`; canvas landing page |
| S2 | `sources/site/about.html` | L7 meta "through fully autonomous research"; L35 "Our goal is fully autonomous…"; L36 "We are building…"; L37 "a proof you can check in Lean"; L48 "202 results · 10 fields"; L56 "Our GitHub workflow builds every project" |
| S3 | `sources/site/catalogue.html` | 202-result catalogue, release filter, "Verification" detail level |
| S4 | `sources/site/invitation.html` | L35 offer to "walk through the proof"; L38 "Write to us privately"; L44 "Index of names 169"; L49 "Names follow the printed credits" |
| S5 | `sources/site/contact.html` | Form posts to `docs.google.com/forms/d/e/1FAIpQLSeq…/formResponse` |
| S6 | `sources/site/robots.txt` | Blocks GPTBot/ClaudeBot/Google-Extended/CCBot/etc.; allows OAI-SearchBot/Claude-SearchBot/PerplexityBot |
| S7 | `sources/site/sitemap.xml` | 207 URLs = 5 pages + 202 `/research/<id>/` |
| S8 | `sources/site/assets/results.js` | 202 records, 10 fields, commit pin, Lean 4.33.1, origin `sotaresearch.org` |
| S9 | `sources/site/assets/papers.js` | Full published texts (1.7 MB) |
| S10 | `sources/site/assets/publication.js` | Citation template "SOTA PROJECT. <title>. <date>. Git revision <commit> · Lean declaration <name>."; build guard `test "$(git rev-parse HEAD)" = "<commit>"` |
| S11 | `sources/site/assets/visits.js` | GA4 consent mode; ads denied; GPC/DNT respected |
| S12 | `sources/site/network.txt` | WHOIS: created 2026-12-23T18:46:42Z; GoDaddy; ns59/60.domaincontrol.com; no MX; DNSSEC unsigned; TXT `hosting-site=sotaresearch-org` |
| S13 | `sources/site/MANIFEST.json` | ETags; `Last-Modified` 2026-12-25T01:01:48Z; `favicon.ico` and `/.well-known/security.txt` 404 |
| S14 | `sources/site/hosting.web.app/catalogue.html` | Byte-identical duplicate origin (`sotaresearch-org.web.app`) |
| G1 | `sources/github/repo.json` | Owner type User; created 2026-12-02T22:11:43Z; pushed 2026-12-23T21:06:57Z; `license: null`; 0 stars/forks; `has_discussions: false`; 0 subscribers |
| G2 | `sources/github/commits.json` | 15 commits; `dc2042a7` (2 Dec) → `fa9259a1` (23 Dec); withdrawal `e18ec6c6` |
| G3 | `sources/github/workflow_runs.json` | 15 runs; #15 `cancelled` at `fa9259a1`; #11 `success` at `e18ec6c6`; #12 `failure` |
| G4 | `sources/github/jobs/*.json` | Per-job conclusions, incl. group 1 cancelled 2026-12-24T08:28:57Z |
| G5 | `sources/github/logs/run-51438228280.log` | Group 1 = `problems/exact-query-all-gaps/lean/ExactGapFamilyTwo`; `BasePackG5` built in 5,096 s; orphan `lean` process terminated |
| G6 | `sources/github/workflow_file_lean.yml` | Incremental "last verified ancestor"; group recovery across pushes; 5 groups; `cancel-in-progress: false` |
| G7 | `sources/github/releases.json`, `tags.json` | `[]`, `[]` — no GitHub releases or tags |
| G8 | `sources/github/contributors.json` | 1 contributor (`continuable-intelligence`, 15 commits) |
| G9 | `sources/github/pulls.json`, `issues.json` | 0 pulls, 0 issues |
| R1 | `README.md:7-16` (clone) | Publication table 45/50/89/18; "Continuable Intelligence autonomously produces mathematical proofs" |
| R2 | `problems/*/README.md` | 202 READMEs; headings overlap but all 202 have at least one verification section: 166 "## Formal verification", 25 "## Formal scope", 18 "## Check the proof", 9 "## Files and verification"; 118 explicit "not formalized / outside the Lean project / cited, not read" boundaries |
| R3 | `problems/*/lean` | 4,232 `.lean`; 202 Lean dirs; 0 `sorry`; 0 `axiom`; 1,482 internal Lean links; 904 declaration anchors |
| R4 | `problems/*/*.pdf` | 404 PDFs; 220 `Author: SOTA PROJECT` (202 notes + 18 guides); note timestamps partition exactly by release: 45/45 first → 2026-11-26 16:00:00; 50/50 (4 Dec) + 89/89 (11 Dec) → fixed 2025-11-24 08:00:00; 10/10 (23 Dec new) → 22 Dec; 8/8 (23 Dec consolidated) → 23 Dec; 6 guides also carry the fixed 2025 stamp |
| R5 | git history | `dc2042a7` first commit (human "assembled and reviewed"); `b520eda5` 21 Dec +13; `e18ec6c6` withdrawal; `00d80073` "one or more"; `fa9259a1` +8 consolidated |
| L1 | Live badge SVG | `<title>Lean checked - failing</title>` |
| L2 | Live `/research/token-sliding-distances/` | 200; commit pin embedded; build guard; ZIP package 200; PDFs 200 under `/problems/…` |
| L3 | Live `/research/<withdrawn-slug>/` ×5 | All **404** |
| L4 | `arxiv.org/abs/2607.10629` | "Independent Set Reconfiguration via Dilworth Decompositions", Ziad Ismaili Alaoui; abstract mentions sliding token, threshold, signed |
| L5 | `api.github.com/users/continuable-intelligence` | Type User; created 2011-04-20; name "Artist 0.4"; 2 repos; 3 followers |
| L6 | Web search | No third-party coverage of `sotaresearch.org` / "Continuable Intelligence"; only the repo and unrelated AI-for-math literature |

---

## 4. Method coverage

| # | Method | Applicability | Confidence | Principal finding IDs |
|---|---|---|---|---|
| M01 | `narrative_threat_assessment` | Applied | Medium | CS01-03, CS01-13 |
| M02 | `source_credibility_evaluation` | Applied | Medium-High | CS01-04, CS01-06, CS01-10 |
| M03 | `manipulation_technique_identification` | Applied | Medium | CS01-01, CS01-05, CS01-11 |
| M04 | `prebunking_inoculation_design` | Applied (design only, not deployed) | Medium | CS01-14, CS01-15 |
| M05 | `cognitive_bias_audit` | Applied (reader-side judgment) | Medium | CS01-03, CS01-05, CS01-14 |
| M06 | `influence_operation_mapping` | Limited — **no operation detected** | Medium | CS01-12 |
| M07 | `disinformation_campaign_analysis` | Limited — claim-classification only | Medium-High | CS01-03, CS01-12 |
| M08 | `rumor_and_virality_assessment` | Applied with limited data | Low-Medium | CS01-13 |
| M09 | `epistemic_security_posture_review` | Applied | Medium | CS01-01, CS01-09, CS01-15 |
| M10 | `trust_and_credibility_modeling` | Applied | Medium-High | CS01-02, CS01-04, CS01-14 |
| M11 | `information_provenance_tracing` | Applied | High (artifact chain) / Medium (claim chain) | CS01-01, CS01-07, CS01-15 |
| M12 | `deepfake_synthetic_media_triage` | Limited — no photorealistic media | High (checks run) | CS01-07 |

---

## M01 · Narrative Threat Assessment (`cognitive_security.narrative_threat_assessment`)

**Applicability: applied.** The target carries a compact, high-salience narrative package aimed at mathematicians, AI researchers, journalists and funders.

**Narrative as object of study (not endorsed).**
- Master claim: *"Continuable Intelligence autonomously produces mathematical proofs"* (README:16) and *"through fully autonomous research"* (about.html:7), with *"Our goal is fully autonomous mathematical research"* (about.html:35).
- Scale claim: *"202 results · 10 fields"* (about.html:48), publication log 45 → 50 → 89 → 18 (README:11-14).
- Verification claim: *"a proof you can check in Lean"* (about.html:37), *"Our GitHub workflow builds every project"* (about.html:56), badge label *"Lean checked"*.
- Social claim: *"Index of names 169"* (invitation.html:44), *"Names follow the printed credits"* (invitation.html:49).
- Invitation: *"We can walk through the proof with you, adapt a statement to the form you need or formalize your own results in Lean"* (invitation.html:35).

**Audience and levers.** Primary: mathematicians named in the index and their communities (identity/recognition lever); AI-capability watchers (awe/novelty lever); journalists (conflict "AI vs mathematicians" lever); funders (momentum lever). The narrative assumes a prior belief that formal verification is a strong quality signal and that volume implies productivity.

**Techniques present.** Prestige framing (SOTA, "frontiers"), authority/social proof by association (169 cited names), bandwagon via volume and cadence, transfer from Lean/Mathlib, and one material omission (withdrawn release). Fear, scarcity, urgency, out-group threat and false dilemma are **absent** — a deliberate negative finding (see M03).

**Provenance and likely intent.** The narrative originates with the producing project itself, is published on its own domain and repository, and has no observed third-party amplification. The most parsimonious reading is **organic self-promotion of a genuine artifact**, with an autonomy claim that outruns the disclosed method. `[INF]` Alternative: a deliberate capability overclaim for funding/recruitment. The evidence does not distinguish these; the absence of hype vocabulary and the presence of explicit formal-scope hedges favour the first. `[ALT]`

**Reach.** 0 stars, 0 forks, 0 watchers, 0 issues, no social accounts, no press coverage found (L6). Sitemap is complete (207 URLs) and robots.txt invites AI *search* crawlers while blocking AI *training* crawlers — a distribution choice, not evidence of reach.

**Harm and urgency.** Harm is epistemic and reputational: a reader may over-credit 202 unvetted novelty claims, or a cited mathematician may be read as endorsing the project. No physical-safety, electoral or public-health dimension. **Harm: Low–Medium. Urgency: Low.** Confidence: **Medium** (narrative text is well evidenced; intent and reach are not).

**What this method cannot determine.** Whether the autonomy claim is true; whether any named mathematician has endorsed the project; actual audience reach.

**Next discriminating check.** Ask the maintainer for a method statement (model, human review, evaluation); monitor for the first third-party pickup and for any named mathematician's public reaction.

---

## M02 · Source Credibility Evaluation (`cognitive_security.source_credibility_evaluation`)

**Applicability: applied.** Two-axis grading, kept separate: the **letter** judges the source; the **number** judges the specific claim.

**Source-level assessment.**
- *Proximity/access:* primary producer of the corpus; maximal access to its own artifacts. `[OBS]`
- *Track record:* ~3 weeks public, 15 commits, one withdrawal handled by deletion, CI not green at the current release, no external citations or peer review. `[OBS]`
- *Motive:* reputational and possibly recruitment/funding; no funding or commercial disclosure. `[GAP]`
- *Independence:* none for its own novelty claims; the Lean kernel and Mathlib are independent *mechanical* checks of proof validity, not of statement fidelity or priority. `[OBS]`
- *Identity:* pseudonymous single-maintainer account; no legal entity; new domain. `[OBS]`

**Source-reliability letter: C ("fairly reliable")**, with strong claim-class variance: A/B for artifact facts, D for autonomy/novelty framing. Confidence: **Medium-High**.

**Claim-level matrix (the number judges *this* claim).**

| Claim | Letter | Number | Combined | Downstream bound |
|---|---|---|---|---|
| At `fa9259a1` there are 202 entries, each with README + 2 PDFs + `lean/` | B | 1 | **B1** | Usable as fact (directly verified) |
| 1,482 internal Lean links and 904 declaration anchors resolve | B | 1 | **B1** | Usable as fact (directly verified) |
| 0 `sorry` / 0 `axiom` across 4,232 Lean files | B | 1 | **B1** | Usable, with caveat that `native_decide`/`ofReduceBool` were not audited here |
| "Every project builds" / "Lean checked" | C | 3 | **C3** | Do not repeat; verify locally at the cited commit |
| "202 new results answering open questions" | C | 4 | **C4** | Treat as *claimed*; require independent priority/novelty review |
| "Fully autonomous mathematical research" | D | 4 | **D4** | Do not repeat without method disclosure; quote as the project's claim |
| "169 mathematicians indexed as credits" | B | 3 | **B3** | Count usable; completeness partial (see CS01-05) |
| Site content corresponds to the pinned commit | B | 2 | **B2** | Usable for the snapshot; re-check the pin |

**Why not A1.** A1 requires genuine independent confirmation. The only independent confirmations here are mechanical (link/declaration resolution, `sorry` scan); the novelty, autonomy and completeness claims are self-asserted. Repetition of the project's own text on its own two origins is **not** independent confirmation. `[OBS]`

**Alternatives.** A new research project with a real artifact can legitimately have no track record; the low letter reflects *absence of evidence*, not evidence of unreliability. `[ALT]`

**Next check.** Third-party mathematical review of 3–5 results, including one "answers X's question" claim; a statement-fidelity audit of one Lean theorem against its source paper.

---

## M03 · Manipulation Technique Identification (`cognitive_security.manipulation_technique_identification`)

**Applicability: applied.** Technique-by-technique, with the passage that instantiates it. Manipulation is defined by *method* (bypassing rational agency), not by whether the conclusion is contested.

| Technique (taxonomy) | Passage / artifact | Targeted vulnerability | Potency | Confidence |
|---|---|---|---|---|
| Glittering generality / unexplained brand token | "SOTA RESEARCH"; "advance the frontiers of mathematics" (S2:36). "SOTA" is **never expanded**; "state of the art" occurs 0 times on the site | Prestige heuristic; connotation of top-tier status without a falsifiable claim | Low | High (absence of expansion verified) |
| Authority + social proof by association | "Index of names 169", incl. "T. Tao 3", "E. H. Lieb 1" (S4) | Authority heuristic; readers may read cited authors as endorsers | Medium | Medium (the page does say "Names follow the printed credits") |
| Transfer | Lean/Mathlib/GitHub badge framing: "proof you can check in Lean" (S2:37); badge "Lean checked" | Credibility transfer from a high-trust technical ecosystem to the project's novelty claims | Medium | High |
| Bandwagon / volume heuristic | "202 results · 10 fields" (S2:48); "+89" in one week (README:13) | Volume-as-quality; consensus-by-numbers | Medium | High |
| Card stacking / selective omission | Publication log lists 4 releases and omits the 21 Dec 13-result release (README:11-14; S2) | Omission neglect; readers cannot see the withdrawal | Medium | High (observable); intent unknown |
| Reciprocity / commitment | "We can walk through the proof with you… or formalize your own results" (S4:35) | Reciprocity and consistency; invitation to co-invest | Low | High (transparent, legitimate scholarly outreach) |
| Scarcity / urgency | **Absent.** No deadline, no "limited", no "act now"; cadence only ("weekly") | — | — | High (negative finding) |
| Fear appeal / out-group threat / name-calling / false dilemma | **Absent** | — | — | High (negative finding) |
| Testimonial / plain folks | **Absent.** No quoted endorsements, no founder persona | — | — | High (negative finding) |
| Astroturfing / firehose repetition | **Absent.** One account, one origin, no repetition network | — | — | Medium (public surface only) |

**Synthesis.** There is **no coherent manipulation strategy**: the technique set is the ordinary prestige grammar of research marketing, plus one material omission. The strongest single item is card stacking (withdrawn release invisible). The strongest *counter*-indicator is the corpus's sober, hedged language: "unprecedented", "breakthrough", "to our knowledge" = **0** occurrences; READMEs say "a precise form, stated by us" and even "which it does not answer" (kuramoto README). `[OBS]`

**Weakest evidence link.** Intent behind the omitted release. The content was consolidated and one item superseded, which is a benign explanation. `[ALT]`

**Next check.** Compare the withdrawn PDFs (available at `b520eda5`) with the consolidated versions for changed constants/statements; ask for a public changelog.

---

## M04 · Prebunking & Inoculation Design (`cognitive_security.prebunking_inoculation_design`)

**Applicability: applied (design only; not deployed or tested).** Audience: mathematicians, journalists and citing scholars encountering the site or a citation to it. Format: short, technique-based, worked examples.

**Inoculation module (warning → weakened dose → refutation → call to action).**

1. **"Autonomy" is not a verification result.**
 *Warning:* a claim that a system "autonomously produces proofs" tells you nothing about who posed the problem, who checked the statement, or who assembled the release.
 *Weakened dose:* "An AI wrote this proof" — plausible and impressive, but ambiguous between generation, assembly and review.
 *Refutation:* generation, formalisation and editorial assembly are different labour claims; the project's own first README said humans "assembled and reviewed" the first 45 results, and that sentence later disappeared.
 *CTA:* before repeating "fully autonomous", ask for the method statement and quote the claim as the project's claim.

2. **"Lean checked" is not "your theorem is formalised".**
 *Warning:* a kernel checks a proof of a *formal statement*; it does not check that the formal statement matches the informal claim, the source paper, or the priority claim.
 *Weakened dose:* a theorem named `main` compiles, therefore the paper's theorem is true.
 *Refutation:* statement fidelity is a separate audit; the project itself marks 118 READMEs with "not formalized / outside the Lean project / cited, not read" boundaries — read them.
 *CTA:* open the "Formal scope" section and the cited declaration before citing the result.

3. **Volume and speed are not quality signals.**
 *Warning:* "202 results in four weeks" is a production statistic; review depth is the missing variable.
 *Weakened dose:* a long catalogue with a weekly cadence looks like a healthy research programme.
 *Refutation:* the 21 Dec release was withdrawn after publication; the current 202-result release has no green CI run at its commit; one build group was terminated after 5 h 50 min.
 *CTA:* check the CI run at the cited commit, not the badge alone.

4. **Commit pinning is your best defence — use it.**
 *Warning:* a live site can change under a citation; a commit cannot.
 *Weakened dose:* citing the project URL is enough.
 *Refutation:* the project itself provides a commit-pinned citation and a `git rev-parse HEAD` build guard; use them.
 *CTA:* cite `SOTA PROJECT, <title>, Git revision <sha>`, clone, run the guard, `lake build`.

5. **Absence of a release row is not evidence it never existed.**
 *Warning:* withdrawals can be silent; a deleted result leaves a 404, not a tombstone.
 *Weakened dose:* the publication log looks complete (45/50/89/18 = 202).
 *Refutation:* the 21 Dec 13-result release existed (`b520eda5`) and was deleted (`e18ec6c6`); five tested withdrawn URLs 404.
 *CTA:* run `git log` on the README and on `problems/` before treating the catalogue as complete.

6. **Prestige by association is not endorsement.**
 *Warning:* an "index of names" can be read as a collaborator or endorser list.
 *Weakened dose:* "169 mathematicians" beside a catalogue looks like a community.
 *Refutation:* the page says "Names follow the printed credits" — these are cited authors; one credited source author (Z. Ismaili Alaoui) is not even in the index.
 *CTA:* check whether a name appears as a citation, and ask the person before treating the listing as support.

**Efficacy-check items (untested; for a future evaluation).**
- Recognition: "Here are two claims — 'the Lean kernel checked this proof' and 'this Lean theorem matches the paper's theorem'. Which one does the badge establish?" (target: the first, not the second)
- Recognition: "A catalogue shows 45/50/89/18 = 202. What is missing from that arithmetic?" (target: the withdrawn 13)
- Attitudinal: "How confident are you that 'fully autonomous' has been demonstrated?" (target: decrease)
- Behavioural: "Would you cite a result without opening its Formal scope section?" (target: no)

**Dose calibration.** Examples are kept generic and non-persuasive; no fabricated quotes and no vivid "AI takeover" framing, to avoid modelling the technique being refuted. Backlash risk: audiences sympathetic to AI may read the module as motivated scepticism; hence the explicit positive findings (link integrity, zero `sorry`) are included.

**Confidence: Medium.** The techniques and audience are evidenced; resistance transfer is untested. **Next check:** pilot the efficacy-check items with a reader sample.

---

## M05 · Cognitive Bias Audit (`cognitive_security.cognitive_bias_audit`)

**Applicability: applied to the reader-side credibility judgment** (as assigned), with a self-audit at the end. The unit of analysis is the inferential path a reader takes from "202 results, Lean, 169 names" to "trustworthy new mathematics".

| Bias | Trigger text / artifact | Distortion mechanism | Magnitude | Debiasing action |
|---|---|---|---|---|
| **Automation bias / automation trust** | "fully autonomous" (S2:7,35); "autonomously produces" (R1:16) | Equates machine generation with reliability; suppresses scrutiny of method and error rates | **High** | Ask for the human/AI division of labour and an error/withdrawal rate; read the Formal scope |
| **Authority / "Lean halo"** | "proof you can check in Lean" (S2:37); badge "Lean checked" | Kernel validity is over-generalised to statement fidelity, novelty and priority | **High** | Separate three claims: proof valid / statement faithful / result new; audit each |
| **Omission neglect / survivorship** | Publication log 45/50/89/18; withdrawn row absent; 404s | Reader treats the visible catalogue as the complete record | **High** | Run `git log`; check for 404s and missing release rows |
| **Prestige by association** | 169 names incl. Tao, Lieb (S4) | Cited-author prestige transfers to the project without endorsement | Medium-High | Verify the name is a citation; ask before treating it as support |
| **Bandwagon / social proof** | "202 results · 10 fields"; "+89" in a week (S2:48, README:13) | Volume and cadence read as community validation | Medium | Compare against review depth and external citations (0) |
| **Anchoring** | "202" appears on the landing page, About and catalogue | First number anchors quality judgments | Medium | Anchor instead on the single result you intend to use |
| **Confirmation bias (both directions)** | AI-enthusiast and AI-sceptic audiences | Each side selects confirming evidence (Lean artifacts vs red badge) | Medium | Apply Analysis of Competing Hypotheses to both signals |
| **Satisficing** | Catalogue summaries; "Compact/Summary" detail levels | Reader stops at the summary and never opens the formal scope | High | Require one primary-artifact check before citing |
| **Availability** | Dramatic "AI does maths" frame | Vividness substitutes for base rates (most new claims are unvetted) | Medium | Use the base rate: new, unreviewed corpora are usually partly wrong |

**Aggregate bias load: High** for a reader who stops at the landing page; **Medium** for one who opens a result and runs the build. The single most important debiasing step is **opening the Formal scope section**, because it converts an unbounded trust claim into a bounded one.

**Self-audit (limits of this report).** I read the git history, so the withdrawal is *available* to me in a way it is not to a casual reader — an availability asymmetry that could overstate the salience of CS01-01. I looked for manipulation, so confirmation bias could inflate M03; the explicit negative findings and the benign consolidation explanation are the counterweight. I did not verify the mathematics, so I cannot say the results are correct or incorrect — only that the verification *apparatus* is unusually strong. `[GAP]`

**Confidence: Medium** (bias triggers are evidenced; actual reader effects are not measured). **Next check:** test whether opening the Formal scope section changes citation behaviour.

---

## M06 · Influence Operation Mapping (`cognitive_security.influence_operation_mapping`)

**Applicability: limited — no operation detected.** The ABCD decomposition is reported so that the negative finding is auditable.

| Dimension | Observation | Evidence | Coordination signal? |
|---|---|---|---|
| **Actors** | One GitHub User account (id 741586; created 2011-04-20; display name "Artist 0.4"; 2 repos; 3 followers); one domain; one Google Form; no linked social accounts | G1, L5, S5 | None observed |
| **Behaviors** | Weekly publication cadence; self-linking; CI repair commits; one withdrawal | G2, G3 | Cadence is editorial, not amplification |
| **Content** | 202 templated entries, 10 fields, consistent style, hedged claims, formal artifacts | R2, R3 | Template reuse is a production method, not sock-puppetry |
| **Distribution** | Own site (Firebase Hosting, duplicate `.web.app` origin), GitHub, complete sitemap, robots allowing AI search bots; no press, no social, 0 engagement | S6, S7, S14, G1, L6 | No seeding/amplification layer observed |

**Attribution.** No actor network, no coordinated inauthentic behaviour, no infrastructure overlap, no timing synchronisation, no bot signatures. The single-account, single-origin pattern is the *opposite* of a distributed influence operation. **Confidence: Medium** (public surface only; no platform telemetry).

**Indicators that would change this assessment.** Multiple accounts posting identical text; sudden engagement spikes with bot-signature accounts; paid promotion; fabricated endorsements; impersonation of institutions or named mathematicians; sock-puppet issues/PRs; a network of clone domains.

**Defensive recommendation.** None required beyond ordinary source-checking. Do **not** characterise this as an influence operation on current evidence; doing so would itself be an information hazard. **Next check:** monitor for the indicators listed above.

---

## M07 · Disinformation Campaign Analysis (`cognitive_security.disinformation_campaign_analysis`)

**Applicability: limited.** There is no campaign to decompose. The useful application is **claim classification**, which prevents both false accusation and uncritical amplification.

| Class | Items | Evidence | Confidence |
|---|---|---|---|
| **Verified artifact facts** | 202 entries; 202 Lean dirs; 4,232 files; 0 `sorry`/`axiom`; 1,482 links resolve; 904 declaration anchors resolve; PDFs serve | R3, R4, L2 | High |
| **Unverified novelty/priority** | "202 new results"; "answers the question of X"; priority over the cited literature | R2; no peer review; 0 external citations | High that it is unverified |
| **Unsubstantiated framing** | "fully autonomous mathematical research"; "autonomously produces"; no model/method/oversight disclosure | S2, R1; first README credits human assembly/review | Medium-High |
| **Material omission** | 21 Dec 13-result release absent from the public log; 404s; no errata | R5, L3 | High |
| **Verified positive controls** | Commit-pinned citations; `git rev-parse HEAD` guard; formal-scope boundaries; "precise form stated by us" hedges | S10, R2 | High |

**Narrative hierarchy (counterfactual, for completeness).** If this were a campaign, the master frame would be "AI has surpassed human mathematicians", supported by volume ("202 in four weeks"), formal-verification halo ("Lean checked"), and prestige ("169 mathematicians"). The observed artifacts are consistent with that frame but **do not establish** coordination, intent to deceive, or a campaign structure. `[INF]`

**TTP inventory (DISARM-style), with observed/not-observed status.** Observed: "Develop content" (research notes), "Establish assets" (domain, repo), "Maximise exposure to Legitimate Media" (sitemap, AI-search-friendly robots) — all ordinary publishing. **Not observed:** fake personas, sock puppets, coordinated amplification, hashtag hijacking, impersonation, fabricated experts, astroturfing, brigading, platform manipulation.

**Verdict.** On available evidence this is **not a disinformation campaign**. It is a genuine research artifact with marketing language, an unsubstantiated autonomy claim, and weak withdrawal disclosure. Conflating those with disinformation would be an unfounded accusation. **Confidence: Medium-High.**

**Alternatives.** (a) Honest overclaiming by an early-stage project; (b) deliberate capability marketing for funding/recruitment; (c) a research project whose disclosure norms lag its production speed. The evidence favours (a)/(c); it cannot exclude (b). `[ALT]`

**Next check:** look for coordination signals before any campaign characterisation; request the withdrawal rationale.

---

## M08 · Rumor & Virality Assessment (`cognitive_security.rumor_and_virality_assessment`)

**Applicability: applied with limited data.** No social telemetry; scoring is of *potential*, plus an observed-spread estimate from public signals.

| Factor | Rating | Evidence |
|---|---|---|
| Emotional valence/intensity | High | Awe ("fully autonomous") + threat to mathematical labour; AI-tribal resonance |
| Ambiguity | High | "Fully autonomous", "results", "new" are all undefined; invites projection from both AI-enthusiasts and sceptics |
| Moral-outrage load | Medium | Credit appropriation from cited authors; "AI replaces mathematicians" frame |
| Novelty | Very high | 202 results in 26 days is schema-violating |
| Narrative fit | High | Slots into the existing AI-capability-race frame and the formal-verification frame |
| Network amplification potential | Low (artifact) | No hashtags, no social accounts, no share buttons beyond copy-link; complete sitemap and AI-search-friendly robots help discovery, not virality |
| Audience resonance | High in AI/media; Medium in mathematics | Named-author index gives mathematicians a personal hook |

**Composite: High potential / Low observed.** Observed: 0 stars, 0 forks, 0 watchers, 0 issues, no press coverage found, no social accounts. The claim is **dormant**, not spreading.

**Trajectory.** Slow-seeding; trigger-sensitive. Plausible triggers: pickup by an AI-news aggregator, a named mathematician publicly reacting, or a journalist noticing the "169 names" page. Decay: low once the "no peer review" objection surfaces, unless a strong result is independently verified.

**Amplifier archetypes.** AI-news aggregators and newsletters; AI-capability commentators (both enthusiastic and sceptical); science journalists; mathematical-Twitter/Bluesky reviewers. No bot or coordinated network observed.

**Counter-windows.** (1) Before first mainstream pickup: prebunk the autonomy/verification conflation. (2) At first pickup: supply the commit-pinned verification path and the withdrawal history. (3) After a named mathematician reacts: avoid amplification; correct specific misreadings.

**Caveats.** No platform telemetry; "no coverage" is a search observation, not proof of absence; virality potential is not truth value.

**Confidence: Low-Medium.** **Next check:** monitor the three trigger classes (AI-news aggregators, citation indexes, named-mathematician reactions).

---

## M09 · Epistemic Security Posture Review (`cognitive_security.epistemic_security_posture_review`)

**Applicability: applied.** Unit of analysis: the project's knowledge-formation and correction process, not any individual's beliefs.

| Dimension | Score (1–5) | Evidence | Gap |
|---|---|---|---|
| Source diversity (validation) | **2** | Single pipeline, single maintainer, single repo; no external review, no issues/discussions, no independent replication. *Input* diversity is high (269 arXiv + 37 DOI + HAL/Zenodo/repository links), but inputs are not validators | No independent check of novelty or statement fidelity |
| Analytic culture / licensed challenge | **2** | CI is the only challenger; 0 issues, 0 discussions, no comments; no reviewer names | No external dissent channel with a track record |
| Feedback integrity | **3** | Withdrawal + consolidation + CI repair commits + explicit formal-scope boundaries + errata awareness when citing others ("Parobek's withdrawn manuscript") | Silent log edit; 404s; no errata page; no reason given |
| Adversarial awareness | **3** | Robots policy for AI crawlers; consent-mode analytics; HSTS/nosniff/referrer-policy; commit pinning; pinned Lean/Mathlib | No threat model, no `security.txt`, no disclosure policy, no DNSSEC, no CSP |
| Personnel/training | **unrated** | No humans disclosed | Cannot assess |
| Boundary management | **4** | 118 READMEs state what is "not formalized / outside the Lean project / cited, not read"; formal-scope tables; "precise form, stated by us"; pinned toolchain; reproducible commands | Boundary is per-result, not summarised at catalogue level |

**Ranked attack surfaces.**
1. **Silent withdrawal / citation rot** (high): a cited result can vanish to a 404 with no notice; an adversary or an honest error can both exploit this.
2. **Verification-claim mismatch** (high): badge/CI vs "builds every project"; a critic can show the badge is red, and a supporter can show 4/5 groups green — both are right, which is worse than a clear status.
3. **Identity/legal opacity** (high): no accountable entity, no licence, no funding; a domain/account compromise would be hard to attribute or remedy.
4. **Statement-fidelity gap** (medium): Lean validates proofs of formal statements; no independent audit ties each formal statement to the informal claim and the source paper.
5. **Prestige-index misread** (medium): the 169-name page can be read as endorsement.
6. **Single-maintainer bus factor / account takeover** (medium): a renamed personal account with 2FA unknown; commit pinning protects artifacts, not the live site.
7. **DNS/domain risk** (medium-low): new domain, GoDaddy, **DNSSEC unsigned**; site integrity depends on registrar/account security.

**Remediation roadmap (structural, in order).**
- Publish an **errata/withdrawal page** with date, reason, and redirect/tombstone for every withdrawn result (low complexity, high gain).
- Display **CI status at the pinned commit** on the site, including the exact run ID and any incomplete group (low complexity, high gain).
- Add **LICENSE**, **CITATION.cff**, **SECURITY.md**, and a **method/oversight statement** (low complexity, high gain).
- Publish a **statement-fidelity note** per result: which informal claim maps to which declaration, and what is not formalised (medium complexity, high gain).
- Add a **non-endorsement disclaimer** to the names index (low complexity, medium gain).
- Enable **DNSSEC**, add a **CSP**, and document **account security** (medium complexity, medium gain).

**Confidence: Medium.** The architecture is observable; internal process is not. **Next check:** verify whether an errata page, method statement and CI-status display are added after this audit.

---

## M10 · Trust & Credibility Modeling (`cognitive_security.trust_and_credibility_modeling`)

**Applicability: applied.** Trust is modelled on three independent components — competence, benevolence, integrity — and on directional transfer.

| Actor / anchor | Competence | Benevolence | Integrity | Evidence |
|---|---|---|---|---|
| **SOTA PROJECT / Continuable Intelligence** | High for artifact production (202 entries, Lean projects); unknown for novelty/priority | Unknown (no entity, no funding, no contact person) | Mixed: strong artifact transparency (commit pins, formal scope) vs silent withdrawal and undisclosed method | G1, R1–R4, S2, S10 |
| **Lean kernel / Mathlib** | Very high (mechanical) | N/A | Very high within scope | R3, G6 |
| **Cited authors (169 names)** | High in their own domains | N/A | High, but **no relationship to this project** | S4, L4 |
| **GitHub / Google infrastructure** | High | N/A | High, but third-party dependencies | S5, S11, S12 |
| **The reader's community** | Variable | N/A | The real validator | — |

**Trust-transfer map (directional).**
- *Cited authors → project*: weak, unidirectional, **not endorsement**. The index says "Names follow the printed credits", but there is no explicit "these people have not endorsed this work" statement. This is the most exploitable transfer pathway.
- *Lean/Mathlib → project*: strong technical transfer, but **scope-limited** (proof validity, not statement fidelity/novelty).
- *"SOTA RESEARCH" name → institutional authority*: a brand token that mimics a research institute without asserting one; no expansion of "SOTA" anywhere.
- *Commit pinning → reproducibility*: strong and genuine; the best trust signal in the system.
- *Google Form → benevolence*: weak; opaque handling, no privacy notice, no response commitment.

**Exploitation vectors (feasibility × impact).**

| Vector | Feasibility | Impact | Evidence |
|---|---|---|---|
| Credential mimicry (org-like name/domain) | Medium | Medium | "SOTA RESEARCH", new `.org`, no entity |
| Authority cascade (famous citations → project credibility) | High | Medium | 169-name index incl. Tao/Lieb |
| Integrity theatre (transparency artifacts while withholding identity/withdrawal) | Medium | High | Commit pins + silent withdrawal |
| Competence–benevolence split (accurate artifacts → trust in novelty claims) | High | High | Lean artifacts + unverified "202 new results" |
| Parasocial trust manufacture | **Low/absent** | — | No founder persona, no social accounts |
| Institutional spoofing | Low | — | No claim of university/institute affiliation |

**Hardening.** Non-endorsement disclaimer; errata page; CI status display; licence/CITATION.cff; named accountable contact; DOI/Zenodo archive for each release; DNSSEC; disclosure policy. Structural fixes matter more than reader education.

**Confidence: Medium-High** for the observed signals; **Medium** for the benevolence/integrity ratings, which rest on absence of disclosure. **Next check:** re-rate integrity after an errata page and a method statement exist.

---

## M11 · Information Provenance Tracing (`cognitive_security.information_provenance_tracing`)

**Applicability: applied.** Two chains: the **artifact chain** (site → commit → README → Lean → CI → PDF) and the **claim chain** (novelty, autonomy, priority).

**Artifact chain (verified primary source).**

| Link | Artifact | Verification | Mutation |
|---|---|---|---|
| 1 | Site record `token-sliding-distances` | `results.js` pins `fa9259a1`; live page embeds the same SHA | None observed |
| 2 | `README.md` for the result | Claim + "Source paper, Lemma 8 and §5" + Lean links | None observed |
| 3 | Lean file `…/Shortest/CompleteHalfGraphShortest.lean#L31` | Theorem `halfGraph_exact_shortest_interval_word` matches the README's exact-shortest-route claim; `ExampleH5.lean#L134` proves distance nine | None observed |
| 4 | CI | Run 51438228280: groups 2–5 success; group 1 (`ExactGapFamilyTwo`) cancelled after 5 h 50 min | **Status mutation**: "builds every project" → incomplete |
| 5 | PDF | `GUIDE.pdf` 200; note PDF 200; LaTeX-produced, vector-only | Metadata date anomalies (CS01-07) |
| 6 | Cited source | arXiv 2607.10629 = "Independent Set Reconfiguration via Dilworth Decompositions", Z. Ismaili Alaoui; abstract mentions sliding token/threshold/signed | Citation resolves; statement-level match not audited |

**Internal link integrity (strong positive).** 1,482 Lean links, **0 broken**; 904 declaration anchors, **all 904** resolve to a line containing the named declaration. 202/202 Lean dirs; 0 `sorry`; 0 `axiom`. This is the strongest part of the chain and should be credited.

**Claim chain (self-asserted).**

| Claim | Earliest recoverable instance | Chain | Verdict |
|---|---|---|---|
| "45 results in a single 24-hour session" | `dc2042a7` README (2 Dec) | PDFs dated 26 Nov 2026 for exactly the 45 first-release dirs | Corroborated in date, not in method |
| "Every result obtained autonomously" | `99d5fe0` README (5 Dec) | No method disclosure; first README says "we assembled and reviewed" | **Contradicted in part** |
| "Each entry … checked by the Lean kernel" | `99d5fe0` → `13e636e` | Removed at `00d8007` (23 Dec), replaced by "one or more standalone Lean projects" | **Softened after withdrawal** |
| "202 results" | `fa9259a1` | 45+50+89+18 = 202; 21 Dec 13 removed | Arithmetically consistent; history omitted |
| "Fully autonomous" | Site meta (current) | No model/method statement | **Unverified** |

**Mutation log (README claim language).**
- `dc2042a7`: "We assembled and reviewed **45 mathematical results** in a single 24-hour research session with Continuable Intelligence"; the badge URL points at a different account name (since renamed to the current login).
- `99d5fe0`: "Every result in this collection was obtained autonomously by Continuable Intelligence" + "checked by the Lean kernel".
- `13e636e`: "Continuable Intelligence autonomously produces mathematical proofs" + "independent Lean proofs of previously stated results" + "checked by the Lean kernel".
- `00d8007` (after withdrawal): "one or more standalone Lean projects" — the kernel-check phrase is dropped.
- `fa9259a1`: same as `00d8007`.

**Origin verdict.** For **artifact existence and internal consistency**: verified primary source (high confidence). For **novelty/priority**: self-asserted, unverified (low confidence). For **autonomy**: self-asserted and partly contradicted by the project's own earliest text (medium confidence that the framing overstates). The earliest recoverable instance of the first 45 results is the 26 Nov 2026 PDF set, **before** the public repository (created 2 Dec 2026) — the repo is a publication snapshot, not the origin of the work.

**Weakest link.** The jump from "Lean proves the formal statement" to "the paper's theorem is new and true". No independent statement-fidelity or priority check exists in the evidence.

**Next check.** Diff one withdrawn PDF against its consolidated replacement; audit one Lean theorem against the cited paper's theorem statement; check the 26 Nov PDFs for pre-repo provenance.

---

## M12 · Deepfake & Synthetic Media Triage (`cognitive_security.deepfake_synthetic_media_triage`)

**Applicability: limited.** The corpus contains **no photorealistic media**: 404 PDFs (all LaTeX-typeset, vector-only — `pdfimages` lists zero raster images in the samples), 1 SVG (`ring.svg`), 1 PNG (`sota-ring.png`, a graphic of a particle ring), 0 photos, 0 video, 0 audio. The relevant authenticity question is therefore **document/authorship provenance**, not face/voice synthesis.

**Checks completed.**
- **Producer/creator consistency:** 202 notes `pdfTeX-1.40.26`; 202 guides `xdvipdfmx (20240305)`; all `Creator: LaTeX with hyperref`. No mixed/unknown producers.
- **Fonts:** embedded and subsetted (`LMRoman…`, Type 1, `emb yes`), consistent with LaTeX.
- **Active content:** `JavaScript: no`, `Form: none`, `Encrypted: no` across the sample; no XMP metadata stream in the sample.
- **Images:** none (vector figures only).
- **Author field:** `Author: SOTA PROJECT` on 220/404 PDFs; the 202 guides mostly omit Author.
- **Timestamps:** the creation timestamps **partition the corpus exactly by release**: 45/45 first-release notes `Thu Nov 26 16:00:00 2026 PST`; 50/50 (4 Dec) and 89/89 (11 Dec) notes plus 6 guides share the fixed stamp `Mon Nov 24 08:00:00 2025 PST`; 10/10 (23 Dec new) notes were built 22 Dec 2026; 8/8 (23 Dec consolidated) notes were built 23 Dec 2026. The fixed 2025 stamp is a build-template artifact: wrong in absolute terms, but *release-discriminating*, which corroborates the chronology rather than undermining it.
- **C2PA/Content Credentials:** absent (expected for LaTeX PDFs; absence is not evidence of manipulation).

**Contextual plausibility.** The timestamp partition matches the release log exactly (45/45, 50/50, 89/89, 10/10, 8/8), which **corroborates** the 27 Nov release and shows the corpus predates the public repo. The fixed 2025-11-24 stamp on 139 notes (the 4 Dec + 11 Dec releases) plus 6 guides is **inconsistent in absolute terms**; the most likely explanation is a deterministic build template/fixed date (`[ALT]`), not fabrication. It does mean PDF metadata cannot be used to date or authenticate a note.

**Rating: No concerns observed** for synthetic media (high confidence in the checks run). **One explained metadata anomaly** (low severity, high confidence in the observation, medium confidence in the benign explanation). **This is a triage, not forensics**; absence of anomalies does not establish authenticity, and text-level synthetic authorship is in fact the project's premise, not a defect.

**Escalation.** Not warranted for media forensics. If a PDF's date or authorship is used as evidence in a priority dispute, escalate to a document examiner and use the git commit/PDF content, not metadata. **Next check:** inspect the LaTeX build template for a fixed date/`SOURCE_DATE_EPOCH`.

---

## 5. Cross-method synthesis: the trust architecture

The project's trust architecture is **verification-forward and identity-light**. Its strongest signals are mechanical and reproducible: a pinned commit, a `git rev-parse HEAD` guard, 1,482 resolving Lean links, 904 resolving declaration anchors, 0 `sorry`/`axiom`, per-result formal-scope tables, and 118 explicit statements of what is *not* formalised. Its weakest signals are institutional: no entity, no named humans, no licence, no funding, no errata page, no independent review, a red badge, and a silent withdrawal.

That combination produces a specific failure mode: **a reader who does the technical check gets a well-bounded, genuinely checkable artifact; a reader who does the social check gets an unaccountable brand.** The prebunking module is designed to move readers from the second path to the first.

**What is genuinely strong (credit where due).** Link/declaration integrity; formal-scope honesty; commit-pinned citations; reproducible build commands; sober language; explicit "precise form, stated by us" hedges; consolidation of withdrawn work into stronger studies rather than silent discard; robots/consent/security-header hygiene.

**What is genuinely weak.** Withdrawal disclosure and citation durability; CI status vs verification claim; autonomy/method disclosure; identity/legal accountability; licence/citation metadata; external validation.

---

## 6. Findings

| ID | Finding | Severity | Confidence | Methods | Evidence |
|---|---|---|---|---|---|
| **CS01-01** | The 21 Dec 2026 release (13 results, 197 total) was withdrawn by deletion: the publication-log row was removed, the site shows only 4 releases, and 5/5 tested withdrawn result URLs return 404 with no tombstone, redirect or errata. Content was largely preserved: 5 of 13 republished under the same id, 7 absorbed into 3 consolidated studies (12/13 accounted for), and the remaining 4×4 Parrott example appears superseded by a stronger least-size-three theorem [INF], so the defect is disclosure/citation durability, not demonstrated falsification. | **High** | High (observations); Medium (intent) | M01, M03, M07, M09, M11 | R5 (`b520eda5`, `e18ec6c6`), R1:11-14, S2, L3 |
| **CS01-02** | Verification claim vs observable CI: the README badge renders **"Lean checked - failing"**; run 51438228280 at `fa9259a1` is **cancelled**, with group 1 (`ExactGapFamilyTwo`) terminated after 5 h 50 min while a `lean` process ran. The site says "Our GitHub workflow builds every project" — at the pinned commit it did not. 4/5 groups succeeded. | **High** | High | M02, M09, M10, M11 | L1, G3, G4, G5, S2:56 |
| **CS01-03** | Autonomy claim outruns disclosure: "fully autonomous" / "autonomously produces" is asserted in present tense, but the five snapshot pages never say "AI/LLM/model/agent" (0 occurrences), no method or oversight statement exists, and the first public README said humans "assembled and reviewed" the first 45 results — a sentence later removed. | **High** | Medium-High | M01, M03, M05, M07, M10, M11 | S2:7,35; S1 OG; R1:16; R5 (`dc2042a7`, `99d5fe0`) |
| **CS01-04** | Identity opacity: no legal entity, named humans, funding, licence, `CITATION.cff`, `SECURITY.md` or `security.txt`; GitHub owner is a **User** account (created 2011-04-20, display name "Artist 0.4", 2 repos, 3 followers); domain created **2026-12-23**, no MX, DNSSEC unsigned; contact is a Google Form. Pseudonymity is legitimate; this is a trust-calibration finding, not evidence of deception. | **High** | High (observations); Medium (implications) | M02, M09, M10 | G1, L5, S5, S12, S13; `ls -a` root |
| **CS01-05** | The 169-name index is a partial credit index, not an endorsement list: "Names follow the printed credits" but there is no non-endorsement disclaimer; at least one credited source author (Z. Ismaili Alaoui, cited in 2 READMEs) is absent from the index; 2 indexed surnames (Bournez, Branicky) do not appear in any README (likely PDF-only credits). | **Medium** | Medium-High | M03, M05, M10 | S4:44,49; L4; README greps |
| **CS01-06** | No external corroboration or durable release artifacts: 0 stars/forks/watchers, 0 issues, 0 discussions, no press coverage found, no GitHub releases or tags, no DOI/Zenodo archive. Citation is possible only by commit SHA. | **Medium** | High (observed); Medium ("no coverage") | M02, M07, M08, M10 | G1, G7, G9, L6 |
| **CS01-07** | PDF metadata is templated but release-discriminating: 145/404 PDFs (139 notes — exactly the 50 4-Dec + 89 11-Dec notes — plus 6 guides) share the fixed timestamp **2025-11-24 08:00:00**; the 45 first-release notes share **2026-11-26 16:00:00**; the 10 new and 8 consolidated 23-Dec notes carry 22/23 Dec build times. 220/404 PDFs carry `Author: SOTA PROJECT` (202 notes + 18 guides); no C2PA. The absolute dates are wrong for 139 notes, but the partition matches the release log exactly — consistent with a deterministic build template, not fabrication. | **Low** | High (observation); Medium (explanation) | M11, M12 | R4 (pdfinfo tallies) |
| **CS01-08** | Canonical-origin mismatch: the pinned README links to `https://sotaresearch-org.web.app/catalogue.html`, while the site's canonical is `https://sotaresearch.org` and `results.js` records `origin: https://sotaresearch.org`; both origins serve byte-identical catalogue HTML. | **Low** | High | M10, M11 | R1; S8; S14 |
| **CS01-09** | Corrigibility channels are thin: no errata/changelog page, no `security.txt`, no disclosure policy; the only private channel is a Google Form with no stated handling or response commitment; GitHub Issues are enabled but 0 issues; Discussions disabled. | **Medium** | High | M09, M10 | S5, S13, G1, G9 |
| **CS01-10** | **Positive:** artifact-level integrity is unusually strong — 1,482 Lean links, 0 broken; 904/904 declaration anchors resolve; 202/202 Lean dirs; 4,232 `.lean`; 0 `sorry`; 0 `axiom`; 118 READMEs state formal boundaries; commit-pinned citations and a `git rev-parse HEAD` build guard. | **Info** | High | M02, M10, M11 | R2, R3, S10, L2 |
| **CS01-11** | **Positive (mitigating):** the corpus avoids hype vocabulary — "unprecedented", "breakthrough", "to our knowledge" = 0 occurrences; READMEs hedge ("a precise form, stated by us"; "which it does not answer"). This argues against manipulative intent. | **Info** | High | M01, M03, M07 | R2 greps |
| **CS01-12** | **No evidence of an influence operation or disinformation campaign:** one account, one domain, no sock puppets, no synchronized amplification, no bot signals, no social accounts, 0 engagement. Any such characterisation would be an unfounded accusation on current evidence. | **Info** | Medium | M06, M07 | G1, G8, G9, L6 |
| **CS01-13** | Virality: the "fully autonomous AI produced 202 results in four weeks" claim scores **High potential / Low observed**; it is dormant, trigger-sensitive, and most likely to spread via AI-news aggregators or a named mathematician's reaction. Harm is epistemic, not physical. | **Medium** | Low-Medium | M01, M08 | S2, R1, G1, L6 |
| **CS01-14** | "Lean halo" / statement-fidelity gap: kernel checking validates proofs of formal statements, not the fidelity of those statements to the informal claim, the cited paper, or priority. The project mitigates this well per-result (formal-scope sections) but provides no independent statement-fidelity audit or catalogue-level summary. | **Medium** | High | M04, M05, M10 | S2:37, R2, R3 |
| **CS01-15** | Publication precedes verification: release commits are pushed while CI is still running; the 21 Dec release was public ~2 h 46 min before its first green run, and was withdrawn ~2 h 50 min after it (5 h 36 min public in total); the current 202-result release has **no green run at its commit** (last success: run 50964215943 on `e18ec6c6`, 184 results). | **Medium** | High | M09, M11 | G3, G4, G5 |

---

## 7. Gaps and prioritized next checks

| Priority | Gap | Discriminating check |
|---|---|---|
| 1 | Withdrawal reason unknown | Diff the withdrawn PDFs at `b520eda5` against the consolidated studies; ask the maintainer for a public changelog |
| 2 | Autonomy/method undisclosed | Request a method statement: model, human review, error rate, evaluation protocol |
| 3 | "Every project builds" not true at HEAD | Re-run CI with `scope=all` at `fa9259a1`, or build `ExactGapFamilyTwo` locally with a longer timeout |
| 4 | Statement fidelity unverified | Audit 3 theorems: Lean declaration ↔ README claim ↔ cited paper theorem |
| 5 | Novelty/priority unverified | Independent expert review of 3 "answers X" claims; check priority against the cited literature |
| 6 | Identity/legal accountability | Public registry/entity check; ask for a named accountable contact and licence |
| 7 | Reach unknown | Monitor social platforms and citation indexes for the first third-party use |
| 8 | PDF timestamp anomaly | Inspect the LaTeX build template for a fixed `\date`/`SOURCE_DATE_EPOCH` |

---

## 8. Machine-readable mirror

A full JSON mirror is written to `method-reports/cogsec-01-narrative-and-trust.json` with: report metadata, target, evidence register, method records (applicability, confidence, evidence, findings, alternatives, next check), the 15 findings with severity/confidence/method IDs/evidence refs, the source-credibility claim matrix, virality factors, posture scores, gaps and the prebunking module. The JSON is the authoritative machine-readable copy; this Markdown is the human-readable report.

---

## 9. Appendix — key quotations held as objects of study

- "Our goal is fully autonomous mathematical research." — about.html:35
- "SOTA RESEARCH is building Continuable Intelligence to advance the frontiers of mathematics through fully autonomous research." — about.html:7 (meta description)
- "Continuable Intelligence autonomously produces mathematical proofs." — README.md:16
- "Each entry includes a guide to the problem, a research paper and a proof you can check in Lean." — about.html:37
- "Each project pins Lean 4.33.1 and its Mathlib revision. Our GitHub workflow builds every project." — about.html:56
- "We assembled and reviewed **45 mathematical results** in a single 24-hour research session with Continuable Intelligence…" — README at `dc2042a7` (first commit)
- "Every result in this collection was obtained autonomously by Continuable Intelligence… checked by the Lean kernel." — README at `99d5fe0`
- "Select a name to see related questions, theorems and examples. Names follow the printed credits. The same initials and surname may refer to different people." — invitation.html:49
- "If you recognize a question from your work, we would love to hear from you. We can walk through the proof with you, adapt a statement to the form you need or formalize your own results in Lean." — invitation.html:35
- "Withdraw the publication of 21 December 2026: 13 results, 184 in the collection." — commit `e18ec6c6`
- "Publish 21 December 2026: 13 new result(s), 197 in the collection." — commit `b520eda5`
- "Publish eight consolidated studies, bringing the catalogue to 202 results." — commit `fa9259a1`
