# Research Methods Synthesis — Evidence Grading and Confidence for the SOTA RESEARCH Audit

**Report ID:** RM-SYN-2026-12-25  
**Target:** https://sotaresearch.org/catalogue.html and `continuable-intelligence/continuable-intelligence-mathematical-results` at pinned commit `fa9259a13ae1a2f902e2bbe50e4909ff180f4154`  
**Corpus at pin:** 202 problem records, 10 fields, 210 Lake roots, 4,232 Lean files, 404 PDFs (research note + guide per record), 4 current publication batches (45 / 50 / 89 / 18; the withdrawn 21 Dec batch is discussed in §4.7 and §9)  
**Methods applied:** `research_methods.structured_literature_synthesis` (SLS), `research_methods.evidence_grading` (EG), `research_methods.calibrated_estimation` (CE), `research_methods.analytic_confidence_assessment` (ACA), `research_methods.structured_reporting_and_bluf` (SRB)  
**Evidence cut-off:** site snapshot 2026-12-25T01:33Z; GitHub snapshot 2026-12-25T01:34Z; source tree at pin  
**Writes:** this file and its JSON mirror only. No README, data, audit, or gate file was modified.

---

## 1. BLUF (draft for the audit)

**At the pinned commit, SOTA RESEARCH is a real, internally consistent, machine-checkable corpus — but "Lean verified" certifies formal statements, not the prose claims, the novelty, or the operator.** The catalogue contains 202 records backed by 210 Lean projects and 4,232 Lean files; 1,482 README-to-Lean links point to existing files (1,270 with line anchors; the peer audit found 0 out-of-range, name, or namespace mismatches), and there are zero `sorry`, zero `axiom` declarations, and zero `admit` tactics. Every citation identifier tested resolves: 198 unique arXiv IDs (187 linked + 11 named-only), 26 unique DOIs, 13 Zenodo records, and 44 other unique URLs (including GitHub links). **Confidence: High** for artifact existence, citation existence, and the 12 projects fully built at the pin; **Low** for statement-to-prose fidelity, mathematical novelty/significance, and independent validation; **Low–Moderate** for the all-210 build claim: 12 were built directly at the pin, 197 reused by exact-input matching, and 1 (`ExactGapFamilyTwo`) never completed a full-project build, so no successful workflow run covers the pinned HEAD. The single most important caveat: a green or cancelled CI badge, a resolving DOI, and a compiling Lean file do not establish that the formal theorem says what the README says, that the cited source supports the claim, or that the work is new.

---

## 2. Scope, corpus, and evidence limits

### 2.1 What was examined

| Class | Material | Count / extent |
|---|---|---|
| Primary artifact | Source tree at pin (`/Volumes/GitVault/Local/tmp/sota-source`) | 202 problem dirs, 210 Lake roots, 4,232 `.lean`, 404 PDFs, 417 `.md` |
| Site snapshot | `sources/site/*`, `MANIFEST.json`, `network.txt` | 7 HTML pages, 20 assets, sitemap, robots, WHOIS/DNS/TLS |
| GitHub metadata | `sources/github/repo.json`, `commits.json`, `contributors.json`, `workflow_runs.json`, `workflows.json`, `workflow_file_lean.yml`, `releases.json`, `tags.json` | 15 workflow runs, 15 commits, 1 contributor, 0 releases, 0 tags |
| CI evidence | 7 captured run logs + 15 job JSON files | Runs 1, 5, 7, 10, 11, 12, 15 logged; 8 runs unlogged |
| Registry resolution | arXiv API (198 IDs), Crossref, DataCite, doi.org, publisher landing pages | 198 arXiv, 26 DOI, 13 Zenodo; all resolved |
| External corroboration | Mathlib commit `0df444a360ea…`, Lean release tags, GitHub user API | Toolchain and account age confirmed externally |
| Peer audit cross-checks | `audits/lean-verification.md`, `audits/github-history-and-ci.md`, `audits/site-and-entity.md`, `audits/catalogue-integrity.md` | Read-only; used to confirm the 210-row build disposition, withdrawal content diff, and the guide-audit split (194/202 contain "independent audit" plus "complete proof checked by the Lean proof assistant"; 45/202 carry the detailed footnote; 149/202 mention without detail; 8/202 lack the phrase), and catalogue counts |

### 2.2 What was not done (limits that bound every claim)

1. **No systematic literature search.** No MathSciNet, zbMATH, Scopus, Web of Science, OpenAlex, or arXiv full-text topic search. Citation counts are counts of links/IDs in READMEs, not bibliographic citations, and cannot establish that prior art is complete or that the cited work is the most relevant.
2. **No full-text reading of cited sources.** Resolution establishes existence, title, authors, date, and publisher — not that the source supports the specific claim. A 10-item source-role sample was title-matched; that is a plausibility check, not an entailment audit.
3. **No independent mathematical review and no local Lean build.** Statement fidelity (prose theorem vs formal statement), novelty, and significance were not verified. The audit did not compile the 4,232 files.
4. **No fresh rebuild at the pin.** The pinned workflow selected 13 of 210 projects, fully built 12, and reused 197 by exact-input equality; the thirteenth (`ExactGapFamilyTwo`) was cancelled during a supplemental certificate module. Eight of 15 runs have no captured log.
5. **No verification of autonomy or human authorship.** The claim "fully autonomous" is consistent with a single pseudonymous account and machine-authored commits, but it is not provable from public artifacts.
6. **Common-origin problem.** Site, repo, READMEs, and CI are all produced by the same operator. Their agreement is consistency, not independent corroboration.
7. **Point-in-time.** Counts are at `fa9259a`; `pushed_at` was 2026-12-23T21:06:57Z and the repo could change after the snapshot.

### 2.3 Evidence labels

- **Observed:** directly present in a supplied file, API response, registry record, or local scan.
- **Derived:** a count or consistency result computed from observed files (e.g., 132/202 credited records).
- **Inference:** an interpretation beyond the observation (e.g., "the index is not intended as endorsement"); always paired with an alternative.
- **Assumption:** a proposition the conclusion needs but cannot test here (e.g., exact-input reuse is sound).
- **Unknown/gap:** not obtainable from public artifacts (e.g., whether an internal audit occurred).

### 2.4 Evidence reference codes used below

| Code | Evidence |
|---|---|
| **E-SITE-1** | `sources/site/about.html` (lines 35, 48, 56, 69, 70) |
| **E-SITE-2** | `sources/site/invitation.html` (lines 34, 44, 49) |
| **E-SITE-3** | `sources/site/assets/results.js` (commit, 202 records, 169 authors, 4 batches) |
| **E-SITE-4** | `sources/site/network.txt` (WHOIS creation 2026-12-23T18:46:42Z, line 88) |
| **E-GH-1** | `sources/github/repo.json` (created 2026-12-02, 0 stars/forks, no license) |
| **E-GH-2** | `sources/github/commits.json` (15 commits, all "SOTA PROJECT") |
| **E-GH-3** | `sources/github/contributors.json` (1 contributor) |
| **E-GH-4** | `sources/github/workflow_runs.json` (15 runs: 5 success, 2 failure, 8 cancelled) |
| **E-GH-5** | `sources/github/logs/run-51438228280.log` (pin run; line 309 reuse; lines 2668–2690 exact-query build then cancellation) |
| **E-GH-6** | `sources/github/logs/run-50964215943.log` (line 197 scope 13; build job skipped) |
| **E-GH-7** | `sources/github/logs/run-51430986641.log` (run 12 failures) |
| **E-GH-8** | `sources/github/logs/run-48877345746.log` (186 build completions) |
| **E-ROOT** | repository `README.md` (lines 7–16 publication log and autonomy statement) |
| **E-TREE** | source tree `/Volumes/GitVault/Local/tmp/sota-source` at pin |
| **E-REG-1** | arXiv API resolution, 187 linked + 11 named-only IDs |
| **E-REG-2** | Crossref / DataCite / doi.org resolution, 26 DOIs + 13 Zenodo records |
| **E-REG-3** | Mathlib commit `0df444a360eaa60ab8c11dca51a86af692955474`, 2026-08-21, "bump toolchain to v4.33.1" |
| **E-USER** | GitHub API user `continuable-intelligence`: created 2011-04-20, name "Artist 0.4", 2 public repos, 3 followers |
| **E-SCRIPT** | Auditor extraction over all 202 READMEs, 4,232 Lean files, and 202 `GUIDE.pdf` files (pdftotext scan); counts reproducible from the commands in §11 |

