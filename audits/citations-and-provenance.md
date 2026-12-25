# Citations, attribution and external provenance — SOTA research catalogue

**Audit date:** 2026-12-24 (America/Los_Angeles); network snapshots 2026-12-25 UTC.
**Target:** public catalogue <https://sotaresearch.org/catalogue.html> and the pinned repository `continuable-intelligence/continuable-intelligence-mathematical-results` at `fa9259a13ae1a2f902e2bbe50e4909ff180f4154` (site `catalogueData.commit` matches).
**Corpus:** all 202 `problems/*/README.md` in the read-only clone `/Volumes/GitVault/Local/tmp/sota-source`; site assets `sources/site/assets/{papers.js,results.js}`.
**Machine record:** `data/citation_verification.json` (per-record citation records, checks, novelty samples, findings) and `data/citation_cache.json` (resolution cache). Script: `scripts/check_citations.py`.

---

## BLUF

1. **Citation metadata is largely accurate and unusually transparent.** 352 of 360 arXiv/DOI link mentions resolved (97.8%); 6 unresolved are four Zenodo DOIs rate-limited by DataCite (HTTP 429), not evidence of dead or fabricated sources. 41 of 42 other external URLs returned 2xx and one redirected. No link-text author mismatch, no cited arXiv version that fails to exist, no DOI metadata gap, and no site-versus-README source-link discrepancy was found after canonicalisation.
2. **The collection is structurally arXiv-centric and single-source.** 139 records cite only arXiv, 19 only a DOI, 10 both; 120 of 202 (59.4%) cite exactly one external scholarly source. Median 1, range 1–8. Every record has at least one source link.
3. **Secondary citation is declared rather than hidden.** 70 records (133 statements) say “cited, not read”; 29 of those 70 also contain an explicit secondary pointer somewhere in the README (“as quoted in / as reported by / as cited by”). This is a transparency strength, but the remaining unread-source claims need targeted checking.
4. **Priority language is mostly scoped and hedged.** 277 claim sentences in 149 records; 112 are named-answer sentences, 83 self-attributed, 53 unhedged by the phrase test. Against that, 84 sentences say “precise form / stated by us” and 64 say “we did not find / we know of no” in 50 records. No “first proof” or “novel” claim was found.
5. **No fabricated or distorted citation was identified.** Eight high-value citation-integrity spot checks passed, including the delicate arXiv version history of Pal’s 1712.05707 (v1 title versus v3 open-problem statement) and Witte’s 1986 DOI metadata.
6. **Residual novelty risk is bounded, not eliminated.** In the fixed 15-claim sample, the initial bounded search found four related or parallel records; the deep pass then confirmed **Cintioli arXiv:2612.00687 v1 (1 Dec 2026) is a prior uniform proof of Carter–O’Bryant–Tao Conjecture 4.1** (NS-04 correction; `DEEP-OUT-01`). The now-410 Zenodo record on ternary Chebyshev optima remains unresolved, Zixuan He’s 10 Dec 2026 note is a parallel proof of the same `harmonic-cubic-chebyshev-ratio` $n=3$ clause (`DEEP-PRIO-05`), and Henriksson on harmonic intervals is related work. “Not found within bounded search” is not “new”.

**Overall integrity rating:** provenance and attribution **strong**; independent external validation **not established** (new results are by definition uncorroborated); novelty claims **adequately hedged with localized overclaim risk**.

---

## 1. Scope, extraction and method

Every external link, bare URL, plain `arXiv:` identifier and plain DOI in the 202 `problems/*/README.md` was extracted with its sentence context, section, line number, named theorem/conjecture references and person-name mentions. Relative links (`GUIDE.pdf`, `lean/`, note PDFs) were recorded as internal artifacts and excluded from scholarly-source counts. Fenced build instructions were not present in the top-level READMEs; the `lean/README.md` files were out of scope.

