# Red-team re-verification — catalogue-integrity, citations-provenance, research-methods

**Part:** `rt-catalogue-citations` · **Date:** 2026-12-25 UTC
**Fresh clone:** `/Volumes/GitVault/Local/tmp/sota-live` @ `fa9259a13ae1a2f902e2bbe50e4909ff180f4154`
**Sources attacked:** catalogue-integrity (14), citations-provenance (9), method:research-methods (15) — **38/38 checked**

## BLUF

The catalogue's mechanical facts are unusually reproducible: 202 unique records, field counts `[28,12,23,27,20,29,21,24,9,9]`, date buckets 45/50/89/18, 202 problem directories, 166/166 `## Result` equality, 210 Lake roots over 4,232 `.lean` files, 181 duplicated Lean-file hash groups, 1,482 README→Lean links, 194/45/8 guide-audit split, and the citation corpus (363 canonical link pairs / 365 exact pairs / 271 unique sources; 120 single-source records; 70 "cited, not read"). All 31 CONFIRMED findings hold.

**Seven audit errors/contradictions were found (none fabricated; all count/denominator or stale-table errors):**

| Error | Finding(s) | Prior audit | Re-derived |
|---|---|---|---|
| RT-CAT-01 | RM-01 vs CP-03 | "13/13 Zenodo resolve"; arXiv split 187 linked + 11 named-only | 4 Zenodo DOIs (6 mentions) remain HTTP 429; arXiv = 197 linked + 1 named-only (198) |
| RT-CAT-02 | RM-02 | 122/202 one external link; 149/202 one arXiv source | **120/202** one external source; **106** exactly one arXiv ID (93 one link mention); 170 cite ≥1 arXiv |
| RT-CAT-03 | RM-03, RM-13 | 47 records "cited, not read" | **70** records (78 broader) |
| RT-CAT-04 | CP-04 | 70 records / 133 statements; 29/41 secondary pointers | 133 statements span **79** records (121 in the 70); **26/44** pointers |
| RT-CAT-05 | CP-01 | §2 table: 2611.10136 cited by 10 records | **13** records (K13 graph supplies 78 edges) |
| RT-CAT-06 | RM-10 | 139/400 (34.8%), 100/187 (53.5%) | 137/404 (33.9%), 101/195 (51.8%) from cache; 169/368/132 exact |
| RT-CAT-07 | RM-01, CP-01 | 362 links / "3 have none" | 413 mentions → 368 exact pairs (3 self) → 365 non-self → 363 canonical; 271 unique; all 202 have an identifier |

## Non-CONFIRMED claims (7)

| ID | Verdict | Summary of correction |
|---|---|---|
| CP-04 | CORRECTED | Denominator mismatch: 133 statements belong to 79 records, not 70; 121 are inside the 70 explicit "cited, not read" records. Secondary pointers: 26/44, not 29/41. |
| RM-01 | CORRECTED | "13/13 Zenodo resolved" contradicts CP-03's 4 HTTP-429 DOIs; 198 arXiv = 197 linked + 1 named-only (not 187+11); 44 other URLs = 42 non-self + 2 self, all live. |
| RM-02 | CORRECTED | One-source count is 120/202, not 122; one-arXiv-source is 106/202 (93 one mention), not 149. 14 sources ≥3 and 2611.10136 = 13 reproduce. |
| RM-03 | CORRECTED | 70 records explicitly say "cited, not read" (78 broader), not 47. |
| RM-10 | PLAUSIBLE | 169/368/132 and credit-not-endorsement confirmed; surname coverage ~34%/~52% close; **0.02 intent / 0.12 reader inference are subjective estimates**, not facts. |
| RM-12 | PLAUSIBLE | No-evidence-of-disinformation portion supported; **~4% campaign probability is an uncalibrated estimate**. |
| RM-13 | CORRECTED | Same correction as RM-03: 70 "cited, not read" records, not 47; all other transparency strengths reproduce. |

## Notable confirmations

- **CI-01..CI-14 (all 14 confirmed):** 202/202 ids/titles/dirs; 45/50/89/18; 166/166 result equality; 169 names/368 assignments/132 credited; 70 uncredited (49 with `/abs/`, 52 any arXiv URL); 210 roots; 4,232 `.lean`; 181 groups/436 files; 3 repeated names; sitemap 207; 2 site-hygiene 404s; 1267 papers.js declarations vs 1270 README line anchors (metric distinction, not conflict); contribution 18/202.
- **CI-03/CI-02 nuance:** run 15 for HEAD is `cancelled` (5 success / 8 cancelled / 2 failure); latest success `e18ec6c` is 4 commits behind; badge title is `Lean checked - failing`. The 18 Dec-23 records are 10 + 5 + 3 by first-add commit; 9 new + 9 re-released is the substantive split (26 roots, 7 multi-root).
- **CP-01..CP-03, CP-05..CP-09 confirmed:** 271 unique sources (197 arXiv / 32 DOI / 42 other); 352/360 arXiv/DOI mentions resolved, 6 failed (4 Zenodo DOIs, 6 mentions), 2 not attempted (`arxiv.org/html`); 41/42 other URLs 2xx + 1 redirect; 3 outdated arXiv pins; 43 text-only refs; 45 repeated mentions; 3 self-links; 112/83/53 named-answer, 84 stated-by-us, 64 not-found, zero "first proof"/"novel"; 15-claim novelty sample with 4 related records.
- **RM-04..RM-09, RM-11, RM-14, RM-15 confirmed:** 1,482/1,270/904 links, 0 `sorry`, 0 `axiom`, 20 prose `admit`, 583 `decide +kernel`; 15 reproof indicators / 10 credits; 53 "answers" / 66 "stated by us"; CI 12 direct + 197 reused + 1 never built (`ExactGapFamilyTwo` 8,733 jobs then cancelled during `BaseH4`); 8/15 unlogged; 9 new + 9 re-released (26 roots); 194/45/149/8 guide audit split; identity facts exact.

## Method / evidence

- Loaded `sources/site/assets/{results.js,papers.js}` and audited `/Volumes/GitVault/Local/tmp/sota-live` (202 READMEs, 4,232 Lean files, 404 PDFs) with fresh Python scans.
- Re-used `scripts/check_citations.py` extraction functions, then independently recomputed canonical vs exact denominators, link status, text signals and rarity.
- Re-ran git history (`git show --name-only`, first-add mapping), pdftotext on all 202 GUIDE.pdf, filesystem/hash scans, and live HTTP probes for `/research/.../`, `GUIDE.pdf`, web.app catalogue and favicon.
- Read `sources/github/*` snapshot for workflow runs, logs, commits, contributors, repo metadata; `network.txt` for WHOIS creation.
- Citation status is taken from `data/citation_cache.json` / `citation_verification.json` (snapshot baseline); failed Zenodo DOIs were not re-probed after the 429s.

## Limitations

- GitHub REST was rate-limited at baseline; API-dependent facts rely on the authenticated snapshot.
- CP-09's external novelty searches were not re-run; only sample composition and recorded related records were verified.
- RM-08's 12/13 content-equivalence claim was cross-checked against the peer git-blob audit, not re-diffed blob-by-blob.
- RM-10 surname coverage uses cached arXiv metadata and simple last-token matching; compound names may shift counts slightly.
- Named-only/publisher-hosted DOI counts are sensitive to extraction method; the arXiv named-only ID `2612.03262` was resolved via the arXiv API.