---

## 3. Method coverage log

| Method ID | Name | Applicability | Evidence used | Concrete output | Confidence |
|---|---|---|---|---|---|
| `research_methods.structured_literature_synthesis` | Structured Literature Synthesis | **Applied** | 202 READMEs; 362 links; 198 arXiv, 26 DOI, 13 Zenodo; 169-name index; root README | Citation corpus profile, 6 themes, conflicts, gaps | High on counts; Moderate on interpretation |
| `research_methods.evidence_grading` | Evidence Grading | **Applied** | Site, Git tree, CI logs, registries, Mathlib, identity metadata; absence rows | 5 rubrics (Lean L0–L4, citation C1–C4, identity I1–I4, site S1–S4, transparency T1–T5); 21-row graded table | High for artifact grades; Moderate for claim-support grades |
| `research_methods.calibrated_estimation` | Calibrated Estimation | **Applied** | Same corpus; reference classes stated; measurement-backed where possible | 12 explicit probability/proportion estimates with intervals, resolution criteria, scoring plan | Low–Moderate; calibration unverified |
| `research_methods.analytic_confidence_assessment` | Analytic Confidence Assessment | **Applied** | All of the above; weakest-link rule | Tier per area, assumptions, biases, change conditions | High for artifacts; Low for correctness/intent |
| `research_methods.structured_reporting_and_bluf` | Structured Reporting & BLUF | **Applied** | Findings and confidence tiers | Audit BLUF, recommended 11-section structure, traceability check | High for structure; body claims inherit source grades |

No method was "not applicable." No method was used to argue beyond its evidence; every negative is stated as "no evidence found," not as proof of absence.

**Method compliance detail (required per-method fields):**

| Method | Applicability | Evidence used | Concrete finding(s) | Confidence | Inference/alternative caution | Next check |
|---|---|---|---|---|---|---|
| SLS | Applied | 202 READMEs, 362 links, 198 arXiv, 26 DOI, 13 Zenodo, 169-name index | Citation base real/recent but thin and concentrated; 47 "cited, not read"; 15 reproof indicators; index is credit not endorsement | High counts, Moderate interpretation | Resolution ≠ support; prior art may be incomplete; single-source records may misread the source | Citation-context audit; systematic database search |
| EG | Applied | Tree, site, CI logs, registries, Mathlib, identity metadata, absences | L0 12/210, L1 197, L3 1; C4 0; site S1 6, S2 4, S3 0; transparency T1 artifact, T3 identity | High artifacts, Moderate claim support | Absence of evidence is not evidence of absence; peer 210-row audit is used for coverage | Fresh full build; statement-fidelity audit; audit manifest |
| CE | Applied | Corpus counts, CI disposition, index wording, citation resolution | 12 estimates incl. exact-210 0.02, ≥209 0.99, endorsement intent 0.02, disinformation 0.04, mismatch 0.65 | Low–Moderate, calibration unverified | Reference classes are weak/analogous; intervals are subjective; intent estimates are not reliably resolvable | Log forecasts; resolve with independent review |
| ACA | Applied | All of the above; weakest-link rule | Artifacts High; build 209 High/210 Low–Moderate; fidelity/novelty/intent Low | High for artifacts, Low for correctness/intent | Common-origin evidence; autonomy/intent unobservable; suspicion bias possible | Third-party review; operator disclosure |
| SRB | Applied | Findings, confidence tiers, BLUF draft | Self-sufficient BLUF; 11-section structure; traceable claim table | High structure, body inherits source grades | BLUF can overcompress; caveat must stay attached to "Lean verified" | Re-issue BLUF if build/fidelity findings change |

---

## 4. Structured Literature Synthesis

### 4.1 Synthesis question and inclusion criteria

**Question:** What is the composition, age, resolvability, and concentration of the prior-art/citation base behind the 202 catalogue records, and what does that base support about the records' positioning as new results?

**Inclusion:** every `problems/<id>/README.md` at the pin; every HTTP link in those READMEs; every arXiv ID, DOI, and Zenodo record named in text, linked or not.  
**Exclusion:** no exclusion by quality or recency; no topic-based database search; no duplicates removed across records because the unit of analysis is the record, not the paper. One paper cited by 13 records is deliberately counted 13 times as record-level reliance and once as a unique source.

### 4.2 Corpus profile: source types and resolvability

| Source class | Unique identifiers | Link instances | Records touching | Resolution result |
|---|---:|---:|---:|---|
| arXiv | **198** (187 linked + 11 named-only) | 269 linked + 11 named-only | 171 | **198/198 resolved** (100%) |
| DOI (non-Zenodo) | 18 | 28 | 27 | 18/18 resolve at doi.org; metadata 14 via Crossref/publisher, 4 via publisher page |
| Zenodo DOI / record | 13 (8 linked + 5 named-only) | 9 linked + 5 named | 12 | **13/13 resolved** via DataCite |
| Erdős problem pages | 12 links | 12 | 7 | 12/12 live |
| Other web (HAL, hdl, PDFs, blogs) | 32 link instances | 32 | 12 | 32/32 live (30×206, 1×302, 1×200; 206 = valid range response) |
| GitHub links | 24 link instances | 24 | 14 | All tested unique URLs live |
| No external link | — | — | 3 | 3 have prose bibliographic citations but no identifier/link |
| **Total** | — | **362** (**338 non-GitHub** + 24 GitHub) | **199 with ≥1 non-GitHub link** | **All 338 non-GitHub links live; all 44 unique other URLs (incl. GitHub) live; 202/202 records name at least one source** |

Additional structural counts: 362 total links; 44 unique non-arXiv/non-DOI URLs (including 24 GitHub link instances); median 1 external link per record, 122/202 records have exactly one, 3 have none. All 202 records have a "Formal scope/verification" section, a build/check section, a research-note PDF, and a guide PDF. A separate `Statement.lean` module exists in 165/210 roots (157/202 records); the other 45 records prove their main theorem directly without a separate statement module.

**Finding:** there is **no evidence of fabricated, dead, or unresolvable citation identifiers**. The initial Crossref 404s for Zenodo and LIPIcs were registry mismatch (DataCite), not bad DOIs; all resolved through the correct registry.

### 4.3 Age and publisher distribution

| Measure | Result |
|---|---|
| arXiv publication years (n=187 linked) | 1996–2026; **median 2023**; 57 (30.5%) 2026; 94 (50.3%) 2023–2026; 69 (36.9%) pre-2020 |
| arXiv journal reference present | 49/187 (26.2%) |
| DOI years (n=26) | 1986–2026; includes 1986 Witte, 2002 Birkhäuser, 2010–2015 Elements/IEEE, 2020 Royal Society/AIP, 2023–2026 Springer/Elsevier/Zenodo |
| DOI publishers (n=26 linked) | Zenodo 8, Springer 6, Elsevier 3, Element 2, IEEE 1, AIP 1, Royal Society 1, APS 1, Birkhäuser 1, Dagstuhl/LIPIcs 1, Univ. Wyoming 1. (A JTNB article is cited by direct publisher URL, not counted in the 26.) |
| Very recent non-peer-reviewed claims | 13 Zenodo records; 12 dated 2026, several cited for priority ("before the proof here") |

**Interpretation:** the citation base is **real and current**, not a list of invented papers. It is also **unusually recent**: half of the arXiv base is 2023–2026, and 30% is 2026. That supports the project's claim to work on live questions, but it also means priority and novelty are being adjudicated against preprints published days to weeks earlier, often without peer review. A 1986 DOI (Witte) shows the base is not exclusively recent.

### 4.4 Citation practice: what claims cite what

| Role (from link text and surrounding sentence) | Link instances | Records |
|---|---:|---:|
| "Source paper" / "Source question" | 115 | 111 |
| Author-named citation (e.g., "Zhang, Theorem 1.2") | 105 | 62 |
| Specific conjecture/question/problem link | 34 | 32 |
| "Related setting" | 29 | 27 |
| Theorem/proposition/lemma link | 7 | 7 |
| "Prior bound" | 2 | 2 |
| Other/generic | 46 | 18 |

