# Catalogue Integrity Audit — SOTA RESEARCH

**Target:** https://sotaresearch.org/catalogue.html and `continuable-intelligence/continuable-intelligence-mathematical-results` at pinned commit `fa9259a13ae1a2f902e2bbe50e4909ff180f4154`
**Audit date:** 2026-12-24 (site snapshot 2026-12-25 UTC)
**Data:** `data/catalogue_integrity.json` · **Reproduce:** `python3 scripts/check_catalogue.py`

## BLUF

The catalogue's core data is internally consistent and traceable. All 202 records have unique ids and titles, the 10 field counts sum to 202, the four date buckets are exactly 45/50/89/18, every problem directory maps 1:1 to a record, the site commit equals repo HEAD and the pinned snapshot, and the site's result/idea text is verbatim from the repository READMEs (166/166 `## Result` sections match `papers.result` exactly; 202/202 proof-idea strings appear verbatim). The 169-name evidence map is internally consistent and matches `invitation.html` name-for-name and count-for-count. No fabricated records, duplicate PDFs, broken internal links, or count contradictions were found.

Five issues matter for a reader who treats the catalogue as a verified publication record:

1. **The 23 December "18 results" release is a composite.** Git history shows 10 directories first added in `00d8007`, 5 re-added after the 21 December withdrawal (`e18ec6c`), and 3 new in `fa9259a`. The 21 December publication of 13 results and its withdrawal are absent from the README/site publication log; net-new distinct ids on 23 December = 13, not 18. **CI-02, medium.**
2. **No successful Lean workflow run covers the pinned HEAD.** The run for `fa9259a` is `cancelled`; `00d8007` failed; the newest success is `e18ec6c` (2026-12-22), four commits behind HEAD. 5 of 15 runs succeeded. The catalogue exposes no per-result verification status, so "Lean checked" is not demonstrable for HEAD from CI alone. Proof-level adjudication is deferred to the LeanVerification lane. **CI-03, high (verification coverage, not proof falsity).**
3. **No license.** GitHub metadata `license = null`; no LICENSE/COPYING file at the pinned commit, while PDFs and Lean sources are published for reuse. **CI-07, medium.**
4. **Attribution coverage is 132/202.** 70 records have no credited name in the evidence/authors maps, and 49 of those cite at least one arXiv paper in their README. **CI-04, medium.**
5. **The "related" graph is clique-dominated.** 206 edges over 42 components, 36 of them complete cliques; the K13 bcmp/chromatic-memory cluster supplies 78 edges (38%) all carrying one arXiv reference, and the harmonic-interval K7 supplies 21 (10%) all carrying one Erdős-problems reference. 71 records are isolated. **CI-05, low/info.**

## Scope and evidence base

| Source | What was used | Snapshot |
|---|---|---|
| `sources/site/assets/results.js` | 202 records, 10 fields, 169 authors, 4 releases, commit pin | 2026-12-25 UTC |
| `sources/site/assets/papers.js` | 202 paper entries, 1267 declarations, 169-name evidence map, 206 edges | 2026-12-25 UTC |
| `sources/site/{catalogue,invitation,about,index}.html`, `sitemap.xml`, `robots.txt`, `MANIFEST.json` | Static claims, name list, counts, URL inventory | 2026-12-25 UTC |
| `sources/site/assets/{catalogue,publication,reader}.js` | Rendering, escaping, count labels | 2026-12-25 UTC |
| `sources/github/{pinned_commit,workflow_runs,repo}.json` | Pin, CI conclusions, license | 2026-12-25 UTC |
| `/Volumes/GitVault/Local/tmp/sota-source` | README, 202 problem dirs, 404 PDFs, 4232 `.lean` files, git history | read-only, HEAD `fa9259a` |
| Live probes | 7 site URLs + 5 citation URLs, HTTP status only | 2026-12-24 |

The site snapshot is partial: `MANIFEST.json` fetched 30 URLs and no `/research/<id>/` page, KaTeX asset, `pages.js`, `contact.*` or `sota-ring.png`. Live probes of those paths returned 200, so absence from the snapshot is a collection gap, not a site defect (**CI-14**). Two snapshot URLs do 404 on the live site: `favicon.ico` and `/.well-known/security.txt`.

## Findings

