# Red-team part: rt-sat-info

**Scope:** 63 findings from `method:sat-01-structured-mapping` (17), `method:sat-02-hypotheses-and-critique` (18), and `method:information-environment` (28).
**Target:** read-only clone `/Volumes/GitVault/Local/tmp/sota-live` at `fa9259a13ae1a2f902e2bbe50e4909ff180f4154`; live `sotaresearch.org`; live authenticated `gh api` for repo/Actions/meta; fresh arXiv API and web-search/DNS/WHOIS probes.
**Coverage:** 63/63 checked — 45 CONFIRMED, 14 CORRECTED, 4 PLAUSIBLE, 0 REFUTED, 0 UNVERIFIED, 0 DUPLICATE.

## BLUF

The core factual spine of these three lanes holds: 202 records/10 fields/45+50+89+18; 202 each README, research PDF, guide PDF and Lean dir; 210 roots all pinned to Lean 4.33.1 + one Mathlib rev; 4,232 `.lean` files; 1,267/1,267 linked declarations resolving; 12 direct / 197 reused / 1 cancelled root at HEAD; HEAD run cancelled and badge failing; the 21 Dec 13-result release withdrawn after 5h36m and all 13 reworked into 8 consolidated studies; with 206 relation edges, 113 components, 42 with edges, 36 complete cliques, 71 isolates, 5 cross-field edges, 23 linkless edges, 4 sources = 60.2% and 97.6% same-field; 169 authors/132 credited/70 uncredited; 15 commits over 21 days/0.71 per day; no tags/releases, unprotected main, no license; health 28%, `security.txt` 404, DMARC `p=quarantine` with registrar reporting, duplicate `web.app` host, no CSP; and live SOTA2 (`sota2.com`) / SOTA Lab (`sota-research.org`) brand collisions.

Fourteen findings need corrections, four are analytic and remain plausible. The most important correction: **the GUIDE independent-audit claim appears in 195/202 guides, not 194/202, and the exceptions are 7, not 8** — `lieb-thirring-sum-three/GUIDE.pdf` visibly contains the sentence; default `pdftotext` mangles it with stray integral/sum glyphs. Other corrections are count-level: 184 "2025" PDF dates are actually 139 from 2025 + 45 from 2026-11-26; "202 distinct arXiv IDs" is 171 base IDs (193 versioned; 197 in the README census); "106+ source papers, 79 singleton sources" misreads the 106-records-sharing-a-source metric; "97 outside-Lean records" is 119 notes/90 READMEs; "436 duplicate Lean files" is 436 files in 181 duplicate groups (255 extra copies); "300-file commit" is 317 files; "12 near-duplicate title pairs" is 11; and "13/210 roots built" is 13 attempted / 12 built + 1 cancelled.

No exact duplicates among the 63 IDs. Substantial overlap clusters: correction opacity (`IE-PAR-03`, `IE-TEM-03`, `SAT2-03`), CI cancellation (`IE-PAR-01`, `SAT1-04`, `SAT2-01`), governance (`IE-PAR-02`, `SAT2-09`), relation graph (`IE-IFN-01`, `SAT1-06`), audit-phrase counts (`SAT2-02`, `SAT1-08`/`10`/`11`, `SAT2-17`).

## Top errors / corrections