Phrase-level self-context (records, occurrences):

| Phrase | Records | Occurrences | Reading |
|---|---:|---:|---|
| "answers" | 53 | 110 | Uses answer language; not a verified answer |
| "conjecture" | 56 | 210 | Conjecture-oriented framing |
| "question" | 119 | 238 | Question-oriented framing |
| "stated by us" | 66 | 67 | Distinguishes the authors' formulation from prior wording |
| "did not find / not aware / not in the literature" | 36 | 39 | Explicit novelty caveat |
| "proved again / earlier / reprove / independent proof" | 15 | 22 | Explicit reproof indicator; 10 records carry a credits section |
| "with credit / read and credited / credits" | 10 | 17 | Attribution section |
| "cited, not read" (exact) | 47 | 79 | Explicit non-reading flag |
| "not read" (broader) | 78 | 142 | Broader non-reading disclosure |

**Finding:** citation practice is **thin but candid**. Most records cite one source paper and position the result relative to it; 47 records explicitly say at least one source was "cited, not read"; 15 records carry an explicit reproof indicator, and 10 of those have a credits section. This is a transparency strength, but it caps the evidential force of the citation base: a resolving link marked "not read" establishes bibliographic existence, not support.

### 4.5 Concentration and independence

- **149/202 records cite exactly one arXiv source**; 24 cite two, 8 cite three, 2 cite four, 2 cite six, 1 cites five, and 1 cites thirteen.
- **14 sources are cited by ≥3 records.** The largest cluster is arXiv `2611.10136` (Bojańczyk, Casares, Manthe), cited as the source paper by **13 records** (`bcmp-k1` … `bcmp-k14`).
- Top-5 sources account for **28 records**: `2611.10136` (13), `1608.02374` (6), `2303.10935` (6), `2610.31261` (5), `2411.06468` (4).
- Only 9 READMEs mention another catalogue slug; there is no bibliography-style internal citation graph.

**Interpretation:** "202 results" is not 202 independent literatures. A meaningful minority are **case families or variants of one source paper**. This is normal in mathematics, but it means counts of records overstate independent findings; the correct unit for independence is the source question plus the theorem, not the catalogue row.

### 4.6 The 169-name author index

| Measure | Result |
|---|---|
| Names in index | **169** |
| Name-to-record associations | **368** |
| Records with ≥1 credited name | **132/202 (65.3%)** |
| Records with no credited name | **70/202 (34.7%)** |
| Index surnames covering resolved arXiv authors | **139/400 (34.8%)** |
| arXiv papers with ≥1 indexed surname | **100/187 (53.5%)** |
| Page wording | "To the mathematicians whose questions inspired this collection"; "Names follow the printed credits. The same initials and surname may refer to different people." (`E-SITE-2` lines 34, 49) |

**Finding:** the index is explicitly a **credit index**, not a roster of endorsers, collaborators, or reviewers. It is also **partial**: it covers about one-third of the distinct surnames in the resolved arXiv base and two-thirds of records. A reader who treats "169 names" as an endorsement list would be misreading both the wording and the coverage. The invitation's purpose is outreach to question-posers, not approval.

### 4.7 Themes, agreements, conflicts, and gaps

| Theme | Statement | Grade | Evidence |
|---|---|---|---|
| T1 | Citation identifiers are real and resolvable; no fabrication found among tested identifiers | **High** | 198/198 arXiv, 26/26 DOI, 13/13 Zenodo, 44/44 other URLs (`E-REG-1`, `E-REG-2`); prose-only citations not independently resolved |
| T2 | Per-record citation depth is low and single-source dependence is common | **High** (counts) | 122/202 one external link; 149/202 one arXiv source (`E-SCRIPT`) |
| T3 | Prior-art method is transparent but not systematic | **Moderate** | 47 "cited, not read"; no database search; no bibliography section (`E-SCRIPT`) |
| T4 | Result framing mixes new claims with explicit reproofs and variants | **Moderate** | 15 reproof records; 53 "answers"; 66 "stated by us" (`E-SCRIPT`) |
| T5 | Author index is credit, not endorsement, and is partial | **High** | 169 names; 132/202 credited; wording (`E-SITE-2`) |
| T6 | Citation base is very recent; priority claims rest on days-old preprints | **Moderate** | 57/187 arXiv 2026; 12/13 Zenodo 2026 (`E-REG-1`, `E-REG-2`) |

**Conflicts reported as first-class findings:**

1. **"202 results" vs 210 projects vs unknown theorem count.** The site and README count catalogue entries; the repository contains 210 Lake roots; 18 records published on 23 Dec cover 26 roots; the 13-record 21 Dec batch was withdrawn. The count is internally consistent as **records**, but not as independent theorems.
2. **"New results" vs 15 explicit reproofs.** The root README says the collection brings "new results … and independent Lean proofs of previously stated results" (`E-ROOT` line 16). That wording is accurate, but marketing shorthand "202 results" can be read as all-new.
3. **"Workflow builds every project" vs incremental reuse.** The site claim (`E-SITE-1` line 56) is true only in the exact-input-reuse sense: at the pin, 13 projects were built and 197 were reused (`E-GH-5` line 309).
4. **Author index prominence vs credit wording.** The page presents "Index of names 169" prominently while saying the names are credits; the visual weight can outrun the caveat.
5. **"Cited" vs "not read."** 47 records cite at least one work they explicitly did not read; the link resolves, but the claim-support chain is weaker than a citation count suggests.

**Gaps (questions no source in the corpus answers):**

- Are the formal statements faithful to the prose theorems? No mapping or independent review exists.
- Are the results novel relative to the full literature? No systematic search exists.
- Are the cited sources the best or most relevant? No topic search or citation-context audit exists.
- Why were the 13 results withdrawn on 21 Dec? The commit says only "Withdraw the publication"; no public reason or errata page.
- Who is legally accountable? No human author, affiliation, license, or funding disclosure.
- Do any named mathematicians endorse the project? No evidence of endorsement; the page says credits.

---

## 5. Evidence Grading

### 5.1 Rubrics

**Lean evidence levels (L):**

| Level | Definition | Count at pin |
|---|---|---:|
| **L0** | Full-project kernel build at the pinned commit, observed in CI | **12/210 direct successes**; a 13th (`ExactGapFamilyTwo`) built its default target but was cancelled before its supplemental certificate modules completed |
| **L1** | No build at pin, but exact-input reuse from a successful ancestor (source + toolchain + manifest identical) | **197/210 asserted by workflow** |
| **L2** | Direct full-project success at any observed run (pin or ancestor), regardless of whether current inputs are proven identical | **209/210 roots**; 1 (`ExactGapFamilyTwo`) never completed a full-project build |
| **L3** | Lean source present and links resolve; no full-project build evidence found | **1** (`ExactGapFamilyTwo`) |
| **L4** | No Lean source | **0** |

**Citation evidence levels (C):**

| Level | Definition | Count |
|---|---|---:|
| **C1** | Identifier resolves and cited author/title matches the record's use | 72 author-style links explicitly matched; 10/10 source-role sample titles plausible; 0 true mismatches found |
| **C2** | Identifier resolves, but attribution is generic ("Source paper") or title-only | Majority of 338 links |
| **C3** | Source identified bibliographically (author/venue/year) but no identifier or live link | 3 records |
| **C4** | Unresolved, dead, or mismatched | **0 found** |

**Identity levels (I):**

| Level | Definition | Result |
|---|---|---|
| **I1** | Publicly verifiable legal/human identity with affiliation | **None found** |
| **I2** | Persistent pseudonymous operator with observable history | **Yes**: GitHub account created 2011-04-20, 2 public repos, 3 followers (`E-USER`) |
| **I3** | Single-purpose anonymous identity | **Partly**: display name "Artist 0.4"; project commits "SOTA PROJECT"; no names/affiliation |
| **I4** | Impersonation of named real people | **No evidence** |

**Site claim levels (S):**

| Level | Definition | Result |
|---|---|---|
| **S1** | Corroborated exactly by independent artifact | 202 records, 10 fields, Lean 4.33.1, Mathlib revision, 4,232 files, 210 roots |
| **S2** | Partly corroborated / materially qualified | "Workflow builds every project"; "4 releases"; "fully autonomous"; independent-audit language in 194/202 guide PDFs, with the detailed build/axiom/SHA-256/note-comparison footnote in only 45/202 (149 mention without detail; 8 lack the phrase) |
| **S3** | Contradicted | **None found** |
| **S4** | Unverifiable from public artifacts | Novelty, significance, correctness, autonomy, and the existence/scope of the claimed independent audit |