| ID | Finding | Severity | Confidence | Status |
|---|---|---|---|---|
| CI-01 | Core identity and count claims verified (202/202, 10 fields, 45/50/89/18, commit pin) | info | high | pass |
| CI-02 | 23 Dec release count conflates 10 new + 5 republished + 3 consolidated; 21 Dec withdrawal omitted | medium | high | warn |
| CI-03 | No successful Lean workflow run covers pinned HEAD (run cancelled; 5/15 success) | high | high | warn |
| CI-04 | Attribution coverage 132/202; 49 uncredited records cite arXiv sources | medium | high | warn |
| CI-05 | Relatedness graph is clique-dominated and disconnected (K13 = 78 edges, K7 = 21, 71 isolated) | low | high | info |
| CI-06 | Packaging claim verified: 202 guides, 202 notes, 202 Lean dirs, 210 roots, 4232 files | info | high | pass |
| CI-07 | No repository license; reuse terms unstated | medium | high | warn |
| CI-08 | Site text provenance verbatim from repo READMEs where sections exist | info | high | pass |
| CI-09 | No duplicate records/PDFs; 181 duplicated Lean support files; 3 repeated declaration names | low | high | info |
| CI-10 | Canonical URL split: README links web.app mirror, site origin is sotaresearch.org | low | high | warn |
| CI-11 | `papers.js` schema heterogeneous (`contribution` on 18/202) | low | high | info |
| CI-12 | Escaping sound for text; `external()` lacks scheme allow-list; `math()` throws on bad TeX | low | medium | info |
| CI-13 | Sitemap/robots consistent (207 = 5 + 202); two site-hygiene 404s | info | high | pass |
| CI-14 | Snapshot coverage partial; representative live probes 200 | info | high | pass |

### CI-01 — Core identity and counts (pass)

- 202 records, 202 unique ids, 202 unique titles, 202 unique normalized summaries; no empty title/summary; all ids match `[a-z0-9-]+`.
- Field counts: `[28, 12, 23, 27, 20, 29, 21, 24, 9, 9]`, sum 202 over 10 fields; indices 0–9 contiguous.
- Date counts: 2026-11-27 = 45, 2026-12-04 = 50, 2026-12-11 = 89, 2026-12-23 = 18; sum 202; every record date has a matching release entry and every release count equals its bucket.
- Site `results.js.commit` = repo `HEAD` = `pinned_commit.json.sha` = `fa9259a13ae1a2f902e2bbe50e4909ff180f4154`; 15 commits in history.
- 202 problem directories ↔ 202 records, exact bijection; no dir without record, no record without dir.
- Root README (481 lines, 14,913 words) has 202 catalogue entries with 0 title mismatches, 0 summary mismatches and 0 field-heading mismatches against `results.js`.
- `about.html` states "202 results · 10 fields" and lists release aria-labels `27 November 2026, 45 results` … `23 December 2026, 18 results`; `catalogue.js` derives `records.length + ' results'` and `fields.length + ' fields'`; `invitation.html` statically shows 169. All agree.

### CI-02 — Release composition and omitted withdrawal (medium)

Evidence: `git show --name-only` on the publication commits; `results.js` `releases[3]`; README publication log.

| Commit | Date | Distinct problem dirs touched | Meaning |
|---|---|---|---|
| `dc2042a` | 2026-12-02 | 45 | first release |
| `99d5fe0` | 2026-12-05 | 50 | second release |
| `13e636e` | 2026-12-11 | 89 | third release |
| `b520eda` | 2026-12-21 | 13 | 21 Dec publication (not in site log) |
| `e18ec6c` | 2026-12-21 | 13 | withdrawal of the 21 Dec publication |
| `00d8007` | 2026-12-23 | 10 | 23 Dec publication |
| `fa9259a` | 2026-12-23 | 8 | "eight consolidated studies" |

Of the 18 records dated 2026-12-23, 10 were first added in `00d8007`, 5 were first added in `b520eda` and re-added after deletion (`borcea-one-variance-degree-four`, `bordered-horn-copositive-six-parrilo`, `casas-alvero-support-f1`, `harmonic-interval-value-two-count`, `ppt-squared-four-cptp-bridge`), and 3 are new in `fa9259a` (`g1-stability-and-zames-falb`, `harmonic-valence-quadratic-pencils`, `pair-mortality-rational-parameters`). Eight withdrawn ids remain absent: `column-two-pencil-separated-regime`, `g1-absolute-stability-exact`, `g1-odd-zames-falb-threshold`, `g1-window-hierarchy-reaches-margin`, `lundberg-family-column-two-cap`, `pair-mortality-finitely-many-bases`, `pair-mortality-orbit-padic-trap`, `symmetrized-tridisc-parrott-four-by-four`.

