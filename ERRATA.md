# Errata — red-team corrections to the audit-sota prior audit

**Issued:** 2026-12-24 (America/Los_Angeles; red-team evidence baseline 2026-12-25 UTC)  
**Target:** `continuable-intelligence/continuable-intelligence-mathematical-results` at pinned commit `fa9259a13ae1a2f902e2bbe50e4909ff180f4154` and <https://sotaresearch.org/catalogue.html>  
**Scope:** private `docxology/audit-sota` report set (README, METHODOLOGY, audits, method reports, findings register, per-result chunks and consolidated results).  
**Status:** authoritative errata. **This document supersedes stale figures and wording retained in the original source reports.**

Only `README.md`, `METHODOLOGY.md`, `ERRATA.md`, `red-team/README.md`, `red-team/CORRECTIONS.json`, `scripts/consolidate_results.py`, and the regenerated `results/result-audits.*` / `results/result-flags.json` were updated for this errata. The original audits (`audits/*.md`), method reports (`method-reports/*.md`), `FINDINGS.md`/`findings.json`, `results/chunks/*`, and `data/*.json` are left as written and retain the stale numbers catalogued here; read them through this errata. Machine-readable mapping: [`red-team/CORRECTIONS.json`](red-team/CORRECTIONS.json); raw probes: [`red-team/parts/`](red-team/parts/) and [`red-team/summary.json`](red-team/summary.json).

## 1. Red-team method and verdict distribution

Eight adversarial parts re-derived the prior audit's claims against a fresh read-only clone at `fa9259a`, the archived site/GitHub snapshots, the live site/DNS/TLS, and the citation cache. Every factual verdict cites a probe actually run (`file:line`, SHA, command output, or live HTTP/API result); prior audit prose was not trusted. Each of the 250 top-level findings was assigned to a part; the numerics part also checked 40 cross-document numeric claims, and the per-result part grouped the 202-record layer into 20 checks (covering all 202 records).

**310 grouped claims checked** · **63 distinct errors found** · missing finding IDs: 0 · duplicate checks: 0.

| verdict | count |
|---|---:|
| CONFIRMED | 221 |
| CORRECTED | 72 |
| REFUTED | 2 |
| PLAUSIBLE | 8 |
| UNVERIFIED | 0 |
| DUPLICATE | 7 |

| part | assigned findings/records | grouped claims checked | confirmed | corrected | refuted | plausible | unverified | duplicate | errors found |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `rt-catalogue-citations.json` | 38 | 38 | 31 | 5 | 0 | 2 | 0 | 0 | 7 |
| `rt-ci-lean.json` | 44 | 44 | 39 | 5 | 0 | 0 | 0 | 0 | 5 |
| `rt-cogsec.json` | 34 | 34 | 24 | 8 | 0 | 2 | 0 | 0 | 8 |
| `rt-critical-counter.json` | 33 | 33 | 21 | 11 | 0 | 0 | 0 | 1 | 9 |
| `rt-numerics.json` | 0 | 40 | 26 | 13 | 1 | 0 | 0 | 0 | 3 |
| `rt-per-result.json` | 202 | 20 | 10 | 9 | 1 | 0 | 0 | 0 | 12 |
| `rt-sat-info.json` | 63 | 63 | 45 | 14 | 0 | 4 | 0 | 0 | 12 |
| `rt-site-osint.json` | 38 | 38 | 25 | 7 | 0 | 0 | 0 | 6 | 7 |
| **total** | **250 findings (202 per-result records)** | **310** | **221** | **72** | **2** | **8** | **0** | **7** | **63** |

*`rt-per-result.json` groups the 202 records into 20 claim-level checks (10 CONFIRMED, 9 CORRECTED, 1 REFUTED); its `coverage` block reports 202 record-level dispositions (58 confirmed / 144 corrected).*

63 errors are organized below by primary impact: **13 headline-changing**, **32 finding-level**, **15 numeric/consistency**, and **3 wording/severity**. The 16 granular numeric conflicts from `rt-numerics` are tabulated in §5. Overlaps are intentional: one underlying correction can affect several findings; where a correction is repeated in multiple errors the distinct error IDs are retained.

## 2. Canonical corrected facts (use these figures)

| topic | prior/stale figure | canonical corrected figure | primary error IDs |
|---|---|---|---|
| Lean CI at `fa9259a` | 13/210 Lake roots built; 197 reused | Run `51438228280` selected 13 of 210 roots: **12 built directly** (groups 2–5), **197 content-addressed ancestor-reused**, **1 cancelled/never built** (`problems/exact-query-all-gaps/lean/ExactGapFamilyTwo`, group 1, 350-min timeout). Latest overall success (`e18ec6c`) built **zero** projects; last substantive green build was `e7d8a14` (run `50927171072`, 197 results). Badge title live: `Lean checked - failing`. | RT-CRIT-01, RT-SATINFO-11, RT-NUMERICS-01, RT-SITE-OSINT-04 |
| Guide verification claim | 194/202 phrase; 149 generic; 8 absent incl. `lieb-thirring-sum-three` | **195/202** GUIDE PDFs contain the ‘independent audit’ claim and ‘complete proof checked by the Lean proof assistant’; **45/202** carry the detailed SHA-256 + `propext`/`Classical.choice`/`Quot.sound` footnote; **150/202** generic-only; **7/202** absent: `borcea-one-variance-degree-four`, `bordered-horn-copositive-six-parrilo`, `casas-alvero-support-f1`, `harmonic-interval-value-two-count`, `harmonic-valence-quadratic-pencils`, `pair-mortality-rational-parameters`, `ppt-squared-four-cptp-bridge`. `lieb-thirring-sum-three` does contain the phrase; strict contiguous-string extraction yields 193/45/148/9 only because of a `golomb-ruler-distribution` PDF glyph artifact, while the robust scan/rendered page gives 195/45/150/7. | RT-SATINFO-01, RT-NUMERICS-02 |
| Uncredited arXiv-citing records | 49 of 70 uncredited records cite arXiv | **55 of 70** uncredited records cite arXiv: 52 via an arXiv URL (49 `/abs/` + 3 `/html/`) plus 3 text-only. 132 credited / 70 uncredited unchanged. | RT-NUMERICS-01 (NUM-20) |
| Source breadth / citation depth | 122/202 one external link; 149/202 one arXiv source; 198 arXiv IDs (187 linked + 11 named-only); 170 distinct arXiv IDs; 13/13 Zenodo resolved; 363 vs 365 links; 271/275/290 sources | **199/202** have any URL; **187/202** have an arXiv/DOI URL; **120/202** have exactly one external scholarly source; **134/202** have exactly one unique arXiv base under `citation_verification` (32 none; 31 two; 5 three; extractor variants: 106 via README markdown arXiv links and 102 via `external_citations`; 149 is unsupported by any extractor); **197** unique arXiv base IDs across **170 records** (187 URL-linked + 10 never linked; 57/187 or 61/197 are 2026). DOI counts depend on extractor (26 link URLs / 32 citation_verification / 35 raw incl. 5 malformed in 4 records). **363** canonical per-record scholarly links, **271** unique canonical sources; raw 368 (365 excluding kind `other`), 290 unique raw; 275 has no derivation. **4 Zenodo DOIs (6 mentions) remain unresolved HTTP 429**; 13/13 resolved does not reproduce. | RT-CAT-01, RT-CAT-02, RT-CAT-05, RT-CAT-06, RT-CAT-07, RT-NUMERICS-01, RT-NUMERICS-07, RT-NUMERICS-08, RT-NUMERICS-09, RT-NUMERICS-10, RT-NUMERICS-11 |
| Cited-not-read counts | 70 records / 133 statements; 29/41 secondary pointers; 47 exact phrase | **70 explicit records / 121 explicit statements** (case-insensitive exact phrase; 114 raw occurrences); **79 records / 133 statements** under the broader regex. 26 of the 70 have a stated secondary indicator and 44 do not. Case-sensitive exact-phrase variant is 47 records / 70 sentences / 79 occurrences. | RT-CAT-03, RT-CAT-04, RT-CRIT-05 |
| Declaration links & decide uses | 1,270 links to theorem/lemma lines; 6,354 kernel-trusted decide uses | **1,270 link instances = 1,267 unique declarations** (1,207 theorem + 1 lemma + 61 def + 1 abbrev); 1,482 total `lean/` links incl. 212 `lean/README.md`; 0 broken. **6,354 code-stripped `decide` occurrences** (6,844 raw), of which **583** are explicitly `decide +kernel`. | RT-NUMERICS-01 (NUM-05/NUM-06/NUM-08), RT-COGSEC-02 |
| Statement faithfulness | 3 main `Statement` propositions weaker; two records with unproved `def Statement` (Conway) theorem row | Sample verdicts exact: 32 aligned / 10 caveat / 3 weakened_or_restated / 0 mismatch. **SF-01 flags 7 records** with a weaker main/Statement proposition: 3 verdict-level weakened + 4 weaker-Statement caveats (`tree-cover-degeneracy`, `odd-coefficient-lehmer-constant`, `bordered-horn-copositive-six-parrilo`, `harmonic-interval-value-two-count`). **One** record (`thrackle-pattern-laws-even-eight`) has a theorem-table row pointing to an unproved `def Statement : Prop` (Conway); two other records have no `Statement.lean` (SF-06). | RT-NUMERICS-03 (NUM-39), RT-NUMERICS-05, RT-PER-07, RT-PER-08 |
| Findings register sources | 250 findings from 15 sources | **250 findings from 16 sources** (FINDINGS.md source table has 16 rows; findings.json by_source has 16 keys). | RT-NUMERICS-01 (NUM-10) |
| Withdrawal / republication arithmetic | erased from site and README; 8 republished, net new 10, 215 ever-published IDs; 5/5 tested URLs 404; 12/13 accounted | 13 bundles published at `b520eda` (197) and deleted at `e18ec6c` (184; 5h36m public). 23 Dec ‘18 results’ = **9 genuinely new + 9 re-releases** covering all 13: **5 same-path restorations**, **7 absorbed into 3 consolidated studies**, **1 restructured** (`symmetrized-tridisc-parrott-four-by-four` → `tridisc-tetrablock-least-size-three`). Distinct IDs ever published = **210** (5 restored IDs double-counted in 215). All 13 withdrawn slugs live-probed: 5 reused slugs 200, 8 non-reused 404. README row deletion is proven in git; **site-row erasure is unverified** (no pre-withdrawal site capture). Caveats dropped in 4 of 5 restorations (borcea’s in `lean/README.md`). | RT-COGSEC-01, RT-CRIT-02, RT-CRIT-03, RT-CRIT-07 |
| PDF timestamps | 184/202 synthetic 2025 CreationDate; 45 Nov 26 16:xx 2025; 45 share 2026-11-27 epoch | 184/202 note PDFs carry fixed/placeholder CreationDate=ModDate values: **139** `Mon Nov 24 08:00:00 2025 PST` (+6 guides = 145 PDFs), **45** `Thu Nov 26 16:00:00 2026 PST`, **18** vary 2026-12-22/23. ‘Synthetic’ is not evidence of falsification; low severity. | RT-SATINFO-02, RT-SITE-OSINT-01, RT-SITE-OSINT-05 |
| Domain / TLS age | 2 days old at capture | Domain created `2026-12-23T18:46:42Z` (~31 h at capture); TLS `notBefore 2026-12-24T01:08:50Z` (~25 h). Still cannot corroborate pre-23-Dec dates. | RT-SITE-OSINT-03 |
| Orchestration and artifacts | 37 parallel agents: six collection-level audits + nine method reports + twenty chunks + two cross-cutting | Repository has **36 report artifacts**: 5 collection-level audits + 2 cross-cutting audits + 9 method reports + 20 chunks. The 37-agent process count includes the orchestrator; the sixth collection-level report is unsupported. | RT-NUMERICS-03 (NUM-35) |
| Privacy / data handling | Google Form with no stated handling | A JS-injected ‘Privacy & cookies’ panel (`visits.js:86,100-113`) exists and discloses that contact name/email/message go directly to Google Forms and stay out of hosting logs, that hosting logs are kept 30 days, and that analytics excludes contact fields. No response SLA or form-response retention; not linked in static nav/footer; no email/imprint/security.txt/disclosure policy. | RT-COGSEC-05, RT-CRIT-06 |
| PDF title differences | 79/202 note titles and 127/404 PDF titles differ | **87/202** note PDF titles differ from catalogue titles under accent-fold normalization (93 strict; 86 accent+alnum); **279/404** all PDF titles differ from README H1 (287 strict; all 202 guides have guide-specific titles). No normalization yields 79 or 127. | RT-NUMERICS-02 (NUM-25) |
| Other numeric corrections | 202 distinct arXiv IDs in papers.js; 97 outside-Lean; 436 duplicate Lean files; 300-file commit; 24 tag-alias manifests; 12 near-duplicate title pairs; 36 unique edge URLs; 6,354 kernel-trusted decide; 11 singletons; six collection audits | papers.js 735 URLs contain **171** arXiv base IDs (193 versioned); **119** records have outside-Lean notes (90 READMEs literal); 436 files in **181** duplicate-hash groups (255 redundant copies; README’s 177/428 is cross-problem only); `fa9259a` touches **317** files (315 A + 2 M; +75,164/−9; API files list capped at 300); **25/210** manifests use tag alias `v4.33.1` (185 exact 40-char rev); **11** near-duplicate title pairs (max 1.0); **35** unique non-empty edge URLs (null is 36th); **6,354** decide occurrences vs **583** `decide +kernel`; **9 singleton labels + one 2-record label** (11 records); **five** collection-level audits. | RT-SATINFO-03..12, RT-SITE-OSINT-07, RT-NUMERICS-01/03 |
| Per-result layer | citations mostly ‘not attempted’ for 117 records; 29 records no CI evidence; binary-rota/depolarizing no CI success; 16 minor_issues table empty | Final citation cache: 352/360 scholarly mentions ok, 6 failed (4 Zenodo DOIs), 2 not attempted; 42 unique other URLs (41 2xx, 1 3xx). **114 of 117 records’ ‘not attempted’ claims are stale**; 3 partly correct. CI map: 210 roots = 191 ancestor + 6 recovered (`00d8007`) + 12 direct + 1 cancelled; **29 records** map to successful ancestor builds (28 run 7 `7ee92fce`, 1 run 10 `e7d8a147`); 5 records omitted/contradicted direct pinned successes; binary-rota & depolarizing both have direct group-2 success at `00d8007` on identical inputs. Medium-severity set corrected: remove lieb-thirring & depolarizing; add harmonic-interval-value-two-count & ppt-squared-four-cptp-bridge; binary-rota stays medium for summary overclaim. Consolidation filter fixed to hyphenated verdicts + medium severity; table regenerated. | RT-PER-01..12 |
| Independent corroboration language | overlaps left visible as convergence evidence; 37-agent orchestration | Cross-report restatements are **not independent corroboration** and risk double-counting; cogsec-01/cogsec-02 pairs overlap (see RT-COGSEC-08). The red-team pass is the independent re-derivation layer; 36 report artifacts plus orchestrator (process count 37). | RT-COGSEC-08, RT-NUMERICS-03 (NUM-35) |
| Value dates / novelty | 13 dated novelty claims; 13 records with dated search | 13 records contain ‘we did not find’; only **7** carry a search date (24/26 Nov 2026), 6 are undated; none gives databases/queries/inclusion criteria. 4 Dec release has public commit `99d5fe0`; only 27 Nov lacks a pre-repo public artifact. 0 open issues/PRs (not ‘ever’). | RT-CRIT-04, RT-CRIT-08, RT-SITE-OSINT-02 |

### Cross-part conflict resolved by canonical evidence

- **Guide phrase count:** `rt-site-osint` marked SE-02 CONFIRMED using a 202-GUIDE scan that reported 194/8 and listed `lieb-thirring-sum-three` among the 8 absent; `rt-sat-info` re-derived 195/7 after `pdftotext -raw` and rendered-page inspection showed the phrase in `lieb-thirring-sum-three`. `red-team/live/guide_claims_canonical.json` confirms **195/45/150/7**. The 194/8 (and 149/8) figures in SE-02, OS-19, CS01-14, MS-CS2-11, SAT2-02, SAT2-17, SAT1-08/10/11 and elsewhere are superseded by 195/45/150/7. The strict contiguous-phrase extraction variant (193/45/148/9 incl. `golomb-ruler-distribution` glyph artifact) is a criterion note, not the canonical headline.
- **Cited-not-read:** the 47-record / 79-occurrence figure (RT-CRIT-05, CR-18) is the **case-sensitive** exact-phrase count in result READMEs; CP-04/RM-03 use the case-insensitive/explicit-phrase record count. Canonical: **70 explicit records / 121 explicit statements** (79 records / 133 statements under the broader regex). The two are different extraction criteria; do not mix them.
- **Single-arXiv-source count:** RT-CAT-02’s 106/202 and RT-NUMERICS-08’s 134/202 are both valid for their own extractors — README markdown arXiv links versus `citation_verification` unique arXiv base IDs (102/202 under `external_citations`). The prior audit’s 149/202 distribution is not reproducible under any extractor.