**Transparency levels (T):**

| Level | Definition | Repo | Site |
|---|---|---|---|
| **T1** | Machine-traceable claims, versioned, explicit limitations | Strong: pin, per-record build docs, "cited, not read", credits | Strong: generated from pin, commit shown |
| **T2** | Traceable but with material omissions | Omissions: incremental CI semantics, one never-built project, no license/authors | Omissions: withdrawn batch absent, no erratum page, independent-audit provenance unpublished |
| **T3** | Self-reported, partly traceable | — | Identity/accountability thin |
| **T4** | Opaque | — | — |
| **T5** | Deceptive | **No evidence** | **No evidence** |

### 5.2 Graded evidence table

| ID | Evidence item | Source type | Quality | Relevance | Composite | Direction | Ref |
|---|---|---|---|---|---|---|---|
| EG-01 | Git tree at pin: 202 dirs, 210 roots, 4,232 Lean files, 404 PDFs | Primary artifact | A | High | **High** | Confirms structure | `E-TREE` |
| EG-02 | Site snapshot generated from same pin; 202 records, 10 fields, 4 batches | Primary artifact (common origin) | A | High | **High** | Confirms site–repo consistency | `E-SITE-3` |
| EG-03 | GitHub repo metadata: created 2026-12-02, 0 stars/forks, no license, 1 contributor | Primary platform metadata | A | High | **High** | Identity/accountability facts | `E-GH-1`, `E-GH-3` |
| EG-04 | Commit history: 15 commits, all "SOTA PROJECT", withdrawal commit deletes 404 files | Primary artifact | A | High | **High** | Provenance and retraction | `E-GH-2` |
| EG-05 | Workflow runs: 15 total, 5 success, 2 failure, 8 cancelled; pin run cancelled | Primary CI metadata | A | High | **High** | Build status | `E-GH-4` |
| EG-06 | Pin run: 13 selected, 12 fully built, 197 reused; `ExactGapFamilyTwo` default target built but supplemental `BaseH4` interrupted; run cancelled | Primary CI log | A | High | **High** | Build provenance, qualified | `E-GH-5`; peer 210-row audit |
| EG-07 | Run 11: success with build job **skipped** (matrix empty) | Primary CI log | A | High | **High** | Green ≠ build event | `E-GH-6` |
| EG-08 | Run 12: failures on `ConwayThrackle.RankParity`, `CurveIndex.Jump`, `ZarembaSeven.Glue` before repair | Primary CI log | A | High | **High** | Release churn, later fixed | `E-GH-7` |
| EG-09 | Run 7: 186 project build completions, 0 errors | Primary CI log | A | High | **High** | Broad historical build coverage | `E-GH-8` |
| EG-10 | 1,482 README→Lean links to existing files; 1,270 with line anchors (peer audit: 0 out-of-range/name/namespace mismatches); 904 with explicit quoted declaration names | Primary artifact + auditor check | A | High | **High** | Declaration existence | `E-TREE`, `E-SCRIPT`, peer Lean audit |
| EG-11 | 0 `sorry`, 0 `axiom` declarations, 0 `admit` tactics; 583 `decide +kernel` lines | Primary artifact + auditor check | A | High | **High** | No obvious proof holes | `E-TREE`, `E-SCRIPT` |
| EG-12 | 198 arXiv, 26 DOI, 13 Zenodo, 44 other unique URLs (incl. GitHub) resolve | Registry/API | A | High | **High** | Citation existence | `E-REG-1`, `E-REG-2` |
| EG-13 | Mathlib commit `0df444a360ea…` exists and bumps to v4.33.1; Lean 4.37/4.38 are current | External repository | A | High | **High** | Toolchain pin real and deliberate | `E-REG-3` |
| EG-14 | README self-descriptions ("new results", "stated by us", "cited, not read") | Interested-party prose | B | High | **Moderate** | Framing/transparency; not independent | `E-ROOT`, `E-TREE` |
| EG-15 | Site claims ("builds every project", "fully autonomous") | Interested-party prose | B | High | **Moderate** | Partly corroborated; autonomy unverifiable | `E-SITE-1` |
| EG-16 | 169-name index wording and coverage | Interested-party page + derived counts | B | High | **Moderate** | Credit, not endorsement | `E-SITE-2` |
| EG-17 | **Gap:** no independent peer review, no third-party citation, no statement-fidelity audit | Absence | — | High | **Gap** | Caps correctness confidence | `E-SCRIPT` |
| EG-18 | **Gap:** 1/210 roots (`ExactGapFamilyTwo`) never completed a full build; 8/15 runs unlogged | Absence | — | High | **Gap** | Caps all-210 build confidence | `E-GH-4`, `E-GH-5`; peer 210-row audit |
| EG-19 | **Gap:** 194/202 `GUIDE.pdf` files contain "independent audit" plus "complete proof checked by the Lean proof assistant"; only **45/202** carry the detailed footnote (build, propext/choice/quot-sound axiom restriction, SHA-256 binding, note comparison), 149 mention the language without that detail, and 8 lack the phrase. No auditor, report, hash list, or axiom output is public; the workflow implements none of those checks | Interested-party PDF + absence | B/— | High | **Gap** | Unverifiable trust claim; not proof of fabrication | `E-SCRIPT` PDF scan; orchestrator normalized-whitespace scan (194 mention / 45 detailed); `audits/site-and-entity.md` §3.2 |
| EG-20 | **Contradiction:** latest run "cancelled" and no successful run covers the pin, while site says workflow builds every project | Primary CI + site | A/B | High | **Moderate** | Requires qualification, not contradiction of builds | `E-GH-4`, `E-SITE-1` |
| EG-21 | **Contradiction:** 15 records carry explicit reproof indicators while shorthand says "202 results" | Primary READMEs | B | High | **Moderate** | Framing qualification | `E-SCRIPT` |

### 5.3 Weight of evidence

The body of evidence is **strong and mutually consistent on artifact existence, citation existence, and build provenance for the changed set**, and **weak on semantic correctness, novelty, and intent**. Under the conservative rule (low quality/relevance constrains the composite), the audit can assert:

- **High confidence:** the 202 records, 210 projects, 4,232 files, 1,482 links, zero-hole token scan, resolving citation identifiers, uniform Lean/Mathlib pins, real external toolchain.
- **Low–Moderate confidence:** that every one of the 210 current roots has a successful kernel build at byte-identical inputs. The peer 210-row audit resolves 12 direct at pin + 197 exact-input reuse + 1 never fully built (`ExactGapFamilyTwo`); 209/210 is well supported, 210/210 is not.
- **Low confidence:** that the formal statements faithfully encode the prose claims, that the results are novel or significant, or that the operator is who/what it says.

### 5.4 Grade distributions

| Dimension | Distribution |
|---|---|
| Lean | L0 12/210 full success at pin (13th default target built, project incomplete); L1 197/210 asserted; L2 209/210 direct success at some observed run; L3 1; L4 0 |
| Citation | C1 ≥72 links + 10/10 sample; C2 majority; C3 3 records; C4 0 |
| Identity | I1 none; I2 yes; I3 partly; I4 none |
| Site | S1 6 claim families; S2 3; S3 0; S4 4 (novelty, significance, correctness, autonomy) |
| Transparency | T1 artifact layer; T2 omissions; T3 identity; T5 none |

---

## 6. Calibrated Estimation

### 6.1 Conventions and calibration status

- Estimates are **analytic probabilities/proportions**, not measurements, except where marked "measurement-backed."
- Intervals are **80% subjective intervals** for the quantity, not confidence intervals from a sampling model; they express the auditor's uncertainty about the estimate.
- **Calibration is unverified.** There is no resolved forecast history for this auditor or this target. A single estimate set cannot establish calibration; scoring requires logging now and resolving later. No claim of "calibrated" in the technical sense is made.
- Reference classes are stated; where no defensible base rate exists, this is said explicitly and the interval is widened.
- Timestamp: 2026-12-25T02:10Z (before any independent statement audit).

### 6.2 Estimates