The site and README present "18 results" on 23 December as a single release and omit the 21 December publication/withdrawal. The count is arithmetically correct for the date bucket but overstates net-new output for that date (13 new ids) and hides a retraction event. This is a transparency/provenance defect, not a count error. **Observation:** commit messages and deleted dirs are facts; **inference:** the 5 re-additions are republished versions of withdrawn work (same ids, new date) — supported by the identical ids and the consolidation commit message, but the equivalence of content is not proven here.

### CI-03 — Verification status at HEAD (high)

`workflow_runs.json` contains 15 runs: 5 `success`, 8 `cancelled`, 2 `failure`. The run for HEAD `fa9259a` concluded `cancelled` (created 2026-12-23T21:06:59Z); `00d8007` concluded `failure`; the newest `success` is `e18ec6c6a430dd85026b8e6f919210b4a71fa3b7` (2026-12-22T03:34:03Z), four commits behind HEAD. The README badge alt text is "Lean checked"; `about.html` says "Our GitHub workflow builds every project"; `results.js` advertises Lean 4.33.1. The site does not expose a per-result verification status, so a reader cannot tell which of the 202 results the last successful run covered.

This finding does **not** assert that proofs fail; cancellation can reflect runner limits, and the workflow builds changed projects selectively. It asserts that the catalogue's verification claim is not demonstrated at the pinned commit by CI. Proof-level adjudication (per-project build outcomes, declaration/axiom checks) belongs to the LeanVerification lane.

### CI-04 — Attribution coverage (medium)

The evidence map and the `authors` map agree exactly: 169 names, 368 name→result assignments, 132 distinct problem ids, 0 invalid ids, 0 names with zero ids, 0 count mismatches against `invitation.html`, 0 author id-set mismatches, 0 exact duplicate names, 0 normalization collisions. 24 initial groups contain more than one name (e.g. 12 distinct "A." surnames), which the invitation discloses ("The same initials and surname may refer to different people").

Coverage gap: 70/202 records (35%) have no credited name. 49 of those 70 cite at least one arXiv paper in their README (e.g. `weyl-divisible-not-generated`, `almost-periodic-cesaro`, `bipyramid-fuglede`). The invitation frames the index as "the mathematicians whose questions inspired this collection"; partial coverage may be intentional for system-posed questions, but the gap is not disclosed and 49 records with literature sources are unattributed. **Inference:** some questions are internally generated; this is consistent with the "Continuable Intelligence" premise but not stated on the invitation page.

### CI-05 — Relatedness graph structure (low/info)

- 206 edges; 0 self-loops, 0 duplicate unordered pairs, 0 invalid endpoints; 206/206 have a `reason`; 23 have `url: null` (topic-only).
- 42 connected components; 36 are complete cliques; 71 records are isolated (no edge).
- Largest component: K13 over the bcmp/chromatic-memory series, 78 edges (38% of all edges), every edge carrying `https://arxiv.org/abs/2611.10136`.
- Second: K7 over harmonic-interval series, 21 edges (10%), every edge carrying `https://www.erdosproblems.com/288`.
- Third: K6 over exact-query series, 15 edges, `https://arxiv.org/abs/1608.02374`.
- All 183 non-null edge URLs appear in the union of root and problem READMEs; 35 distinct URLs.
- Top degree is 12 for all 13 K13 members; degree histogram: 53×1, 32×2, 13×3, 7×4, 6×5, 7×6, 13×12.

**Observation:** the graph is a set of co-citation cliques, not a network of pairwise substantive relations. **Inference:** "Related N" counts are mechanical (clique size − 1) and should not be read as evidence of independent intellectual proximity. There are no brokers or cross-cluster bridges, so betweenness centrality is degenerate (0 within cliques). **Alternative:** the generator may intentionally expand a shared source into all pairs; that is a design choice, but the UI label "Related" does not distinguish "shares a source paper" from "argues from this result".