Per record the JSON stores: link text, URL, kind (arXiv / DOI / publisher / repository / problem-site / other / self / build), line, context sentence, named results, names, resolution metadata (title, authors, year, version), checks and flags. Text-only journal references, “cited, not read” sentences and priority/novelty sentences are stored separately.

**Resolution.** arXiv IDs were queried through `export.arxiv.org/api/query` in batches of ≤50 (title, authors, published/updated dates, latest version, category, journal reference, comment). DOIs went through Crossref, with DataCite and then the Zenodo record API as fallbacks. Other URLs were probed with HEAD and a ranged GET, with redirects, status, final URL and page title recorded. Concurrency was bounded at 8 with per-request timeouts; results are cached in `data/citation_cache.json` and reuse is TTL-bounded. Failures are cached and retried once per run, not indefinitely.

---

## 2. Corpus statistics

| Metric | Value |
|---|---:|
| Problem READMEs | 202 |
| Records with ≥1 external scholarly source | 202 (100%) |
| Scholarly source link mentions (deduplicated per record) | 363 |
| Unique scholarly sources (canonical) | 271 |
| Unique arXiv IDs | 197 |
| Unique DOIs | 32 |
| Other unique URLs (publisher, repository, problem site, other) | 42 |
| Distinct external hosts | 20 |
| Links per record: median / min / max | 1 / 1 / 8 |
| Records with exactly one scholarly source | 120 (59.4%) |
| Records with no scholarly source | 0 |

**Source profile per record**

| Profile | Records |
|---|---:|
| arXiv only | 139 |
| DOI only | 19 |
| arXiv + DOI only | 10 |
| Publisher/repository/problem-site/other only (no arXiv/DOI) | 12 |
| Mixed (arXiv/DOI plus another kind) | 22 |

**Top reused sources**

| Source | Records |
|---|---:|
| `arXiv:2611.10136` (Bojańczyk–Casares–Manthe–Parys games paper) | 10 |
| `erdosproblems.com/288` | 7 |
| `arXiv:1608.02374` (Ambainis–Iraids–Nagaj) | 6 |
| `arXiv:2303.10935` (Yao–Ye) | 6 |
| `arXiv:2610.31261` | 5 |
| `arXiv:2411.06468` | 4 |
| `arXiv:2607.23599` | 4 |

The BCMP cluster (`bcmp-k*`) and the six exact-query records account for most reuse. This is coherent citation of one source question, not padding.

**Text-level signals**

| Signal | Count |
|---|---:|
| Claim sentences extracted | 277 (149 records) |
| Named-answer sentences | 112 |
| Named-answer, self-attributed | 83 |
| Named-answer, self-attributed and unhedged by phrase test | 53 |
| “We did not find / we know of no” sentences | 64 (50 records) |
| “Precise form / stated by us” sentences | 84 |
| “Cited, not read” records / statements | 70 / 133 |
| Text-only journal references (no DOI/URL) | 43 |
| Repeated in-record URL mentions | 45 |
| Self-referential repository/site links | 3 (2 records) |

---

## 3. Resolution coverage (honest denominators)

| Result | Count |
|---|---:|
| arXiv/DOI link mentions resolved | 352 |
| arXiv/DOI link mentions failed | 6 |
| arXiv/DOI link mentions not attempted by the current parser | 2 |
| Other URLs, unique: 2xx | 41 |
| Other URLs, unique: final 3xx (redirect) | 1 |
| Other URLs, unique: 4xx / 5xx / network error | 0 / 0 / 0 |

**Six failed mentions (four unique DOIs), all DataCite HTTP 429:**

- `10.5281/zenodo.24865975` — `problems/binary-rota-basis-ranks-four-five/README.md:3,20,69`
- `10.5281/zenodo.25252842` — `problems/borcea-one-variance-degree-four/README.md`
- `10.5281/zenodo.23509172` — `problems/exact-query-all-gaps/README.md:69`
- `10.5281/zenodo.23539836` — `problems/inexact-gradient-worst-case/README.md`