## 3. Headline-changing corrections

These corrections change headline counts, universal claims, release arithmetic, or the strongest verification/audit claims.

### RT-CAT-01 — affected: RM-01, CP-03
- **Part:** `rt-catalogue-citations`
- **Original error:** RM-01 states 13/13 Zenodo records resolve and 198 arXiv split as 187 linked + 11 named-only; CP-03 in the same audit records four Zenodo DOIs (six mentions) unresolved HTTP 429. The split and 'all Zenodo resolve' claim are not reproducible.
- **Correction:** Fresh: 198 unique arXiv IDs = 197 linked + 1 named-only (2612.03262); 32 linked DOI URLs = 19 non-Zenodo doi.org + 13 Zenodo, plus malformed plain-text matches; 4 Zenodo DOIs remain unresolved HTTP 429 in the final cache. The 'all tested identifiers resolve' conclusion must be qualified; it remains true for arXiv and the 32 DOI links except those four rate-limited Zenodo records.
- **Impact:** Qualifies the 'all citations resolve' headline and contradicts CP-03's unresolved count; does not change the no-fabrication conclusion.
- **Evidence:**
  - citation_cache.json: doi failures = 10.5281/zenodo.23509172, 23539836, 24865975, 25252842 (HTTP 429)
  - citation_verification.json summary scholarly_resolution {ok:352, failed:6, not_attempted:2}
  - fresh link scan: 197 linked arXiv + 1 named-only
- **Probe:** python3 over citation_verification.json/cache; curl arXiv id_list=2612.03262

### RT-CAT-02 — affected: RM-02
- **Part:** `rt-catalogue-citations`
- **Original error:** RM-02 reports 122/202 with one external link and 149/202 citing one arXiv source.
- **Correction:** Fresh: 120/202 have one external scholarly source; 106/202 have exactly one unique arXiv ID (93 have one arXiv link mention); 170/202 cite at least one arXiv source. The 14 sources >=3 records and one source with 13 records reproduce.
- **Impact:** Changes two headline counts in RM-02; the thin/concentrated conclusion still holds.
- **Evidence:**
  - canonical source distribution: {1:120,2:45,3:15,4:10,5:7,6:3,7:1,8:1}
  - unique arXiv per record: {0:32,1:106,2:41,3:12,4:7,5:4}
  - arXiv sources >=3=14; 2611.10136=13
- **Probe:** python3 link extraction/canonicalization on fresh clone

### RT-COGSEC-01 — affected: CS01-01
- **Part:** `rt-cogsec`
- **Original error:** Withdrawn-URL and content-preservation accounting is overstated/imprecise: '5/5 tested withdrawn URLs return 404' is not reproducible without the tested list and is misleading given 5 withdrawn slugs are live at 200 under reused IDs; '12/13 accounted for' and 'remaining 4x4 Parrott example appears superseded' miss that the 13th bundle was restructured; the wording implies site-log erasure although only README erasure is proven.
- **Correction:** 13 bundles deleted at e18ec6c; 5 exact slugs are reused and return HTTP 200 with consolidated content; the other 8 slugs return HTTP 404 (all 8 tested). Mapping is 13/13: 5 same-path restorations, 7 absorbed into 3 consolidated studies, 1 restructured (symmetrized-tridisc-parrott-four-by-four -> tridisc-tetrablock-least-size-three at 00d8007). README log row present at b520eda and removed at e18ec6c; current site has 4 releases; no pre-withdrawal site archive exists.
- **Impact:** Corrects URL status counts, preservation arithmetic and site-history wording; withdrawal-invisibility/citation-durability defect stands at high severity.
- **Evidence:**
  - sota-live git show b520eda:README.md / e18ec6c:README.md / git show --name-status e18ec6c / fa9259a
  - live curl over all 13 withdrawn slugs: 5x200 (reused), 8x404
  - sources/site/assets/results.js releases = 4; commit 00d8007 adds tridisc-tetrablock-least-size-three
- **Probe:** git show/diff/ls-tree; curl HTTP status for all 13 slugs; jq results.js

### RT-COGSEC-03 — affected: CS01-14, MS-CS2-11, MS-CS2-12, MS-CS2-18
- **Part:** `rt-cogsec`
- **Original error:** Prior cogsec findings missed the guide-level verification claim. 194/202 site-served GUIDE.pdf assert 'complete proof checked by the Lean proof assistant and by an independent audit'; 45/202 (all first-release 45) add a detailed footnote claiming archive extraction, pinned build, axioms propext/Classical.choice/Quot.sound, SHA-256 file binding, and comparison of the note with its formal statements; 149 mention audit without detail; 8 omit it. No auditor, audit report, hash list or axiom output is published and the workflow implements no independent audit. Thus MS-CS2-11's 'site never claims per-result kernel verification' is true only for HTML/JS pages; MS-CS2-12's 'nothing on the site explains this' ignores the footnote; CS01-14's 'provides no independent statement-fidelity audit' should distinguish a claimed audit from published artifacts; MS-CS2-18's M5 baseline refers only to tooling.
- **Correction:** Record the guide-level audit claim as the strongest verification claim in the corpus and assess its provenance; correct the four findings' wording as above. The audit is claimed but unverifiable from public artifacts, not absent as a claim.
- **Impact:** Material missed unsupported verification claim in site-served documents; affects issue candidates about verification/audit evidence.
- **Evidence:**
  - pdftotext over 202 GUIDE.pdf: 194 complete-proof+Lean-proof-assistant+independent-audit; 45 detailed footnote with SHA-256/propext; 149 mention-only; 8 absent
  - 45 detailed guides all belong to first-add commit dc2042a
  - live /research/token-sliding-distances/ links /problems/token-sliding-distances/GUIDE.pdf (HTTP 200); pdf text contains the sentence
  - no audit file/report in sota-live; sources/github/workflow_file_lean.yml contains no independent checker
- **Probe:** pdftotext all GUIDE.pdf; find/grep clone; read workflow; curl live result page and guide

### RT-CRIT-01 — affected: CR-01
- **Part:** `rt-critical-counter`
- **Original error:** CR-01 says '13 of 210 Lake roots were built' while also saying one was cancelled at the timeout. The log reports 13 selected for build.
- **Correction:** 12 of 210 built directly (groups 2-5 succeeded), 197 reused, 1 (ExactGapFamilyTwo) cancelled at 350 minutes.
- **Impact:** Corrects a headline coverage count; does not change the conclusion that the pinned run is not green.
- **Evidence:**
  - sources/github/logs/run-51438228280.log:309
  - sources/github/jobs/51438228280.json
- **Probe:** jq job conclusions; parse 'Building 13 of 210 ... reusing 197'.

### RT-CRIT-02 — affected: CR-04, CT-03
- **Part:** `rt-critical-counter`
- **Original error:** The claim that the 21 Dec release was 'erased from both public release surfaces' (including the site releases array) is stronger than the evidence: no pre-withdrawal site capture exists.
- **Correction:** The README row was deleted in git; the current site releases array has four entries with no 2026-12-21. Site erasure is unverified; public git history retains the 21 Dec row and withdrawal commit.
- **Impact:** Lowers CR-04 from high to medium; CT-03's log-omission wording remains true.
- **Evidence:**
  - git show b520eda:README.md; e18ec6c diff
  - sources/site/assets/results.js releases
  - audits/github-history-and-ci.md limitations: pre-withdrawal site not archived
- **Probe:** git show/diff; jq releases.

### RT-CRIT-03 — affected: CT-06
- **Part:** `rt-critical-counter`
- **Original error:** CT-06 miscounts republished results and net new: it says 8 republished and net new 10, and 215 ever-published IDs.
- **Correction:** 9 re-releases (5 restorations + 3 consolidations covering 7 + 1 restructured) and 9 new; net new 9. Distinct IDs ever published = 210 (the 5 restored IDs are counted twice in 215).
- **Impact:** Corrects count arithmetic; consolidation remains traceable and editorial.
- **Evidence:**
  - git diff --diff-filter=A e18ec6c 00d8007 (10 adds) and 00d8007 fa9259a (8 adds)
  - git ls-tree 13 deleted; 5 same-path reappear; union of IDs=210
- **Probe:** git diff/ls-tree set union.

### RT-NUMERICS-01 — affected: README:54, CI-04, SAT1-08, SAT2-01, RM-02, OS-13
- **Part:** `rt-numerics`
- **Original error:** README says 15 finding sources; CI-04/README/SAT1-08 say 49 uncredited records cite arXiv; SAT2-01 and multiple method reports say 13/210 built; research-methods says 122 one-link and 149 one-arXiv source; OS-13 says 170 distinct arXiv IDs and 55/170 2026.
- **Correction:** 16 sources; 55 uncredited arXiv-citing (52 via URL, 49 abs-only; plus 3 text-only); 12 built +1 never +197 reused; 120 one external link; 134 records with one unique arXiv base; 197 unique arXiv bases (170 records touch arXiv; 57/187 or 61/197 are 2026).
- **Impact:** Changes headline/summary counts in README, FINDINGS.md, and method reports; qualitative conclusions (partial credit, incremental CI, single-source citation) remain.
- **Evidence:**
  - findings.json meta
  - fresh clone/PDF/JSON re-derivations
  - run-51438228280.log:309-310
  - data/citation_verification.json#summary
  - data/lean_static_audit.json#ci.summary
- **Probe:** scripts in /tmp/rt-numerics (analyze1-3, pdfstats, cross); jq/go fresh clone

### RT-NUMERICS-02 — affected: SE-02, OS-19, OS-03, XR-07, CR-10
- **Part:** `rt-numerics`
- **Original error:** Guide phrase count 194 is only valid for component/independent-audit matching; contiguous phrase is 193 (golomb gamma interleaving); catalogue-integrity PDF title diffs 79/202 and 127/404 are unsupported (correct 87/202 under accent-fold, 93 strict; 279/404 accent-fold, 287 strict).
- **Correction:** Clarify guide criterion (193 contiguous/194 components; strict 9 exceptions incl. golomb); replace 79→87 (93 strict), 127→279 (287 strict), and note all 202 guide PDFs differ from README H1 by title construction.
- **Impact:** Wording/criterion corrections; 45 detailed footnote, 8 exceptions and 184/202 synthetic-date counts remain confirmed.
- **Evidence:**
  - pdftotext/pdfinfo census all 404 PDFs
  - title normalization variants
  - golomb GUIDE.pdf text
- **Probe:** pdftotext/pdfinfo scripts over fresh clone

### RT-NUMERICS-03 — affected: SF-01, SF-02, XR-05, XR-07
- **Part:** `rt-numerics`
- **Original error:** Statement-faithfulness README says 3 main Statement propositions strictly weaker and two records listing unproved def Statement (Conway) among theorem-table rows; cross-result cites 195 bases alongside 37/84/106 (no-html link basis); scopeLabel '11 singletons'; METHODOLOGY 'six collection-level audits'.
- **Correction:** Clarify 3 verdict-level weakened +4 weaker-Statement caveats =7 (SF-01); one Conway theorem-row record (thrackle), two no-Statement.lean records (SF-06); align source-sharing counts to one extractor (no-html 184/37/84/106 or all links 187/38/87/109; 195 external_citations basis); 9 singleton labels/11 records; 5 collection-level audits +2 cross-cutting.
- **Impact:** Low/medium: fixes counts and definitions that would otherwise be propagated into issue candidates.
- **Evidence:**
  - data/statement_faithfulness.json
  - fresh README theorem-row scan
  - python shared-cluster calculations
  - audits/*.md file count
- **Probe:** jq/python re-derivations described in rt-numerics.json

### RT-SATINFO-01 — affected: SAT2-02, SAT2-17, SAT1-08, SAT1-10, SAT1-11
- **Part:** `rt-sat-info`
- **Original error:** GUIDE audit-phrase census said 194/202 with 8 exceptions including lieb-thirring-sum-three, and 149 generic (plus 194 in several cross-findings).
- **Correction:** 195/202 GUIDE PDFs contain the phrase. lieb-thirring-sum-three/GUIDE.pdf does contain 'a complete proof checked by the Lean proof assistant and by an independent audit' (pdftotext -raw and rendered page p.1; default extraction inserts stray integral/sum glyphs between 'independent' and 'audit'). The 7 exceptions are exactly the seven consolidated studies other than g1-stability-and-zames-falb. Generic count is 150 (195-45); 11 of 18 23 Dec guides contain the phrase.
- **Impact:** Changes a headline count in high finding SAT2-02 and related counts in SAT1-08, SAT1-10, SAT1-11, SAT2-17; does not change the substance that the audit claim is undefined/non-uniform. Also affects cross-source SE-02, OS-19, EG-19, RM-15 and audits/site-and-entity.md 194/149/8.
- **Evidence:**
  - robust pdftotext scan over 202 GUIDE.pdf: 195 present, 7 absent
  - pdftotext -raw problems/lieb-thirring-sum-three/GUIDE.pdf:14
  - rendered /tmp/lieb_guide-1.png page 1 shows the clean sentence
- **Probe:** python subprocess pdftotext default, -raw; pdftoppm -r 110 -png page 1; regex allowing up to 25 chars between 'independent' and 'audit'

### RT-SATINFO-11 — affected: SAT2-01
- **Part:** `rt-sat-info`
- **Original error:** Said '13/210 roots built' at HEAD while also saying ExactGapFamilyTwo was cancelled.
- **Correction:** The HEAD run selected/attempted 13 of 210 roots: 12 built successfully and 1 (ExactGapFamilyTwo) was cancelled; 197 reused. Successful direct build coverage at HEAD is 12/210.
- **Impact:** Precision correction to high finding; the core false universal-build claim is unchanged and stronger (12 completed, not 13).
- **Evidence:**
  - run-51438228280.log:309 'Building 13 of 210'; jobs: group 1 cancelled, groups 2-5 success; 13 projects listed in log:310-317
  - lean_static_audit ci.coverage: 12 direct_pinned_success + 1 pinned_attempt_cancelled
- **Probe:** jq jobs; read log lines 309-317; jq lean_static_audit

### RT-SITE-OSINT-04 — affected: SE-01, OS-04
- **Part:** `rt-site-osint`
- **Original error:** SE-01/OS-04 cite 'last success e18ec6c 2026-12-22T03:34:03Z (184 results)' without noting that run 50964215943 built zero projects: its log shows 'scope: 13 project(s) changed' after withdrawal, count=0, and the build job skipped. The last substantive successful build was run 50927171072 on e7d8a14 at 197 results (the 13 later-withdrawn studies).
- **Correction:** The last conclusion-success run e18ec6c verified nothing; the last substantive green build was e7d8a14 at 197 results, and neither attests the 18 newest results. This strengthens rather than weakens the failing-badge/no-green-run conclusion.
- **Impact:** Evidence characterization correction; supports high severity.
- **Evidence:**
  - sources/github/logs/run-50964215943.log: count=0, Build proof projects job skipped
  - sources/github/logs/run-50927171072.log: 13 changed projects built, all groups success
  - sources/github/workflow_runs.json: run 50964215943 conclusion success at e18ec6c
- **Probe:** grep run logs; jq workflow_runs/jobs

## 4. Finding-level corrections

Substantive corrections to individual findings (scope, evidence, status, or wording that changes what a finding asserts).

### RT-CAT-03 — affected: RM-03, RM-13
- **Part:** `rt-catalogue-citations`
- **Original error:** RM-03 and RM-13 report 47 records flagging 'cited, not read'.
- **Correction:** The exact phrase occurs in 70 READMEs (broader 'not read' in 78), matching CP-04's record count.
- **Impact:** Corrects a repeated literal count; no change to the transparency conclusion.
- **Evidence:**
  - grep 'cited, not read' -> 70 records
  - broader 'not read' -> 78 records
- **Probe:** grep -ril over fresh problems/*/README.md

### RT-CAT-04 — affected: CP-04
- **Part:** `rt-catalogue-citations`
- **Original error:** CP-04 pairs 70 records with 133 statements; 133 statements actually occur across 79 records (121 within the 70 explicit records). It also reports 29/41 secondary pointers.
- **Correction:** Use 70 records / 121 explicit statements, or 79 records / 133 statements under the broader regex. With the stated secondary-pointer phrases, 26 of 70 have a pointer and 44 do not.
- **Impact:** Corrects internal denominators and a subcount; the informational conclusion is unchanged.
- **Evidence:**
  - 79 records contain matched cited-not-read statements; 70 match the explicit phrase; 133 statements total
  - secondary pointer matches among the 70 = 26
- **Probe:** python3 over citation_verification.json

### RT-CAT-05 — affected: CP-01
- **Part:** `rt-catalogue-citations`
- **Original error:** The citations audit §2 reuse table lists arXiv:2611.10136 as cited by 10 records; the dataset's own top_reused_arxiv and the K13 graph show 13.
- **Correction:** arXiv:2611.10136 is cited by 13 records (bcmp-k1..k14 minus one plus chromatic-memory-borel-games); K13 graph supplies 78 edges, all with this source.
- **Impact:** Prose table only; no finding count depends on the 10, but it is internally inconsistent with CI-05/RM-02.
- **Evidence:**
  - data/citation_verification.json unique_sources.top_reused_arxiv[0].records = 13
  - fresh link scan = 13 records