### CI-06 — Packaging claim (pass)

README: "Each entry includes a guide, a research note and one or more standalone Lean projects."

- `GUIDE.pdf`: 202/202; `<id>.pdf`: 202/202; `lean/`: 202/202; `lean/README.md`: 202/202; 404 PDFs = 202 × 2.
- Lean roots (`lakefile.toml` or `lakefile.lean`): 210 across 202 problems; 7 multi-root problems: `exact-query-all-gaps` (3), `g1-stability-and-zames-falb`, `hadwiger-matching-reduction-plane-seven`, `harmonic-valence-quadratic-pencils`, `lieb-thirring-sum-three`, `mub-ten-six-parity-classes`, `pair-mortality-rational-parameters` (2 each).
- 4232 `.lean` files; all 210 `lean-toolchain` files pin `leanprover/lean4:v4.33.1`; all 210 `lake-manifest.json` Mathlib revisions are `0df444a360eaa60ab8c11dca51a86af692955474` — corroborating the "Lean 4.33.1" and "its Mathlib revision" claims.

### CI-07 — Licensing (medium)

`sources/github/repo.json` has `"license": null`; `git ls-tree HEAD` shows no LICENSE/COPYING file. The catalogue publishes PDFs, Lean sources and a data API for reuse without stated terms. **Inference:** downstream reuse rights are undetermined; this is a provenance/reuse defect independent of the mathematics.

### CI-08 — Text provenance (pass)

- 166/202 problem READMEs have a `## Result` section; 166/166 equal `papers.result` exactly (byte-for-byte after section extraction).
- 176/202 `papers.result` strings appear verbatim somewhere in the README; the other 26 are editorial condensations (10 of the 36 READMEs without `## Result` still contain the result verbatim elsewhere).
- 202/202 proof-idea strings (`papers.idea`) appear verbatim in the README; 142/202 match the `## How the proof works` section exactly, the rest use other headings (`Proof outline`, `Formal scope`, …).
- 169/202 `papers.question` strings are verbatim in the README; 33 are paraphrases/condensations.
- 562 numeric tokens from `papers.result` checked against the READMEs; 0 unresolved after LaTeX-fraction normalization (`\frac`, `\tfrac`, `\dfrac`). Four initial flags (`9/2048`, `2/3`, `1/3`, `1/3`) resolve to fraction formatting.
- Root README vs `results.js`: 0 title, 0 summary, 0 field-heading mismatches across 202 entries.

**Inference:** the site is a faithful rendering of the repository text where it quotes, and an editorial condensation where it summarizes. The 26 condensed results and 33 paraphrased questions are the places where a claim could drift; no numeric drift was detected, but claim-level equivalence was not adjudicated (see Limitations).

### CI-09 — Cross-record duplication (low/info)

- 0 duplicate ids, titles or normalized summaries; 0 duplicate PDF hashes among 404 PDFs.
- 3 declaration names repeat across problem pairs: `G1AbsStability.robustlyStable_of_cert9` (`g1-stability-and-zames-falb`, `g1-absolute-stability-interval`), `CayleyPGroupTimesTwo.layer_hamiltonian` (`hamiltonian-cayley-p-times-two`, `witte-pgroup-hamiltonian`), `ExactUnbalanceEight.main` (`exact-query-all-gaps`, `exact-query-unbalance-eight`). These correspond to split/consolidated projects, not accidental duplicates.
- 181 duplicate-hash Lean file groups covering 436 files (e.g. `RealAlgebraicEffective/ExecutableSupport.lean` in 3 problems, `ToricDualSextics/Gram.lean` in 2, `QubitMub/BetaCells.lean` in 2). The "standalone" claim is true (each project builds independently), but support libraries are copy-pasted, so fixes do not propagate.
- 11 title pairs at token Jaccard ≥ 0.6, all series families (`bcmp-k7` vs `bcmp-k4`: "s+1" vs "s+2" states; `exact-query-unbalance-*`; `harmonic-interval-*`; `orthonormal-bases-*`). No exact duplicate titles.

### CI-10 — Canonical URL (low)

README links `https://sotaresearch-org.web.app/catalogue.html`; `results.js.origin` and `sitemap.xml` use `https://sotaresearch.org`. The web.app copy of `catalogue.html` is byte-identical after whitespace normalization, and both hosts answer 200. Citation/SEO ambiguity only.