These appear to be project-associated Zenodo deposits (the collection links other Zenodo DOIs in the same namespace); authorship was not verified. The failure is a rate limit, and the DOI strings are well formed. They should be retried, not treated as dead.

**Two not-attempted:** `arxiv.org/html/1610.03766v1` (`binary-tree-minors-in-bipartite-doubles`) and `arxiv.org/html/2610.13569v1` (`guarded-forest-certificates`) were classified as arXiv only after the last online run; the resolver supports `abs|pdf|html` now but the cache has no entries for these two IDs. Their `abs` counterparts are valid.

---

## 4. Findings

| ID | Severity | Confidence | Finding |
|---|---|---|---|
| CP-01 | info | high | Single-source reliance is the median case: 120/202 (59.4%) cite exactly one external scholarly source; 139 are arXiv-only. |
| CP-02 | low | high | Three citations pin an older arXiv version than the current one; the tridisc pin is explicitly historical, and the other two pin a section/theorem in the older version. Re-anchoring is advisable, not evidence of a dead link. |
| CP-03 | medium | high | Six link mentions (four unique Zenodo DOIs) are unresolved because DataCite returned HTTP 429; two `arxiv.org/html` links were not resolved by the parser. |
| CP-04 | info | high | 70 records / 133 statements explicitly flag “cited, not read”; 29 of 70 also contain an explicit secondary pointer, leaving 41 records for targeted quote checking. |
| CP-05 | info | high | 45 repeated in-record URL mentions; concentrated in BCMP/exact-query records and consistent with repeated reference to one source, not padding. |
| CP-06 | low | high | 43 journal/volume/year references carry no DOI or URL and cannot be machine-verified from the README alone. |
| CP-07 | info | high | Three self-referential GitHub links in two records; excluded from external-source counts. |
| CP-08 | info | high | Priority language inventory: 112 named-answer, 83 self-attributed, 53 unhedged by phrase test; 84 “precise form / stated by us”; 64 “we did not find / know of no”; zero “first proof” or “novel”. |
| CP-09 | medium | medium | In a 15-claim bounded novelty sample, no precedence was established, but four related/parallel external records surfaced and are not all cited by the corresponding READMEs. |

### CP-01 — Single-source reliance

120 records cite one external scholarly source; the median is 1. Examples: `adversarial-estimation-radius` (one DOI), `alternating-projections-quadratic` (one arXiv), and most `bcmp-k*` records (one arXiv:2611.10136). The link usually identifies the *question*, not independent evidence for the new theorem. This is appropriate for a result announcement, but it means the catalogue cannot independently corroborate its own claims; external validation must come from later literature. No record has zero sources, contrary to the initial hypothesis.

### CP-02 — Superseded arXiv version pins

Three links point to versions earlier than the latest record:

- `problems/tridisc-tetrablock-least-size-three/README.md:20` pins `1712.05707v1` explicitly for the 2017 title and infinite-dimensional example, and separately cites `v3` at line 3 for the open question. This is **correct historical citation**, not staleness.
- `problems/golomb-ruler-distribution/README.md:3` pins `2610.36207v1` for Conjecture 4.1 “as posed”. A v2 exists; the quoted conjecture should be rechecked against v2 if the claim is intended to track the current formulation.
- `problems/unitary-evolution-dilations/README.md:3` pins `2501.16314v4` for §7.2; v6 exists. Theorem numbering may have moved; the §7.2 locator should be re-anchored.

### CP-03 — Unresolved and unparsed links

The four Zenodo DOIs are all in the project’s own deposit namespace and were rate-limited by DataCite after Crossref returned 404. The two `arxiv.org/html` links are real source links that the parser did not normalize. Neither category indicates a fabricated source. See §3 for exact paths.

### CP-04 — “Cited, not read” and secondary attribution