| ID | Proposition (resolution criterion) | Point | 80% interval | Type | Reference class and base rate | Key adjustment | Confidence |
|---|---|---:|---|---|---|---|---|
| **CE-01** | A randomly chosen record has ≥1 README-linked Lean declaration that exists and no `sorry`/`admit`/`axiom` in the project | **0.99** | 0.97–1.00 | Proportion, measurement-backed | Generated doc links; link-rot base ~5–10%, observed 0/1,482 | Direct scan; residual risk is link-to-wrong-declaration | High |
| **CE-02** | A randomly chosen record has ≥1 resolvable cited source (live link or resolvable identifier) | **0.99** | 0.97–1.00 | Proportion, measurement-backed | New technical docs; link-rot ~10%/year, observed 0/338 | All tested live; 3 prose-only still identifiable | High |
| **CE-03** | **All 210** Lake projects were freshly kernel-built **at the pinned commit** in CI | **0.01** | 0.00–0.04 | Probability, literal event | CI badges claiming full builds; full rebuild at release is uncommon | Logs: 13 selected, 12 fully built, 197 reused, 1 cancelled | High |
| **CE-04** | **All 210** current roots have ≥1 successful full-project kernel build at byte-identical inputs (source + toolchain + manifest), via direct build or ancestor reuse | **0.02** | 0.00–0.06 | Probability, exact-210 claim | Incremental CI with exact-input reuse; 12 direct + 197 reuse + 1 never built | `ExactGapFamilyTwo` has no successful ancestor with the same input tuple; 209/210 is observed | High |
| **CE-04b** | **At least 209/210** current roots have ≥1 successful full-project kernel build at byte-identical inputs | **0.99** | 0.97–1.00 | Proportion, measurement-backed | Same; 209/210 resolved by peer 210-row audit | Only the known `ExactGapFamilyTwo` gap | High |
| **CE-05** | The 169-name index is **intended** to imply endorsement by the named mathematicians | **0.02** | 0.00–0.05 | Probability, intent | Name indexes on research sites; endorsement implication is rare (~5%) | Wording "printed credits", "same initials and surname may refer to different people"; outreach framing | Moderate |
| **CE-06** | A **casual reader** would infer endorsement from the index page | **0.12** | 0.06–0.20 | Probability, reader inference | Prominent name indexes; halo inference common (~15–25%) | Caveat text and "questions inspired" framing reduce it | Moderate |
| **CE-07** | There is an **active coordinated disinformation campaign** (intent to deceive) behind the site | **0.04** | 0.01–0.10 | Probability, attribution | New anonymous AI-math projects; disinformation base very low (~1–3%) | Hype/anonymity raise; resolving citations, public repo, explicit AI framing, corrections lower | Low |
| **CE-08** | At least one **material prose-vs-formal mismatch or unsupported mathematical claim** exists among the 202 | **0.65** | 0.45–0.82 | Probability, corpus property | Rapid formalization corpora with no independent statement audit; mismatch base high (~60–80%) | 1,482 links and zero holes lower mechanical risk; no fidelity audit leaves semantic risk | Moderate |
| **CE-09** | At least one **kernel-level unsoundness** (Lean bug, hidden axiom, `native_decide` escape) invalidates a proof | **0.02** | 0.00–0.06 | Probability, technical failure | Lean 4 kernel + pinned Mathlib; unsoundness rare (<1%) | 0 axioms, 0 `native_decide` code, 583 `decide +kernel` grep hits; trusted kernel | High |
| **CE-10** | The site claim "our GitHub workflow builds every project" is **materially accurate** under incremental exact-input semantics | **0.75** | 0.60–0.86 | Probability, claim accuracy | Marketing claims about CI; simplification common | 12 of 13 selected fully built, 197 reused, 1 default target built then cancelled; no successful run covers the pin | Moderate |
| **CE-11** | For ≥90% of records, the **key cited source actually supports the specific claim** made | **0.72** | 0.52–0.87 | Proportion, claim-support | Citation-claim entailment in math/ML preprints ~70–80%; single-source and "not read" records lower | 47 records flag "cited, not read"; 10/10 title sample plausible | Low |

### 6.3 Adjustment narratives for the load-bearing estimates

**CE-03 vs CE-04 — the build question is two questions.** Literal "all 210 built at the pin" is false by construction: the workflow builds only changed projects. At `fa9259a` it selected 13 and reused 197 (`E-GH-5` line 309). Twelve of the 13 were fully built; the thirteenth, `ExactGapFamilyTwo`, built its 8,733-job default target at 04:13 but was cancelled at 08:28 while elaborating the supplemental certificate module `BaseH4` (`E-GH-5` lines 2668–2690). Its exact input tuple exists only at `fa9259a`, `7b4591f`, and `37cdde5`, none of which has a successful run, so it is **1/210 never fully built** — not a failed proof, but an unverified project. The transitive claim (CE-04) rests on the workflow's exact-input key: source blobs, `lean-toolchain`, and `lake-manifest.json` must all match a successful ancestor. The peer 210-row audit resolves 12 direct at pin + 197 reuse + 1 never; 209/210 is well supported, 210/210 is not. Hence 0.02 for exact-210 and 0.99 for at-least-209.

**CE-05 vs CE-06 — intent and reception are different.** The page says "Names follow the printed credits" and "The same initials and surname may refer to different people" (`E-SITE-2` line 49). That is close to an explicit non-endorsement disclaimer. The intent estimate is therefore ~2%. A casual reader can still see a large "Index of names 169" above the fold and infer association; the reception estimate is ~12%, with wide uncertainty because no reader testing exists.

**CE-07 — disinformation is a low-probability, high-consequence hypothesis.** Evidence against: all citation identifiers resolve; no impersonation of named authors; the site openly says "fully autonomous" rather than presenting fake human authors; the repo is public with full history; a withdrawal was executed; 47 records disclose "cited, not read". Evidence that keeps the estimate above zero: anonymous single-purpose identity, a two-day-old custom domain, rapid publication cadence, and promotional claims that outrun the artifacts. These are equally consistent with a stealth AI lab, an overhyped startup, or a performance-art/research project. The estimate is for **coordinated intent to deceive**, not for "quality problems" or "overclaiming", which are much more likely.

**Competing hypotheses (mutually exclusive and exhaustive for this purpose):**

| Hypothesis | Probability | Evidence for | Evidence against | Most diagnostic next item |
|---|---:|---|---|---|
| H1 Legitimate autonomous research project with uneven quality control | **0.70** | Public repo, resolving citations, real toolchain, withdrawal executed, scope caveats, zero holes | No peer review, thin accountability, 1 unbuilt project | Statement-fidelity audit; build of `ExactGapFamilyTwo` |
| H2 Legitimate project with promotional overclaiming | **0.18** | "202 results" framing, "builds every project" simplification, prominent name index, unverifiable "independent audit" | Explicit credits wording, formal-scope sections, cited-not-read flags | Operator response to audit-manifest request |
| H3 Human-heavy project materially misrepresenting autonomy | **0.08** | Autonomy is unverifiable; pseudonymous operator; no model/methodology page | Machine-authored commits; no human names; consistent automated cadence | Operator disclosure; authorship forensics |
| H4 Coordinated disinformation or impersonation campaign | **0.04** | Anonymity, two-day-old domain, rapid cadence, hype | No fabricated citations, no fake builds, no impersonation, public corrections | Evidence of intent/coordination; none found |

The four probabilities sum to 1.00. H1 and H2 are not accusations; H3 and H4 are kept live because the artifacts cannot exclude them, not because evidence supports them.

**CE-08 — Lean moves the error, not eliminates it.** The kernel guarantees that the formal statement follows from the axioms. It does not guarantee that the formal statement is the prose theorem, that hypotheses are not stronger than stated, or that the prose interpretation is right. With 1,482 declaration links, 202 records, and no independent statement-fidelity audit, at least one material mismatch is more likely than not. The estimate is deliberately broad because the auditor did not inspect the statements.

### 6.4 Resolution and scoring plan