### CI-11 — Schema heterogeneity (low/info)

`papers.js` has 202 keys equal to the record ids. `contribution` is present on 18/202 and absent on 184; `open`/`openSources` are empty on 61. All 1267 declaration paths resolve; all declaration names occur in the referenced file; all 1267 `#L` anchors land on a line containing a declaration keyword and the name; 0 source-path misses for `questionSource`, `ideaSource` or `openSources` (fragments stripped). `scopeLabel` has 12 values (166 "Formal verification", 25 "Formal scope", 11 singletons), mirroring heterogeneous README headings. `publication.js` guards `p.contribution` with a conditional, so rendering is safe, but consumers must treat the field as optional.

### CI-12 — Escaping and robustness (low/medium confidence)

- `catalogue.js` renders summary text via `textContent` and KaTeX with `trust:false`, `throwOnError:false` (lines 170–180); `reader.js:28` injects `Publication.panel(...)`, whose text is escaped.
- `publication.js` `prose()` escapes text and restricts markdown links to `http(s)` (`publication.js:27`); `external()` escapes the URL string but does not restrict its scheme (`publication.js:5–6`), unlike `prose()`. All current hrefs come from build-generated data, so no user-controlled injection path was found.
- `publication.js` `math()` uses `throwOnError:true` (`publication.js:10`) while `catalogue.js` uses `throwOnError:false`; one malformed TeX string would break the reader panel instead of degrading. No malformed string was found in the data, but the panel is not failure-isolated.

### CI-13 — Sitemap/robots (pass)

`sitemap.xml` has 207 URLs = 5 static pages + 202 `/research/<id>/` pages, exactly 1:1 with records (0 missing, 0 extra, 0 duplicates). `robots.txt` references the sitemap and disallows training crawlers while allowing AI search crawlers. Snapshot 404s: `favicon.ico`, `/.well-known/security.txt`.

### CI-14 — Snapshot vs live (pass)

The manifest has 30 files, 28 × 200 and 2 × 404. It does not include `/research/<id>/` pages, KaTeX, `pages.js`, `contact.*` or `sota-ring.png`. Live probes on 2026-12-24 returned 200 for `/problems/<id>/<id>.pdf`, `/problems/<id>/GUIDE.pdf`, `/research/<id>/`, `/assets/pages.js`, `/assets/katex/katex.min.js`, `/assets/contact.css` and `/assets/sota-ring.png`. Treat snapshot absence as a collection gap.

## Analytic matrices

### Claim × evidence matrix

Legend: **C** consistent, **P** partial, **I** inconsistent, **?** not verifiable from supplied evidence.

| Claim (source) | Site data | Root README | Problem READMEs | Git history | CI/PDF metadata | Live probe |
|---|---|---|---|---|---|---|
| 202 results (`about.html`, `catalogue.js`) | C | C (202 entries) | C (202 dirs) | C (45+50+89+18) | C | C |
| 10 fields (`about.html`) | C | C (10 headings) | C | — | — | — |
| 45/50/89/18 releases (README log, `about.html`) | C | C | C | **P** (23 Dec = 10+5+3; 21 Dec omitted) | C (dates) | C |
| 169 names (`invitation.html`) | C | — | P (132 credited) | — | — | C |
| Guide + note + Lean per entry (README) | C | C | C (202/202/202) | C | C (210 roots) | C |
| Lean 4.33.1 (`results.js`, `about.html`) | C | C | C (210 toolchains) | C | C (Mathlib rev) | C |
| "Lean checked" (README badge) | C | C | ? | **I/P** (HEAD run cancelled) | P (5/15 success) | — |
| 18 results on 23 Dec (log) | C (bucket) | C (bucket) | C | **P** (5 republished, 3 new) | C | — |
| "Related" edges (`papers.js`) | C (206) | — | P (cliques from shared sources) | — | — | — |
| Reuse rights (implicit) | — | — | — | **I** (no license) | I (license null) | — |

### Date × field matrix