133 statements in 70 records declare that a source was not read. Twenty-nine of those READMEs also contain an explicit secondary pointer (“as quoted in”, “as reported by”, “as cited by”, “bibliographic data are taken from”). The remaining 41 mostly use the flag for bibliographic data or for a theorem’s existence, not for a verbatim quotation. Twenty lines in 18 records combine a “not read” flag with quoted text; these are the highest-value targets for a quote-versus-intermediary check. Examples: `adversarial-estimation-radius` (Jung and Kirszbraun–Valentine, both explicitly unread), `aliquot-smooth-totients` (Erdős–Granville–Pomerance–Spiro as stated by Pollack–Pomerance–Thompson), `witte-pgroup-hamiltonian` (Witte’s paper unread; theorem taken from Ghaderpour–Morris and Maghsoudi–Marušič–Miraftab).

### CP-05 — Repeated mentions

45 repeated URL mentions. `bcmp-k8-residual-index` cites `2611.10136` three times; `binary-rota-basis-ranks-four-five` cites `zenodo.24865975` three times. Repetition follows section structure (question, contribution, verification), not an attempt to inflate a count. No record shows the many-unrelated-sources pattern that would suggest citation padding; the maximum is 8 unique sources, and the largest clusters share one source question.

### CP-06 — Text-only references

43 journal/volume/year strings without identifiers, e.g. `J. Operator Theory 46 (2001)`, `New York J. Math. 27 (2021)`, `Phys. Rev. A 57 (1998)`, `J. Combin. Theory Ser. B 40 (1986)`. Most are classic results whose metadata can be checked by title/author; they are not machine-resolvable from the README alone. The Witte DOI spot check shows the collection can and does supply identifiers when available.

### CP-07 — Self links

Three links to `github.com/continuable-intelligence/...` in `bordered-horn-copositive-six-parrilo` and `exact-query-all-gaps`. They are cross-record navigation, not external evidence.

### CP-08 — Priority and novelty language

The dominant pattern is scoped, hedged priority:

- “We prove a precise form, stated by us, of …” (84 sentences).
- “We did not find the theorem/value in the literature (search of 26 November 2026)” (64 sentences in 50 records).
- “We settle the case of … of the question/conjecture of …” (23 sentences), “We answer the question of … exactly as they posed it” (10), “We prove Conjecture …” (3).
- No “first proof”, “for the first time”, or “novel” sentence; two “new theorems” uses are descriptive.

The 53 self-attributed unhedged named-answer sentences are the overclaim-risk set. Manual reading of the 15 sampled claims shows most are scoped by “the case of”, “for the family”, or a specific parameter range; the strongest unqualified phrasing is the Golomb claim (“We prove Conjecture 4.1 … exactly as they posed it”), which is nonetheless accompanied by a constants caveat in the same sentence. **Claim-evidence grading:** 33 named-answer sentences are explicitly hedged; 53 are unhedged but mostly scope-limited; 1 has medium overclaim risk (Golomb, because related parallel work exists and is uncited); 0 are unsupported by any source link; 0 are contradicted by the resolved metadata.

### CP-09 — Bounded novelty search

Selection rule (fixed): the 12 highest-risk unhedged named-answer self-claims by phrase score, plus 3 deterministic hedged controls (seed 20261224, “precise form / stated by us”). Each was searched with OpenAlex title/keyword queries, an arXiv exact-title query, and a web search. OpenAlex returned HTTP 429 for part of the batch; arXiv exact-title queries returned 0 hits for all 15 (expected for unpublished work, not evidence of novelty).