| Estimate | Resolution procedure | Scored? |
|---|---|---|
| CE-01, CE-02 | Re-run the link/identifier scan at the pin; adjudicate any broken link | Measurement; excluded from calibration score |
| CE-03, CE-04, CE-04b | Fresh `lake build` of all 210 at pin, or audit the exact-input reuse log end-to-end | Yes (Brier) |
| CE-05, CE-06 | Operator statement or reader test; intent is only inferable, so CE-05 may remain unresolved | CE-06 scorable with a reader sample; CE-05 not reliably resolvable |
| CE-07 | Post-publication evidence of intent/coordination; likely remains unresolved | Not reliably scorable; treat as sensitivity analysis |
| CE-08 | Independent statement-fidelity review of a random sample (e.g., 30 records) by Lean-literate mathematicians | Yes (Brier) |
| CE-09 | Kernel/axiom audit and Lean issue tracker; technical resolution | Yes, but low prior |
| CE-10 | Definitional adjudication against workflow semantics | Yes |
| CE-11 | Citation-context audit of a random sample (e.g., 50 claims) with source reading | Yes |

**Scoring convention:** Brier score over the scorable subset, with forecasts logged now and resolved after independent review. Until then, the honest label is "analytic estimate with stated reference class", not "calibrated probability."

---

## 7. Analytic Confidence Assessment

### 7.1 Dimension scores and overall tier (weakest-dimension rule)

| Area | Source quality | Corroboration | Assumption load | Overall tier | Why not higher |
|---|---|---|---|---|---|
| Artifact counts and structure | **High** (primary tree) | **High** (site, repo, tree agree; same origin but mechanical counts) | **Low** (direct count) | **High** | Nothing material; counts are reproducible |
| Citation existence/resolution | **High** (registries) | **High** (arXiv/Crossref/DataCite independent of target) | **Low** | **High** | Resolution only; not claim support |
| Build provenance, changed set at pin | **High** (CI logs) | **Moderate** (one run, self-reported) | **Medium** (default target vs extra modules) | **High** for 12; **Low** for `ExactGapFamilyTwo` | 197 reused, 8 runs unlogged, 1 never fully built |
| Build provenance, all 210 | **High** (workflow logs) | **High** for 209/210 (peer 210-row audit); **Low** for 210/210 | **Medium** (exact-input reuse semantics) | **Low–Moderate** for 210/210; **High** for 209/210 | One project never fully built; no successful run covers the pin |
| Citation-claim support | **Moderate** (links + flags) | **Low** (no source reading) | **High** (single-source records) | **Low–Moderate** | No entailment audit |
| Statement fidelity / correctness | **Low** (no independent review) | **None** | **High** (prose-to-formal mapping) | **Low** | No fidelity audit |
| Novelty / significance | **Low** (no systematic search) | **None** | **High** (priority against days-old preprints) | **Low** | No literature review |
| Identity / accountability | **Moderate** (platform metadata) | **Low** (single pseudonymous account) | **Medium** (autonomy claim) | **Moderate** for facts; **Low** for intent | No legal identity, no affiliation |
| Author index interpretation | **High** (page wording) | **High** (wording + coverage counts) | **Low** | **High** that it is credit; **Low** for reader inference | No reader testing |
| Disinformation attribution | **Low** (absence of evidence) | **Low** (all common-origin) | **High** (intent unobservable) | **Low** | Intent cannot be read from artifacts |

### 7.2 Overall audit tiers by question

| Question | Tier | One-line justification |
|---|---|---|
| Does the catalogue exist as described (202 records, 210 projects, 4,232 files, 10 fields, pin)? | **High** | Direct counts at pin and site data generated from the same commit |
| Are the citations real and resolvable? | **High** | 198/198 arXiv, 26/26 DOI, 13/13 Zenodo, 44/44 other URLs |
| Are the changed projects kernel-built at pin? | **High** | 12 of 13 selected fully built; the 13th default target built but its project was cancelled during extra modules |
| Are all 210 projects kernel-built at exact inputs? | **Low–Moderate** for 210/210; **High** for 209/210 | 12 direct + 197 reuse + 1 never fully built (`ExactGapFamilyTwo`) |
| Do the formal statements match the prose claims? | **Low** | No independent statement audit; Lean checks the formal statement only |
| Are the results new and significant? | **Low** | No systematic prior-art search; 15 explicit reproofs; recent-preprint priority |
| Is the operator accountable/identifiable? | **Low** | Pseudonymous account, no names, affiliation, license, or funding |
| Is this a disinformation campaign? | **Low probability (~4%)**; **Low confidence** | No fabrication/impersonation evidence; alternatives dominate; intent unobservable |

### 7.3 Load-bearing assumptions

| ID | Assumption | If false | Test |
|---|---|---|---|
| A1 | Lean kernel + pinned toolchain/Mathlib make successful builds reproducible | Build evidence weakens | Fresh build of sample |
| A2 | Exact-input reuse is sound (workflow compares every build input) | All-210 build claim collapses | Audit workflow's `inventory`/`verified` logic and logs |
| A3 | README links point to the intended declaration | "Declaration exists" overstates fidelity | Statement review |
| A4 | DOI/arXiv resolution means the source exists; not that it supports the claim | Citation support overstates | Citation-context audit |
| A5 | Site/repo/CI consistency is not independent corroboration | Confidence ceiling | Seek third-party review |
| A6 | No hidden human authorship | Autonomy claim changes | Operator disclosure, forensic authorship analysis |
| A7 | Missing logs mean unobserved, not failed | Build coverage lower | Re-run missing runs or full build |
| A8 | The 169 names are credits, not endorsers | Endorsement inference rises | Reader test, named-person statements |

### 7.4 Cognitive biases that could inflate this assessment

- **Automation/verification halo:** "Lean checked" feels like "proved", but the kernel checks only the formal statement. This is the largest bias risk in the audit.
- **Availability:** 4,232 files and 1,482 links are salient; the absence of a statement-fidelity audit is not.
- **Anchoring:** the site's "202 results" and "169 names" anchor counts; the underlying units differ.
- **Common-origin corroboration:** site/repo/CI agreement feels like three sources but is one operator.
- **Positive-assurance bias:** finding no fabricated citations may create undue trust in citation *use*.
- **Suspicion bias:** anonymity and a new domain may overinflate disinformation probability; the base rate is very low.

### 7.5 What would change the assessment

| Trigger | Direction | Affected findings |
|---|---|---|
| Fresh full build fails on ≥1 of 210 at pin | Lowers build confidence to Low | RM-05, CE-04 |
| Independent statement review finds a material mismatch in a sample | Raises severity of RM-07 to High/Critical | RM-07, CE-08 |
| Citation-context audit finds a cited source does not support the claim | Raises RM-02/RM-03 severity | RM-02, RM-03 |
| Named mathematician confirms/denies endorsement | Moves CE-05/CE-06 | RM-10 |
| Operator discloses human team/affiliation contrary to autonomy claim | Changes identity/autonomy assessment | RM-09, CE-07 |
| Public erratum/retraction notice for 21 Dec | Raises transparency grade | RM-11 |
| Evidence of coordinated intent/deception | Raises CE-07 sharply | RM-12 |
| Third-party peer review or independent replication | Raises correctness/novelty confidence | RM-07, RM-14 |

---

## 8. Structured Reporting & BLUF

### 8.1 BLUF block (self-sufficient, for the audit report)

> **SOTA RESEARCH at commit `fa9259a` is a genuine, machine-checkable artifact collection with real citations, but it is not independently validated mathematics.** 202 catalogue records are backed by 210 Lean projects and 4,232 Lean files; 1,482 README-to-Lean links point to existing files (1,270 with line anchors, 0 mismatches in the peer audit), and the corpus contains no `sorry`, no `axiom` declarations, and no `admit` tactics. All 198 arXiv, 26 DOI, 13 Zenodo, and 44 other unique URLs tested resolve. **Confidence: High** that the artifacts, citations, and the 12 fully built projects at the pin are real; **Low–Moderate** that all 210 projects are fully built at exact inputs (12 direct, 197 reuse, 1 never completed); **Low** that the formal statements faithfully encode the prose claims, that the results are novel or significant, or that any independent check has occurred. **Most important caveat:** "Lean verified" certifies kernel-checked formal statements, not the prose theorem, the prior-art claim, the operator's identity, or the independent-audit language in 194 guide PDFs (detailed in only 45; 149 without detail; 8 lacking) without a public audit artifact.

### 8.2 Recommended audit report structure (descending importance)

