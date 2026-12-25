# Curator summary — catalogue (private issue drafts)

Curator: `catalogue`
Coverage: **30/30 assigned candidates** (21 issues; 7 merge groups; 0 dropped).

## Issues

| ID | Severity | Priority | Submit ready | Title | Candidates |
|---|---|---|---|---|---|
| C-01 | major | P1 | yes | Restore the withdrawn 21 December release and distinguish 9 new results from 9 re-released results | CD-01, OPS-02, OPS-03 |
| C-02 | medium | P2 | no | 27 November 2026 release/verification date predates the repository and its first workflow run | CD-02, LC-17 |
| C-03 | medium | P2 | no | Define or replace the placeholder 'SOTA PROJECT' author name across citations, PDFs and metadata | CD-05, CIT-08, SF-09 |
| C-04 | medium | P2 | yes | Add credited coauthors missing from record READMEs and regenerate the 169-name author index | CD-11, CIT-01 |
| C-05 | minor | P3 | yes | Define one canonical title per record across catalogue, README H1 and PDF metadata | CD-06, MATH-06 |
| C-06 | minor | P3 | yes | Point README to the canonical sotaresearch.org site and populate repository homepage/topics | CD-12, OPS-14 |
| C-07 | medium | P2 | yes | Add release tags, GitHub Releases and CITATION.cff for citable catalogue snapshots | OPS-09, LC-16 |
| C-08 | medium | P2 | yes | Fix synthetic PDF CreationDate/ModDate timestamps (139 notes dated 2025 and 6 guides) | CD-04 |
| C-09 | medium | P2 | yes | Restore dropped ownership/'precise form' caveats in seven re-published records | CD-07 |
| C-10 | medium | P2 | yes | Retain the 'precise form / stated by us' hedge in 68 catalogue summaries | CD-08 |
| C-11 | medium | P2 | yes | Make summaries and the exact-query H1 stop overstating what is proved (binary rank five; every gap) | CD-09 |
| C-12 | minor | P3 | yes | Add omitted main theorems to 11 catalogue summaries | CD-10 |
| C-13 | minor | P3 | no | Document or uniformize Statement.lean, per-root notes and literature sections across Lean projects | CD-13 |
| C-14 | medium | P2 | yes | Add a non-endorsement and correction/removal notice to the 169-name author index | OPS-11 |
| C-15 | minor | P3 | yes | Pin README local-verification commands to the cited commit | OPS-16 |
| C-16 | minor | P3 | yes | Hyperlink plain-text arXiv, DOI and journal citations in record READMEs | CIT-03 |
| C-17 | minor | P3 | yes | Cite the 13 December version DOI for the Goel Zenodo priority claim | CIT-04 |
| C-18 | minor | P3 | yes | Label or update stale arXiv version pins (unitary-evolution-dilations v4; golomb v1) | CIT-05 |
| C-19 | minor | P3 | yes | Fix off-by-one slide citation for Morris's UCLA talk (slide 5, not 6) | CIT-06 |
| C-20 | minor | P3 | no | Identify or qualify the unnamed 'list of open problems' cited by 50 READMEs | CIT-07 |
| C-21 | minor | P3 | no | Align the site author-evidence map with README citations (32 links; 7 author pairs absent from README) | CIT-02 |

## Count and evidence corrections applied

- **Withdrawal / 23 Dec composition:** 13 withdrawn = 5 same-path restorations + 7 absorbed into 3 consolidations + 1 restructured; 23 Dec 18 = 9 genuinely new + 9 re-releases. README/site show only 45/50/89/18 = 202.
- **27 Nov chronology:** 45 records first added in dc2042a (2026-12-02); repo created 2026-12-02T22:11:43Z; first run 46982714685 at 2026-12-02T22:13:24Z; no 27 Nov git object/tag/release/run.
- **Re-publication caveat drops:** fresh b520eda→fa9259a diff confirms 7 affected current entries (5 restored + 2 consolidated). Red-team verified 4 of the 5 restorations and the lean/README.md path nuance; the harmonic restoration and two consolidated READMEs also dropped withdrawn wording.
- **Author credits:** 12 credited (record, author) assignments absent from 6 READMEs; 20 coauthor pairs across 14 records absent from the 169-name index; 17 names absent from the whole index. Uncredited coverage corrected to **70 records, 55 arXiv-citing** (52 via arXiv URL: 49 /abs/ + 3 /html/, plus 3 text-only), not 49/52.
- **Guide/CI/citation canonical figures:** guide claims 195/202 mention independent audit (45 detailed, 150 generic-only, 7 absent); pinned CI run fa9259a = 13 selected, 12 direct built, 197 reused, 1 never built; declaration links 1,270 = 1,267 unique. Not central to these issues but used where relevant.
- **Zenodo:** the four audit-cache HTTP 429 DOIs (24865975, 25252842, 23509172, 23539836) resolved live HTTP 200 on 2026-12-24; C-17 phrases them as previously rate-limited, not dead. Goel concept DOI 25162752 resolves to v5 dated 2026-12-24; version DOI 25162753 is v1.04 dated 2026-12-13.
- **Title divergence:** 25/202 catalogue-vs-H1 differences under NFKD-ASCII normalization; PDF metadata mismatches vary 86–91/202 with normalizer (87 prior audit, 91 candidate) and three-way 12–17; counts documented in C-05.
- **PDF timestamps:** fresh pdfinfo confirms 139 notes dated 2025-11-24, 45 dated 2026-11-26 16:00, and 6 guides dated 2025-11-24.

## Notes

- All candidate IDs are in `source_candidate_ids` or `merged`; `dropped` is empty.
- No live GitHub writes; private drafts only.
- Submit-not-ready items require maintainer decisions: C-02 (historical provenance), C-03 (author-of-record identity), C-13 (Lean layout convention), C-20 (identity of the open-problem list), C-21 (evidence-vs-README contract).