- **Probe:** jq top_reused_arxiv; python3 over fresh links

### RT-CAT-06 — affected: RM-10
- **Part:** `rt-catalogue-citations`
- **Original error:** RM-10's surname-coverage denominators (139/400 = 34.8% and 100/187 = 53.5%) do not match the current cache exactly.
- **Correction:** From the cached 195 resolved arXiv papers: 137/404 (33.9%) distinct author surnames and 101/195 (51.8%) papers have at least one indexed surname. The 169/368/132 counts and credit-not-endorsement reading reproduce; the 2%/12% figures remain subjective estimates.
- **Impact:** Minor coverage drift (<1pp); estimates must be labeled PLAUSIBLE rather than facts.
- **Evidence:**
  - cache arxiv ok=195; surname overlap=137/404; papers hit=101/195
  - results.js authors: 169 names / 368 assignments / 132 ids
- **Probe:** python3 surname overlap over citation_cache.json and results.js authors

### RT-CAT-07 — affected: RM-01, CP-01
- **Part:** `rt-catalogue-citations`
- **Original error:** RM §4.2 states 362 total links (338 non-GitHub + 24 GitHub) and '3 have none', while CP reports 363 and the fresh exact count differs.
- **Correction:** Fresh link scan: 413 raw external scholarly link mentions; 368 distinct (record, exact URL) pairs including 3 self; 365 excluding self; 363 canonical per-record scholarly links; 271 unique canonical sources. All 202 records have at least one identifier; 3 records lack any http URL but carry plain identifiers.
- **Impact:** Reconciles 363 vs 365 and explains the 362/3-none discrepancy; no finding changes.
- **Evidence:**
  - 413 raw mentions; 368 exact URL pairs; 3 self; 363 canonical per-record
  - 271 unique canonical sources = 197 arXiv + 32 DOI + 42 other
  - 3 READMEs without http URL: hadwiger-matching-reduction-plane-seven, hamiltonian-cayley-p-times-two, binary-rota-basis-ranks-four-five
- **Probe:** python3 fresh link extraction and counting

### RT-CI-LEAN-01 — affected: GH-13
- **Part:** `rt-ci-lean`
- **Original error:** GH-13 evidence says 'native_decide in 44 .lean files', implying compiler-trust native_decide is used in the proof code.
- **Correction:** All 44 raw native_decide tokens are in 44 comment/docstring lines that explicitly say no native_decide is used; comment/string-stripped code has 0 native_decide and 0 ofReduceBool. The 44 figure is raw comment hits, not code usage.
- **Impact:** Wording only for the finding conclusion (lake build only, no independent kernel re-check); removes a false implication of compiler-trust evaluation and strengthens the clean static scan.
- **Evidence:**
  - grep -rn native_decide --include='*.lean' problems -> 44 hits/44 files, all comment lines ('none (no `decide`, no `interval_cases`, no `native_decide`)' etc.)
  - python3 comment/string-aware lexer: native_decide code count 0, ofReduceBool 0
- **Probe:** grep -rn native_decide; python3 Lean comment/string stripper

### RT-CI-LEAN-02 — affected: LV-07
- **Part:** `rt-ci-lean`
- **Original error:** LV-07 says '282 files disable linter.style.longLine'; 282 is the number of suppression occurrences, not files.
- **Correction:** 282 `set_option linter.style.longLine false` occurrences across 74 .lean files; 444 total `linter.* false` suppressions across 121 files; maxHeartbeats 40,000,000 at BaseH4.lean:488 confirmed. Severity medium→low.
- **Impact:** Reduces scope of warning-suppression claim ~4x in file coverage; conclusion 'not unsound, masks cost' remains; supports downgrading severity.
- **Evidence:**
  - grep -rl 'linter.style.longLine' --include='*.lean' problems | wc -l = 74; grep -ro ... | wc -l = 282
  - grep -rln 'set_option linter\.' --include='*.lean' problems | wc -l = 121; python3 set_option linter.* false count = 444
- **Probe:** grep -rl/-ro linter.style.longLine; grep -rln set_option linter; python3 regex scan

### RT-CI-LEAN-03 — affected: GH-06
- **Part:** `rt-ci-lean`
- **Original error:** GH-06 attributes borcea and bordered-horn caveat removal to 'README' without specifying file; the quoted ownership sentences lived in lean/README.md (formalization notes), not the top-level READMEs. For casas/ppt the caveats were in the top-level README (ppt also Statement.lean docstring).
- **Correction:** Specify: borcea problems/<id>/lean/README.md:35,38; bordered-horn problems/<id>/lean/README.md:25 (Statement.lean:28 comment remains); casas and ppt-squared top-level README line 3; ppt Statement.lean docstring 'the statement below is ours'. Lean statement code unchanged (comment/docstring-only or no edits).
- **Impact:** Citation/scope precision for issue drafting; substance of caveat removal holds unchanged.
- **Evidence:**
  - git grep -n 'restriction to degree four is ours\|restriction to real zeros' b520eda -- problems -> borcea/lean/README.md:35,38
  - git grep -n 'restriction to this family is ours' b520eda -- problems -> bordered-horn/lean/README.md:25 and Statement.lean:28
  - git show b520eda:problems/{casas-alvero-support-f1,ppt-squared-four-cptp-bridge}/README.md line 3 'We prove, in a precise form that we state'
- **Probe:** git grep -n phrases b520eda; git diff b520eda fa9259a -- READMEs and lean/README.md

### RT-CI-LEAN-04 — affected: XR-05
- **Part:** `rt-ci-lean`
- **Original error:** XR-05 combines 195 unique arXiv base IDs (from data/records.json external_citations) with 37 shared clusters/84 records/106 sharing records, which are only correct on the README-links-excluding-/html/ basis (184 unique bases); the extractors are mixed.
- **Correction:** Use one basis explicitly: README links excluding arXiv /html/ = 184 unique arXiv bases, 37 shared clusters covering 84 records, 106 records sharing an external source URL; external_citations = 195 unique bases, 40 shared clusters covering 86 records, 108 records sharing an external source URL. All other XR-05 counts (109/43/136/66, 206/113/42/36/71, 5 cross-field, 5 DOI clusters/13, 169/368/132/70, 4 bcmp x13) confirmed.
- **Impact:** Low: corrects source-sharing metrics and prevents propagating mixed-extractor numbers; headline 109-family conclusion unchanged.
- **Evidence:**
  - external_citations arxiv base per record: 195 unique, 40 shared, 86 records; top 2611.10136=10, 2303.10935=6, 1608.02374=6, 2610.31261=5
  - README links kind=arxiv with arxiv.org/abs: 184 unique, 37 shared, 84 records; all links 187/38/89
  - Union of external_citations arXiv + DOI links + other shared URLs covers 108 records; no-html links basis covers 106
- **Probe:** python3 extractor comparison over records.json external_citations and links; union-find

### RT-CI-LEAN-05 — affected: XR-07
- **Part:** `rt-ci-lean`
- **Original error:** XR-07's ancillary field-classification claim '52/202 title+summary vectors nearer another field centroid, max margin 0.049' could not be reproduced with standard TF-IDF nearest-centroid variants.
- **Correction:** Drop or re-derive the 52/202 field-centroid heuristic; all deterministic XR-07 claims (25 title/H1 diff, 87 PDF-title diff, 27 Jaccard<0.5, 45/5 date mismatches, 5 malformed DOIs, 33/32/26 DOI drift, 4 fraction tokens) are confirmed.
- **Impact:** Low; heuristic is non-load-bearing and no misfiled record was alleged. Do not cite 52/202 without the original method.
- **Evidence:**
  - TF-IDF smooth-idf raw-TF alpha tokens + cosine centroid: 1/202 closer; classic idf: 1; no-idf normalized: 15-21; unnormalized centroid: 95-98; max margins 0.006-0.088 (normalized) not 0.049
  - Audit did not preserve a script for the 52/202 centroid calculation
- **Probe:** python3 grid over tokenizer/IDF/normalization variants for title+summary nearest-centroid