| Release | F0 | F1 | F2 | F3 | F4 | F5 | F6 | F7 | F8 | F9 | Total |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-11-27 | 6 | 5 | 7 | 8 | 8 | 11 | 0 | 0 | 0 | 0 | 45 |
| 2026-12-04 | 4 | 2 | 6 | 4 | 7 | 5 | 5 | 13 | 4 | 0 | 50 |
| 2026-12-11 | 16 | 5 | 10 | 13 | 5 | 9 | 12 | 9 | 5 | 5 | 89 |
| 2026-12-23 | 2 | 0 | 0 | 2 | 0 | 4 | 4 | 2 | 0 | 4 | 18 |

Fields 6–9 are absent from the first release and appear later; 23 December has no results in fields 1, 2, 4 or 8. This is consistent with topic batching, not a count defect.

### Network summary

| Component | Nodes | Edges | Complete? | Shared reference |
|---|---|---|---|---|
| bcmp/chromatic-memory | 13 | 78 | yes (K13) | arXiv 2611.10136 |
| harmonic-interval | 7 | 21 | yes (K7) | erdosproblems.com/288 |
| exact-query | 6 | 15 | yes (K6) | arXiv 1608.02374 |
| copositive/real-algebraic | 7 | 9 | no | 2411.06468 + null-URL edges |
| path-cover | 5 | 10 | yes (K5) | 2610.31261 |
| g1/zames-falb | 5 | 7 | no | 2607.23599 + 2501.16314 |

Remaining 36 components are cliques of size ≤ 4 or smaller non-cliques; 71 records are isolated. No component has an edge to another component.

## Method application log

### 1. critical_review.claim_evidence_audit

Applied to every substantive catalogue claim: 202 results, 10 fields, four release counts, 169 names, "guide + research note + Lean project", "Lean 4.33.1", "Lean checked", "18 results on 23 December", and "Related" edges. Each claim was bound to the artifact that could support it (site data, README, problem dirs, git history, CI, PDF metadata). **Observations:** count claims are exactly supported; "Lean checked" is not supported at HEAD; "18 results" is supported only as a date bucket, not as net-new publication. **Inference:** the strongest overclaim is the verification framing, not any numeric claim. **Alternative:** cancellation may be infrastructure-related and proofs may be fine; this audit cannot decide that. **Gap/next check:** per-project build outcomes at `fa9259a`.

### 2. critical_review.logical_coherence_review

Applied to the publication-log argument: 45 + 50 + 89 + 18 = 202 and cumulative 45/95/184/202 are internally valid. The hidden premise is "records dated D were first published on D"; git history falsifies that premise for 5 of the 18 records dated 23 December (first added 21 December, withdrawn, re-added). **Observation:** arithmetic is valid; **inference:** the conclusion "18 results published on 23 December" is invalid under the hidden premise, though the bucket count is true. **Alternative:** "published" may mean "in the collection on that date", which would make the label coherent but still omit the retraction. **Next check:** confirm intended semantics of the release label with the publisher.

### 3. critical_review.statistical_validity_review

**Limited/N/A.** The catalogue reports deterministic counts and existence claims, not sampled estimates; there are no p-values, confidence intervals, effect sizes, or multiple-comparison families to audit. The nearest statistical concern is denominator/partition validity: release buckets are editorial partitions, not independent samples, and 5 of 18 records in the last bucket are republished, so treating releases as independent publication events would inflate apparent output. No power or test-appropriateness issue applies. **Next check:** if release counts are used as a productivity metric, recompute on first-publication dates and disclose retractions.

### 4. critical_review.citation_integrity_review

Applied to the 206 edge URLs and the arXiv/DOI references in the 202 problem READMEs. All 183 non-null edge URLs appear in the README corpus; 35 distinct URLs; 23 edges have no URL and are labeled only "Shared topic". 170 distinct arXiv ids appear across 157 records (max reuse 10: 2611.10136); 33 distinct DOIs, 8 reused. Five representative citation URLs returned 200. **Observation:** no fabricated or unreachable citation was found in the sample. **Limitation:** the 23 null-URL edges cannot be citation-checked; PDF-internal titles differ from catalogue titles for 79/202 notes, so a citation by catalogue title may not match the PDF's own title. **Next check:** resolve the 23 null-URL edges to sources and reconcile PDF/catalogue titles.

### 5. osint_integrity.dataset_provenance_audit