| # | Record | Claim (abridged) | External record found | Assessment |
|---|---|---|---|---|
| NS-01 | alternating-projections-quadratic | answers Borwein–Li–Yao on the right exponent | Borwein–Li–Yao 2014 source; no later proof | no prior result found; source question verified |
| NS-02 | anderson-numerical-radius | answers Lerman–Zhang on nonspectraloid matrices | Lerman–Zhang arXiv:2610.30073 source | no prior answer found; authors match |
| NS-03 | gaussian-line-coprime-mappings | proves Carlos–Iwanojko–Keller–Robertson for all primitive lines | Carlos et al., INTEGERS 23 (2023) A66 (partial cases) | no full proof found |
| NS-04 | golomb-ruler-distribution | proves Carter–O’Bryant–Tao Conjecture 4.1 | **Cintioli arXiv:2612.00687 v1 (2026-12-01; v3 2026-12-16)** establishes Conjecture 4.1 in its stated uniform form (strengthening Bado’s fixed-triple result) | **correction:** prior uniform proof predates the 2026-12-04 record; SOTA README’s fixed-triple claim and “uniformity is the next question” are superseded; uncited (recorded as DEEP-OUT-01) |
| NS-05 | hadwiger-matching-reduction-plane-seven | new theorems toward the α≤2 question | general Hadwiger α≤2 literature | search low-specificity; claim is explicitly partial |
| NS-06 | harmonic-cubic-chebyshev-four | proves Tkachev Conjecture 6.8 (35/9, 32/9) | Tkachev arXiv:2610.13532 (conjecture verified); **Zixuan He, Synapse/DOI 10.5281/zenodo.25039178**, published 2026-12-10 (Zenodo record deleted 2026-12-18 as blocked-user/tombstone; HTTP 410) | deep pass: Synapse page states an independent proof of the **dimension-three clause** ($35/9$); the collection’s 4 Dec `harmonic-cubic-chebyshev-four` already had $n=3$ and $n=4$, but the 11 Dec `harmonic-cubic-chebyshev-ratio` record omits He and says no proof was found — `DEEP-PRIO-05`; no retrievable 4-D prior proof |
| NS-07 | inexact-gradient-worst-case | answers Vernimmen–Glineur exactly | Vernimmen–Glineur arXiv:2506.17145 / Neurocomputing 660 (2026) | no prior exact formula found |
| NS-08 | matrix-completion-threshold | proves Zhang–Yalcin–Lavaei–Sojoudi threshold conjecture | source family PMLR 151 / arXiv:2204.02364 | no prior proof found |
| NS-09 | orthonormal-bases-sharpness | answers Gribonval–Nielsen sharpness question | Gribonval–Nielsen 2003 source | no prior answer found |
| NS-10 | orthonormal-bases-spark | answers Gribonval–Nielsen extremal-spark question | Gribonval–Nielsen 2003 + sparse literature | no prior construction found |
| NS-11 | prescribed-rates-range | answers Táfula negatively for h≥3 | Táfula arXiv:2405.01530 (2024; v3 2026) | no prior negative answer found |
| NS-12 | root-lines-grothendieck | proves Fishburn–Reeds conjecture (3k−5)/(2k−3) | Márton et al. arXiv:2611.22893 source; **Zixuan He, “asymptotic optimal uniform shift”** (different quantity) | related but different; no precedence |
| NS-13 | qutrit-superactivation-certificate | precise form of smallest qutrit superactivation example | Ozols–Smith–Smolin arXiv:1305.0848 / PRL 112 (2014) | no prior example found; claim hedged |
| NS-14 | harmonic-interval-region | exact value-one range log b ≤ 10^1000 | Erdős Problem 288; **Henriksson Zenodo 24747724** (2026-12-02) related, cited elsewhere | no prior exact-range theorem found |
| NS-15 | barycenter-support-three | s(3,3)=7 | Anderes–Borgwardt–Miller arXiv:1507.07218 source bound | no prior value found; claim explicitly date-stamped |

**Interpretation (corrected 2026-12-25 in the deep scientific pass).** Cintioli’s arXiv:2612.00687 v1 (1 Dec 2026; v3 16 Dec) explicitly states that it establishes Conjecture 4.1 “in its stated uniform form,” strengthening Bado’s fixed-triple positional result, so this is a demonstrated prior proof of the same claim, not merely related parallel work. The Golomb record (first added 4 Dec 2026) and its “uniformity in the triple is the next question” wording are superseded; recorded as DEEP-OUT-01. Zixuan He’s 10 Dec 2026 Synapse/DOI 10.5281/zenodo.25039178 note states an independent proof of the same dimension-three clause later omitted by the 11 Dec `harmonic-cubic-chebyshev-ratio` record; the collection’s 4 Dec `harmonic-cubic-chebyshev-four` record predates He and already covered $n=3$ and $n=4$ (DEEP-PRIO-05). The Zenodo record was deleted 2026-12-18 (tombstone/HTTP 410), so its full text is not retrievable. Henriksson addresses a different harmonic-interval range. The remaining samples produced only the source question, consistent with new work.