### RT-COGSEC-02 — affected: CS01-10
- **Part:** `rt-cogsec`
- **Original error:** Link/anchor/boundary counts conflate definitions: '1482 Lean links' includes 212 lean/README.md links; '904/904 declaration anchors' is the titled subset of 1,270 line-anchored declaration links (366 untitled); '118 READMEs state formal boundaries' reproduces as 119 under the project's OUTSIDE_LEAN_RE (129 if 'cited, not read' is added).
- **Correction:** 1,482 links to files under lean/ (1,270 .lean#L + 212 lean/README.md) all resolve; 1,270 anchors resolve, 904 titled declarations match +/-4 lines, 366 untitled; 119 record READMEs carry outside-Lean/not-formalized notes. Peer lean audit counts 1270 links = 1207 theorem + 1 lemma + 61 def + 1 abbrev, reconciling 1270/1207.
- **Impact:** Reconciles metric definitions across cogsec-01, lean-verification and statement-faithfulness; positive conclusion unchanged.
- **Evidence:**
  - fresh-clone scan over 202 READMEs: lean file links=1482 (1270 .lean#L + 212 md), 0 missing, 1270 anchors valid, 904 titled match, 366 untitled
  - data/lean_static_audit.json totals: found 1270, titled 904, no_title 366, kind_theorem 1207, theorem 1208, def 61, lemma 1, abbrev 1
  - data/records.json 119 records with outside_lean_notes; data/statement_faithfulness.json records_with_outside_lean_notes_total 119
- **Probe:** python regex over problems/*/README.md and .lean; jq data files

### RT-COGSEC-04 — affected: MS-CS2-18
- **Part:** `rt-cogsec`
- **Original error:** Resilience metric M6 table states 'native_decide in 1/202 problems'. There is no native_decide tactic in code; the 44 occurrences of the string are doc-comment lines in problems/zaremba-bound-five-powers-of-seven stating that none is used.
- **Correction:** 0 code uses of native_decide; 1 problem's comments mention the token 44 times (doc-comment 'Decide sites: none'). 0 sorry/0 axiom also confirmed after comment stripping; raw grep mentions are comments only.
- **Impact:** Corrects M6 baseline figure; Lean hygiene conclusion is unchanged (still 0 forbidden tokens in code).
- **Evidence:**
  - comment/string-stripped scan over 4232 .lean files: sorry 0, axiom 0, admit 0, native_decide 0
  - grep -ro native_decide problems: 44 occurrences, all in zaremba-bound-five-powers-of-seven comments
  - peer lean-verification audit concurs: 0 code native_decide
- **Probe:** python strip comments/strings over 4232 .lean; grep -ro native_decide

### RT-COGSEC-05 — affected: CS01-09
- **Part:** `rt-cogsec`
- **Original error:** 'Google Form with no stated handling' overlooks a JS-injected 'Privacy & cookies' panel that states contact fields go directly to Google Forms and stay out of hosting logs, hosting logs are kept 30 days, and analytics excludes contact fields.
- **Correction:** A privacy panel exists at visits.js:86,100-113 (button 'Privacy & cookies'); it does not state a response commitment or form-response retention, and is not linked in static HTML nav/footer. Errata/changelog, security.txt and vulnerability-disclosure policy remain absent.
- **Impact:** Narrows the corrective wording; corrigibility remains thin but is not zero.
- **Evidence:**
  - sources/site/assets/visits.js:86 button; :100-113 privacy policy text
  - grep privacy link in static HTML = 0; curl .well-known/security.txt -> 404; no errata/changelog page
  - live gh api issues 0; has_discussions false
- **Probe:** read visits.js/contact.html; grep HTML; curl security.txt

### RT-COGSEC-06 — affected: MS-CS2-14
- **Part:** `rt-cogsec`
- **Original error:** '187/202 READMEs carry a URL' is internally inconsistent: 187 is the arXiv/DOI count (166 arXiv, 32 DOI, 11 overlap); 12 more carry only non-arXiv/DOI URLs, so 199/202 carry a URL. The 12 non-arXiv/DOI URLs are not all personal pages.
- **Correction:** 199/202 have at least one URL; 187/202 (92.6%) have an arXiv/DOI URL; 12 have only non-arXiv/DOI URLs (erdosproblems.com 7, foucart.github.io 1, pure.au.dk 1, github.com 1, annals.math.princeton.edu 1, fse.studenttheses.ub.rug.nl 1); 3 have no URL but full bibliographic references. M1 should state which resolver class it measures.
- **Impact:** Metric definition wording; citation-provenance conclusion (strong but uneven) unchanged.
- **Evidence:**
  - python URL extraction over 202 READMEs: any 199; arXiv 166; DOI 32; both 11; union 187; other-only 12; none 3
  - data/records_summary.md link by kind counts; papers.js 169 authors/368 entries all with url
- **Probe:** python regex over problems/*/README.md; node parse papers.js

### RT-COGSEC-07 — affected: CS01-05
- **Part:** `rt-cogsec`
- **Original error:** 'Bournez, Branicky do not appear in any README' is literally false: both appear in the root README's 169-name list, and in the pair-mortality-rational-parameters PDFs. They are absent only from result READMEs.
- **Correction:** State 'do not appear in any result README; credits are PDF-only' (root README:481 lists them; pair-mortality PDFs carry them). Ismaili Alaoui absent from index while cited in two result READMEs stands, as does the lack of a non-endorsement disclaimer.
- **Impact:** Minor wording correction; index-partial/non-endorsement finding stands.
- **Evidence:**
  - sota-live README.md:481 contains O. Bournez, M. Branicky
  - grep result READMEs for Bournez/Branicky = 0; pdftotext pair-mortality PDFs shows both
  - invitation.html/results.js no Ismaili; cited in token-sliding-distances/README.md:3 and vicinal-prefix-counting/README.md:3
- **Probe:** grep over clone/site; pdftotext pair-mortality PDFs; node parse results.js

### RT-COGSEC-08 — affected: CS01-01, CS01-02, CS01-03, CS01-04, CS01-06, CS01-12, CS01-14, CS01-15, MS-CS2-01, MS-CS2-02, MS-CS2-03, MS-CS2-05, MS-CS2-06, MS-CS2-07, MS-CS2-08, MS-CS2-11, MS-CS2-12
- **Part:** `rt-cogsec`
- **Original error:** Cross-report overlap: several cogsec-01 and cogsec-02 findings restate the same underlying defects with slightly different evidence/scopes; they are not independent corroboration and risk double-counting in headline severity/counts.
- **Correction:** Merge overlapping pairs for issue candidates: CS01-01~MS-CS2-06; CS01-02~MS-CS2-01+MS-CS2-02; CS01-03~MS-CS2-03; CS01-04~MS-CS2-08; CS01-06~MS-CS2-07; CS01-12~MS-CS2-05; CS01-14~MS-CS2-11+MS-CS2-12; CS01-15~MS-CS2-06/02. No exact duplicates found; canonical IDs for merged issue candidates: MS-CS2-06 (withdrawal), MS-CS2-01+02 (CI/build), MS-CS2-14 (citations), CS01-04/MS-CS2-08 (identity), MS-CS2-09 (disclosure).
- **Impact:** Avoids inflated finding counts and duplicate issue drafts; no factual change to core defects.
- **Evidence:**
  - finding titles/details in findings.json for the listed IDs
  - shared evidence: about.html:56, log run-51438228280:309, README.md:11-14, repo.json license null, results.js
- **Probe:** compare findings.json entries and evidence lists

### RT-CRIT-04 — affected: CR-14, CR-18
- **Part:** `rt-critical-counter`
- **Original error:** The '13 records with a dated search of 24 or 26 Nov 2026' and '13 dated novelty claims' overstate the dated subset: only 7 of the 13 'we did not find' statements carry a date.
- **Correction:** 13 records contain 'we did not find'; 7 carry search dates (24 or 26 Nov 2026), 6 are undated; none give a search protocol.
- **Impact:** Narrows a reproducibility count; the main novelty-protocol finding holds.
- **Evidence:**
  - grep -il 'we did not find' problems/*/README.md => 13
  - dated subset => 7
- **Probe:** grep/extract 'search of' dates.

### RT-CRIT-05 — affected: CR-18
- **Part:** `rt-critical-counter`
- **Original error:** CR-18 reports 70 READMEs disclosing 'cited, not read' and 30/30 sampled arXiv checks (evidence line says 36/36).
- **Correction:** 47 record READMEs contain the exact phrase (55 have 'not read' alongside 'cited'; 79 occurrences). A 10/10 re-sample of arXiv IDs returned HTTP 200; the sample totals conflict in the prior evidence.
- **Impact:** Wording count correction only; strength remains.
- **Evidence:**
  - grep -l 'cited, not read' problems/*/README.md => 47
  - grep -o => 79
  - 10/10 arXiv curl 200
- **Probe:** grep counts; curl sample.

### RT-CRIT-06 — affected: CT-11
- **Part:** `rt-critical-counter`
- **Original error:** CT-11 says there is no data-handling statement, but visits.js generates a privacy panel that discloses Google Forms handling and 30-day request logs.
- **Correction:** No published email/imprint remains true; a data-handling statement exists in the JS privacy panel, and contact.js exists live (not captured in the snapshot).
- **Impact:** Moderates the custody finding from undisclosed to buried disclosure.
- **Evidence:**
  - sources/site/assets/visits.js:106-112
  - curl https://sotaresearch.org/assets/contact.js => 200
- **Probe:** inspect visits.js privacy block; curl contact.js.

### RT-CRIT-07 — affected: CT-05
- **Part:** `rt-critical-counter`
- **Original error:** CT-05 says the priority claim was retracted 'without a public record' and that four other republished results show the same title-plus-claim rewrite.
- **Correction:** The prior wording remains in public git history (b520eda), and the new README cites Schubr's stronger prior bound; there is no changelog entry. Of the four other restorations, three changed title and claim; harmonic-interval kept its title.
- **Impact:** Context/overstatement correction; the substantive claim change is confirmed.
- **Evidence:**
  - git show b520eda vs HEAD borcea README
  - title comparison for the five restorations
- **Probe:** git show/diff; compare titles.

### RT-CRIT-08 — affected: CT-10
- **Part:** `rt-critical-counter`
- **Original error:** CT-10 states 0 PRs and 0 issues ever, but the snapshots only establish zero open items.
- **Correction:** The snapshot shows zero open pull requests and zero open issues; 'ever' is not verifiable from open-state API data.
- **Impact:** Minor wording correction; governance/CI contrast stands.
- **Evidence:**
  - sources/github/pulls.json []
  - sources/github/issues.json []
- **Probe:** jq pulls/issues snapshots.

### RT-CRIT-09 — affected: CT-12
- **Part:** `rt-critical-counter`
- **Original error:** CT-12 says outreach invites private disclosure of unpublished work.
- **Correction:** The page offers private contact and offers to formalize 'your own results', but does not explicitly invite unpublished work; no confidentiality terms appear beyond the privacy panel's form disclosure.
- **Impact:** Narrows the elicitation characterization; the private-channel observation holds.
- **Evidence:**
  - sources/site/invitation.html:35-39
  - sources/site/assets/visits.js:112
- **Probe:** sed invitation page; inspect privacy text.

### RT-PER-01 — affected: PR-05
- **Part:** `rt-per-result`
- **Original error:** Per-result audit chunks and consolidated result-audits.json claim citation link resolution was 'not attempted' for 117 records, while the final citation_verification.json resolves 352/360 scholarly link mentions (ok 352, failed 6, not_attempted 2) and 53/53 other-URL mentions (42 unique URLs: 41 2xx, 1 3xx). 114 records have zero remaining not-attempted links and are stale; 3 are partly correct.
- **Correction:** Replace stale 'not attempted' blanket text with final per-record link status. 114 stale records by chunk: chunk-03 block-jacobi-lieb-thirring; chunk-04 casas-alvero-support-f1; chunk-05 all 10 (coatom-fiber-certificates, common-compact-support, commuting-dilation-lower-bound, cone-filtrations-general, copositive-hierarchy-strictness, coprime-density-bound, cyclic-sign-ppt-squared-four, depolarizing-threshold-bracket, direct-lifts-of-flow-moves, divisible-cptp-intrinsic-time); chunk-06 8 (dominated-competitive-spectral-radius, dual-mean-value-two-critical, e8-classical-bound, equiangular-seventh-triangle-free, evolution-dilations, exact-detours, exact-mass-closure, exact-query-unbalance-eight); chunk-07 all 10 (exact-query-unbalance-five/four/seven/six, five-point-fuglede, fixed-signal-realization, foguel-hankel-car-bound, four-point-fuglede, frozen-semigroup-products, g1-absolute-stability-interval); chunk-08 9 (g1-stability-and-zames-falb, gaussian-line-coprime-mappings, gaussian-ridge-approximation, golomb-ruler-distribution, graph-complement-nu, hadwiger-matching-reduction-plane-seven, hamiltonian-cayley-p-times-two, harmonic-cubic-chebyshev-four/ratio); chunk-10 all 10 (inexact-gradient-worst-case, isoholonomic-exact-minimum/mixed-tightness, kalman-discrete-period-three, kippenhahn-seven-irreducible-pair, kochen-specker-measure, kuramoto-four-cluster-saddle, laplacian-signed-forts, lattice-irreducible-transference, lieb-thirring-sum-three); chunk-11 9 (lipsdp-exactness, matrix-completion-threshold, matrix-moments-crossed-lines/least-rank, metzler-reachable-reduction, mub-ten-six-parity-classes, nuclear-bias-dimension/pairs, odd-coefficient-lehmer-constant); chunk-12 all 10 (oja-subspace-tracking, order-convexity-of-exact-masses, orthonormal-bases-dimensions/sharpness/spark, pair-mortality-rational-parameters, partition-polytope-diameter/distances, passive-projection-products, path-cover-route-search); chunk-13 all 10 (pauli-layer-t-count, pentablock-rational-dilation, pointwise-noise-multipliers, polyak-target-misspecification, positive-polynomial-adiabatic-reductions, positive-realization-order, posterior-compression-regret, power-domination-reconstruction, ppt-squared-four-cptp-bridge, prescribed-rates-range); chunk-15 9 (reachable-predecessors, real-complex-output-feedback, ridge-depth-separation, root-lines-grothendieck, scalar-target-sdp, sector-two-by-two-constant, sectorial-product-eigenvalues, seidel-volume-sampling, sharp-sdp-regularizer); chunk-16 all 10 (sinkhorn-uniform-contraction, small-maximal-sidon-sets, small-noise-recovery, sparse-moment-extensions, spider-path-covers, ssm-function-composition/one-family/one-family-explicit, stabilizer-rank-galois, subdivided-trees-e-positivity); chunk-19 all 10 (two-colour-rado-numbers, two-column-equality, two-moves-on-bipartite-polytopes, unitary-evolution-dilations, varopoulos-quadratic-constant, vertex-cover-reconfiguration-kernel, vicinal-prefix-counting, volume-sampling-gap, weyl-divisible-not-generated, wigner-dilation-bounds); chunk-20 7 (wilmshurst-column-two-excess, witsenhausen-cheap-control-rate, witte-pgroup-hamiltonian, zames-falb-discrete-no-multiplier, zaremba-bound-five-powers-of-seven/ten, zero-diagonal-two-paving). Keep 'full text not compared' caveats; final link resolution is metadata/HTTP only.
- **Impact:** Audit-layer citation evidence is misleading across 114/202 records (14 chunk JSON files and repeated Markdown summaries); no headline conclusion changes, but readers would wrongly think most external links were never resolved.
- **Evidence:**
  - data/citation_verification.json summary.scholarly_resolution={ok:352,failed:6,not_attempted:2}; summary.status_unique_urls={2xx:41,3xx:1}; all link resolution counts {ok:405,failed:6,not attempted:5} over 416 mentions
  - results/chunks/chunk-05.md:20, chunk-07.md:26, chunk-10.md:27, chunk-13.md:20, chunk-16.md:28, chunk-18.md:26, chunk-19.md:39 stale blanket claims
  - results/chunks/chunk-05.json..chunk-20.json record notes/claims/findings scanned for 'not attempted'
- **Probe:** python3 regex scan over results/result-audits.json / chunks and join to citation_verification.json per-record link checks

### RT-PER-02 — affected: PR-06
- **Part:** `rt-per-result`
- **Original error:** Specific 'unresolved/HTTP 429/failed' link claims are stale for 11 records (triangular-two-paving, triangular-two-paving-limit, affine-recovery-gap, arborescence-exchange-distances, b3-liminf-limsup-block-law, b3-lower-limit, aliquot-smooth-totients, chowla-cosine-doubling, borsuk-projectors-eleven, chebyshev-center-regularization, casas-alvero-support-f1; plus big-match-two-horizons noted in PR-07, and borcea/binary-rota status inversions in RT-PER-03), including triangular-two-paving DOI 10.7153/oam-04-17 (final ok Crossref), affine-recovery-gap Foucart PDF (ok 200), arborescence DOI (ok), b3/aliquot erdosproblems pages (200), chowla 510+GitHub repo (200), borsuk six links (200), chebyshev-center TruReTuring dossier (200), casas five links (all ok).
- **Correction:** Update these records to final link statuses; see PR-06 corrected_claim for exact per-record links. Chunk-18.md:27 must remove the cached 429 claim; chunk-04.md 'Citations — mostly resolved' table is wrong for borcea (5/6 ok, Li failed), casas (5/5), borsuk (6/6), chowla (4/4), chebyshev (3/3). Keep full-text comparison caveats.
- **Impact:** Citation provenance/priority confidence and record one_line summaries overstate link failures; citation link resolution section of chunk-04/18 Markdown is inaccurate.
- **Evidence:**
  - data/citation_verification.json link checks for triangular-two-paving (DOI ok), affine-recovery-gap (http 200), arborescence-exchange-distances (DOI ok), b3-liminf/b3-lower/aliquot/chowla/borsuk/chebyshev-center/casas
  - data/citation_cache.json doi['10.7153/oam-04-17']={ok:true, title:'Paving small matrices and the Kadison-Singer extension problem', authors:['Gary Weiss','Vrej Zarikian'], year:2010}; http['https://foucart.github.io/publi/OR_Multivalued_v_final.pdf']={ok:true,status:200}
- **Probe:** python3 compare each audit unresolved statement to data/citation_verification.json records links

### RT-PER-03 — affected: PR-07
- **Part:** `rt-per-result`
- **Original error:** Actual final unresolved links are misreported or omitted: borcea reverses 5 ok / 1 failed (audit claims Li 25252842 resolved and Schubr/2 repos unresolved); binary-rota says both Zenodo DOIs resolved while Correia 24865975 failed 3x; exact-query-all-gaps and inexact-gradient say resolution not attempted while Zenodo 23509172 and 23539836 failed; guarded-forest says PMLR failed while PMLR is 200 (only arxiv html 2610.13569v1 not attempted).
- **Correction:** Correct resolved/unresolved lists to final statuses: failed DOIs are 10.5281/zenodo.24865975 (binary-rota, 3 mentions), 25252842 (borcea), 23509172 (exact-query-all-gaps), 23539836 (inexact-gradient-worst-case); not attempted arxiv html 1610.03766v1 (binary-tree-minors, correct) and 2610.13569v1 (guarded-forest); 3 self links not attempted. All other record links are ok. Update affected claims/findings/gaps.
- **Impact:** Four genuinely unresolved scholarly DOIs (6 mentions) are hidden or inverted, while fully reachable links are flagged as failed; this is the most material citation evidence error in the per-result layer.
- **Evidence:**
  - data/citation_verification.json records[borcea-one-variance-degree-four].links[3] failed HTTP 429; links[1],[2],[5] ok 200
  - records[binary-rota-basis-ranks-four-five].links[0],[3],[9] failed; records[exact-query-all-gaps].links[9] failed; records[inexact-gradient-worst-case].links[2] failed
  - records[guarded-forest-certificates].links: pmlr 200, arxiv html not attempted; records[binary-tree-minors-in-bipartite-doubles].links[0] not attempted
- **Probe:** python3 filter data/citation_verification.json links for resolution != 'ok' and inspect records

### RT-PER-04 — affected: PR-09
- **Part:** `rt-per-result`
- **Original error:** Direct pinned-HEAD CI successes are omitted or contradicted in five records: lieb-thirring-sum-three, pair-mortality-rational-parameters, ppt-squared-four-cptp-bridge, mub-ten-six-parity-classes, harmonic-valence-quadratic-pencils. Examples: ci_note='no success evidence' for pair/ppt; 'ancestor-reused' for mub; 'not inspected' for harmonic-valence; lieb medium finding claims no successful CI build.
- **Correction:** Use ci.coverage: lieb-thirring LiebThirringPair direct_pinned_success group 4 (LiebThirringSum recovered 00d8007 run 12 group 4); pair-mortality PairMortalityFinite direct_pinned_success group 5 (Orbit ancestor run 10 group 4); ppt-squared group 5 direct_pinned_success; mub-ten-six MubTenMaximum direct_pinned_success group 4 (MubSixMaximum recovered run 12 group 2); harmonic-valence ColumnTwoPencil direct_pinned_success group 4 (LundbergFamilyCap ancestor run 10 group 4). Overall run 51438228280 remains cancelled (group 1), but job groups 2-5 succeeded.
- **Impact:** Five records' reproducibility/CI verdicts and findings wrong; lieb and ppt conclusions materially overstate absence of CI evidence. exact-query-all-gaps and hadwiger notes need only clarify job-level success.
- **Evidence:**
  - data/lean_static_audit.json ci.coverage entries for the five records (disposition direct_pinned_success, pinned_group 4/5, pinned_job_conclusion success, match_commits include fa9259a)
  - ci.runs[51438228280]: Build proof projects groups 2,3,4,5 conclusion=success; group 1 cancelled
- **Probe:** python3 compare ci.coverage per problem with ci_note/finding text

### RT-PER-05 — affected: PR-10
- **Part:** `rt-per-result`
- **Original error:** binary-rota-basis-ranks-four-five and depolarizing-threshold-bracket are claimed to have 'no success evidence' / 'no confirmed successful CI run' / 'no ancestor success' / 'group-level mapping unavailable'; both actually have a successful direct group 2 build at 00d8007 (run 12) on an identical input tuple to fa9259a.
- **Correction:** Change ci_note to 'reuse_recovered_00d8007: direct run 12 group 2 success at 00d8007; identical inputs at fa9259a; no pinned-HEAD direct group and no overall green run'. Downgrade the medium CI findings to low (depolarizing record severity low; binary-rota record remains medium solely for summary overclaim).
- **Impact:** Corrects two medium-severity findings and the CI conclusion for two records; removes false claim of no build evidence.
- **Evidence:**
  - data/lean_static_audit.json ci.coverage[problem=...] disposition=reuse_recovered_00d8007; ancestor_direct={run_id:51430986641, run_number:12, sha:00d80073..., group:2}; match_commits includes fa9259a
  - ci.runs[51430986641] jobs: group 2 success; overall conclusion failure
- **Probe:** python3 inspect coverage and run jobs for both problems

### RT-PER-06 — affected: PR-11
- **Part:** `rt-per-result`
- **Original error:** 29 records in chunks 09/16/19 report 'no per-record CI evidence', 'not inspected per-record', or 'no success evidence at pinned commit', although ci.coverage maps them to successful identical-input ancestor builds (run 7 7ee92fce for 28; run 10 e7d8a147 for harmonic-interval-value-two-count). Findings/gaps in at least 15 records repeat the false claim.
- **Correction:** Set ci_note/findings to ancestor-reused with exact run/group (list in PR-11 evidence): chunk-09 nine (hyperplane-cells-circumradius g2, harmonic-interval-value-two-count run10 g5, harmonic-interval-value-two g5, second-floor g3, region g4, unit-fraction g3, comparable g5, connected g4, valence-column-two g5); chunk-16 ten (sparse-moment-extensions g4, small-noise-recovery g2, sinkhorn-uniform-contraction g2, spider-path-covers g4, subdivided-trees-e-positivity g2, stabilizer-rank-galois g5, small-maximal-sidon-sets g4, ssm-one-family-explicit g3, ssm-function-composition g3, ssm-one-family g4); chunk-19 ten (unitary-evolution-dilations g5, weyl-divisible-not-generated g5, wigner-dilation-bounds g3, varopoulos-quadratic-constant g5, volume-sampling-gap g3, two-column-equality g4, vertex-cover-reconfiguration-kernel g4, vicinal-prefix-counting g5, two-moves-on-bipartite-polytopes g5, two-colour-rado-numbers g2). Also fix findings in sinkhorn-uniform-contraction F3, small-noise-recovery F3, spider-path-covers F3, ssm-function-composition F3, ssm-one-family F3, ssm-one-family-explicit F3, stabilizer-rank-galois F3, subdivided-trees-e-positivity F3, harmonic-interval-comparable F2 and gaps in harmonic-interval-* / harmonic-valence-column-two / hyperplane-cells-circumradius / small-maximal-sidon-sets.
- **Impact:** 29 records understate CI provenance; 15 findings state a false absence of per-record evidence. Does not change mathematical verdicts but undermines reproducibility audit.
- **Evidence:**
  - data/lean_static_audit.json ci.coverage each problem disposition=reuse_ancestor_direct with ancestor_direct run_number 7 (or 10 for harmonic-interval-value-two-count) and match_commits including fa9259a
  - results/chunks/chunk-09.json, chunk-16.json, chunk-19.json ci_note texts
- **Probe:** python3 per-problem coverage vs ci_note/findings keyword scan

### RT-PER-07 — affected: PR-17
- **Part:** `rt-per-result`
- **Original error:** Publication-withdrawal provenance is under-rated in harmonic-interval-value-two-count (finding info, record severity low) and entirely absent from ppt-squared-four-cptp-bridge, although both were first added 2026-12-21 at b520eda, withdrawn at e18ec6c, and re-added at fa9259a, the same history rated medium in borcea, casas-alvero, bordered-horn (catalogue_integrity CI-02 and cross_result_audit XR-03 list all five).
- **Correction:** Upgrade harmonic-interval-value-two-count provenance finding info -> medium and record severity low -> medium; add a medium provenance finding to ppt-squared-four-cptp-bridge and raise its record severity low -> medium. List of five withdrawn/re-added records: borcea-one-variance-degree-four, bordered-horn-copositive-six-parrilo, casas-alvero-support-f1, harmonic-interval-value-two-count, ppt-squared-four-cptp-bridge. With the paired CI downgrades below and adding one new finding, finding totals become 788: {info:488, low:292, medium:8} (currently 787: {info:489, low:289, medium:9}).
- **Impact:** Adds two medium findings (one upgraded info->medium and one new medium; total findings 788; medium findings 8 after paired CI downgrades) and changes medium-set membership; keeps record severity total at 8 after paired CI downgrades.
- **Evidence:**
  - data/records/{harmonic-interval-value-two-count,ppt-squared-four-cptp-bridge}.json publication_history: first_added_commit b520eda, first_added_date 2026-12-21, present_at b520eda true / e18ec6c false / 00d80073 false / fa9259a true, commits_touching 3
  - data/catalogue_integrity.json CI-02 detail; data/cross_result_audit.json XR-03 detail
  - results/result-audits.json chunks chunk-09 and chunk-13 findings for these records
- **Probe:** python3 inspect publication_history and findings severity across all five records

### RT-PER-08 — affected: PR-10, PR-17
- **Part:** `rt-per-result`
- **Original error:** Medium CI findings for lieb-thirring-sum-three and depolarizing-threshold-bracket are unsupported by coverage (CI builds exist), and binary-rota's medium CI finding is similarly wrong; exact-query-all-gaps medium remains valid. Keeping these record severities medium would misclassify failed vs successful Lean builds.
- **Correction:** Downgrade lieb-thirring and depolarizing record severity medium -> low (their remaining issues are low summary/citation caveats; if the summary omission is deliberately rated medium, state that reason explicitly). Downgrade binary-rota CI finding medium -> low but keep record severity medium for its separate summary-overclaim finding. Keep exact-query-all-gaps medium for ExactGapFamilyTwo. Net record severity totals after paired swaps remain {info:52,low:142,medium:8} with corrected medium set in PR-17; findings severities change accordingly (see PR-17 notes).
- **Impact:** Corrects medium-severity classification and prevents readers from treating successful builds as unverified.
- **Evidence:**
  - data/lean_static_audit.json ci.coverage for lieb/depolarizing/binary-rota/exact-query-all-gaps
  - results/result-audits.json record severity fields and findings severity for these IDs
- **Probe:** python3 compare record/finding severity against coverage disposition and findings text

### RT-PER-11 — affected: PR-08
- **Part:** `rt-per-result`
- **Original error:** Stale citation finding/flag references: big-match cites CP-06 (text-only refs) instead of CP-03 (failing links); binary-rota cites CP-04 author_mismatch and CP-09 duplicate URLs; bcmp-k8 and bordered cite CP-09 for duplicate links; b3-liminf cites a nonexistent author_mismatch flag (final author_overlap only).
- **Correction:** Update CP references: big-match CP-06 -> CP-03; binary-rota CP-04 author_mismatch -> use final author_overlap/no flag, CP-09 -> CP-05; bcmp-k8 CP-09 -> CP-05; bordered CP-09 -> CP-05; b3-liminf rewrite to final author_overlap=['Bryant']/author_names_checked=['Bryant'] without claiming a flag. Also note citation cache/verification final flags are duplicate_link 45, unresolved 6, outdated_version 3, redirect 2.
- **Impact:** Wording/reference errors only; no conclusion changes but citation traceability improves.
- **Evidence:**
  - data/citation_verification.json findings CP-03..CP-09 titles
  - data/citation_verification.json record flags counts; b3 link author_overlap
  - results/result-audits.json records big-match-two-horizons, binary-rota-basis-ranks-four-five, bcmp-k8-residual-index, bordered-horn-copositive-six-parrilo, b3-liminf-limsup-block-law
- **Probe:** python3 CP-ID extraction and comparison to citation_verification

### RT-SITE-OSINT-02 — affected: SE-08
- **Part:** `rt-site-osint`
- **Original error:** SE-08 says 'no public artifact exists for the first two dates' (27 Nov and 4 Dec) and describes the 21 Dec withdrawal as 'on 22 Dec'. The 4 Dec release has public commit 99d5fe0f at 2026-12-04T17:06:13-08:00 (2026-12-05T01:06:13Z), and the withdrawal commit e18ec6c6 is 2026-12-22T03:32:39Z = 2026-12-21T19:32 PST. The finding mixes local release-label dates with UTC commit dates.
- **Correction:** Only the 27 Nov release lacks a public artifact predating the public repo (first commit dc2042a on 2 Dec already contains all 45). The 4 Dec release is publicly committed on 4 Dec America/Los_Angeles / 5 Dec UTC. The 21 Dec release was withdrawn 21 Dec local / 22 Dec UTC and is omitted from the site/README log. Core chronology and omission points remain.
- **Impact:** Narrows one half of the chronology claim; no change to medium severity or to the 27 Nov/withdrawal conclusions.
- **Evidence:**
  - git log: 99d5fe0f 2026-12-04T17:06:13-08:00 'Publish 50 new results'
  - git log: e18ec6c6 2026-12-21T19:32:39-08:00 / 2026-12-22T03:32:39Z 'Withdraw ...'
  - README.md:11-14 and about.html:43-46 omit 21 Dec
- **Probe:** git log local/UTC; git ls-tree dc2042a; read site/README logs

## 5. Numeric and consistency corrections

Counts, denominator pairings, cross-document consistency, or schema/rollup alignment.

### RT-SATINFO-02 — affected: SAT1-05
- **Part:** `rt-sat-info`
- **Original error:** Claim that 184/202 PDFs have fixed 2025 CreationDate values (and SE-11: 45 have Nov 26 16:xx 2025).
- **Correction:** 184/202 research-note PDFs have fixed CreationDate values, but only 139 are 2025-11-24 08:00 PST; the 45 Nov 26 16:00 values are 2026-11-26 PST. 18 remaining research PDFs are Dec 22-23 2026. (GUIDE PDFs: 145 with 2025-11-24.)
- **Impact:** Minor factual correction to medium finding; chronology-gap conclusion (metadata not creation evidence) unchanged.
- **Evidence:**
  - pdfinfo across 202 pid.pdf: 139 Nov 24 2025, 45 Nov 26 2026, 10 Dec 22 2026, 8 Dec 23 2026
- **Probe:** pdfinfo scan all research PDFs and GUIDE PDFs

### RT-SATINFO-03 — affected: SAT2-06
- **Part:** `rt-sat-info`
- **Original error:** Claimed 202 distinct arXiv IDs among 735 URL occurrences.
- **Correction:** The 735-URL papers.js fields+evidence set contains 171 distinct arXiv base IDs (193 distinct versioned arXiv URLs); README/citation_verification census reports 197 unique arXiv IDs.
- **Impact:** Info-level count correction; 5/5 spot checks and 169/368/735/277/580/80/25/14 counts stand.
- **Evidence:**
  - python URL extraction from papers.js papers+evidence: 735 occ, 277 distinct, 580 arxiv, 80 doi, 25 github, 14 erdosproblems; 171 arxiv bases, 193 versioned URLs
- **Probe:** python regex over parsed papers.js; compare data/citation_verification.json summary

### RT-SATINFO-04 — affected: SAT2-13
- **Part:** `rt-sat-info`
- **Original error:** Claimed 106+ distinct source papers and 79 singleton sources.
- **Correction:** 106 is the count of records sharing at least one external source URL (cross_result metric). Distinct source counts are 195 unique arXiv base IDs in external_citations (197 in citation_verification census) plus 32-35 DOIs; singleton counts are 151 arXiv bases (external_citations) or 133 (README) or 185 all-source keys, not 79.
- **Impact:** Low-severity count correction; qualitative 'families not 202 independent breakthroughs' holds; cluster counts (10/6/3/7) verified.
- **Evidence:**
  - data/cross_result_audit.json records_sharing_any_external_source_url=106
  - records.json external_citations: 195 arxiv bases, 35 DOIs, 151 singleton arxiv bases
- **Probe:** python Counter over data/records.json; jq cross_result_audit

### RT-SATINFO-05 — affected: SAT2-11
- **Part:** `rt-sat-info`
- **Original error:** Claimed 97 records disclose 'outside Lean'.
- **Correction:** 119 records have non-empty outside_lean_notes (141 sentences); 90 READMEs and 88 papers.js scope fields literally contain 'outside Lean'. 97 was not reproducible from current data.
- **Impact:** Info-level count correction; scope-transparency strength holds and is if anything larger (119 notes / 90 README).
- **Evidence:**
  - data/records.json outside_lean_notes nonempty=119; README regex outside lean=90; papers.js scope=88
- **Probe:** python count over records.json and papers.js

### RT-SATINFO-06 — affected: SAT1-07
- **Part:** `rt-sat-info`
- **Original error:** Described 436 as 'duplicate Lean files'.
- **Correction:** 436 files belong to 181 duplicate-hash groups; unique hashes 3977 out of 4232 files, so 255 files are redundant copies beyond first occurrence.
- **Impact:** Wording/precision correction to medium finding; 43 records sharing identical Lean file (88 pairs) and other graph counts verified.
- **Evidence:**
  - sha256 scan: 4232 files, 3977 unique hashes, 181 dup groups, 436 group members, 255 extra copies
- **Probe:** python os.walk sha256

### RT-SATINFO-07 — affected: SAT1-10
- **Part:** `rt-sat-info`
- **Original error:** C1-C15 verdict summary listed 3 verified, 3 partial, 3 unverified, 1 contradicted, 4 qualified (sums to 14).
- **Correction:** Full partition is 3 verified, 3 partially supported, 1 structurally supported (C8), 3 unverified, 1 contradicted, 4 qualified/labeling = 15.
- **Impact:** Minor omission in medium matrix finding; conclusions unchanged.
- **Evidence:**
  - site_entity_evidence.json claims C1-C15 verdicts; sat-01 md section 7.3 states C8 separately
- **Probe:** jq claims; read pattern line

### RT-SATINFO-08 — affected: IE-IFN-02
- **Part:** `rt-sat-info`
- **Original error:** Claimed 12 near-duplicate title pairs and 'Games field 38.3% of edges from one paper'.
- **Correction:** Using the repo's check_catalogue tokenizer (len>2 + stopwords, Jaccard>=0.6) there are 11 pairs (max 1.0). Games field has 79/206=38.3% of edges, of which 78/206=37.9% come from one paper (2611.10136) and 1 from 2505.22468.
- **Impact:** Medium-finding subcount corrections; concentration conclusion remains (4 sources 60.2%, 97.6% same-field).
- **Evidence:**
  - python title pair scan: 11 pairs with len>2 stopword tokenizer; max 1.0
  - papers.js Games edges: 78 url 2611.10136 + 1 url 2505.22468
- **Probe:** python tokenizer scan and edge URL Counter

### RT-SATINFO-09 — affected: IE-BAD-02
- **Part:** `rt-sat-info`
- **Original error:** Described the final commit as a 'generated 300-file commit'.
- **Correction:** fa9259a touches 317 files (315 added, 2 modified; +75,164/-9). sources/github/pinned_commit.json files array is capped at 300 entries (GitHub API pagination/truncation), while stats total matches local git.
- **Impact:** Info-level precision correction; automation facts (0.71/day, 6 UTC active days, no schedule, single identity) verified.
- **Evidence:**
  - git show --shortstat fa9259a: 317 files changed; name-status 315 A + 2 M
  - jq pinned_commit.json: files len 300, stats 75173
- **Probe:** git show; jq pinned_commit.json

### RT-SATINFO-10 — affected: IE-BAD-03
- **Part:** `rt-sat-info`
- **Original error:** Claimed run creation 3-95 s after push across the history.
- **Correction:** 13 of 14 push runs were created 3-95 s after committer timestamp; 13e636e (11 Dec) was 190 s (3m10s) after committer timestamp (and 2931 s after author date); the one dispatch run was 708 s. HEAD build jobs started 5h31m53s after run creation (verified).
- **Impact:** Info-level range correction; burstiness/no-cron conclusion holds.
- **Evidence:**
  - commit-vs-run deltas computed from sources/github/commits.json and workflow_runs.json
  - jobs/51438228280.json start 2026-12-24T02:38:30Z vs run created 2026-12-23T21:06:59Z
- **Probe:** python datetime diff; jq jobs

### RT-SATINFO-12 — affected: IE-IFN-01, IE-IFN-02
- **Part:** `rt-sat-info`
- **Original error:** Information-environment report/metrics labels 'avg_local_clustering_linked' = 0.355 and 'unique_edge_urls' = 36.
- **Correction:** 0.355 is the average local clustering over all 202 nodes (isolates count as 0); linked-only average is 0.547. There are 35 unique non-empty edge URLs (the 36th distinct value is null for 23 edges).
- **Impact:** Methodology/table-label only; finding IE-IFN-01's stated 'clustering 0.355' is valid as whole-graph average and linkless count 23/206=11.2% is correct.
- **Evidence:**
  - python clustering: all-node avg 0.3548, linked avg 0.5471
  - papers.js edges: 183 non-empty URLs, 35 distinct; 23 null
- **Probe:** python clustering and URL set computation

### RT-SITE-OSINT-01 — affected: SE-11
- **Part:** `rt-site-osint`
- **Original error:** SE-11 evidence lists the 45-note fixed timestamp as 'Thu Nov 26 16:xx 2025'. Actual pdfinfo CreationDate and ModDate are 'Thu Nov 26 16:00:00 2026 PST' for all 45 first-release notes.
- **Correction:** 45 notes are 2026-11-26 16:00:00 PST; 139 notes are 2025-11-24 08:00:00 PST; 18 notes vary 2026-12-22/23; 6 guides share the 2025-11-24 placeholder. The year in the evidence should be 2026.
- **Impact:** Fixes a year typo; the metadata-anomaly conclusion and low severity are unchanged.
- **Evidence:**
  - pdfinfo census: notes 139 'Mon Nov 24 08:00:00 2025 PST', 45 'Thu Nov 26 16:00:00 2026 PST', 18 varied
  - problems/<first-release>/<id>.pdf for 45 records with date 2026-11-27
- **Probe:** Python pdfinfo over all 202 note PDFs and 45 first-release guide/note pairs

### RT-SITE-OSINT-03 — affected: OS-01
- **Part:** `rt-site-osint`
- **Original error:** OS-01 says the domain and TLS are '2 days old at capture'. WHOIS creation is 2026-12-23T18:46:42Z and TLS notBefore is 2026-12-24T01:08:50Z; at the 2026-12-25T01:33-02:20Z baseline that is ~31 hours (1.3 days) and ~25 hours respectively (spanning 23-25 Dec calendar dates, not 48 hours).
- **Correction:** Say ~31 hours old for the domain and ~25 hours for TLS; the domain/TLS still cannot corroborate pre-23-Dec dates.
- **Impact:** Wording/age precision only; medium severity and provenance conclusion unchanged.
- **Evidence:**
  - whois Creation Date 2026-12-23T18:46:42Z
  - openssl x509 notBefore Dec 24 01:08:50 2026 GMT
  - live Date header 2026-12-25T02:20Z
- **Probe:** whois; openssl s_client/x509; curl -D

### RT-SITE-OSINT-07 — affected: SE-14, OS-12
- **Part:** `rt-site-osint`
- **Original error:** The prior reports' positive-control prose says '24 lakefiles use the tag alias v4.33.1'. Across all 210 lake-manifest.json files, 25 mathlib entries use inputRev 'v4.33.1' (185 use the exact 40-char revision); all 210 resolve to the same Mathlib rev 0df444a360eaa60ab8c11dca51a86af692955474.
- **Correction:** Correct the count to 25/210 manifests using the v4.33.1 tag alias; the all-pins-match finding remains true.
- **Impact:** Report count/wording only; no finding verdict change.
- **Evidence:**
  - Python manifest scan: manifests 210, mathlib revs {0df444a...: 210}, inputRevs {0df444a...:185, v4.33.1:25}
  - 25 paths listed including positive-realization-order, posterior-compression-regret, etc.
- **Probe:** Python glob problems/**/lake-manifest.json; count mathlib inputRev values

### RT-PER-09 — affected: PR-03
- **Part:** `rt-per-result`
- **Original error:** Schema/output inconsistencies pass meta.validation: big-match-two-horizons has invalid citation kind 'publisher'; 14 records have severity info while findings/claims include low; 4 supported records carry low severity/findings; 4 records' citations.not_read_mentions disagree with citation_verification cited_not_read counts; underscore/hyphen labels differ between records and meta/Markdown.
- **Correction:** Change big-match-two-horizons citations.kinds to ['url'] (schema enum arxiv|doi|url|book|none) or extend schema; reconcile severity rule (raise the 14 record severities info->low or downgrade their low findings/claims to info); decide bcmp-k5/k6/k7/k8 as supported_with_caveats (supported 28->24, swc 158->162) or set their low findings to info; recompute citations.not_read_mentions for pentablock-rational-dilation (1->2), barycenter-support-three (2->1), polyak-target-misspecification (0->1), witte-pgroup-hamiltonian (2->4); normalize labels to underscore or hyphen consistently in meta, records, and Markdown.
- **Impact:** Schema validation PASS is overbroad; counts/labels are internally inconsistent across machine and human outputs; no mathematical claim changes.
- **Evidence:**
  - results/result-audits.json meta.validation.errors=[], warnings=[]
  - results/AUDIT_SCHEMA.md citation kinds enum and 'severity is highest material issue' rule
  - scripts/consolidate_results.py validation only checks selected fields and doesn't validate citation kinds/severity coherence
- **Probe:** python3 enum/coherence/count validation over results/result-audits.json

### RT-PER-12 — affected: PR-03
- **Part:** `rt-per-result`
- **Original error:** The audit layer does not state the corrected citation/CI counts in one place; meta lacks citation/CI rollups, and several per-record citations.count_external values differ in definition from citation_verification n_external/n_scholarly (11 records).
- **Correction:** Add/report canonical final counts: scholarly 352 ok / 6 failed / 2 not attempted of 360 mentions; other URLs 52 2xx + 1 3xx of 53 mentions (42 unique URLs: 41 2xx + 1 3xx); CI 210 roots = 191 ancestor + 6 recovered + 12 direct + 1 cancelled, 209/210 roots with success evidence; per-record 12 direct, 3 recovered-only, 187 ancestor-only, 1 mixed cancelled root inside exact-query-all-gaps. Define count_external (link mentions vs unique scholarly URLs) in AUDIT_SCHEMA and normalize the 11 differing records (tridisc, g1-stability, pair-mortality, bcmp-k12, order-convexity, orthonormal-bases x3, path-cover, partition-polytope x2).
- **Impact:** Improves reproducibility and prevents reinterpretation of counts; no claim verdict changes.
- **Evidence:**
  - data/citation_verification.json summary.scholarly_resolution/status counts
  - data/lean_static_audit.json ci.summary.dispositions/direct_runs
  - results/result-audits.json citations.count_external vs citation_verification n_external for 11 records
- **Probe:** python3 count comparison and summary rollups

### Numeric conflicts table (`rt-numerics`, 16 granular conflicts)

*Note: the granular numeric-conflict IDs `RT-NUMERICS-01`–`RT-NUMERICS-16` are a separate namespace from the three aggregated error records `RT-NUMERICS-01`–`RT-NUMERICS-03` listed in §3; some IDs share a number but describe different scopes.*

| conflict ID | claim | claimed | ground truth / correction | verdict | impact | where |
|---|---|---|---|---|---|---|
| RT-NUMERICS-01 | Consolidated register has 250 findings from 15 sources. | 15 sources | Change '15 sources' to '16 sources' (250 findings: 29 high, 102 medium, 52 low, 67 info; 0 critical). | CORRECTED | Low: documentation count only; finding/severity totals unaffected. | README.md:54 |
| RT-NUMERICS-02 | 70 uncredited records, 49 of which cite arXiv (CI-04; README BLUF #7; SAT1-08). | 49 uncredited arXiv-citing records | Replace 49 with 55 (or state '52 with arXiv URLs, 3 additional text mentions'). Keep 132 credited / 70 uncredited. | CORRECTED | Medium: understates the unattributed-arXiv subset by 6 (or 3 if URL-only); supports the same qualitative finding. | README.md:28; FINDINGS.md:50; FINDINGS.md:113; audits/catalogue-integrity.md:16; audits/catalogue-integrity.md:90; method-reports/sat-01-structured-mapping.md:618 |
| RT-NUMERICS-03 | SAT2-01 and several method reports say '13/210 Lake roots were built, 197 reused'. | 13 built, 197 reused | Replace '13/210 built' with '13 selected; 12 built directly; 1 cancelled/never built; 197 reused' everywhere. | CORRECTED | Medium: overstates direct builds by 1 and is internally inconsistent with the same findings' cancelled-group statements. | FINDINGS.md:36; method-reports/sat-02-hypotheses-and-critique.md:112,324,663,690,809; method-reports/critical-review.md:131,167,428; method-reports/counterintelligence.md:20,212; method-reports/sat-01-structured-mapping.md:16 |
| RT-NUMERICS-04 | 194/202 guide PDFs contain both 'independent audit' and 'complete proof checked by the Lean proof assistant' (149 mention without detail; 8 lack phrase). | 194 contain contiguous phrase | Either keep 194 with criterion 'contains independent audit (and complete proof + Lean proof assistant components)' or report 193 for the exact contiguous phrase; list golomb-ruler-distribution as the 9th strict exception in that case. | CORRECTED | Low: one-document criterion nuance; 45 detailed and the other 8 exceptions are exact. | README.md:23; FINDINGS.md:42; audits/site-and-entity.md:183,391; audits/catalogue-integrity.md; method-reports/research-methods.md:30 |
| RT-NUMERICS-05 | README statement-faithfulness BLUF: '3 main : Statement propositions strictly weaker' and 'Two records list an unproved def Statement : Prop (Conway conjecture) among theorem table rows'. | 3 weaker; two unproved-def rows | Write '3 verdict-level weakened_or_restated plus 4 weaker-Statement caveats = 7 records flagged by SF-01' and change 'Two records' to 'One record (thrackle-pattern-laws-even-eight)' (or explicitly refer to the two no-Statement.lean records if intended). | CORRECTED | Medium: understates SF-01's statement-fidelity risk count and overstates the Conway/theorem-row count. | README.md:30; audits/statement-faithfulness.md:7; data/statement_faithfulness.json SF-01/SF-02 |
| RT-NUMERICS-06 | catalogue-integrity: 79/202 note titles differ from catalogue titles; 127/404 PDF titles differ from README H1. | 79/202 and 127/404 | Replace 79/202 with 87/202 (or 93/202 strict lowercase-whitespace) and 127/404 with 279/404 (or 287/404 strict), noting all 202 guides carry guide-specific titles. | REFUTED | Low: metadata description; no headline/count conclusion affected. | audits/catalogue-integrity.md:215; audits/catalogue-integrity.md:223 |
| RT-NUMERICS-07 | RM-02: 122/202 records have exactly one external link; 3 have none. | 122/202 one external link | Change 122 to 120. | CORRECTED | Medium: headline citation-depth statistic off by 2; qualitative single-source conclusion unchanged. | method-reports/research-methods.md:122,194,492; FINDINGS.md:101 |
| RT-NUMERICS-08 | RM-02: 149/202 records cite exactly one arXiv source (distribution 149/24/8/2/1/2/1). | 149/202 one arXiv source | Replace 149/202 and the 24/8/2/1/2/1 distribution with the extractor-appropriate distribution (134 one /32 zero /31 two /5 three using citation_verification). | CORRECTED | Medium: overstates single-arXiv-source records by 15 and presents an unsupported distribution. | method-reports/research-methods.md:168,194,492; FINDINGS.md:101 |
| RT-NUMERICS-09 | arXiv/DOI unique counts vary: research-methods 198 arXiv IDs (187 linked+11 named-only), 26 DOIs, 13 Zenodo; OS-13 170 distinct arXiv IDs / 55 (32%) 2026; catalogue-integrity 170 distinct ids across 157 records; critical-review 36 of 170 (21%). | 170/198 arXiv unique IDs; 55/170 2026 | Use 197 unique arXiv base IDs (187 linked + 10 never-linked; 61/197 = 31.0% 2026, or 57/187 linked =30.5%) and 170 records touching arXiv; fix the critical-review sample denominator from 170 to 197 (36/197=18.3%, or state it was 36 of the 187 linked IDs =19.3%). Replace '170 distinct arXiv ids across 157 records' with 197 IDs across 170 records; state the DOI extractor explicitly (26 link URLs /32 resolved DOIs /35 raw values incl. 5 malformed in 4 records). | CORRECTED | Medium: multiple citations/age/coverage denominators wrong; 2026 share remains ~31%. | method-reports/research-methods.md:14,111,285,452,491; method-reports/osint-integrity.md:37,130; FINDINGS.md:99; audits/catalogue-integrity.md:215; method-reports/critical-review.md:33,295 |
| RT-NUMERICS-10 | Citations provenance: 363 scholarly links vs 365; 271 unique scholarly sources vs 275 vs 290. | 363/365 links; 271/275/290 sources | Keep 363 and 271; document that 365/368 are raw non-canonical variants and that 275 has no derivation and should not be used. State canonical unique sources =271. | CORRECTED | Low: definitions clarification; 271/363 are correct. | audits/citations-and-provenance.md:39-43,227,236; README.md:23; data/citation_verification.json#summary |
| RT-NUMERICS-11 | Cross-result: 195 unique arXiv base IDs; 37 shared arXiv clusters covering 84 records; 106 records share at least one external source URL; top 2611.10136=10. | 195/37/84/106 | Pick one source set and report consistent figures: either no-html README links (184 bases/37 clusters/84 records/106 sharing) or all README links (187/38/87/109); if citing 195 bases, use external_citations shared counts (40/86). Do not mix 195 with 37/84/106. | CORRECTED | Low: union component totals 109/43/136/66 remain reproducible under README-link sets; family/concentration conclusions unchanged. | audits/cross-result-consistency.md:20,66,113-116,298; FINDINGS.md:162,164; method-reports/sat-01-structured-mapping.md:332,617 |
| RT-NUMERICS-12 | papers.js scopeLabel has 12 values (166 Formal verification, 25 Formal scope, 11 singletons). | 11 singletons | Say '9 singleton labels plus one 2-record label (11 records across 10 additional labels)'. | CORRECTED | Low: wording/count of minor label categories. | audits/catalogue-integrity.md:140 |
| RT-NUMERICS-13 | METHODOLOGY: audit executed as 37 parallel task agents: six collection-level audits, nine method reports, twenty per-result chunks, two cross-cutting audits. | six collection-level audits / 37 agents | Change 'six collection-level audits' to 'five collection-level audits' (or identify the sixth); describe 36 report artifacts plus orchestrator if that is the intent. | CORRECTED | Low: process bookkeeping only. | METHODOLOGY.md:144-148 |
| RT-NUMERICS-14 | README: 1,270 README declaration links resolve to existing theorem/lemma lines; 6,354 kernel-trusted decide uses. | theorem/lemma lines; 6,354 kernel-trusted decide uses | Say 'exist to Lean declaration lines (1,207 theorem, 1 lemma, 61 def, 1 abbrev)' and '6,354 code-stripped decide uses (583 explicit decide +kernel)'. | CORRECTED | Low: wording precision; numbers themselves confirmed. | README.md:16 |
| RT-NUMERICS-15 | README line count 10,127 (records_summary) vs fresh physical lines 10,329. | 10,127 README lines | State '10,127 newline-terminated lines' or use splitlines=10,329. | CORRECTED | Low: definitional off-by-202-per-file; no substantive effect. | data/records_summary.md:53; scripts/build_dataset.py extraction |
| RT-NUMERICS-16 | SAT1-08: '12 direct-pin records vs 190 reuse-only'; SAT2-01/CR etc '13/210 built' (also overlapping RT-NUMERICS-03). | 190 reuse-only records; 13 built | Say '12 direct-pin records vs 189 pure-reuse records + exact-query-all-gaps (2 reused, 1 never-built)'; use 12 built, 1 cancelled, 197 reused. | CORRECTED | Low/medium: minor record-disposition wording; builds count already covered in RT-NUMERICS-03. | FINDINGS.md:113; method-reports/sat-01-structured-mapping.md:618; FINDINGS.md:36; method-reports/critical-review.md:428 |

## 6. Wording and severity corrections

Severity harmonization and output-generation wording; no factual change beyond what is stated.

### RT-PER-10 — affected: PR-04
- **Part:** `rt-per-result`
- **Original error:** results/result-audits.md 'Records with material issues' table is empty (placeholder row) despite 16 minor_issues and 8 medium-severity records; generator compares hyphen-normalized verdict to underscore literals.
- **Correction:** Fix scripts/consolidate_results.py:320 to compare against {'material-issues','minor-issues'} (and optionally include severity medium), regenerate result-audits.md; expected table rows: 16 minor_issues (foguel-hankel-car-bound, cone-filtrations-general, orthonormal-bases-dimensions, orthonormal-bases-spark, orthonormal-bases-sharpness, pair-mortality-rational-parameters, path-cover-route-search, graph-complement-nu, partition-polytope-distances, bipartite-three-moves, arborescence-exchange-distances, partition-polytope-diameter, depolarizing-threshold-bracket, exact-query-unbalance-eight, zaremba-bound-five-powers-of-seven, harmonic-valence-quadratic-pencils) or 22 rows if medium-severity supported_with_caveats records are also intended.
- **Impact:** Human-facing summary hides all minor-issue records; mismatch with JSON despite validation PASS.
- **Evidence:**
  - results/result-audits.md:33-37
  - scripts/consolidate_results.py:320
- **Probe:** inspected Markdown line 33-37 and generator condition

### RT-SITE-OSINT-05 — affected: SE-03, OS-18, SE-09, OS-20, OS-03, SE-11
- **Part:** `rt-site-osint`
- **Original error:** The prior audit rates the same/overlapping claims inconsistently: autonomy is high (SE-03) vs medium (OS-18); the 169-author index is medium (SE-09) vs low (OS-20); fixed note-PDF timestamps are medium (OS-03) vs low (SE-11).
- **Correction:** Harmonized severities: autonomy high for both (headline trust claim; unverified, not disproven); 169-author index low for both (public authors, standard scholarly credit, modest endorsement risk); fixed note-PDF timestamps low for both (likely deterministic build epoch, no falsification evidence).
- **Impact:** Severity fields only; no factual change.
- **Evidence:**
  - findings.json: SE-03 high / OS-18 medium; SE-09 medium / OS-20 low; OS-03 medium / SE-11 low
- **Probe:** jq findings.json severity/confidence by ID

### RT-SITE-OSINT-06 — affected: SE-10, OS-13
- **Part:** `rt-site-osint`
- **Original error:** SE-10 is rated medium for implying peer-review status, but the live page/BibTeX/JSON-LD make no venue, journal, DOI, or peer-review claim; @misc and ScholarlyArticle are standard for preprints/notes. OS-13 is rated medium for citing 2026 preprints, but recency is expected for a Dec 2026 project and citation existence is not a defect.
- **Correction:** Lower SE-10 and OS-13 to low severity: keep the caveats/recommendations (add 'not peer reviewed'; distinguish recent preprints) without medium-risk framing.
- **Impact:** Severity only; no factual change.
- **Evidence:**
  - Live research page meta/JSON-LD and citation.bib @misc have no venue/DOI/peer-review field
  - README census: 170 arXiv IDs, 55 2026; 114/368 evidence links 2026 arXiv
- **Probe:** curl live research page/citation.bib; Python link census

### Severity changes across non-CONFIRMED findings

| finding | verdict | severity before → after | note |
|---|---|---|---|
| `CR-04` | CORRECTED | high → medium | site erasure unverified; README row deletion proven |
| `CS01-13` | PLAUSIBLE | medium → low | analytic virality/monitoring item |
| `LV-07` | CORRECTED | medium → low | 282 occurrences across 74 files, not 282 files; style suppression only |
| `NUM-14` | CORRECTED | medium → low | 363/271 canonical confirmed; 365/368/290 definitional variants; 275 unsupported |
| `OS-03` | CORRECTED | medium → low | fixed/placeholder metadata, not proof of falsification; harmonized with SE-11 |
| `OS-13` | CORRECTED | medium → low | citing 2026 preprints expected for a Dec 2026 project |
| `OS-18` | DUPLICATE | medium → high | duplicate of canonical SE-03; autonomy severity harmonized to high |
| `PR-03` | CORRECTED | info → low | schema enum/severity-coherence inconsistencies |
| `SE-09` | CORRECTED | medium → low | public authors/standard scholarly credit; residual risk modest |
| `SE-10` | CORRECTED | medium → low | no venue/peer-review claim; preprint framing standard |

The record-level calibration in `PR-17` remains medium at the top level, but the medium-severity membership changes: remove `lieb-thirring-sum-three` and `depolarizing-threshold-bracket`; add `harmonic-interval-value-two-count` and `ppt-squared-four-cptp-bridge`; keep `binary-rota-basis-ranks-four-five` for its summary overclaim (see RT-PER-08/RT-PER-07).

## 7. Unverified, duplicate, plausible, dropped and refuted claims

### REFUTED (2)
- **NUM-25** (`rt-numerics.json`) — original: catalogue-integrity: 79/202 note titles differ from catalogue titles; 127/404 PDF titles differ from README H1.  **Correction/evidence:** Note PDF title vs catalogue title differs for 87/202 under accent-fold normalization (93/202 strict lowercase-whitespace; 86/202 accent+alnum), not 79. PDF title vs README H1 differs for 279/404 under accent-fold normalization (287/404 strict); all 202 guides have guide-specific titles differing from README H1; not 127.
- **PR-10** (`rt-per-result.json`) — original: binary-rota-basis-ranks-four-five and depolarizing-threshold-bracket have no successful CI build evidence (medium findings; no ancestor success; group mapping unavailable).  **Correction/evidence:** Both roots have a successful direct group 2 build at 00d8007 in run 51430986641: binary-rota (run 12 group 2 success) and depolarizing (run 12 group 2 success), with identical input-tuple hashes to fa9259a (match_commits includes fa9259a; disposition reuse_recovered_00d8007). They lack a direct fa9259a group 1/other build and lack an overall successful run, but 'no success evidence' / 'no ancestor success' / 'group mapping unavailable' is false. Keep the caveat as no pinned-HEAD direct job and no fully green workflow run; downgrade the CI finding from medium to low and correct the record severity.

### DUPLICATE (7; canonical finding with overlap)
- **CT-01** → Same core claim as CR-01 (canonical). CT-01 adds the mechanism explanation; not counted separately.
- **OS-06** → Canonical finding: SE-07. Exact duplicate content; listed separately per source IDs.
- **OS-07** → Canonical finding: SE-04. Exact duplicate content.
- **OS-18** → Canonical finding: SE-03 (high). This method-report duplicate was rated medium; harmonized to high (RT-SITE-OSINT-05).
- **OS-19** → Canonical finding: SE-02. Exact duplicate content.
- **OS-20** → Canonical finding: SE-09 (corrected medium->low). This source already rated it low; severity inconsistency noted in RT-SITE-OSINT-05.
- **OS-21** → Canonical finding: SE-15. Exact duplicate content.

### PLAUSIBLE (8; analytic judgments retained as estimates, not facts)
- **CS01-13** (`rt-cogsec.json`) — Low observed spread confirmed; 'high potential' is analytic and unmeasurable with available data. Monitoring item, not a falsifiable defect; downgraded severity. Overlaps MS-CS2-16/17. Severity after: low.
- **IE-NCA-01** (`rt-sat-info.json`) — Narrative-competition assessment is analytic and depends on limited search coverage; underlying observations verified. Severity after: medium.
- **MS-CS2-17** (`rt-cogsec.json`) — Analytic model without audience measurement; ranking cannot be tested with available data. Confirm only that S1 channels are unused (0 issues). Severity after: medium.
- **RM-10** (`rt-catalogue-citations.json`) — The 169/368/132 counts and credit-not-endorsement reading hold. The surname-coverage figures drift by <1pp from the fresh cache; the 2%/12% figures are subjective estimates and must stay labeled PLAUSIBLE. Severity after: low.
- **RM-12** (`rt-catalogue-citations.json`) — No-evidence portion is supported; the 4% probability is an analytic estimate, not a fact, and should remain PLAUSIBLE. Severity after: info.
- **SAT1-13** (`rt-sat-info.json`) — Arithmetic verified; pruning and 'most likely configuration' are analytic judgments, not independently testable. Confidence medium as in the report. Severity after: medium.
- **SAT1-14** (`rt-sat-info.json`) — Scenario construction is analytic; signposts are grounded. No probability claims to falsify. Severity after: medium.
- **SAT1-17** (`rt-sat-info.json`) — Benign composite supported by artifact evidence; 'not fabrication' and tail probabilities are analytic judgments. No intent inferred. Severity after: medium.

### UNVERIFIED (0)

No claim was left UNVERIFIED. Claims that could not be re-probed were restated as PLAUSIBLE with their missing evidence identified.

### Dropped or non-reproducible heuristics and qualifiers

- **XR-07 field-centroid heuristic (`52/202`, max margin `0.049`)** — not reproduced with standard TF-IDF nearest-centroid variants (0–21 closer under normalized variants, 95–98 unnormalized); drop or re-derive (`RT-CI-LEAN-05`).
- **SAT2-13 (`106+` distinct source papers / `79` singleton sources)** — not reproducible; 106 is records sharing an external source URL; singleton counts are extractor-specific (133 README arXiv singletons, 151 external_citations, 185 all-source keys) (`RT-SATINFO-04`).
- **SAT2-11 (`97` outside-Lean records)** — not reproducible; 119 records have `outside_lean_notes` (141 sentences), 90 READMEs literal (`RT-SATINFO-05`).
- **RM-01 `13/13` Zenodo resolved and `187 linked + 11 named-only` arXiv split** — replaced by 197 linked + 1 named-only (2612.03262) and 4 Zenodo DOIs unresolved HTTP 429 (`RT-CAT-01`).
- **RM-01/CP-01 `275` unique scholarly sources and `362` total links** — 275 has no derivable definition; canonical 363 per-record canonical links / 271 unique canonical sources (raw 368/290) (`RT-CAT-07`, `RT-NUMERICS-01`).
- **CS01-01 ‘5/5 tested withdrawn URLs 404’ and ‘12/13 accounted for’** — all 13 live-probed: 5 reused slugs 200, 8 non-reused 404; 13/13 mapped including restructured 13th (`RT-COGSEC-01`).
- **CR-04/CT-03 ‘site erasure’** — no pre-withdrawal site capture exists; README row deletion proven, site-row erasure unverified (`RT-CRIT-02`).
- **CT-10 ‘0 PRs and 0 issues ever’** — snapshots establish zero open PRs/issues only; ‘ever’ unverified (`RT-CRIT-08`).
- **CT-12 ‘invites private disclosure of unpublished work’** — page offers private contact and to formalize ‘your own results’ without explicit unpublished-work invitation or confidentiality terms (`RT-CRIT-09`).
- **NUM-25 `79/202` note-title and `127/404` PDF-title differences** — refuted; 87/202 and 279/404 under accent-fold (93/287 strict) (`RT-NUMERICS-02`).
- **PR-10 no CI evidence for binary-rota/depolarizing** — refuted; both have a direct group-2 build success at `00d8007` on identical inputs (`RT-PER-05`, `RT-PER-08`).
- **‘13/210 built’** — 13 selected, 12 built, 1 cancelled, 197 reused (`RT-CRIT-01`, `RT-SATINFO-11`, `RT-NUMERICS-01/03`).
- **‘two records list unproved def Statement (Conway) theorem rows’** — one (`thrackle-pattern-laws-even-eight`); the two no-Statement.lean records are separate (`SF-06`) (`RT-NUMERICS-03`).
- **‘202 distinct arXiv IDs’ in papers.js / ‘170 distinct arXiv IDs’; ‘55/170 2026’** — 171 distinct base IDs in the 735-URL papers.js set; 197 unique README/citation IDs across 170 records; 57/187 linked or 61/197 total are 2026 (`RT-SATINFO-03`, `RT-NUMERICS-01`).
- **‘12 direct-pin records vs 190 reuse-only’** — 12 direct-pin records vs 189 pure-reuse + exact-query-all-gaps (2 reused, 1 never-built) (`RT-NUMERICS-03`/NUM-16).

## Appendix A — All non-CONFIRMED claims (89)

Full corrected claims/evidence are in [`red-team/CORRECTIONS.json`](red-team/CORRECTIONS.json). This index is complete for audit traceability (sorted by part then finding ID).

| finding ID | part | verdict | severity before → after | correction summary |
|---|---|---|---|---|
| `CP-04` | `rt-catalogue-citations` | CORRECTED | info → info | 70 records explicitly contain 'cited, not read'/'did not read'; those 70 contain 121 matched statements. The 133 matched statements belong to 79 records (the broader secondary-citation regex). Using the three stated secondary-pointer phras… |
| `RM-01` | `rt-catalogue-citations` | CORRECTED | info → info | Fresh evidence supports 198 unique arXiv IDs (197 linked + 1 named-only: 2612.03262) and all 197 linked arXiv records resolve in cache (2 arxiv.org/html links not attempted). DOI/link counts are 32 unique DOI URLs (19 non-Zenodo doi.org +… |
| `RM-02` | `rt-catalogue-citations` | CORRECTED | medium → medium | 120/202 records have exactly one external scholarly source (fresh extraction). 106 records have exactly one unique arXiv ID; 93 have exactly one arXiv link mention; 170 records cite at least one arXiv source. 14 arXiv sources are cited by… |
| `RM-03` | `rt-catalogue-citations` | CORRECTED | medium → medium | 70 records contain the explicit phrase 'cited, not read' (or 'did not read'); 78 records contain any 'not read' wording. The negative claims (no MathSciNet/zbMATH/Scopus search, no bibliography section) were not disproven. |
| `RM-10` | `rt-catalogue-citations` | PLAUSIBLE | low → low | The 169/368/132 counts and credit-not-endorsement reading hold. The surname-coverage figures drift by <1pp from the fresh cache; the 2%/12% figures are subjective estimates and must stay labeled PLAUSIBLE. |
| `RM-12` | `rt-catalogue-citations` | PLAUSIBLE | info → info | No-evidence portion is supported; the 4% probability is an analytic estimate, not a fact, and should remain PLAUSIBLE. |
| `RM-13` | `rt-catalogue-citations` | CORRECTED | info → info | Same strengths hold, except 'cited, not read' is 70 records (not 47); 15 reproof indicators with 10 credit cues reproduce, as do the pin, withdrawal, generated site and toolchain facts. |
| `GH-06` | `rt-ci-lean` | CORRECTED | medium → medium | Re-published documentation drops explicit self-scoping caveats: borcea and bordered-horn lose the ownership sentences from lean/README.md (borcea:35,38; bordered-horn:25 at b520eda), while casas and ppt-squared lose 'We prove, in a precise… |
| `GH-13` | `rt-ci-lean` | CORRECTED | info → info | Verification depth is lake build only; leanchecker, lean4checker and nanoda are all false; 0 code sorry, 0 axiom declarations and 0 code native_decide (the 44 raw native_decide tokens are in 44 comment lines, each stating no native_decide… |
| `LV-07` | `rt-ci-lean` | CORRECTED | medium → low | Warning suppression is present but covers fewer files than stated: 282 occurrences of `set_option linter.style.longLine false` across 74 .lean files; 444 `linter.* false` suppressions across 121 files; maxHeartbeats reaches 40,000,000 in B… |
| `XR-05` | `rt-ci-lean` | CORRECTED | low → low | The family collapse is confirmed: 109 union components (43 multi-record clusters covering 136 records, 66 isolated; sizes 13,10,7,6,5,5,4,4,...), paper graph 206 edges/113 components (42 with edges, 36 cliques, 71 isolates, 5 cross-field),… |
| `XR-07` | `rt-ci-lean` | CORRECTED | low → low | All title, PDF and date/DOI counts are confirmed: 25/202 catalogue titles differ from README H1 (177 exact normalized), including exact-query-all-gaps H1 'at every gap' vs even gaps title/body; 87/202 PDF metadata titles differ from catalo… |
| `CS01-01` | `rt-cogsec` | CORRECTED | high → high | The 21 Dec release existed at b520eda (README row '21 December 2026 | 13 | 197') and was deleted at e18ec6c (13 bundles removed; README row removed; 184 in collection). The current site shows 4 releases (45/50/89/18) and no 21 Dec row. Liv… |
| `CS01-05` | `rt-cogsec` | CORRECTED | medium → medium | The index has 169 names, carries 'Names follow the printed credits. The same initials and surname may refer to different people.' and no non-endorsement disclaimer; Z. Ismaili Alaoui is cited in 2 result READMEs and absent from the 169-nam… |
| `CS01-09` | `rt-cogsec` | CORRECTED | medium → medium | No errata/changelog page, no security.txt, no vulnerability-disclosure policy; Issues enabled with 0 issues and Discussions disabled; private contact is a Google Form (contact.html:36). A JS-injected 'Privacy & cookies' panel (visits.js:86… |
| `CS01-10` | `rt-cogsec` | CORRECTED | info → info | The positive holds, with reconciled definitions: 1,482 links to files under lean/ (1,270 .lean#L declaration links + 212 lean/README.md) all resolve; all 1,270 line-anchored declaration links resolve to a valid line; 904 are titled/quoted… |
| `CS01-13` | `rt-cogsec` | PLAUSIBLE | medium → low | Low observed spread confirmed; 'high potential' is analytic and unmeasurable with available data. Monitoring item, not a falsifiable defect; downgraded severity. Overlaps MS-CS2-16/17. |
| `CS01-14` | `rt-cogsec` | CORRECTED | medium → medium | The conceptual gap is real and per-result formal-scope sections are present, but the project does make a statement-fidelity audit claim: 194/202 served GUIDE.pdf say 'complete proof checked by the Lean proof assistant and by an independent… |
| `CS01-15` | `rt-cogsec` | CORRECTED | medium → medium | Release commits are public before CI starts/completes (not gated). b520eda was committed 2026-12-21T21:56:17Z; its run 50908627515 started 21:56:22Z and was cancelled 23:30:52Z; the first green run was 50927171072 on repair commit e7d8a14… |
| `MS-CS2-11` | `rt-cogsec` | CORRECTED | medium → medium | The HTML/JS pages do not expose a per-result verification field and the checkability copy is compression-prone, but the site-served PDF guides do explicitly claim per-result verification: 194/202 GUIDE.pdf state 'complete proof checked by… |
| `MS-CS2-14` | `rt-cogsec` | CORRECTED | low → low | 199/202 READMEs carry at least one URL; 187/202 (92.6%) carry an arXiv or DOI URL (166 arXiv, 32 DOI, 11 both); 12 carry only non-arXiv/DOI URLs (erdosproblems.com 7, foucart.github.io 1, pure.au.dk 1, github.com 1, annals.math.princeton.e… |
| `MS-CS2-17` | `rt-cogsec` | PLAUSIBLE | medium → medium | Analytic model without audience measurement; ranking cannot be tested with available data. Confirm only that S1 channels are unused (0 issues). |
| `CR-01` | `rt-critical-counter` | CORRECTED | high → high | The site claim is false at fa9259a, but the build split is 13 selected, 197 reused, 12 built directly (groups 2-5 success), and 1 (ExactGapFamilyTwo) cancelled at the 350-minute timeout. 13 were not built. |
| `CR-04` | `rt-critical-counter` | CORRECTED | high → medium | The 21 Dec 13-result release was withdrawn: the README row was deleted in e18ec6c, the current site releases array has only four entries with no 2026-12-21, and the 13 returned as 9 entries (5 restorations, 3 consolidations covering 7, 1 r… |
| `CR-12` | `rt-critical-counter` | CORRECTED | high → high | 76 record READMEs use a 'stated by us'/'in a precise form that we state' hedge (66 + 10, no overlap); 8 results.js summaries retain 'stated by us' and 68 drop it. Caveats were removed in 4 of 5 restored records (borcea's caveat was in lean… |
| `CR-13` | `rt-critical-counter` | CORRECTED | medium → medium | The GitHub snapshot shows 0 stars, 0 forks, 0 open issues, 0 open pull requests, 1 branch and 1 contributor; no independent replication, external review, benchmark, or baseline is visible. The stronger absolute 'no result has been independ… |
| `CR-14` | `rt-critical-counter` | CORRECTED | medium → medium | Thirteen records contain 'we did not find' novelty statements, but only 7 carry a search date (24 or 26 Nov 2026); 6 are undated. None of the 13 specifies databases, queries, or inclusion criteria. |
| `CR-18` | `rt-critical-counter` | CORRECTED | info → info | Lean hygiene confirmed (0 sorry, 0 axiom declarations, 0 code native_decide—44 occurrences are doc-comment mentions; 583 decide +kernel; 230 #print axioms). 210/210 Lake roots pin v4.33.1 and Mathlib rev. 47 record READMEs contain exact 'c… |
| `CT-01` | `rt-critical-counter` | DUPLICATE | medium → medium | Same core claim as CR-01 (canonical). CT-01 adds the mechanism explanation; not counted separately. |
| `CT-05` | `rt-critical-counter` | CORRECTED | medium → medium | The old priority claim was replaced in place and the new README cites Schubr's stronger prior bound. The old wording remains in public git history (b520eda), so 'without a public record' overstates; there is no changelog/erratum entry. Of… |
| `CT-06` | `rt-critical-counter` | CORRECTED | low → low | The 23 Dec '+18' includes 9 re-releases (5 same-path restorations, 3 consolidations covering 7 withdrawn bundles, 1 restructured tridisc) and 9 genuinely new results; net new is 9. Distinct record IDs ever published = 210 (202 current + 8… |
| `CT-10` | `rt-critical-counter` | CORRECTED | low → low | main is unprotected (protected=false), the pinned commit is unsigned (verified=false), there is one contributor, and the workflow has read-only permissions, persist-credentials:false, SHA-pinned actions and no deploy job. The snapshots lis… |
| `CT-11` | `rt-critical-counter` | CORRECTED | low → low | The contact form posts name/email/message to a Google Form; no published email or imprint exists. However, a data-handling statement does exist in the privacy panel generated by visits.js, including disclosure that contact name, email and… |
| `CT-12` | `rt-critical-counter` | CORRECTED | low → low | The invitation page offers a private contact channel beside a public GitHub issues link and offers to 'formalize your own results in Lean'. It does not explicitly invite disclosure of unpublished work, and no confidentiality/credit terms a… |
| `NUM-06` | `rt-numerics` | CORRECTED | info → info | 1,270 declaration-link instances resolve to existing Lean declaration lines with 0 broken paths, 0 out-of-range lines and 0 name/namespace mismatches; they comprise 1,207 theorem links, 1 lemma link, 61 def links and 1 abbrev link (1,208 t… |
| `NUM-10` | `rt-numerics` | CORRECTED | low → low | 250 findings from 16 sources (14 findings catalogue-integrity ... plus 9 method-report sources; 16 distinct sources; FINDINGS.md source table has 16 rows). |
| `NUM-14` | `rt-numerics` | CORRECTED | medium → low | 363 is the sum over records of unique canonical scholarly URLs (kinds arxiv/doi/publisher/repository/problem_site/other; replicates exactly). Raw per-record unique URLs without canonicalization sum to 368 (365 if the 3 'other'-kind links a… |
| `NUM-16` | `rt-numerics` | CORRECTED | medium → medium | 120/202 records have exactly one external link; 3 have none; 199 have at least one; 362 total external links (269 arXiv + 37 DOI + 56 URL instances, of which 24 are GitHub). |
| `NUM-17` | `rt-numerics` | CORRECTED | medium → medium | Not reproducible. Actual distribution depends on extractor: citation_verification unique arXiv base IDs per record = {0:32, 1:134, 2:31, 3:5}; records.json external_citations = {0:37, 1:102, 2:40, 3:12, 4:7, 5:4}; README markdown arXiv lin… |
| `NUM-18` | `rt-numerics` | CORRECTED | medium → medium | Fresh clone contains 197 unique arXiv base IDs across 170 records: 187 are arXiv-URL-linked and 10 never appear as links (13 are text mentions somewhere with 3 also linked elsewhere). 57 of the 187 linked IDs and 61 of the 197 total IDs ar… |
| `NUM-20` | `rt-numerics` | CORRECTED | medium → medium | 55 of the 70 uncredited records cite arXiv: 52 via an arXiv URL in README (49 using arxiv.org/abs plus 3 using arxiv.org/html: cell-gramian-output-control, guarded-forest-certificates, binary-tree-minors-in-bipartite-doubles), plus 3 that… |
| `NUM-22` | `rt-numerics` | CORRECTED | low → low | 194/202 guides contain 'independent audit' and the components 'complete proof' + 'Lean proof assistant'; 45/202 carry the detailed SHA-256+propext+Quot.sound footnote; 149/202 mention without detail; 8/202 lack the phrase, exactly the 8 li… |
| `NUM-25` | `rt-numerics` | REFUTED | low → low | Note PDF title vs catalogue title differs for 87/202 under accent-fold normalization (93/202 strict lowercase-whitespace; 86/202 accent+alnum), not 79. PDF title vs README H1 differs for 279/404 under accent-fold normalization (287/404 str… |
| `NUM-30` | `rt-numerics` | CORRECTED | medium → medium | The HEAD run selected 13 of 210 roots and reused 197; 12 were built directly (groups 2-5 succeeded), 1 (ExactGapFamilyTwo) was cancelled and never built, and 197 were ancestor-reused. Phrases saying '13/210 built' should say '13 selected;… |
| `NUM-35` | `rt-numerics` | CORRECTED | low → low | The repository contains 7 technical audit reports (5 collection-level: site/entity, github-history-ci, lean-verification, citations-provenance, catalogue-integrity; +2 cross-cutting: cross-result-consistency, statement-faithfulness), 9 met… |
| `NUM-36` | `rt-numerics` | CORRECTED | low → low | 18 contribution / 61 empty openSources / 166 ## Result / 176 result verbatim / 169 question verbatim / 45 records without Statement.lean (157 have; 165 roots; 192 files) all confirmed. scopeLabel has 12 distinct values, but the remaining 1… |
| `NUM-38` | `rt-numerics` | CORRECTED | low → low | The 37 shared clusters /84 records /106 sharing-record counts and top=10 are reproducible only from README markdown links after excluding the 3 arxiv.org/html links (184 distinct base IDs, 160 records with abs/pdf links). With all README a… |
| `NUM-39` | `rt-numerics` | CORRECTED | medium → medium | The sample and verdict buckets are exact: 45 records, 10 fields, per-field 4/4/4/5/5/5/5/5/3/5, 25 phrase records, 32 outside-Lean, 38 union, 32 aligned /10 aligned_with_caveat /3 weakened_or_restated /0 mismatch. However SF-01 enumerates… |
| `PR-03` | `rt-per-result` | CORRECTED | info → low | Most keys/enums are valid, but: (a) big-match-two-horizons uses citations.kinds=['publisher'], which is not in the AUDIT_SCHEMA enum {arxiv,doi,url,book,none}; (b) 14 records have record severity 'info' while carrying low-severity findings… |
| `PR-04` | `rt-per-result` | CORRECTED | low → low | All six distribution lines match meta.stats and all 10 by_field rows match, and 202 chunk Markdown rows match JSON after normalizing underscores/hyphens (3 punctuation-only one_line differences). However the 'Records with material issues'… |
| `PR-05` | `rt-per-result` | CORRECTED | medium → medium | Final citation_verification.json (generated 2026-12-25T01:58:50Z) resolves 352/360 scholarly (arxiv+doi) link mentions: 352 ok, 6 failed (HTTP 429 Zenodo DOIs), 2 not attempted (arxiv.org/html URLs); all 53 other-URL mentions are 2xx/3xx (… |
| `PR-06` | `rt-per-result` | CORRECTED | medium → medium | These link-resolution claims are stale against final citation_verification.json: triangular-two-paving and triangular-two-paving-limit DOI 10.7153/oam-04-17 is ok (Crossref, Weiss & Zarikian 2010); affine-recovery-gap Foucart PDF is HTTP 2… |
| `PR-07` | `rt-per-result` | CORRECTED | medium → medium | Final unresolved links are: failed (HTTP 429) — binary-rota Correia DOI 10.5281/zenodo.24865975 (3 mentions), borcea Li DOI 10.5281/zenodo.25252842 (1), exact-query-all-gaps Zenodo 10.5281/zenodo.23509172 (1), inexact-gradient-worst-case Z… |
| `PR-08` | `rt-per-result` | CORRECTED | low → low | Final citation_verification findings are CP-01 single-source, CP-02 outdated versions, CP-03 failing/unresolvable links, CP-04 cited-not-read, CP-05 repeated URLs, CP-06 text-only refs, CP-07 self-links, CP-08 priority inventory, CP-09 bou… |
| `PR-09` | `rt-per-result` | CORRECTED | medium → medium | Five records omit or contradict direct pinned job success at fa9259a: lieb-thirring-sum-three (LiebThirringPair group 4 success at fa9259a; LiebThirringSum has identical-input recovered build at 00d8007 run 12 group 4), pair-mortality-rati… |
| `PR-10` | `rt-per-result` | REFUTED | medium → medium | Both roots have a successful direct group 2 build at 00d8007 in run 51430986641: binary-rota (run 12 group 2 success) and depolarizing (run 12 group 2 success), with identical input-tuple hashes to fa9259a (match_commits includes fa9259a;… |
| `PR-11` | `rt-per-result` | CORRECTED | medium → medium | All 29 records map to a successful ancestor direct build of the identical input tuple (match_commits includes fa9259a); 28 map to run 7 (7ee92fce) with groups 9/16/19 listed in notes, and harmonic-interval-value-two-count maps to run 10 (e… |
| `PR-17` | `rt-per-result` | CORRECTED | medium → medium | Calibration has two missed medium findings and two over-severe CI findings: (1) harmonic-interval-value-two-count was first added 2026-12-21 at b520eda, withdrawn at e18ec6c and re-added at fa9259a; its audit finding is only info, while bo… |
| `IE-BAD-02` | `rt-sat-info` | CORRECTED | info → info | Repository automation benign/disclosed: 15 commits over 21 days = 0.71/day; 6 UTC active days (5 calendar days in the author's -08:00 dates); no schedule; one identity (14 commits 741586+continuable-intelligence@, 1 commit 741586+alvovich@… |
| `IE-BAD-03` | `rt-sat-info` | CORRECTED | info → info | Burstiness holds: 4 commits in 36m41s (~37m) on 23 Dec; 3 in 9m on 5 Dec; 3-10 day gaps. Run creation occurred 3-95 s after commit timestamp for 13 of 14 push runs; the 11 Dec push 13e636e's run was created 190 s (3m10s) after its committe… |
| `IE-IFN-02` | `rt-sat-info` | CORRECTED | medium → medium | 4 sources generate 124/206 edges = 60.2%; 201/206 edges = 97.6% are same-field; Games field has 79/206 edges = 38.3%, of which 78/206 = 37.9% come from one paper (arXiv 2611.10136) and 1 from arXiv 2505.22468; near-duplicate title pairs =… |
| `IE-NCA-01` | `rt-sat-info` | PLAUSIBLE | medium → medium | Narrative-competition assessment is analytic and depends on limited search coverage; underlying observations verified. |
| `SAT1-05` | `rt-sat-info` | CORRECTED | medium → medium | Chronology gaps hold, but the PDF metadata claim is wrong as stated: 184/202 research-note PDFs carry fixed CreationDate values, of which 139 are 2025-11-24 08:00 PST and 45 are 2026-11-26 16:00 PST (not 2025); 18 have 2026-12-22/23 dates.… |
| `SAT1-07` | `rt-sat-info` | CORRECTED | medium → medium | Same structure, but '436 duplicate Lean files' should read: 181 duplicate-hash groups containing 436 files (255 redundant copies beyond the 3,977 unique hashes). All other counts hold: 210 roots, 7 multi-root records, 43 records sharing an… |
| `SAT1-08` | `rt-sat-info` | CORRECTED | medium → medium | All listed outliers hold except the guide-audit exception count: 7 exceptions (all 23 Dec, the seven consolidated studies other than g1-stability-and-zames-falb), not 8; lieb-thirring-sum-three contains the audit phrase. 70 uncredited: 49… |
| `SAT1-10` | `rt-sat-info` | CORRECTED | medium → medium | Release x field pattern holds. Audit coverage is 195/202 phrase (150 generic + 45 detailed footnote) and 7 exceptions, not 194/8. Credit 132 vs 70 and 120 single-scholarly-link records hold. C1-C15 matrix is 3 verified (C3,C5,C15), 3 parti… |
| `SAT1-11` | `rt-sat-info` | CORRECTED | high → high | Risk cell contains 150 generic-audit records (not 149: 195 phrase minus 45 detailed), 53 unhedged self-claims, 33 'settle' summaries, 197 reused roots, 70 uncredited records, and exact-query-all-gaps (never-built ExactGapFamilyTwo root whi… |
| `SAT1-13` | `rt-sat-info` | PLAUSIBLE | medium → medium | Arithmetic verified; pruning and 'most likely configuration' are analytic judgments, not independently testable. Confidence medium as in the report. |
| `SAT1-14` | `rt-sat-info` | PLAUSIBLE | medium → medium | Scenario construction is analytic; signposts are grounded. No probability claims to falsify. |
| `SAT1-17` | `rt-sat-info` | PLAUSIBLE | medium → medium | Benign composite supported by artifact evidence; 'not fabrication' and tail probabilities are analytic judgments. No intent inferred. |
| `SAT2-01` | `rt-sat-info` | CORRECTED | high → high | HEAD commit Lean CI run cancelled; the run selected 13 of 210 Lake roots, of which 12 built successfully and 1 (exact-query-all-gaps/lean/ExactGapFamilyTwo) was cancelled at the 350-minute limit; 197 roots reused. About page 'workflow buil… |
| `SAT2-02` | `rt-sat-info` | CORRECTED | high → high | 195/202 GUIDE PDFs contain 'complete proof checked by the Lean proof assistant and by an independent audit' (lieb-thirring-sum-three contains it; default pdftotext spaces it with stray glyphs, but pdftotext -raw and the rendered page show… |
| `SAT2-06` | `rt-sat-info` | CORRECTED | info → info | 5/5 arXiv title/author spot checks match (verified via arXiv API); 169 author keys, 368 evidence links, 735 URL occurrences across papers.js fields+evidence (277 distinct; 580 arXiv, 80 DOI, 25 GitHub, 14 erdosproblems), but there are 171… |
| `SAT2-11` | `rt-sat-info` | CORRECTED | info → info | Scope transparency is real, but the '97 records' count is not reproducible: 119 records have parser-identified outside_lean_notes (141 sentences), 90 READMEs and 88 papers.js scope fields literally say 'outside Lean'. 166 'Formal verificat… |
| `SAT2-13` | `rt-sat-info` | CORRECTED | low → low | Collection broad but uneven: 195-197 unique arXiv source IDs (plus 32-35 DOIs); 37 shared arXiv clusters cover 84 records; 106 records share at least one external source URL. Distinct clusters verified: 10 records cite arXiv 2611.10136 (13… |
| `SAT2-17` | `rt-sat-info` | CORRECTED | medium → medium | The seven audit-phrase exceptions are the seven consolidated studies (all except g1-stability-and-zames-falb); lieb-thirring-sum-three does contain the phrase. Cause remains undetermined (truthfulness improvement/template change/oversight)… |
| `OS-01` | `rt-site-osint` | CORRECTED | medium → medium | The domain was created 2026-12-23T18:46:42Z (updated 18:46:43Z) and the TLS certificate notBefore is 2026-12-24T01:08:50Z (notAfter 2027-03-23T20:56:59Z, SAN only sotaresearch.org). At the 2026-12-25T01:33-02:20Z capture/re-probe this is ~… |
| `OS-03` | `rt-site-osint` | CORRECTED | medium → low | Note PDF CreationDate is fixed/placeholder for 184/202: 139 notes share 'Mon Nov 24 08:00:00 2025 PST' (plus 6 guides), 45 notes share 'Thu Nov 26 16:00:00 2026 PST', and 18 notes vary over 2026-12-22/23. CreationDate=ModDate for all 202 n… |
| `OS-06` | `rt-site-osint` | DUPLICATE | medium → medium | Canonical finding: SE-07. Exact duplicate content; listed separately per source IDs. |
| `OS-07` | `rt-site-osint` | DUPLICATE | medium → medium | Canonical finding: SE-04. Exact duplicate content. |
| `OS-13` | `rt-site-osint` | CORRECTED | medium → low | README links contain 170 distinct arXiv IDs, 55 (32%) from 2026; 114/368 papers.js evidence links are 2026 arXiv; 26 distinct DOI links include 13 Zenodo DOIs (at least one 2026). Citations establish existence, not correctness or independe… |
| `OS-18` | `rt-site-osint` | DUPLICATE | medium → high | Canonical finding: SE-03 (high). This method-report duplicate was rated medium; harmonized to high (RT-SITE-OSINT-05). |
| `OS-19` | `rt-site-osint` | DUPLICATE | high → high | Canonical finding: SE-02. Exact duplicate content. |
| `OS-20` | `rt-site-osint` | DUPLICATE | low → low | Canonical finding: SE-09 (corrected medium->low). This source already rated it low; severity inconsistency noted in RT-SITE-OSINT-05. |
| `OS-21` | `rt-site-osint` | DUPLICATE | low → low | Canonical finding: SE-15. Exact duplicate content. |
| `SE-08` | `rt-site-osint` | CORRECTED | medium → medium | Only the 27 Nov 2026 release (45 results) lacks a public artifact predating the public repo: the first commit dc2042a on 2 Dec already contains all 45 bundles. The 4 Dec release (50 results) does have a public commit: 99d5fe0f8f9ecbcbea334… |
| `SE-09` | `rt-site-osint` | CORRECTED | medium → low | 169 names are listed with 368 record links mapping to 132 distinct records; all 169 names have evidence URLs (368/368 URLs) and sampled arXiv author matches hold. The page disclaims ambiguous initials/surnames but has no no-endorsement sta… |
| `SE-10` | `rt-site-osint` | CORRECTED | medium → low | The site labels PDFs 'Paper PDF'/research paper and supplies @misc BibTeX and ScholarlyArticle JSON-LD with collective author SOTA PROJECT, but makes no venue, journal, DOI, or peer-review claim. @misc and ScholarlyArticle are standard for… |
| `SE-11` | `rt-site-osint` | CORRECTED | low → low | 139/202 note PDFs have CreationDate=ModDate 'Mon Nov 24 08:00:00 2025 PST'; 45 notes have 'Thu Nov 26 16:00:00 2026 PST' (2026, not 2025); 18 notes vary 2026-12-22/23; 6 guides share the 2025-11-24 placeholder. All 15 commits are verified=… |

## Appendix B — Evidence and reproduction pointers

- Raw part JSON and Markdown: `red-team/parts/rt-*.json`, `rt-*.md`.
- Verification baseline: fresh read-only clone `/Volumes/GitVault/Local/tmp/sota-live` at `fa9259a13ae1a2f902e2bbe50e4909ff180f4154`; site/GitHub snapshots under `sources/`; canonical guide census `red-team/live/guide_claims_canonical.json`.
- Consolidated per-result layer regenerated by `python3 scripts/consolidate_results.py`; the `Records with material issues` table now includes 16 `minor_issues` plus 8 medium-severity records (21 unique rows; 16+8−3 overlap).
- Stale per-result chunks are intentionally not rewritten; read their citation/CI statements through `red-team/CORRECTIONS.json` (`PR-01`–`PR-20`) and this errata.

---

*This errata is part of a defensive provenance/quality audit; it corrects the audit's own errors and does not allege fraud or bad faith.*