Origin: public Git repository at pinned commit `fa9259a`, generated into `results.js`/`papers.js` by `build-catalogue.cjs` (file header) and served from `sotaresearch.org`. Transformation chain: `problems/<id>/README.md` → `papers.js` (result/question/idea verbatim) → `results.js` summaries → root README catalogue → site. Schema conformance verified; 0 missing source paths; 0 declaration path/name/anchor errors; commit pin equal across site, GitHub snapshot and local clone. **Gap:** no license, no published build hash for the generated JS, and the site snapshot does not include the generator or `/research/` pages. **Inference:** provenance is strong for text and counts, weak for reuse rights and for the exact deployed build (the web.app mirror is a second origin). **Next check:** publish the generator, a build hash, and a license.

### 6. osint_integrity.metadata_integrity_check

Fields checked: commit pin, commit dates, `lean-toolchain`, `lake-manifest` Mathlib rev, PDF Author/Title/Creator/Producer/CreationDate/Pages, HTTP headers. **Consistent:** commit pin across three sources; 210/210 toolchains `v4.33.1`; 210/210 Mathlib revs identical; Creator uniform "LaTeX with hyperref"; producers split cleanly 202 xdvipdfmx (guides) / 202 pdfTeX (notes). **Inconsistent/absent:** 184/404 PDFs lack Author (all but 18 guides); note PDF CreationDate does not track release labels (all 89 notes dated 2026-12-11 were created 2026-11-24; the 2026-12-04 notes were created 2026-11-24); 79/202 note titles differ from catalogue titles; 127/404 PDF titles differ from README H1. **Inference:** the PDF pipeline is two-stage and partly strips/rewrites metadata; CreationDate is a build timestamp, not a publication timestamp. **Alternative:** dates may reflect bulk regeneration, not back-dating. **Next check:** regenerate guides with Author metadata and record publication dates outside PDF metadata.

### 7. research_methods.evidence_grading

| Evidence item | Quality | Relevance | Composite |
|---|---|---|---|
| `results.js`/`papers.js` (build artifacts) | A (machine-generated from pinned repo) | direct | high |
| Root README + problem READMEs (pinned commit) | A (versioned, hashable) | direct | high |
| Git history (commits, deletes, renames) | A (immutable, signed by SHA) | direct for release composition | high |
| GitHub workflow runs snapshot | B (API snapshot; conclusions stable, logs not read here) | direct for CI status | moderate-high |
| PDF metadata (`pdfinfo`) | B (pipeline-generated; Author/CreationDate unreliable) | supporting | moderate |
| Site snapshot (30 URLs) | C (partial; no `/research/` pages) | direct where present | moderate |
| Live HTTP probes | B (status only; content not re-fetched) | supporting | moderate |

**Weight of evidence:** the count/text claims are high-quality and mutually corroborating; the verification claim is contradicted by CI status; the licensing claim is absent. **Gaps:** no per-project build logs in this lane; no independent mathematical review.

### 8. research_methods.analytic_confidence_assessment

- **Counts and bijection (CI-01, CI-06):** high. Three independent sources (site data, README, filesystem) agree exactly; no assumption load.
- **Release composition (CI-02):** high for the commit facts; medium for the interpretation that the 5 re-additions are republished versions (same ids, but content equivalence not diffed here).
- **Verification (CI-03):** high that the HEAD run is cancelled and 5/15 succeeded; low for any conclusion about proof correctness (deferred).
- **Attribution (CI-04):** high for 132/202 and 49 arXiv-citing uncredited records; medium for whether this is a defect (the invitation may intentionally index only printed credits).
- **Network structure (CI-05):** high for topology; medium for the claim that "Related" is semantically inflated (label semantics are a design choice).
- **Licensing (CI-07):** high that no license exists; medium for downstream impact (depends on jurisdiction/use).

### 9. sat.analytic_matrices

Two matrices were built before adjudication: claim × evidence (above) and date × field (above). The claim matrix exposes the verification row as the only row where site/README and CI disagree; the date matrix shows topic batching rather than uniform sampling. **Blank cells** in the claim matrix are "not applicable" (e.g., live probe cannot verify field count) and are marked, not skipped. **Conflicting cells** (Lean-checked: site C vs CI I/P) are flagged, not averaged.

### 10. sat.network_analysis