---

## 5. Attribution, metadata and title checks

| Check | Result |
|---|---|
| Link-text person names vs resolved authors | 0 mismatches. Link texts with names (“S. Pal”, “D. Witte”, “Graf von Bothmer”, “O’Bryant”) all overlap the resolved author list. Context-only names are **not** flagged because a sentence often names a different paper’s authors; 14 apparent context mismatches were manually reviewed as false positives. |
| Cited arXiv version exists | 0 failures. Three citations pin older versions (CP-02); all reviewed are deliberate. |
| DOI title vs link text | No substantiated mismatch. The title-token check only fires for quoted title-like link text; the 12 raw flags were descriptive phrases (“Table I of …”, “conclusion”, author lists), not title claims. |
| DOI metadata completeness | 32/32 resolved DOIs have title, authors and year. |
| Year consistency | Apparent year mismatches are journal year vs arXiv submission year (e.g. Best–Kharaghani 2010 journal / 2012 arXiv; Aschbacher–Childs–Wocjan 2007 journal / 2004 arXiv), not errors. |
| Site catalogue vs README source links | 0 discrepancies. 202/202 record IDs and paper entries match; after canonicalisation every scholarly URL rendered in `papers.js` for a record is present in that record’s README. (Two earlier apparent discrepancies were self-repository navigation links.) |

**Citation-integrity spot checks (all accurate):**

1. `tridisc-tetrablock-least-size-three` — arXiv metadata confirms `1712.05707v1` title “The failure of rational dilation on the symmetrized n-disk for any n ≥ 3” and v3 title “Rational dilation for operators associated with spectral interpolation and distinguished varieties”; README’s version-history statement is exact. Author Sourav Pal matches.
2. `witte-pgroup-hamiltonian:3` — Crossref for `10.1016/0095-8956(86)90068-7` gives Witte, “Cayley digraphs of prime-power order are hamiltonian”, J. Combin. Theory Ser. B 40 (1986) 107–112. README citation matches, and the README explicitly says the paper was not read.
3. `pentablock-rational-dilation:3` — arXiv:2309.15080v3 authors Sourav Pal, Nitin Tomar; the pentablock question attribution is correct.
4. `mub-ten-six-parity-classes` — arXiv:2410.23997v2 authors Daniel McNulty, Stefan Weigert, review title matches.
5. `depolarizing-threshold-bracket` — arXiv:2609.39747v3 authors match the README’s seven-name list (Ahmed, Bhalerao, Lee, Leditzky, Leung, Schaeffer, Smith).
6. `golomb-ruler-distribution` — arXiv:2610.36207 authors Carter, O’Bryant, Tao; Conjecture 4.1 exists in the paper.
7. `harmonic-cubic-chebyshev-four` — arXiv:2610.13532 (Tkachev) states Conjecture 6.8 with κ₃ = 35/9, κ₄ = 32/9 and the stated minimizers.
8. `root-lines-grothendieck` — arXiv:2611.22893v1 authors Márton, Bene, Diviánszky, Vértesi; the Section 4.1 attribution matches.

No fabricated, distorted or selectively quoted source was identified in these checks. The sample is not exhaustive.

---

## 6. Method application log (all assigned methods)