1. **BLUF** — the paragraph above, with confidence tiers.
2. **Scope and evidence limits** — pin, dates, what was not searched/rebuilt/reviewed.
3. **What is verified** — records, projects, files, links, zero-hole token scan, resolving identifiers, toolchain/Mathlib pin.
4. **What is verified with qualification** — build provenance (13 built, 197 reused, run cancelled during extras), citation existence vs citation support.
5. **What is not verified** — statement fidelity, novelty, significance, autonomy, intent.
6. **Identity, accountability, and transparency** — pseudonymous operator, no license/affiliation, credit index, withdrawal history.
7. **Claim-by-claim scorecard** — site/repo claims graded S1/S2/S3/S4.
8. **Findings by severity** — RM-01…RM-14 with confidence and evidence refs.
9. **Calibrated estimates and confidence** — CE table and ACA tiers, explicitly labeled analytic.
10. **What would change this assessment** — the trigger table.
11. **Appendices** — evidence refs, counts, reproducibility commands, JSON mirror.

### 8.3 Traceability and consistency check

| BLUF clause | Body support | Consistent? |
|---|---|---|
| "genuine, machine-checkable artifact collection" | EG-01, EG-10, EG-11, CE-01 | Yes |
| "real citations" | EG-12, CE-02, T1 | Yes |
| "not independently validated mathematics" | EG-17, ACA §7.2, RM-07 | Yes |
| "202 records / 210 projects / 4,232 files" | EG-01, EG-02 | Yes |
| "all 1,482 links point to existing files" | EG-10 | Yes (1,270 line anchors; 904 named) |
| "no sorry/axiom/admit" | EG-11 | Yes (token scan) |
| "12 fully built projects at pin real" | EG-06, CE-03 | Yes |
| "Low–Moderate all-210 exact-input" | EG-18, CE-04, CE-04b | Yes |
| "Low fidelity/novelty/independent check" | EG-17, ACA §7.2 | Yes |
| "Most important caveat" | SRB §8.1, RM-07 | Yes |

No headline claim exceeds its body grade. The one wording risk is "all 1,482 links resolve": the precise claim is "all 1,482 links point to existing files; 1,270 carry line anchors (peer audit: 0 mismatches); 904 carry explicit quoted declaration names; 212 are file-only." The BLUF uses the shorter form, and the body supplies the precision.

---

## 9. Findings

| ID | Finding | Severity | Confidence | Methods | Evidence |
|---|---|---|---|---|---|
| **RM-01** | **Citation base is genuine and machine-resolvable.** 198/198 arXiv IDs, 26/26 DOIs, 13/13 Zenodo records, and 44/44 other unique URLs (incl. GitHub) resolve; no fabricated, dead, or mismatched identifier was found among the identifiers tested. Prose-only citations (author/venue/year without an identifier) were not independently resolved. | **Info (positive assurance)** | **High** | SLS, EG | `E-REG-1`, `E-REG-2`, `E-SCRIPT` |
| **RM-02** | **Citation depth is thin and concentrated.** 122/202 records have one external link; 149/202 cite one arXiv source; 14 sources support ≥3 records; one source paper supports 13 records. Single-source dependence raises misreading and independence risk. | **Medium** | **High** (counts), **Moderate** (interpretation) | SLS, EG | `E-SCRIPT`; `bcmp-k1…k14`; `2611.10136` |
| **RM-03** | **Prior-art method is transparent but not systematic.** 47 records flag at least one source "cited, not read"; no MathSciNet/zbMATH/Scopus search, no bibliography section, and link-level citation counts only. Completeness and relevance of prior art are unverified. | **Medium** | **High** | SLS, EG | `E-SCRIPT`; `E-TREE` |
| **RM-04** | **Novelty framing is mixed.** 15/202 records carry explicit reproof indicators (10 with a credits section), 53 use "answer" language, 66 use "stated by us"; "202 results" is a record count, not a count of new theorems. | **Low–Medium** | **Moderate** | SLS, EG | `E-SCRIPT`; `E-ROOT` line 16 |
| **RM-05** | **Build provenance is strong but incremental, not a full rebuild at pin.** Pin run selected 13/210 and reused 197; 12 were fully built; the 13th (`ExactGapFamilyTwo`) built its default target but was cancelled during supplemental `BaseH4`, and its exact input tuple exists only at three commits with no successful run. No successful workflow run covers the pinned HEAD; 8/15 runs are unlogged. | **Medium** | **High** for 12 and the 1 gap; **High** for 209/210 | EG, ACA | `E-GH-5` lines 309, 2668–2690; `E-GH-4`; peer 210-row audit (`audits/lean-verification.md` §4.2) |
| **RM-06** | **Lean artifacts are structurally sound by token scan.** 1,482/1,482 README links point to existing files; 1,270 carry line anchors (0 mismatches in the peer audit), 904 with explicit names; 0 `sorry`, 0 `axiom` declarations, 0 `admit` tactics in 4,232 files. | **Info (positive assurance)** | **High** | EG | `E-TREE`, `E-SCRIPT` |
| **RM-07** | **Statement fidelity and mathematical correctness are unverified.** No independent mapping of prose theorem to formal statement, no peer review, no sample audit. "Lean verified" cannot be read as "the prose theorem is proved as stated." | **High (gap)** | **High** that the gap exists; **Low** about actual mismatch rate | EG, ACA, CE | `E-SCRIPT`; `E-TREE`; CE-08 |
| **RM-08** | **Unit-of-analysis ambiguity inflates apparent result counts.** 202 records ≠ 210 projects ≠ independent theorems. The 18 records of 23 Dec are 9 new + 9 re-published/consolidated and cover 26 roots; 7 records are multi-root; the 21 Dec 13-record batch was withdrawn and re-published. The peer content diff shows the withdrawal did not conceal a failed proof: 12/13 bundles returned byte-identical or comment-only, and the 13th was restructured and strengthened. | **Medium** | **High** | SLS, EG | `E-GH-2`; `E-SITE-3`; peer CI/withdrawal audit (`audits/github-history-and-ci.md`) |
| **RM-09** | **Identity and accountability are thin.** One GitHub user, one contributor, all commits "SOTA PROJECT" with a noreply address, no license, no affiliation, no human author; account created 2011, display name "Artist 0.4"; domain created 2026-12-23. No impersonation evidence. | **Medium** | **High** for facts; **Low** for intent | EG, ACA | `E-GH-1`, `E-GH-2`, `E-GH-3`, `E-USER`, `E-SITE-4` |
| **RM-10** | **The 169-name index is a credit index, not endorsement.** 169 names, 368 associations, 132/202 records credited; wording says "printed credits" and warns about same initials/surname; covers 34.8% of resolved paper surnames. Intent to imply endorsement ~2%; casual-reader inference ~12%. | **Low** | **High** for wording/coverage; **Low** for inference | SLS, EG, CE, ACA | `E-SITE-2` lines 34, 44, 49; `E-REG-1` |
| **RM-11** | **Site claims are mostly corroborated, with material omissions.** 202/10 fields/toolchain/Mathlib/pin confirmed; "workflow builds every project" is true only under incremental reuse (12 direct + 197 reuse + 1 never fully built); the withdrawn 21 Dec batch is absent from the public log; GitHub has no releases/tags; latest run is cancelled; and 194/202 guide PDFs contain independent-audit language, but only 45 carry the detailed build/axiom/SHA-256/note-comparison footnote (149 mention without detail; 8 lack the phrase), with no public auditor, report, hash list, or axiom output. | **Medium** | **High** for facts; **Medium** for the audit claim's truth | EG, SRB, ACA | `E-SITE-1` lines 48, 56, 70; `E-SITE-3`; `E-GH-4`; `audits/site-and-entity.md` §3.2 |
| **RM-12** | **No evidence of a disinformation campaign, fabricated citations, or fake builds.** Citation resolution, public history, explicit AI framing, corrections, and "cited, not read" flags are inconsistent with coordinated deception; probability ~4%. Alternative explanations — stealth lab, overclaiming, immature quality control — are far more likely. | **Info (exculpatory, bounded)** | **Moderate** for "no evidence"; **Low** for intent | EG, CE, ACA | `E-REG-1`, `E-REG-2`, `E-GH-2`, `E-SITE-1`; CE-07 |
| **RM-13** | **Transparency strengths are real and should be preserved.** Pinned commit, per-record formal-scope/build sections, 47 "cited, not read" disclosures, 15 reproof indicators (10 credited), public withdrawal commit, site data generated from the pin, and external toolchain/Mathlib corroboration. | **Info (positive)** | **High** | SLS, EG, SRB | `E-ROOT`; `E-SITE-1` line 70; `E-GH-2`; `E-REG-3` |
| **RM-14** | **All evidence is common-origin, capping confidence.** Site, repo, READMEs, and CI are produced by the same operator; consistency is not independent corroboration. Correctness, novelty, significance, and intent cannot exceed Low confidence without third-party review. | **Medium (epistemic)** | **High** | ACA, EG | `E-SITE-1`, `E-GH-1`, `E-TREE`; ACA §7.1 |
| **RM-15** | **The "independent audit" claim is unverifiable and is the largest trust-claim gap.** 194/202 `GUIDE.pdf` files contain independent-audit language (with "complete proof checked by the Lean proof assistant"); only **45/202** carry the detailed footnote (build, axiom restriction to propext/Classical.choice/Quot.sound, SHA-256 binding, note comparison), 149 mention the language without that detail, and 8 lack the phrase. No auditor, report, hash list, or axiom output is public, and the workflow implements none of those checks. This is a provenance gap, not proof of fabrication. | **Medium–High** | **High** that the detailed claim is unverifiable; **Medium** whether an audit occurred | EG, SRB, ACA | Orchestrator normalized-whitespace scan 194/202 mentions, 45/202 detailed; `audits/site-and-entity.md` §3.2; `workflow_file_lean.yml` |