| Error | Affected | Prior | Corrected | Impact |
|---|---|---|---|---|
| RT-SATINFO-01 | SAT2-02, SAT2-17, SAT1-08, SAT1-10, SAT1-11 (+ cross-source SE-02/OS-19/EG-19/RM-15) | 194/202 phrase; 8 exceptions incl. lieb-thirring-sum-three; 149 generic | 195/202; 7 exceptions (7 consolidated studies, all except g1-stability); 150 generic; lieb-thirring contains the phrase (`pdftotext -raw` + rendered p.1) | Changes high-finding headline count; undefined/non-uniform audit claim stands |
| RT-SATINFO-02 | SAT1-05 | 184/202 PDFs with fixed **2025** CreationDate | 184/202 research-note PDFs have fixed dates: 139 at 2025-11-24, **45 at 2026-11-26**; 18 at 2026-12-22/23 | Medium count/year fix; chronology gap stands |
| RT-SATINFO-11 | SAT2-01 | "13/210 roots built" | 13 selected/attempted: 12 built success + 1 cancelled (ExactGapFamilyTwo), 197 reused | High finding; successful coverage is 12/210 |
| RT-SATINFO-03 | SAT2-06 | 202 distinct arXiv IDs | 171 distinct base IDs (193 versioned) in the 735-URL set; 197 in README census | Info count fix; 5/5 spot checks stand |
| RT-SATINFO-04 | SAT2-13 | 106+ source papers, 79 singleton sources | 106 = records sharing an external source; 195-197 unique arXiv sources (+32-35 DOIs); 133/151/185 singleton definitions; 37 clusters/84 records | Low count fix; "families not 202 breakthroughs" stands |
| RT-SATINFO-05 | SAT2-11 | 97 records disclose "outside Lean" | 119 outside_lean_notes; 90 READMEs / 88 scope fields literally say "outside Lean"; 166/25 labels verified | Info count fix; scope transparency stands |
| RT-SATINFO-06 | SAT1-07 | "436 duplicate Lean files" | 436 files in 181 duplicate-hash groups; 3,977 unique hashes; 255 redundant copies | Medium wording fix; duplication structure stands |
| RT-SATINFO-07 | SAT1-10 | C1-C15 summary 3/3/3/1/4 (14) | 3 verified, 3 partial, 1 structurally supported (C8), 3 unverified, 1 contradicted, 4 qualified (15) | Medium omission fix |
| RT-SATINFO-08 | IE-IFN-02 | 12 near-duplicate pairs; Games 38.3% "from one paper" | 11 pairs under repo tokenizer (max 1.0); Games 79/206=38.3% field edges, 78/206=37.9% from 2611.10136 + 1 from 2505.22468 | Medium subcount fixes; concentration stands |
| RT-SATINFO-09 | IE-BAD-02 | "generated 300-file commit" | fa9259a touches 317 files (315 A + 2 M, +75,164/-9); `pinned_commit.json` array capped at 300 | Info precision fix |
| RT-SATINFO-10 | IE-BAD-03 | Run creation 3-95 s after push | 13/14 push runs 3-95 s after committer time; 13e636e = 190 s; dispatch = 708 s; HEAD job start 5h31m53s | Info range fix; burstiness stands |
| RT-SATINFO-12 | IE-IFN-01/02 | Metric labels `avg_local_clustering_linked`=0.355; `unique_edge_urls`=36 | 0.355 is whole-graph average (linked-only 0.547); 35 unique non-null edge URLs (36th value is null) | Table/method label only |

## Non-CONFIRMED claims

| ID | Severity (before→after) | Verdict | Correction / caveat |
|---|---|---|---|
| SAT1-05 | medium→medium | CORRECTED | 139 research PDFs dated 2025-11-24; 45 dated 2026-11-26; 18 Dec 2026; other chronology gaps hold |
| SAT1-07 | medium→medium | CORRECTED | 436 files in 181 duplicate-hash groups = 255 redundant copies; all other counts verified |
| SAT1-08 | medium→medium | CORRECTED | 7 guide-audit exceptions (not 8); all other outliers verified; 49 uncredited with README arXiv links |
| SAT1-10 | medium→medium | CORRECTED | 195 phrase / 150 generic / 45 detailed / 7 exceptions; C1-C15 partition includes C8 structurally supported |
| SAT1-11 | high→high | CORRECTED | 150 generic-audit records (not 149); 53 unhedged, 33 settle, 197 reused, 70 uncredited, ExactGapFamilyTwo verified |
| SAT1-13 | medium→medium | PLAUSIBLE | 2,160 = 4×5×3×3×4×3 verified; ~480 pruning and "most likely configuration" are analytic |
| SAT1-14 | medium→medium | PLAUSIBLE | Scenario signposts grounded; probabilities intentionally omitted |
| SAT1-17 | medium→medium | PLAUSIBLE | Benign composite supported by artifacts; intent/deception tail not independently verifiable |
| SAT2-01 | high→high | CORRECTED | 13 selected / 12 built / 1 cancelled at 350-min; 197 reused |
| SAT2-02 | high→high | CORRECTED | 195/202 phrase; 7 exceptions (7 consolidated studies); 11 of 18 23 Dec guides contain it; lieb-thirring is not an exception |
| SAT2-06 | info→info | CORRECTED | 5/5 arXiv checks, 169/368/735/277/580/80/25/14 verified; 171 arXiv base IDs (not 202) |
| SAT2-11 | info→info | CORRECTED | 119 outside_lean_notes / 90 READMEs / 88 scopes say "outside Lean"; 166/25 labels verified |
| SAT2-13 | low→low | CORRECTED | 106/79 source-paper figures not reproducible; 195-197 arXiv sources; 37 clusters/84 records; cluster sizes verified |
| SAT2-17 | medium→medium | CORRECTED | Seven exceptions = seven consolidated studies; lieb-thirring contains phrase; cause still undetermined |
| IE-IFN-02 | medium→medium | CORRECTED | 11 near-duplicate title pairs; Games 78/206 from one paper (37.9%), field total 38.3%; 4 sources 60.2%, 97.6% same-field verified |
| IE-BAD-02 | info→info | CORRECTED | 317-file commit (not 300); 0.71/day, 6 UTC active days (5 local), no schedule, one identity verified |
| IE-BAD-03 | info→info | CORRECTED | 3-95 s after commit for 13/14 push runs; 13e636e 190 s; 4 commits/37m, 3/9m, 3-10 day gaps verified |
| IE-NCA-01 | medium→medium | PLAUSIBLE | Zero external salience in sampled searches; frame/durability analysis is inference |

