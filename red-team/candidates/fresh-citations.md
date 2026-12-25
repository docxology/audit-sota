# Fresh citations audit — README references, site `papers.js`, and quote support

**Date:** 2026-12-25 ~02:20 UTC  
**Area:** citations  
**Sources:** fresh clone `/Volumes/GitVault/Local/tmp/sota-live` (HEAD `fa9259a13ae1a2f902e2bbe50e4909ff180f4154`, clean); `sources/site/assets/papers.js`, `results.js`, `invitation.html`, `about.html`, `assets/publication.js`; live arXiv API, Crossref/DataCite, doi.org, Zenodo, publisher/DOI targets.

## BLUF

All 202 READMEs, the site author index, and the 362 external link mentions were re-scanned from the fresh clone and live metadata. No dead scholarly links remain: all 187 linked arXiv IDs and 26 DOIs resolve, and the Zenodo DOIs previously flagged unresolved (429/404) now resolve via DataCite. All 100 result-number references checked against source PDFs were found. The substantive fresh errors are attribution/index gaps on the site, unlinked plain-text citations in READMEs, one stale arXiv pin whose quoted problem is absent from the latest version, one off-by-one slide locator, and a Zenodo concept-DOI version drift for a date-sensitive priority claim.

**8 candidates:** 8 minor.

| ID | Severity | Finding | Prior overlap |
|---|---|---|---|
| FRESH-CITATIONS-01 | minor | Site author index omits 20 credited coauthors across 14 records; `E. H. Lieb` keyed to Schimmer's paper | new |
| FRESH-CITATIONS-02 | minor | 32 site evidence links across 23 records absent from READMEs; 7 author credits absent from README | new |
| FRESH-CITATIONS-03 | minor | 3 READMEs have zero external links; 42 bare arXiv IDs, 12 bare DOIs, 29 journal refs unlinked | partial (CP-06) |
| FRESH-CITATIONS-04 | minor | Goel concept DOI resolves to v5 (24 Dec) for a 13 Dec priority claim; use version DOI 25162753 | new |
| FRESH-CITATIONS-05 | minor | `unitary-evolution-dilations` cites v4 §7.2 whose Problem 7.4 is gone in v6 (plus golomb v1→v2) | CP-02 (refined) |
| FRESH-CITATIONS-06 | minor | Two READMEs cite Morris slide 6 for a quote on slide 5 | new |
| FRESH-CITATIONS-07 | minor | 50 READMEs attribute the problem to an unnamed/unlinked 'list of open problems' | new |
| FRESH-CITATIONS-08 | minor | Citation instructions and BibTeX use placeholder author `SOTA PROJECT` | overlaps FRESH-SITE-FRONTEND-09 |

## Candidate details

### FRESH-CITATIONS-01 — Site author index omits credited coauthors (minor)

**Affected records:** `alternating-projections-quadratic`, `barycenter-support-three`, `borcea-one-variance-degree-four`, `dominated-competitive-spectral-radius`, `e8-classical-bound`, `lieb-thirring-sum-three`, `qubit-ppt-no-symmetric-extension`, `qutrit-superactivation-certificate`, `rational-plateau-gap`, `root-lines-grothendieck`, `spider-path-covers`, `tree-path-covers`, `zames-falb-discrete-no-multiplier`, `zames-falb-two-frequencies`; plus `sources/site/assets/papers.js`, `results.js`, `invitation.html`.

**Observed:** `catalogueData.authors` (`results.js`) and `invitation.html` agree exactly on 169 names / 368 assignments. Comparing every evidence URL in `paperData.evidence` with fresh arXiv/DataCite metadata and README text shows 20 (record, author) pairs where a README names a coauthor of the evidence paper but the site omits that author from the record's author list; 17 names appear nowhere in the index:

- `barycenter-support-three:3` — README: Anderes, Borgwardt, Miller → `arXiv:1507.07218` has all three; index credits only S. Borgwardt.
- `rational-plateau-gap:3` — Hare, Morris, Sidorov, Theys → `arXiv:1006.2117v2` has all four; index has Hare, Morris only.
- `alternating-projections-quadratic:3` — Borwein, Li, Yao → `arXiv:1304.7965v2`; index has Li, Yao only.
- `dominated-competitive-spectral-radius:11` — Akian, Gaubert, Marchesini, Morris → `arXiv:2505.22468`; index has I. D. Morris only.
- `zames-falb-discrete-no-multiplier:7` — Seiler, Su, Carrasco, Khong → `arXiv:2112.07456v1`; Su/Khong missing.
- `zames-falb-two-frequencies:3` — Zhang, Carrasco, Heath → `arXiv:2008.11975`; Zhang/Heath missing.
- `borcea-one-variance-degree-four:3` — Shimorin missing; `e8-classical-bound:3` and `root-lines-grothendieck:3` — Pokutta missing; `qubit-ppt-no-symmetric-extension:3` — Yard missing; `qutrit-superactivation-certificate:3` — Ozols missing; `spider-path-covers:27` and `tree-path-covers:29` — Yagita missing.
- `lieb-thirring-sum-three:3` — README credits L. Schimmer, and `arXiv:2203.06051v1` is by Lukas Schimmer alone, but `papers.js` keys that URL under `E. H. Lieb` (label says 'Optimal constants · Schimmer, §4.1'); Schimmer is absent from the index.