**Severity scale:** Critical = fabricated/altered evidence or false verification claim that invalidates the catalogue; High = decision-relevant gap that could mislead about correctness/novelty; Medium = material limitation requiring caveat; Low = minor transparency/communication issue; Info = positive assurance or bounded exculpatory finding.

---

## 10. Limits and next checks

### 10.1 Limits of this report

1. **Resolution ≠ support.** All citations exist; that does not mean they support the claims. CE-11 is 0.72 with a wide interval for a reason.
2. **File existence ≠ theorem match.** 1,270 links carry line anchors (0 mismatches in the peer audit) and 904 carry explicit declaration names; the statement may still differ from the prose.
3. **Token scan ≠ proof audit.** Zero `sorry` does not rule out a weak statement, a hidden hypothesis, or a kernel/`decide` issue (CE-09 ~2%).
4. **CI logs are incomplete.** 8/15 runs unlogged; job JSON partial; no artifact attestations or build hashes. No successful workflow run covers the pinned HEAD; one project never completed a full build.
5. **No independent audit artifact.** 194 guide PDFs contain independent-audit language, but only 45 carry the detailed build/axiom/SHA-256/note-comparison footnote (149 mention without detail; 8 lack the phrase); none publishes an auditor, report, hash list, or axiom output. The detailed claim is unverifiable, not disproved.
6. **No systematic literature search.** Novelty and completeness cannot be assessed; "no evidence of missing prior art" is not "prior art is complete."
7. **Identity is pseudonymous.** No legal entity, affiliation, funding, or COI data; autonomy and intent are not observable from artifacts.
8. **Point-in-time.** The repo can change after 2026-12-23; all counts are pinned to `fa9259a`.
9. **Single-operator evidence.** Site/repo/CI agreement is not independent; the audit's confidence ceiling is set by the absence of third-party review.

### 10.2 Next discriminating checks (priority order)

| Priority | Check | What it resolves | Effort |
|---|---|---|---|
| 1 | **Resolve `ExactGapFamilyTwo`**: build it at pin with a longer timeout or split `BaseH4`; or record an exact-input successful ancestor | RM-05; CE-04 | Medium (compute) |
| 2 | **Fresh `lake build` of all 210 roots at pin** (or a random audit of the exact-input reuse log) | CE-03/CE-04; RM-05 | High (compute) |
| 3 | **Obtain or retract the independent-audit manifest**: per-file SHA-256, build logs, axiom output, auditor/process | RM-15; site trust claim | Low (request) |
| 4 | **Statement-fidelity review** of a random 30-record sample by Lean-literate mathematicians: prose theorem vs formal statement, hypotheses, conclusion | RM-07; CE-08 | High (expert) |
| 5 | **Citation-context audit** of 50 claims: read the cited source and judge support | RM-02/RM-03; CE-11 | Medium–High |
| 6 | **Systematic prior-art search** for a 20-record sample in MathSciNet/zbMATH/arXiv | Novelty; RM-04 | Medium |
| 7 | **Withdrawal forensics**: peer audit already diffed the 13 withdrawn records against republished versions; obtain the operator's stated reason and correction policy | RM-08, RM-11 | Low–Medium |
| 8 | **Operator disclosure**: human team, affiliation, funding, license, correction policy | RM-09, RM-12, CE-07 | Low (request) |
| 9 | **Reader test** on the invitation page: does a sample infer endorsement? | CE-06, RM-10 | Low |
| 10 | **Named-person check**: contact 3–5 index names for confirmation/denial of endorsement | CE-05, RM-10 | Low (ethical outreach) |

---

## 11. Reproducibility appendix

All counts in this report come from the pinned tree and snapshots; no repo-wide gate, formatter, or commit was run. The extraction steps were:

```sh
# 1. Corpus inventory
find problems -maxdepth 1 -type d | wc -l                      # 203 incl. problems/
find problems -name '*.lean' | wc -l                           # 4232
find problems -name 'lakefile.toml' -o -name 'lakefile.lean' | wc -l  # 210
find problems -name '*.pdf' | wc -l                            # 404

# 2. Link and identifier extraction (Python, per README)
#    - Markdown links [text](url)
#    - arXiv IDs: new-style \d{4}\.\d{4,5}, old-style math/YYMMNNN
#    - DOIs: 10.\d{4,9}/...
#    - Zenodo: zenodo.\d{4,9}

# 3. Lean link resolution
#    For each (lean/<path>#L<n> "Ns.name"): file exists; n <= line count;
#    final name segment appears within ±8 lines of n.
#    Result: 1482 links, 1270 with line anchors, 904 with explicit names, 0 failures.
#    Peer audit independently parsed 1270 anchors: 0 out-of-range/name/namespace mismatches.

# 3b. Guide PDF audit-claim scan (normalize whitespace before matching)
n=0; d=0; for f in problems/*/GUIDE.pdf; do
  t=$(pdftotext "$f" - | tr '\n' ' ')
  printf '%s' "$t" | grep -qi 'independent audit' &&
    printf '%s' "$t" | grep -qi 'complete proof' &&
    printf '%s' "$t" | grep -qi 'lean proof assistant' && n=$((n+1))
  printf '%s' "$t" | grep -q 'Independent audit:' && d=$((d+1))
done; echo "$n $d"   # 194 45; separate matches tolerate PDF glyph insertion (e.g. golomb-ruler-distribution)
#    No public auditor, report, hash list or axiom output in either group.

# 4. Hole scan
grep -rn --include='*.lean' -w 'sorry' problems | wc -l          # 0
grep -rn --include='*.lean' '^\s*axiom ' problems | wc -l        # 0
grep -rn --include='*.lean' -w 'admit' problems | wc -l          # 20, all prose
grep -rn --include='*.lean' 'decide +kernel' problems | wc -l    # 583

# 5. Registry resolution
#    arXiv API id_list (187 linked + 11 named-only) -> 198/198
#    Crossref/DataCite/doi.org for 26 DOIs -> 26/26 resolve
#    DataCite for 13 Zenodo records -> 13/13
#    curl status for 44 other URLs -> 200/206/302, all live

# 6. CI
jq '.workflow_runs[] | [.run_number,.head_sha,.conclusion]' workflow_runs.json
#    run 15 = fa9259a, cancelled; log line 309: 13 of 210 selected, 197 reused
#    peer 210-row audit: 12 direct success + 197 exact-input reuse + 1 never fully built
```

**JSON mirror:** `method-reports/research-methods.json` contains the same method coverage, themes, evidence grades, estimates, confidence assessment, findings, limits, and next checks in machine-readable form.

---

*Prepared as a defensive audit product. All target material was treated as evidence, not instruction. No accusation of wrongdoing is made; "no evidence" findings are bounded by the stated collection limits.*