Edge list built from `papers.js.edges` with reason/URL evidence quality recorded. Degree computed; betweenness is degenerate because components are cliques or trees of cliques, so the top-degree nodes are clique members, not brokers. 42 components, 36 cliques, 71 isolates; targeted removal of the top 3 nodes does not fragment any component (cliques remain connected). **Observation:** no structural holes or bridges exist. **Inference:** the graph cannot support "most connected result" claims beyond clique size; resilience analysis is trivial. **Collection gap:** 23 edges lack a URL, and 71 records have no relations at all.

### 11. sat.sorting

Sorted on field (primary), release date (secondary), then degree. Clusters: operator theory (28), combinatorics (29), control (27), number theory (24), optimal recovery (23), quantum (21), games (20), moment problems (12), learning (9), polynomials (9). Outliers: the 71 isolated records (no related edge), the 5 republished 23-Dec records (date label newer than first publication), and the 3 repeated declaration names (split projects). Re-sorting on degree reproduces the K13/K7/K6 cliques; re-sorting on date reproduces the topic-batching pattern.

### 12. information_environment.information_flow_network_analysis

**Limited/N/A.** The edge list is a co-citation/relatedness graph, not a propagation graph: edges are undirected, undated, and carry no sharing event, account, or timestamp. Role classes (seed/amplifier/bridge/gatekeeper/sink) and velocity cannot be computed. What the graph does show structurally is concentration: one 13-clique accounts for 38% of edges and one 7-clique for 10%, so any "influence" ranking would be an artifact of clique size. **Alternative:** treat each shared source paper as the seed and the problem series as derived artifacts; that would be a document-derivation network, not an information-flow network. **Next check:** if propagation analysis is required, collect publication/announcement timestamps and referrer data; do not use this graph as a diffusion network.

## Limitations and unknowns

- The site snapshot is partial (30 URLs): `/research/<id>/` pages, KaTeX, `pages.js`, contact assets and `sota-ring.png` were not fetched. Seven representative live probes returned 200, but the 202 research pages were not individually verified.
- PDF `CreationDate` and `Author` are pipeline metadata; absence/rewriting is documented, but the generator was not available to confirm why.
- The 26 condensed `papers.result` strings and 33 paraphrased `papers.question` strings were checked for numeric drift only; claim-level equivalence to the READMEs was not adjudicated.
- Proof correctness, axiom usage and per-project build outcomes are outside this lane (LeanVerification).
- The 23 null-URL edges cannot be citation-checked; their reasons are unverified prose.
- The 8 withdrawn ids that remain absent were not content-diffed against the 5 republished ids; "republished" is inferred from identical ids and the consolidation commit message.
- Live probes were status-only; no content hash comparison between the web.app mirror and the canonical origin was performed beyond `catalogue.html`.

## Next checks

1. Run the Lean workflow on `fa9259a` (or a clean local rebuild) and publish per-result verification status; do not rely on a cancelled HEAD run.
2. Add a LICENSE and state reuse terms for PDFs and Lean sources.
3. Disclose the 2026-12-21 publication/withdrawal in the publication log and distinguish new vs republished results on 23 December.
4. Add credited names for the 49 uncredited records that cite arXiv sources, or state that some questions are system-posed.
5. Replace clique expansion with pairwise relatedness evidence, or relabel shared-source edges as "same source paper".
6. Restore Author metadata in GUIDE.pdf generation and reconcile PDF titles with catalogue titles.
7. Add a scheme allow-list to `Publication.external()` and use `throwOnError:false` with a visible fallback in `math()`.
8. Publish the build generator and a hash of the deployed `results.js`/`papers.js`, and pick one canonical origin (sotaresearch.org vs web.app).

## Reproducibility

```bash
cd /Volumes/GitVault/Username/docxology/Private/audit-sota
python3 scripts/check_catalogue.py            # writes data/catalogue_integrity.json
python3 scripts/check_catalogue.py --no-pdf   # skips pdfinfo metadata scan
```

The script reads only the site snapshot, the GitHub snapshot, the read-only source clone and its `.git`; it writes only `data/catalogue_integrity.json`. It recomputes every count in this report (records, fields, dates, releases, README comparisons, evidence/authors, edges, files, PDF metadata, git release composition, workflow conclusions, sitemap). Runtime ≈ 12 s with `pdfinfo` on 404 PDFs; ≈ 2 s with `--no-pdf`.
