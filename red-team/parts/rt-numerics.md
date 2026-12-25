# rt-numerics — red-team of numeric and count claims

**Target:** `/Volumes/GitVault/Local/tmp/sota-live` at `fa9259a13ae1a2f902e2bbe50e4909ff180f4154`; audit data in `data/*.json`, `sources/github/*`, `sources/site/*`, reports in `README.md`, `METHODOLOGY.md`, `FINDINGS.md`, `audits/*.md`, `method-reports/*.md`, `results/result-audits.*`.

## BLUF

**40 numeric claim groups checked: 26 CONFIRMED, 13 CORRECTED, 1 REFUTED** (no PLAUSIBLE/UNVERIFIED/DUPLICATE). `verified_claims = 26`. The headline structural counts are correct, but several report summaries carry wrong provenance, citation, PDF-metadata, and wording counts.

**Top corrections**

1. **Finding sources:** README says "from 15 sources" (`README.md:54`); actual **16 sources** (`findings.json` meta/source table; 250 findings, 29/102/52/67 confirmed).
2. **Uncredited arXiv count:** "49 uncredited records cite arXiv" (CI-04; `README.md:28`, `FINDINGS.md:50`) is an `/abs/` filter. Actual **52** have arXiv URLs (49 `/abs/` + 3 `/html/`: `cell-gramian-output-control`, `guarded-forest-certificates`, `binary-tree-minors-in-bipartite-doubles`), and **55** total also counting 3 plain-text arXiv citations (`sectorial-product-eigenvalues`, `binary-rota-basis-ranks-four-five`, `hadwiger-matching-reduction-plane-seven`). 132 credited / 70 uncredited remain correct.
3. **"13/210 roots built":** SAT2-01 (`FINDINGS.md:36`) and several method reports say 13 built/197 reused. Actual HEAD run **selected 13 of 210**, built **12** directly (groups 2–5 success), **cancelled 1** (`ExactGapFamilyTwo`, group 1) which was **never built**, and reused **197**. 12+197+1=210.
4. **PDF title diffs:** `catalogue-integrity.md:215,223` gives **79/202** note titles differing and **127/404** PDF titles differing from README H1. Correct under the cross-result accent-fold normalization: **87/202** (115 equal; strict lowercase-whitespace =93/109) and **279/404** (287 strict; all 202 guides carry guide-specific titles). 87/54/184 headline stats are correct; 79 and 127 are not reproducible.
5. **Citation-depth numbers in RM-02:** **122/202** one external link → **120/202** (3 none); **149/202** one arXiv source → not reproducible (citation_verification: **134** records with exactly one unique arXiv base, 32 none, 31 two, 5 three; records.json external_citations: 102; markdown arXiv links: 106).
6. **arXiv unique-ID counts are inconsistent across reports:** 198 (research-methods), 170 distinct (OS-13/catalogue-integrity/critical-review). Fresh re-derivation: **197 unique arXiv base IDs** (187 URL-linked +10 never linked; 13 text-only mentions with 3 overlaps) across **170 records**; 2026 = **57/187 linked** (30.5%) or **61/197 all IDs**; "55/170 2026" not reproduced.
7. **Statement-faithfulness BLUF:** verdicts are 32 aligned /10 caveat /3 `weakened_or_restated` /0 mismatch, but **SF-01 enumerates 7** records with weaker main/Statement propositions (3 + 4 weaker-Statement caveats). Only **one** record (`thrackle-pattern-laws-even-eight`) has a theorem-table row pointing to an unproved `def Statement : Prop` (Conway), not two; the "two" matches SF-06's two records lacking `Statement.lean`.
8. **Guide phrase nuance:** 194/202 guides contain "independent audit" and the phrase components ("complete proof" + "Lean proof assistant"), 45 detailed, 149 generic, 8 exceptions (exactly as listed). Only **193/202** contain the literal contiguous phrase: `golomb-ruler-distribution/GUIDE.pdf` has formula glyph γ interleaved between "by" and "the Lean proof assistant" in `pdftotext` output ("checked by γ the lean proof assistant"). Strict contiguous: 193/45/148/9 (golomb joins exceptions).
9. **Definitional reconciliations (not errors once defined):** 1,270 README declaration links = 1,267 unique declaration targets (3 repeated path#line links) and matches papers.js exactly; 363 scholarly links = canonical per-record dedup (raw per-record 368; excluding the 3 `other` links =365); 271 unique canonical sources = 197 arXiv bases +32 DOIs +42 other URLs (raw unique URLs =290; **275 cannot be derived**). 195 bases +37 clusters/84 records +106 sharing in cross-result are internally consistent only for README links excluding `/html/` (184 bases); all links give 187/38/87/109, external_citations gives 195/40/86.
10. **Minor count/wording fixes:** `scopeLabel` has 9 singleton labels +1 two-record label (11 records across 10 labels), not "11 singletons"; METHODOLOGY counts 6 collection-level audits but `audits/` has 5 collection-level +2 cross-cutting (7 reports; 36 report artifacts, not 37); README "1,270 links to theorem/lemma lines" includes 61 def +1 abbrev; "6,354 kernel-trusted decide uses" = 6,354 code `decide` occurrences (6,844 raw), of which 583 are explicit `decide +kernel`; README lines = 10,127 newline characters vs 10,329 physical lines.

## Claim matrix (non-CONFIRMED)

| ID | Claim (source) | Verdict | Exact correction |
|---|---|---|---|
| NUM-06 | 1,270 declaration links resolve to theorem/lemma lines (README:16) | CORRECTED | 1,207 theorem +1 lemma +61 def +1 abbrev; 1,267 unique targets |
| NUM-10 | 250 findings from 15 sources (README:54) | CORRECTED | 16 sources; 250 findings (29/102/52/67) |
| NUM-14 | 363 vs 365 scholarly links; 271 vs 275 vs 290 sources | CORRECTED | 363 canonical per-record; 368 raw (365 excl. 3 `other`); 271 canonical unique; 290 raw; 275 unsupported |
| NUM-16 | 122/202 one external link (RM-02) | CORRECTED | 120/202; 3 none; 199 ≥1; 362 total |
| NUM-17 | 149/202 one arXiv source (RM-02) | CORRECTED | 134/202 one unique arXiv base (cv); 32 none; 31 two; 5 three |
| NUM-18 | 198 arXiv IDs / 170 distinct / 55/170 2026 (RM/OS-13/catalogue/critical) | CORRECTED | 197 unique arXiv bases (187 linked +10 never-linked); 170 records; 57/187 or 61/197 are 2026 |
| NUM-20 | 49 uncredited arXiv-citing (CI-04/README/SAT1-08) | CORRECTED | 55 total (52 URL: 49 abs +3 html; 3 text-only); 49 = /abs/ only |
| NUM-22 | 194/202 guides contain both phrases (SE-02/site) | CORRECTED | 194 component/independent-audit; 193 contiguous (golomb gamma); strict 148/9 |
| NUM-25 | 79/202 note title diffs; 127/404 PDF-vs-H1 diffs (catalogue-integrity) | REFUTED | 87/202 (93 strict) note-vs-catalogue; 279/404 (287 strict) PDF-vs-H1; all 202 guides differ from H1 |
| NUM-30 | 13/210 roots built, 197 reused (SAT2-01/CR-01/etc.) | CORRECTED | 13 selected; 12 built; 1 cancelled/never; 197 reused |
| NUM-35 | 37 agents: six collection-level audits (METHODOLOGY §6) | CORRECTED | 5 collection-level +2 cross-cutting =7 technical reports; 5+9+20+2=36 report artifacts |
| NUM-36 | scopeLabel 11 singletons (catalogue-integrity:140) | CORRECTED | 9 singleton labels +1 two-record label =11 records across 10 labels |
| NUM-38 | 195 bases +37 shared/84/106 sharing (cross-result) | CORRECTED | 37/84/106 = links excluding arXiv `/html/` (184 bases); all links 187/38/87/109; external_citations 195/40/86; cv 197/41/89/113 |
| NUM-39 | 3 main Statements strictly weaker; two unproved Conway def rows (README:30) | CORRECTED | SF-01 flags 7 (3 weak +4 caveats); one Conway theorem-row record (thrackle); two no-Statement.lean records |

## Headline counts verified

- **202/10/4/210/4232/404:** 202 records/202 complete problem bundles (README, GUIDE, note PDF, lean), 10 fields, 4 releases (45/50/89/18), 202 unique ids/titles/summaries, 404 PDFs with 404 unique SHA-256s, 210 Lake roots (7 multi-root records; 210× Lean 4.33.1; 210× Mathlib `0df444a3…`), 4,232 `.lean` files, 5,684 blobs, 187.1 MB, 15 commits. **CONFIRMED.**
- **1270 vs 1267:** 1,270 README declaration links, 1,267 distinct `(record,path,line)` targets (3 repeats), exact set match with `papers.json` 1,267 declarations; 1,482 README-to-Lean file links =1,270 declarations +212 `lean/README.md`. **CONFIRMED** (wording fix in matrix).
- **352/360, 6 failed /2 not attempted, 41/42 URLs:** 360 arxiv+DOI links (311 arxiv+49 DOI); 352 ok, 6 failed (4 distinct Zenodo DOIs, all HTTP 429; binary-rota repeats 3×), 2 not attempted (2 `arxiv.org/html`); 42 unique non-arXiv/DOI URLs, 41 2xx/1 redirect (53 link instances: 51×200, 1×206, 1×302). **CONFIRMED.**
- **132/202 credited, 169/368, 70 uncredited:** 169 author keys, 368 evidence assignments, 132 credited records, 70 uncredited, top10=87/368, top4 each 13, invitation 169 names. **CONFIRMED** (only 49 arXiv subset corrected).
- **Findings register:** 250 findings, 29 high/102 medium/52 low/67 info, 0 critical, 16 sources; FINDINGS.md tables reconcile. **CONFIRMED** (README 15→16).
- **Per-result:** 202 records, 20 chunks; 28 supported/158 supported-with-caveats/16 minor-issues; 0 material/high/critical; 52 info/142 low/8 medium; 116 medium/86 high confidence; 191 match/11 partial summary; 764 claims (403 well-supported, 254 hedged-adequately, 104 not-assessable, 2 overclaim, 1 unsupported); 787 findings (489 info/289 low/9 medium). **CONFIRMED.**
- **Cross-result:** 181 duplicate Lean hash groups/436 files (177 cross-problem/428 +4 within/8), 3,977 unique hashes, 43 records sharing, 88 pairs, 3 duplicate declaration names; 14 nested/related pairs; 109 union components (43 multi/136 records/66 isolates); paper graph 206 edges, 113 components (42 with edges, 36 cliques, 71 isolates), 5 cross-field edges, 23 null-URL edges, 35 edge URLs; 25 title/H1 differences; 87/54/184 PDF metadata stats (87 title diffs via accent-fold normalization, 54 similarity <0.9, 184 guides without Author). **CONFIRMED.**
- **CI/build:** 15 runs (5 success/2 failure/8 cancelled), 15 job sets, 7 logs (7/7 hashes), 15 commits, 15/15 unsigned; last success `e18ec6c` built 0 (build skipped), last build success `e7d8a14` 27 projects; 12 direct/197 reused/1 never at pin; 3 lint errors (100-char) in `51430986641`; withdrawal 5h36m (b520eda→e18ec6c; 197→184); 18 Dec =9 new +9 re-releases; 5 restored reset to 23 Dec; 45 Nov-27 records first added Dec 2; 5 Dec-23 records first added Dec 21. **CONFIRMED.**
- **PDF metadata/guide:** 184/202 notes synthetic CreationDate (139 placeholder +6 guides=145 PDFs; 45 notes epoch; 18 vary); 45 detailed guide footnote; 194 independent-audit (193 contiguous) /45/149/8; 8 exceptions all on 23 Dec; 184/202 guides lack Author; 220 PDFs carry SOTA PROJECT. **CONFIRMED** (phrase nuance corrected).
- **Repo/site hygiene:** 27/27 saved site files re-hash clean, 20 assets, manifest 30 entries (27 saved+2 404+1 mirror); 7/7 log hashes; sitemap 207=202+5; 100/100 CogSecSkills methods across 7 groups (34/24/12/10/8/7/5); 54 checks =45 default +9 deep branch checks (source inspection; default run 45 PASS). **CONFIRMED.**
- **Withdrawal mapping:** 13 removed at e18ec6c; 5 restored; 7 absorbed into 3 consolidations (`g1-stability-and-zames-falb`, `harmonic-valence-quadratic-pencils`, `pair-mortality-rational-parameters`); 1 replacement/restructure (`symmetrized-tridisc-parrott-four-by-four`→`tridisc-tetrablock-least-size-three`). **CONFIRMED** from directory diffs.

## Method and evidence

- Fresh read-only clone `/Volumes/GitVault/Local/tmp/sota-live` (HEAD `fa9259a`, clean, 15 commits): directory/file/Lean/PDF/README censuses, markdown-link parser replicating `scripts/build_dataset.py`, declaration-link parser replicating `scripts/audit_lean.py`, `git ls-tree` blob-hash duplicate analysis, union-find/clique graph calculations, PDF `pdfinfo`/`pdftotext` census of all 404 PDFs.
- Audit JSON cross-checks: `data/catalogue.json`, `data/papers.json`, `data/records.json`, `data/lean_static_audit.json`, `data/citation_verification.json`, `data/citation_cache.json`, `data/cross_result_audit.json`, `data/statement_faithfulness.json`, `data/catalogue_integrity.json`, `data/method_coverage.json`, `results/result-audits.json`, `results/chunks/*.json`, `findings.json`; snapshots `sources/github/*`, `sources/site/*` (including re-hashing saved files and logs).
- Exact corrections per conflict are in `numeric_conflicts` (16 entries) in `rt-numerics.json`; all 40 claims are itemized in `claims_checked`.

## Limitations

- No `validate_dataset.py --deep` run (default 45 checks passed; deep branch has 9 additional check calls =54 by inspection). No Lean rebuild; no live network resolution beyond snapshots.
- Title-difference counts are normalization-sensitive: 87/115 uses NFKD accent-fold + dash/quote normalization + lowercase + whitespace collapse; strict lowercase-whitespace gives 93/109.
- Unique source/arXiv counts vary by extractor (README markdown links vs `records.json#external_citations` vs `citation_verification`); the audit mixes extractors in several places (documented above).
- Union-graph component total 109 reproduces with README-link source sets; `records.json#external_citations` sets yield 125 components, so the definition must be stated.
- When citing numbers externally, use the corrected values: 16 sources; 55 (or 52 URL) uncredited arXiv; 12 built/1 cancelled/197 reused; 120 one-external-link; 197 unique arXiv bases; 87/279 PDF title diffs; 7 SF-01 weaker-Statement records; one Conway theorem-row record; 271 canonical unique sources.