| Method | Application and output | Limitation |
|---|---|---|
| `critical_review.citation_integrity_review` | Built citation–claim pairs for all 363 source links; resolved 352; classified each as exists/does-not-exist and metadata-match; eight claim-vs-source spot checks; severity CP-02/03/04. | Full text of every cited paper was not read; quote-level comparison limited to eight checks and metadata/abstracts. |
| `critical_review.claim_evidence_audit` | Extracted 277 claim sentences; bound each to its source link or Lean proof; graded 33 hedged, 53 unhedged-but-scoped, 1 medium overclaim risk, 0 unsupported-by-any-source, 0 contradicted. | “Support” means the cited paper is the question source, not independent confirmation of the new theorem. |
| `critical_review.logical_coherence_review` | Checked scope qualifiers: “settle the case of”, “does not answer”, “says nothing about”; no non-sequitur or equivocation found. The Golomb constants caveat and the Kuramoto “does not answer” disclaimer are coherent. | Mathematical validity of the proofs is outside this audit (Lean workstream). |
| `critical_review.assumption_surfacing_review` | Surfaced load-bearing assumptions: link target identifies the paper; the pinned version is the version quoted; secondary reports are faithful; search coverage is adequate. Ranked version-pinning and secondary quotation as highest risk. | Assumptions about search completeness cannot be fully tested. |
| `osint_integrity.claim_provenance_verification` | Traced the Pal version history to arXiv v1/v3 metadata; traced Witte to Crossref; traced Golomb to Carter–O’Bryant–Tao and Cintioli’s prior uniform proof; traced Tkachev to the source conjecture. | Zenodo 25039178 is gone (410); Synapse page and creation timestamp remain for He; provenance stops at a search snippet. |
| `osint_integrity.cross_source_corroboration` | Compared each sampled new claim against independent external records; found no independent confirmation of the new theorems; found related records for 4/15. | New results are expected to be uncorroborated; independence cannot be manufactured. |
| `osint_integrity.source_vetting` | Vetted source types: publisher/peer-reviewed (A–B reliability), arXiv (B), Zenodo self-deposits (C, variable authorship), project self-links (not independent). Identity/access/motive assessed only at artifact level. | No person-level investigation; anonymous project authorship limits motive analysis. |
| `cognitive_security.information_provenance_tracing` | Built version chains for 1712.05707 (v1→v3), 2610.36207 (v1→v2), 2501.16314 (v4→v6); confirmed the README’s mutation narrative for 1712.05707. | No general republication chain exists for new results. |
| `cognitive_security.source_credibility_evaluation` | Graded source reliability separately from claim credibility: e.g. arXiv source B2 (reliable artifact, claim unconfirmed); Zenodo self-deposit C3; publisher DOI A2. | Letter/number grades are only as good as the metadata; no full-text quality review. |
| `research_methods.structured_literature_synthesis` | Clustered 271 unique sources by field; identified arXiv concentration, top reused sources, and the absence of independent validation literature. | Corpus is the catalogue’s own citation set, not a field-wide search. |
| `research_methods.evidence_grading` | Graded provenance evidence high (metadata directly retrieved), novelty evidence medium (bounded search, 429s), claim-truth evidence low/out of scope. | Quality and relevance are graded at the citation level, not the theorem level. |
| `research_methods.analytic_confidence_assessment` | Overall confidence: high for metadata/attribution, medium for novelty, low for claim truth. Weakest dimension is independent corroboration; assumption load is moderate due to version pinning and secondary quotation. | Confidence is audit-scoped, not a judgment on mathematical correctness. |

---

## 7. Limitations and unknowns