## Notable confirmations

- **Inventory and artifact integrity (SAT1-01, SAT2-05):** 202 records/10 fields/45+50+89+18; 202 README/GUIDE/research PDF/Lean dirs; 4,232 Lean files; 210 roots all `leanprover/lean4:v4.33.1` and Mathlib rev `0df444a3…`; 1,267/1,267 declarations resolve (name within ±25 lines); 0 code `sorry`/`axiom`/`native_decide`/`implemented_by` (44 `native_decide` mentions are comments); 230 `#print axioms` lines in 68 files of `isoholonomic-exact-minimum`, one `run_cmd` in `unitary-evolution-dilations`.
- **Timeline and withdrawal (SAT1-04, SAT2-03, SAT2-04, IE-PAR-01/03, IE-TEM-03):** `b520eda` 21:56:17Z → green build `e7d8a14` run 50927171072 23:39–00:42Z → withdrawal `e18ec6c` 03:32:39Z (5h36m); 13 deleted, 5 same-path restorations + 7 absorbed into 3 consolidated studies + 1 restructured = 13/13 accounted; 8 consolidated studies = 5+3; Borcea claim narrowed in place; HEAD run 51438228280 cancelled 08:28:57Z at 350m05s; last substantive green `e7d8a14` (197 results); no reader-facing erratum.
- **Relation graph (SAT1-06, IE-IFN-01/02/03/04):** 206 edges, 113 components, 42 non-singleton, 36 complete cliques (13/7/6/5/4/3×8/2×23) + 6 non-clique components, 71 isolates (35.1%), giant 13 (6.4%), diameter 1; K13=78 edges all arXiv 2611.10136; K7=21 all erdosproblems/288; 23 linkless (11.2%); 201/206 same-field (97.6%); 5 cross-field bridges; 4 sources 60.2%; 338 external README links (269 arXiv=79.6%); 103 unique evidence URLs; 3 records with no external link; 2 READMEs cross-link siblings.
- **Authors/structure (SAT1-07/08/11, SAT2-10/13):** 169 author names/368 links; 132 credited/70 uncredited (34.7%); 119 outside-Lean notes; 12 direct-pin records vs 190 reuse-only; 43 records share identical Lean file (88 pairs); union graph 109 components/43 multi (136 records)/66 singletons; 37 shared arXiv clusters/84 records; 45 records lack `Statement.lean`; 27 single-declaration; 66 "precise form, stated by us"; 33 "we settle"; 26 README "answers"; bcmp 10, exact-query 6, fuglede 3, harmonic-interval 7.
- **ACH / indicators / SAT2 analytics:** ACH 16 evidence rows (15 scored, S13 weight 0) × H1–H6 yields weighted inconsistencies H2 0, H3 1, H4 3, H1 8, H5 8, H6 10; 15 indicators (11 retained: 9 high + 2 medium; 2 invalid, 1 low dropped, 1 context-only); 10 signposts; 14 key assumptions; SAT1 weighted ranking and ±20% sensitivity arithmetic, 24-question starburst, NGT sum 50, cross-impact sums verified.
- **Governance/platform (SAT2-07/08/09, IE-PAR-02/04/05, IE-BAD-02):** live `gh api`: repo created 2026-12-02T22:11:43Z, pushed 2026-12-23T21:06:57Z, license null, 0 stars/forks/open issues, 15 runs (5 success/2 failure/8 cancelled), tags/releases/issues/pulls 0, main `protected=false` + protection 404, single contributor User id 741586; account created 2011-04-20, name "Artist 0.4"; WHOIS domain created 2026-12-23T18:46:42Z, privacy-redacted; DMARC `v=DMARC1; p=quarantine; rua=mailto:dmarc_rua@onsecureserver.net`, no SPF, MX empty; `security.txt` 404; community health 28; `sotaresearch-org.web.app/about.html` sha256 equals apex; no CSP/X-Frame-Options.
- **Ecosystem/brand (IE-NEM-01/02/03/04, IE-CIB-01/02/03):** HN Algolia 0 hits; Wayback only 2005 `robots.txt`; generic "SOTA research" search surfaces SOTA2 (`sota2.com`) and other SOTA entities, not target; `sota-research.org` (SOTA Lab) and `sota.engin.umich.edu` live; invitation has 169 names summing 368 (T. Tao 3, E. H. Lieb 1, M. Bojańczyk 13); 0 issues/PRs/discussions; 1 account/1 contributor, 15 commits (14+1 alias with same id), no earned carrier found.
- **Citation spot checks (SAT2-06/16):** arXiv API confirms titles/authors for 1608.02374 (Ambainis/Iraids/Nagaj), 1712.05707 (Pal), 2201.00788 (Lundberg), 2611.01503 (Putinar/Tsikalas), 2610.36207 (Carter/O'Bryant/Tao).

## Method / evidence

- **Clone counts/hashes:** `os.walk` over `/Volumes/GitVault/Local/tmp/sota-live/problems`; 202 dirs; 4,232 `.lean`; sha256 duplicate analysis; 210 toolchains/manifests; `papers.js` declaration path resolution (1,267/1,267 within ±25 lines); README/PDF counts.
- **Guide audit phrase:** `pdftotext` over all 202 `GUIDE.pdf`, robust regex allowing spacing/glyph artifacts, cross-checked `pdftotext -raw` and `pdftoppm` page render for `lieb-thirring-sum-three`.
- **Graphs:** parsed `sources/site/assets/papers.js` + `results.js`; adjacency, components, cliques, isolates, field homophily, URL concentration, title Jaccard, 735-URL extraction; union-find over edges + normalized arXiv/DOI/URLs + shared Lean hashes.
- **History/CI:** git log/diff/numstat/show for 15 commits and five key commits; parsed GitHub jobs/run JSON and logs; live `gh api repos/.../actions/runs`, commits, contributors, branches/protection, tags/releases/issues/pulls, community profile, users.
- **Live web/DNS:** `curl` site headers, `security.txt`, `web.app`, badge; `dig` TXT/DMARC/MX; WHOIS snapshot; HN Algolia, Wayback CDX; `web_search` for brand/target coverage; arXiv `export.arxiv.org/api/query`.
- **Scratch:** only `/tmp` files (`/tmp/all63*`, `/tmp/guide_fuzzy.json`, `/tmp/lieb_guide-1.png`); no target-clone or site writes.

## Limitations

- No Lean rebuild and no statement-faithfulness review; artifact integrity verified statically.
- Single snapshot (site 2026-12-25T01:33Z; GitHub live reads in the same pass). Deployment history private; GitHub API rate limits on unauthenticated calls, though authenticated `gh api` succeeded.
- Web search used OpenRouter synthesis after Exa/Parallel rate limits; result lists are not exhaustive. Brand "confusion" is inferred from observed collisions, not measured.
- WHOIS registrant identity is privacy-redacted; "single admin" and identity-rename interpretations are inferences from sole owner/contributor and same numeric id.
- Analytic SAT1/SAT2/NCA findings (weighted ranking, cross-impact, morphology, scenarios, brainstorming, narrative competition) are structured judgments; arithmetic and signposts checked where present, weighting/intent not independently falsifiable.
- Audit-phrase detection is extraction-sensitive; default `pdftotext` missed one guide that `-raw` and the rendered page confirm. Other edge-case phrase variants were not manually page-inspected.
- No exact duplicates among the 63; overlap clusters listed in BLUF.

## Next checks

1. Clean `scope=all` build at HEAD for 210/210 roots (especially ExactGapFamilyTwo).
2. Page-inspect/OCR all 202 GUIDE PDFs for audit-language variants to confirm the 195/7 split.
3. Re-run the 70-uncredited/169-author mapping and an independent statement-faithfulness sample.
4. Re-probe search visibility and SOTA2/SOTA Lab collisions once the domain ages/indexes.
5. Propagate RT-SATINFO-01 to cross-source artifacts quoting 194/8 (SE-02, OS-19, EG-19, RM-15, site-and-entity).