**Expected:** Every coauthor of an evidence paper named in the README is present in the author index for that record; an evidence URL is not keyed under a non-author.

**Actual:** 20 missing (record, author) pairs across 14 records; 17 authors absent from the 169-name index.

**Fix:** Regenerate `evidence`/`authors` from evidence URL author metadata (or README credit lines); add missing names; fix `E. H. Lieb`→Lukas Schimmer for `2203.06051v1` (or point the entry at the 1976 origin paper if Lieb is intended); rebuild `results.js` and `invitation.html`.

**Confidence:** high; `submit_ready: true`. Two further Yagita pairs (`tree-slides-not-quadratic`, `exact-detours`) are covered under FRESH-CITATIONS-02.

### FRESH-CITATIONS-02 — Site evidence links absent from READMEs (minor)

**Observed:** 32 (author, record) `paperData.evidence` links across 23 records do not occur in the corresponding README's markdown links. Seven credits across 5 records also name an author absent from the README and from any paper linked there:

| Record | Credited author | Evidence URL |
|---|---|---|
| `pair-mortality-rational-parameters` | O. Bournez, M. Branicky | `https://www.lix.polytechnique.fr/~bournez/load/Chapitre-Mortality.pdf` (chapter is by Bournez and Branicky) |
| `switched-minimal-realization` | M. Engelaar | `https://fse.studenttheses.ub.rug.nl/25519/` |
| `orthonormal-bases-sharpness` | G. Ge, T. Zhang | `https://arxiv.org/abs/2401.15571` |
| `tree-slides-not-quadratic` | A. Suzuki | `https://arxiv.org/abs/1911.03026v2` |
| `exact-detours` | A. Suzuki | `https://arxiv.org/abs/1911.03026v2` |