- **Top-level READMEs only.** `lean/README.md` files, research-note PDFs and guides were not parsed for citations; references that appear only there are outside the counts.
- **Bounded external search.** The novelty sample is 15 of 53 unhedged self-claims. OpenAlex was partly rate-limited (HTTP 429); the arXiv exact-title queries returned zero for all 15, which is uninformative for unpublished work. “Not found” does not mean “does not exist”.
- **Six unresolved Zenodo links.** DataCite returned HTTP 429 for four unique DOIs; the DOI strings and surrounding text are well formed, but title/author verification is incomplete.
- **Two unparsed `arxiv.org/html` links.** The resolver now supports them, but the final cached run did not fetch them; their `abs` IDs are valid.
- **Quote-level verification is sampled.** Eight citation-integrity spot checks passed; 133 “cited, not read” statements and 43 text-only journal references were not individually compared to source text.
- **No judgment on mathematical truth or Lean correctness.** That belongs to the Lean verification and dataset workstreams.
- **Paywalls were not assessed.** DOI metadata came from Crossref/DataCite/Zenodo APIs, not publisher landing pages; a paywalled article can still have complete, correct metadata.
- **Malformed-link check was structural only.** All 32 DOI strings and 197 arXiv IDs are syntactically valid; one DOI with parentheses (`10.1016/0095-8956(86)90068-7`) required balanced-parenthesis parsing and resolves correctly. No other malformed URL was found. The two `arxiv.org/html` links are classification gaps, not malformed URLs.
- **No citation-padding pattern.** The maximum is 8 unique sources in one record; repeated mentions are section-level restatements, and only 3 links point to the project's own repository.
- **Time-of-check.** arXiv versions can change; latest versions were read on 2026-12-25 UTC. The Zenodo 25039178 record was already 410 at check time.
- **Anonymous authorship.** The project’s own identity, funding and review process are outside this artifact-level audit; self-links are excluded from independence claims.

---

## 8. Next discriminating checks

1. **Retry the four Zenodo DOIs** through `https://zenodo.org/api/records/<id>` (not DataCite) and record title/authors/date; close CP-03.
2. **Resolve `arxiv.org/html/1610.03766v1` and `2610.13569v1`** via their `abs` IDs; confirm the html links are not stale variants.
3. **Compare `golomb-ruler-distribution` with Cintioli arXiv:2612.00687** line by line; if the WT-triple optimization overlaps, add a concurrent-work citation and adjust “exactly as they posed it”. This is the highest-value priority check. **[Resolved in deep pass: Cintioli v1 (2026-12-01) establishes Conjecture 4.1 in uniform form; record is superseded and uncited — see DEEP-OUT-01.]**
4. **Retrieve Zenodo 25039178** (Wayback Machine or Zenodo tombstone) to determine whether the ternary Chebyshev result was withdrawn, superseded, or is an independent parallel claim.
5. **Check the 20 quote-plus-“not read” lines** against the named intermediary (30 records already name one; 40 do not).
6. **Verify the Pal Example 5.11 quotation** in 1712.05707v3 full text, not just the metadata, and confirm the v1/v3 mutation narrative.
7. **Resolve the 43 text-only journal references** by author/title/year against Crossref; prioritize `J. Operator Theory 46 (2001)`, `New York J. Math. 27 (2021)`, `Phys. Rev. A 57 (1998)`, and `J. Combin. Theory Ser. B 40 (1986)`.
8. **Extend the novelty sample** to all 53 unhedged self-claims when OpenAlex rate limits clear; use `select=` and a 2–3 s interval.
9. **Check for retractions/withdrawals** among the 197 arXiv IDs (arXiv API comment/journal-ref fields; no withdrawals were surfaced in this pass).
10. **Reconcile the 12 publisher/other-only records** (no arXiv/DOI) to ensure the non-arXiv sources are durable (publisher DOI, HAL, thesis repository) rather than transient pages.

---

## 9. Appendix — machine record pointers

- Per-record citation records: `data/citation_verification.json` → `records.<id>.links[]`, with `text`, `url`, `kind`, `line`, `context`, `refs`, `names`, `checks`, `flags`.
- Resolution cache: `data/citation_cache.json` → `arxiv`, `doi`, `http`, `openalex`, `arxiv_search`.
- Novelty sample: `data/citation_verification.json` → `novelty_checks[]` (15 entries with queries, OpenAlex/arXiv counts, `web_check`, `interpretation`).
- Citation-integrity spot checks: `data/citation_verification.json` → `integrity_spot_checks[]`.
- Findings: `data/citation_verification.json` → `findings[]` (CP-01…CP-09).
- Script: `scripts/check_citations.py` (extraction, resolution, checks, cache, novelty sample).