Other absent evidence URLs correspond to authors named in README text-only (e.g. O'Bryant in `b3-lower-limit`, Moore/Weiss in `four-point-fuglede`/`five-point-fuglede`, Tao forum comments in `harmonic-interval-connected`/`totient-pair-omega`) or internal PDFs/slides.

**Expected:** Evidence/authors map either mirrors README citations or documents/links upstream sources used by the authors.

**Actual:** 23 records have evidence URLs not present in READMEs; 7 author credits are unsupported by README or linked papers.

**Fix:** Decide the evidence contract; if README-aligned, regenerate from README links; if broader, add these sources/citations to the READMEs (Bournez–Branicky chapter; Engelaar thesis; Zhang–Ge; Hoang–Suzuki–Yagita) and document the distinction.

**Confidence:** high on the mismatch; `submit_ready: false` (design intent needs confirmation).

### FRESH-CITATIONS-03 — Plain-text and unlinked citations (minor)

**Observed:**
- `grep -c "http"` = 0 for `binary-rota-basis-ranks-four-five/README.md`, `hadwiger-matching-reduction-plane-seven/README.md`, `hamiltonian-cayley-p-times-two/README.md`; their references are bare arXiv IDs, bare DOIs/journal strings (e.g. `binary-rota-basis-ranks-four-five:3` has `arXiv:2612.11136v1` and Zenodo `10.5281/zenodo.24865975`/`25128724`; `hamiltonian-cayley-p-times-two:7,130-135` has `arXiv:1111.6216`, `arXiv:1009.5795`, `arXiv:2611.13415`, `arXiv:2607.14440`).
- Corpus counts after stripping markdown link targets: 42 bare `arXiv:ID` mentions in 23 records; 12 bare DOI/`doi:` mentions in 5 records (`binary-rota-basis-ranks-four-five`, `depolarizing-threshold-bracket`, `exact-query-all-gaps`, `inexact-gradient-worst-case`, `zaremba-bound-five-powers-of-seven`); 29 journal/volume/year strings in 18 records; union 39 records.
- `orthonormal-bases-sharpness:3` quotes "it is not known in general when the estimate is sharp" from "a later report" with no identifier. Search points to Gribonval & Nielsen, *Highly sparse representations from dictionaries are unique and independent of the sparseness measure*, DOI `10.1016/j.acha.2006.09.003` (Crossref verified); the README does not link it. [source identity inferred from search, not full-text verified here]
- `b3-liminf-limsup-block-law:65` is an unlinked bibliography (O'Bryant, Parobek, Helm, dhhjejjd repo, etc.); `bcmp-k11-landing-ambiguity:22` names S. Manthe's thesis without a link (bcmp-k12 links the handle `https://hdl.handle.net/20.500.11811/14650`).

**Expected:** All cited identifiers are clickable links (or have DOI/URLs); secondary quoted reports are identified.

**Actual:** 3 records have zero external links; 42 bare arXiv IDs + 12 bare DOIs + 29 journal refs remain plain text.

**Fix:** Convert bare IDs/DOIs to links; add links to journal references; first fix the three zero-link READMEs; identify the Gribonval–Nielsen report DOI in `orthonormal-bases-sharpness:3`.

**Confidence:** high; `submit_ready: true`. Partial overlap with prior CP-06; fresh adds zero-link records and bare IDs/DOIs.

### FRESH-CITATIONS-04 — Zenodo concept DOI drift for Goel priority claim (minor)

**Observed:** `depolarizing-threshold-bracket/README.md:13` links `https://doi.org/10.5281/zenodo.25162752` as "Goel ..., 13 December 2026, before the proof here"; line 23 repeats the DOI/date; line 59 lists it as unrefereed. On 2026-12-25:
- `doi.org/10.5281/zenodo.25162752` → `https://zenodo.org/records/25567425`; Zenodo API record `25162752` is version `v5`, `publication_date=2026-12-24`, `doi=10.5281/zenodo.25567425`, `conceptdoi=10.5281/zenodo.25162752`.
- Version record `25162753` is `v1.04`, `publication_date=2026-12-13`, with file `paper_S013_v1.04_1b4f0303.pdf`; the v5 PDF's chronology lists `v1.04: doi:10.5281/zenodo.25162753` on 13 Dec.
- The README's own Theorem 3 and Proposition 4 are its own results; this finding concerns only the date/version mismatch, not theorem numbering.

**Expected:** A date-sensitive priority citation points to the 13 December version (or states the version).

**Actual:** The linked concept DOI resolves to a version published 24 December 2026, a day after the collection's 23 December publication.

**Fix:** Cite `https://doi.org/10.5281/zenodo.25162753` (v1.04, 13 December 2026) in lines 13/23/59, or label the version explicitly.

**Confidence:** high; `submit_ready: true`.

### FRESH-CITATIONS-05 — Stale arXiv pins with version drift (minor)

**Observed:** Of 226 pinned arXiv link mentions, 3 are older than latest:
- `unitary-evolution-dilations/README.md:3` links `arXiv:2501.16314v4` §7.2 for Dahya's question "Does there exist a unitary dilation..." (Problem 7.4 in v4 §7.2 "Non-autonomous systems"). Latest v6 (27 Jan 2026) has §7.2 "Partition systems" and no Problem 7.4 / no "Does there exist a unitary dilation" (only Problems 7.3 and 7.5). The statement is absent from the latest version, so the README should say it cites v4 or restate/relocate the question.
- `golomb-ruler-distribution/README.md:3` links `arXiv:2610.36207v1`; latest v2 still contains Conjecture 4.1 and Theorems 2.4/2.5 (minor stale pin).
- `tridisc-tetrablock-least-size-three/README.md:20` cites `1712.05707v1` deliberately, with full explanation of versions 1–3; not a defect.

**Fix:** Annotate or update `unitary-evolution-dilations` (e.g. "arXiv:2501.16314v4, §7.2 (Problem 7.4; renumbered/removed in v6)"), and optionally bump `golomb-ruler-distribution` to v2 after confirming text; leave tridisc's v1 reference.

**Confidence:** high; `submit_ready: true`. Refines prior CP-02 (which treated all 3 pins as the same issue; tridisc is intentional).

### FRESH-CITATIONS-06 — Off-by-one slide locator (minor)

**Observed:** `witte-pgroup-hamiltonian/README.md:23` and `hamiltonian-cayley-p-times-two/README.md:3` cite "slide 6" of `https://deductivepress.ca/dmorris/talks/HamCyc-Easy-UCLA-2-2015.pdf`. `pdftotext` shows the quoted "Find ham cycle when r = 2 (and |P2| = Z2)" slide has footer `5 / 18`; slide `6 / 18` is the separate "almost abelian" problem.

**Fix:** Change slide 6 → slide 5 in both READMEs.

**Confidence:** high; `submit_ready: true`.

### FRESH-CITATIONS-07 — Unnamed 'list of open problems' (minor)

**Observed:** 50 READMEs (all at line 3) contain "list of open problems drawn from the research literature" or "list of 100 open problems"; none names, dates or links the list, and no repository/site file defines it. Examples: `almost-periodic-cesaro:3`, `barrier-degree-margin:3`, `switched-minimal-realization:3`, `kalman-discrete-period-three:3`. The 50 `record:line` pairs are in `fresh-citations.json` `affected`. Even where the specific source paper is linked, this sentence is the only provenance for why the problem was selected; 18 have no identifier adjacent.

**Fix:** Add the list's owner/title/date/URL (in root README and/or records) or reword to say the list is internal/unpublished.

**Confidence:** high on the missing attribution; `submit_ready: false` (maintainer must identify the list).

### FRESH-CITATIONS-08 — 'SOTA PROJECT' citation placeholder (minor)

**Observed:** `README.md:5,475`, `sources/site/about.html:69` instruct citing "by SOTA PROJECT"; `sources/site/assets/publication.js:77-79` emits `SOTA PROJECT. ...` and BibTeX `author = {{SOTA PROJECT}}`; 128 `problems/*/lean/README.md` contain the same name. The site elsewhere uses "SOTA RESEARCH" and the repo owner is `continuable-intelligence`. No author/organisation identity is defined for citation.

**Fix:** Use the intended author/organisation consistently in README/about/publication.js/lean READMEs, or document that SOTA PROJECT is the collective author and align with SOTA RESEARCH.

**Confidence:** medium; `submit_ready: false`. Overlaps FRESH-SITE-FRONTEND-09; keep one canonical issue on naming.

## Notable confirmations and corrections to prior audit

- **CP-03 is stale:** the 4 Zenodo DOIs (6 mentions) previously unresolved via Crossref 404/DataCite 429 all resolve via `https://doi.org/...` and DataCite on 2026-12-25; no dead scholarly links were found. Publisher 403/503/405 responses are anti-bot/range limits, not dead links (HKUST repository is a captcha redirect loop).
- **CP-02 needs nuance:** all 3 outdated pins confirmed, but `tridisc-tetrablock-least-size-three:20` is an intentional v1 historical reference; only `unitary-evolution-dilations` shows material section/content drift.
- **Quote support:** 100/100 result-number references checked against source PDFs were present; 30 quotes verified verbatim/near-verbatim in PDFs; O'Bryant §5.2, the Barioli et al. tree-cover quote, Goel's Zenodo description, and the `D. A. Hoang, A. Suzuki, T. Yagita` authorship were verified. No misattribution of a named theorem was found in the checked sources.
- **Counts:** 202 READMEs; 362 external link mentions / 271 unique URLs (269 arXiv mentions over 187 IDs; 37 DOI mentions over 26 DOIs; 56 other mentions over 44 URLs). All 187 linked arXiv IDs exist; all 26 DOIs resolve; all 42 bare arXiv IDs and 12 bare DOIs resolve. 78 records mention 'not read'/'cited, not read'; these secondary citations are generally transparent and were not treated as defects by themselves.
- **Site author data:** `results.js` and `invitation.html` agree exactly (169 authors / 368 assignments), but both inherit the omissions and spurious evidence links above.

## Method

Parsed all 202 `problems/*/README.md` with a balanced-parenthesis markdown link regex; queried arXiv API in batches for all linked/bare IDs and versions; resolved all DOIs via doi.org and fetched Crossref (15) / DataCite (11) metadata; curl-checked 70 non-arXiv/DOI URLs with redirects; downloaded 83+ source PDFs (later expanded for theorem-number checks) and used `pdftotext` for quote/theorem-number verification; compared site `paperData.evidence` and `catalogueData.authors` against README links and source metadata; checked Zenodo records/versions via API and PDFs; bounded web searches for two specific quote sources.

## Limitations

- Publisher anti-bot/paywalls blocked full text for Springer, APS, AIP, RSTA and HKUST; full-text theorem/quote checks were not possible there.
- About 125 of 187 arXiv PDFs were downloaded; quotes sourced from theses, slides, Zenodo records or non-downloaded papers remain unverified beyond abstract/metadata.
- Priority/novelty search was bounded (no comprehensive priority search); two web searches used OpenRouter fallback after Exa/Parallel 429s.
- GitHub REST API remained rate-limited; repo metadata is from the supplied prior snapshot.
- The Gribonval–Nielsen report identification in FRESH-CITATIONS-03 relied on a search-synthesized answer plus Crossref DOI verification, not full-text PDF verification.
- Counts reflect commit `fa9259a13ae1a2f902e2bbe50e4909ff180f4154` and live metadata as of 2026-12-25 ~02:50 UTC.
