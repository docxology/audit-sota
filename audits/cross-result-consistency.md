# Cross-Result Consistency, Duplication and Independence Audit — SOTA RESEARCH

**Target:** <https://sotaresearch.org/catalogue.html> and `continuable-intelligence/continuable-intelligence-mathematical-results` at pinned commit `fa9259a13ae1a2f902e2bbe50e4909ff180f4154`.
**Audit date:** 2026-12-24 (America/Los_Angeles) · **Snapshots:** site/git data from 2026-12-25 UTC.
**Read-only source clone:** `/Volumes/GitVault/Local/tmp/sota-source` (HEAD `fa9259a`, 5,684 paths, 4,232 `.lean` files, 404 PDFs).
**Machine mirror:** `data/cross_result_audit.json` (`XR-01`…`XR-09`, metrics, pair lists, finding evidence).
**Scope:** cross-record/global checks only; no Lean builds, no live site writes, no repository gates or commits. Only this report and `data/cross_result_audit.json` were written.

---

## BLUF

1. **No literal duplicate record, PDF, README, or Result text was found.** All 202 ids, normalized titles and summaries are unique; all 202 README hashes and all 404 PDF hashes are unique; zero exact duplicate `Result` sections. Near-duplicate similarity is real but concentrated in same-field series (26 README pairs and 73 full-PDF pairs above 0.75 cosine; all within a family; none cross-field). **XR-01, XR-02.**
2. **The catalogue is not 202 independent research projects.** 43 records share identical Lean files; 14 record pairs share a `Statement`/`Main`-named module or byte-identical statement content (11 have such content on both sides); five records embed a prior record's Main/Statement-bearing proof project (most completely `exact-query-all-gaps` containing all 25 files of `exact-query-unbalance-eight`, and `harmonic-interval-value-two-count` containing all 9 files of `harmonic-interval-value-two`). 181 duplicate Lean-file hash groups cover 436 files (10.3% of 4,232). **XR-04.**
3. **Under shared-source/edge/shared-Lean relations the 202 records collapse to 109 connected components:** 43 multi-record clusters covering 136 records and 66 singleton records. Largest clusters: bcmp/chromatic-memory **13**, moment/copositive/real-algebraic **10**, harmonic-interval **7**, exact-query **6**, g1 **5**, path/tree covers **5**. 202 is a correct record count, not a count of independent programs. **XR-05.**
4. **The 23 December “18 results” release is 9 genuinely new results + 9 re-releases covering the 13 withdrawn 21 December entries** (5 same-path restorations, 3 consolidated studies covering 8 withdrawn ids, 1 restructured/strengthened `tridisc-tetrablock-least-size-three`). Consolidated studies combine prior standalone work with byte-identical Lean content; the 21 December publication and withdrawal are erased from the public release log and site release array. **XR-03.**
5. **Supersession and companion relationships are mostly undisclosed in catalogue metadata.** No hard mathematical contradictions or conflicting constants were found across related families; later bounds are monotone refinements (e.g. `O(sqrt)` → `O(loglog)`, `6n^4` → `18n^3`, interval `107/50..73/34` → exact `73/34`). But superseded records remain at equal standing and one consolidated record (`harmonic-valence-quadratic-pencils`) copies `Main`/`Statement` content from two currently active records without linking them, crediting only “SOTA PROJECT”. **XR-06.**
6. **Cross-source text/data reconciliation passes** (202/202 site records equal `data/records.json`; 202/202 root-README entries; 166/166 `## Result` sections equal `papers.result`; 202/202 proof ideas; 169 invitation names/368 assignments; sitemap 207 = 202 + 5). Residual issues are metadata only: 25 title/H1 differences, 87 PDF-metadata-title differences, one overbroad H1 (“every gap” vs even gaps), 45 records dated 27 Nov but first committed 2 Dec, and 5 malformed DOI values in 4 records. **XR-07, XR-08.**
7. **Lean/CI evidence is partial at the pinned commit:** 210 Lake roots = 12 direct pinned job successes + 197 content-hash ancestor reuses + 1 root (`ExactGapFamilyTwo`, inside `exact-query-all-gaps`) with only a cancelled attempt and no completed success; the latest run is cancelled, the last all-success run (`e18ec6c`) built zero projects. Static scan is clean (0 code `sorry`/`admit`/`axiom`/`native_decide`; 1,270/1,270 README declaration links resolve; one toolchain and Mathlib revision). No proof falsity is asserted. **XR-09.**
8. **Citation/author concentration mirrors the family structure:** 169 names / 368 assignments / 132 credited records (70 uncredited); 4 bcmp authors each cover 13 records (52 assignments); top 10 names hold 87/368 (23.6%) of assignments. 37 shared arXiv clusters cover 84 records (195 distinct arXiv base ids); 106 records share at least one external source URL. **XR-05.**

---

## 1. What was measured and how

**Primary inputs (read-only):** `data/records.json` (202 enriched records), `data/papers.json` (`papers`, `edges`, `evidence`), `data/catalogue.json`, `sources/site/assets/{results,papers}.js`, `sources/site/{invitation,sitemap,about}.{html,xml}`, `data/lean_static_audit.json`, `data/citation_verification.json`, `data/source_manifest.json`, the source clone's `README.md` and all 202 problem bundles, and `git ls-tree -r HEAD` blob ids (5,684 files). All 202 research PDFs were read with `pdfinfo` and `pdftotext` (metadata, first page, full text).

**Transformations:**

- **Text normalization:** strip fenced/LaTeX math, commands, punctuation; lowercase; token lists.
- **Title/summary similarity:** token-set Jaccard on normalized title, normalized summary, and concatenated title+summary.
- **README similarity:** TF-IDF cosine over prose tokens (unigrams), full 202×202 matrix; duplicate-line scan over normalized lines ≥80 characters.
- **PDF similarity:** exact SHA-256 on git blobs for all 404 PDFs; TF-IDF cosine of `pdftotext` first-page and full text over 202 research notes.
- **Lean duplication:** exact blob SHA-256 equality across problem directories for all 4,232 `.lean` files; per-pair shared hashes and file classes (`Statement`, `Main`, `Sanity`, `Support`); within-problem duplicate groups; lexical declaration scan (line/namespace heuristic) and documented headline declarations from `data/papers.json`.
- **Source/author clustering:** arXiv base-id and DOI extraction from `external_citations` and README links; shared-source bipartite graph; union-find over paper edges + shared source URLs + shared Lean files; author → record evidence map.
- **Cross-source checks:** byte/normalized equality of site JS vs `data/records.json`, root README entries/summaries, problem-README `## Result` vs `papers.result`, proof ideas, questions, sitemap ids, invitation names/counts, cross-record links, numeric tokens in summaries vs READMEs.
- **Release/CI reconciliation:** `publication_history` vs catalogue dates vs git first-add commits; `data/lean_static_audit.json` CI coverage and static scan; source commit diffs (`b520eda`, `e18ec6c`, `00d8007`, `fa9259a`).

**Thresholds:** 0.75 Jaccard/cosine is the primary near-duplicate threshold; sensitivity points at 0.60/0.80 are reported where useful. Heuristic similarity is a screening signal, not proof of misconduct. No statement-level proof equivalence was attempted beyond exact hashes, documented declaration names, and text/result similarity.

---

## 2. Key metrics

| Domain | Metric | Result |
|---|---|---:|
| Identity | Records / ids / normalized titles / normalized summaries | 202 / 202 / 202 / 202 unique |
| Exact files | README sha256 unique | 202/202 |
| Exact files | PDF sha256 unique / total | 404/404 |
| Exact text | Exact duplicate `Result` sections across records | 0 |
| Near-duplicate | Title Jaccard > 0.75 | 6 pairs |
| Near-duplicate | Summary Jaccard > 0.75 | 3 pairs (all exact-query 6/7/8) |
| Near-duplicate | README TF-IDF cosine > 0.75 (0.60) | 26 pairs (98 pairs) |
| Near-duplicate | Full-PDF cosine > 0.90 / > 0.80 / > 0.75 | 16 / 42 / 73 pairs (all same field) |
| Near-duplicate | First-page cosine > 0.75 | 62 pairs |
| Lean hashes | Cross-problem duplicate groups / `.lean` files | 177 / 428 (10.1%) |
| Lean hashes | Within-problem-only groups / files | 4 / 8 |
| Lean hashes | All duplicate groups / files | **181 / 436** (matches CI-09) |
| Lean records | Records sharing ≥1 identical Lean file | 43 (21.3%) |
| Lean records | Record pairs sharing any Lean file | 88 |
| Lean records | Pairs sharing Statement/Main content (both sides) | 14 (11) |
| Lean decls | Documented headline declarations / unique / repeated names | 1,267 / 1,264 / 3 |
| Lean decls | Lexical qualified theorem names duplicated across projects | 2,325 groups, 46 records |
| Lean decls | Lexical all-declaration duplicate groups / records | 3,378 / 49 |
| Lean decls | Shared short theorem names / `main` / `statement_witness` | 4,432 / in 137 / in 78 projects |
| Sources | Unique arXiv base ids / shared clusters / records in clusters | 195 / 37 / 84 |
| Sources | Shared DOI URL clusters / records | 5 / 13 |
| Sources | Records sharing any external source URL | 106 |
| Authors | Names / assignments / credited records / uncredited | 169 / 368 / 132 / 70 |
| Network | Paper edges / total components / with edges / cliques / isolated | 206 / 113 / 42 / 36 / 71 |
| Network | Union-find components / multi clusters / singletons / records in multi | 109 / 43 / 66 / 136 |
| Cross-source | Site records mismatching `data/records.json` | 0/202 |
| Cross-source | Root README entries / title mismatches / summaries verbatim | 202 / 0 / 202 |
| Cross-source | README `## Result` exact vs `papers.result` | 166/166 |
| Cross-source | `papers.result` verbatim anywhere / `idea` / `question` | 176/202 / 202/202 / 169/202 |
| Cross-source | Sitemap URLs / research ids / duplicate ids | 207 / 202 / 0 |
| Cross-source | Invitation names / assignment sum / count mismatches | 169 / 368 / 0 |
| Cross-source | Unique cross-record links / broken targets | 6 pairs (7 link instances) / 0 |
| PDFs | Research notes / pages / min–max | 202 / 807 / 2–10 |
| PDFs | Metadata title present / differs from catalogue title | 202 / 87 |
| Release | Date buckets | 45 / 50 / 89 / 18 |
| Release | Date vs first git add mismatches | 45 (27 Nov→2 Dec), 5 (23 Dec←21 Dec) |
| CI | Runs / Lake roots / direct pinned job success / reuse / no success | 15 / 210 / 12 / 197 / 1 |
| Static | Code `sorry` / `admit` / `axiom` / `native_decide` | 0 / 0 / 0 / 0 |
| Static | README declaration links found / broken | 1,270 / 0 |

---

## 3. Near-duplicate records and similarity clusters

### 3.1 Title / summary token Jaccard (>0.75)

| Pair | Title J | Summary J | Why similar |
|---|---:|---:|---|
| `bcmp-k7-hs-memory` ↔ `bcmp-k4-compressed-gs` | 0.933 | — | “three-priority game with s+1/s+2 states…” |
| `orthonormal-bases-dimensions` ↔ `orthonormal-bases-spark` | 0.875 | — | same extremal-spark series |
| `exact-query-unbalance-seven` ↔ `exact-query-unbalance-six` | 0.833 | 0.933 | gap parameter changed |
| `exact-query-unbalance-eight` ↔ `exact-query-unbalance-six` | 0.833 | 0.933 | gap parameter changed |
| `exact-query-unbalance-eight` ↔ `exact-query-unbalance-seven` | 0.833 | 0.933 | gap parameter changed |
| `exact-query-unbalance-five` ↔ `exact-query-unbalance-four` | 0.778 | — | gap parameter changed |

The only summary pairs >0.75 are the three `exact-query-unbalance-{six,seven,eight}` pairs (0.933 each). Title+summary concatenated Jaccard >0.75 is the same three exact-query pairs (0.895–0.946). All 6 title/summary pairs are within a single field and an identified series.

### 3.2 README and PDF text similarity

- **README prose cosine >0.75: 26 pairs**, all same field. Densest: exact-query 4–8 (0.85–0.94), `wilmshurst-column-two-excess` ↔ `harmonic-valence-column-two` (0.879), bcmp pairs (0.75–0.86), `matrix-moments-least-rank` ↔ `matrix-moments-crossed-lines` (0.814), `ssm-one-family-explicit` ↔ `ssm-one-family` (0.795), `tree-path-covers` ↔ `tree-slides-not-quadratic` (0.756). 98 pairs exceed 0.60.
- **Full-PDF text cosine** over the 202 research notes: **16 pairs >0.90, 42 >0.80, 73 >0.75**; all 73 pairs are same-field and every high pair belongs to a known series (e.g. exact-query 0.90–0.98; `harmonic-interval-second-floor` ↔ `harmonic-interval-unit-fraction` 0.955; `gaussian-line-coprime-mappings` ↔ `quadratic-line-coprime-mappings` 0.936; `wilmshurst-column-two-excess` ↔ `harmonic-valence-column-two` 0.926; bcmp 0.81–0.92; `tree-path-covers` ↔ `tree-slides-not-quadratic` 0.897; `g1-stability` ↔ `g1-absolute` 0.863). **No cross-field PDF pair exceeds 0.75.**
- **First-page similarity:** 62 pairs >0.75, 125 >0.60, 172 >0.50; this is dominated by shared title/abstract formatting and is not used as a near-duplicate test by itself.
- **Duplicate paragraphs/lines:** 16 normalized line groups (≥80 chars) occur in ≥2 READMEs. Largest groups are build boilerplate (9 projects; 9 projects), a “Lean proves every numbered statement…” line (4 projects), and exact-query series proof paragraphs (4/3/3/2/2 projects). This is copy-paste/templating, not duplicate whole works.

### 3.3 Same-source clusters

- **arXiv:** 195 distinct base ids; **37 clusters shared by ≥2 records covering 84 records** (133 ids single-use). Largest: `2611.10136` (10 bcmp/chromatic records), `1608.02374` (6 exact-query), `2303.10935` (6 exact-query), `2610.31261` (5 path/tree covers), `2411.06468` (4 moment/copositive), `2607.23599` (4 g1), `2501.16314` / `1611.01593` / `2602.05394` / `2009.02468` / `2210.14992` / `2310.11279` (3 each).
- **DOI URLs:** 26 distinct DOI URLs in README `links`; **5 shared DOI clusters covering 13 records**: `10.7153/oam-04-17` (3), `10.1007/978-3-031-66497-7_1` (3), `10.1016/j.automatica.2023.111065` (3), `10.1007/s44007-026-00207-y` (2), `10.5281/zenodo.8349070` (2).
- **Other URLs:** `erdosproblems.com/288` used by 7 harmonic-interval records; `hal.science/inria-00071943` by 2; `mathdiscoveries.org/results/zaremba-powers-of-7` by 2; `erdosproblems.com/41` by 2. In total **106 records share at least one external source URL** with another record.
- **Extraction caveat:** `external_citations.dois` contains 5 malformed values in 4 records (e.g. `10.5281/zenodo.25121252](https://doi.org/10.5281/zenodo.25121252)` and `10.5802/jtnb.721.pdf`). Normalized DOI totals therefore vary by extractor (33 normalized values here vs 32 in `data/citation_verification.json` vs 26 DOI URLs in links); this is a parser/metadata inconsistency, not a claim conflict.

---

## 4. Lean duplication, nested projects and declaration reuse

### 4.1 Hash-level duplication

- **177 groups of identical `.lean` blob hashes across different problem directories, covering 428 files** (10.1% of 4,232). Including 4 within-problem-only groups (8 files) gives **181 groups / 436 files**, exactly matching CI-09.
- By filename class: 155 Support groups (377 files), 10 Statement groups (24 files), 6 Main groups (13 files), 6 Sanity groups (14 files).
- **43 records (21.3%)** share ≥1 identical Lean file with another record; **88 record pairs** share ≥1 file.
- **14 record pairs** share a `Statement`/`Main`-named module or byte-identical statement content on one side; **11 pairs** have Statement/Main content on both sides; **20 records** are involved.

### 4.2 Nested / overlapping proof projects

| Pair (A ↔ B) | Shared files | Classes on A side | What it means |
|---|---:|---|---|
| `exact-query-all-gaps` ↔ `exact-query-unbalance-eight` | **25** | Support 22, Main 1, Sanity 1, Statement 1 | A contains **all 25 files** of B's project; CI `duplicate_inputs` hash `36ad2e4b00f34569`; README:17,25 credits earlier note and reproduces Theorem 3 (d=8) |
| `qubit-mub-blocks` ↔ `qubit-mub-incompatibility` | **21** | Support 19, Main 1, Statement 1 | shared `QubitMub` base project; distinct headline declarations (`QubitMubBlocks.main` vs `QubitMub.mainEvery`) |
| `g1-absolute-stability-interval` ↔ `g1-stability-and-zames-falb` | **18** | Support 13, Main 1, Sanity 2, Statement 2 | new record embeds `G1AbsStability` in both `G1Odd` and `G1Window` roots; README:7 links earlier bounds |
| `harmonic-interval-value-two` ↔ `harmonic-interval-value-two-count` | **9** | Support 6, Main 1, Sanity 1, Statement 1 | B contains all 9 files of `HarmonicIntervalTwo`; adds count theorem |
| `seidel-volume-sampling` ↔ `two-column-equality` | **7** | Support 4, Main 1, Sanity 1, Statement 1 | `two-column-equality` includes `SeidelVolumeSampling` base modules |
| `bipyramid-fuglede` ↔ `five-point-fuglede` | 4 | Support 3, Statement 1 | shared `FivePointFuglede` support + Statement; companion |
| `harmonic-valence-quadratic-pencils` ↔ `wilmshurst-column-two-excess` | 2 | Main 1, Statement 1 | `LundbergFamilyCap/WilmshurstColumnTwo` Main/Statement identical; new record sharpens/absorbs result |
| `partition-polytope-diameter` ↔ `partition-polytope-distances` | 2 | Support 2 | `distances/PartitionPolytope/Statement.lean` is byte-identical to `diameter/PartitionDiameter/Definitions.lean` + shared `Cycles.lean` |
| `g1-stability-and-zames-falb` ↔ `zames-falb-discrete-no-multiplier` | 2 | Support 1, Statement 1 | shared ZF Statement/support |
| `g1-absolute-stability-interval` ↔ `kalman-discrete-period-three` | 1 | Statement 1 | shared `K73/Statement.lean` ↔ `KalmanPeriodThree/Statement.lean` |
| `g1-stability-and-zames-falb` ↔ `kalman-discrete-period-three` | 1 | Statement 2 (two roots) | shared K73 Statement; README:7 links obstruction |
| `harmonic-valence-column-two` ↔ `harmonic-valence-quadratic-pencils` | 1 | Statement 1 | `HarmonicValenceTwo/Statement.lean` copied into both new roots |
| `g1-stability-and-zames-falb` ↔ `zames-falb-two-frequencies` | 1 | Support 1 | B's `Statement.lean` byte-identical to A's `Frequencies.lean` |
| `zames-falb-discrete-no-multiplier` ↔ `zames-falb-two-frequencies` | 1 | Support 1 | same content, renamed Statement on B side |

Largest non-nested support-library copies: `atomic-dual-ternary-sextics` ↔ `order-convexity-of-exact-masses` **53 files**; `order-convexity` ↔ `positive-polynomial-adiabatic-reductions` **52**; `atomic-dual-ternary-sextics` ↔ `positive-polynomial-adiabatic-reductions` **50** (all `RealAlgebraicEffective` / `AdiabaticPositivity` support modules across three records); `exact-mass-closure` ↔ `order-convexity-of-exact-masses` 13; `vertex-cover-reconfiguration-kernel` ↔ `binary-tree-minors-in-bipartite-doubles` 8; `five-point-fuglede` ↔ `bipyramid-fuglede` 4; `hamiltonian-cayley-p-times-two` ↔ `witte-pgroup-hamiltonian` 4 (including shared `CayleyPGroupTimesTwo.layer_hamiltonian` declaration).

**Interpretation.** The “standalone Lean projects” wording is technically true (each Lake root has no path dependencies and builds independently), but independence is weakened by copy-paste: a fix in one copy does not propagate, duplicated statements can drift, and the same proof project can be counted under two catalogue ids. Exact-query-all-gaps' inclusion of exact-query-unbalance-eight is explicitly credited and not concealed; the same is true for g1 and harmonic-interval earlier notes. The issue is packaging/independence and maintenance, not proof falsity.

### 4.3 Declaration-name duplication

- **Documented headline declarations (`data/papers.json`):** 1,267 declarations, 1,264 unique names; **3 repeated names** across two records each:
  - `G1AbsStability.robustlyStable_of_cert9` — `g1-absolute-stability-interval` and `g1-stability-and-zames-falb` (same file content `G1AbsStability/StrictLMI.lean#L207`).
  - `CayleyPGroupTimesTwo.layer_hamiltonian` — `hamiltonian-cayley-p-times-two` (`Witte.lean#L465`) and `witte-pgroup-hamiltonian` (`Witte.lean#L466`).
  - `ExactUnbalanceEight.main` — `exact-query-all-gaps` and `exact-query-unbalance-eight` (same content, paths `ExactUnbalanceEight/ExactUnbalanceEight/Main.lean#L79` vs `ExactUnbalanceEight/Main.lean#L79`).
- **Lexical scan of all 4,232 `.lean` files:** 48,819 declaration headers (35,458 `theorem`, 919 `lemma`, 11,336 `def`, …); **2,325 qualified theorem/lemma names** repeat across ≥2 problem directories, involving 46 records (1,674 same-file copies, 651 different-file versions); **3,378 qualified names of any kind** repeat across 49 records; **4,432 short theorem/lemma names** are shared. Generic names dominate: `main` in 137 projects, `statement_witness` in 78, `main_witness` in 34, `upper`/`lower` in 18/10. Most are copied support-library lemmas (e.g. `BCMP` library copies in 8–11 bcmp projects), not duplicated headline claims.
- **Caveat:** lexical parsing is line/namespace-heuristic and may overcount declarations in comments or miss multi-line names; documented headline counts are the reliable subset.

---

## 5. Families, independence, and “202 results”

### 5.1 Connected families (union of edges + shared sources + shared Lean)

Union-find yields **109 components**: 43 multi-record clusters covering **136 records**, and **66 singleton records**. Component size distribution: 66×1, 24×2, 10×3, 3×4, 2×5, 1×6, 1×7, 1×10, 1×13. Top families:

| Family | Size | Basis |
|---|---:|---|
| bcmp / chromatic-memory | 13 | K13 edge clique (78 edges, arXiv 2611.10136 cited by 10); shared BCMP support copies; 4 authors cover all 13 |
| moment / copositive / real-algebraic | 10 | shared arXiv 2411.06468 + up to 53 identical `RealAlgebraicEffective`/`AdiabaticPositivity` Lean files |
| harmonic-interval / Erdős 288 | 7 | K7 edge clique (21 edges, erdosproblems.com/288); supersession chain |
| exact-query gaps | 6 | K6 edge clique (15 edges, arXiv 1608.02374); full-PDF cosine 0.90–0.98; umbrella record contains gap-eight project |
| g1 stability / Zames–Falb | 5 | shared 2009.02468/2210.14992/2607.23599; 3 consolidations from withdrawn entries |
| path/tree cover reconfiguration | 5 | K5 edge clique (arXiv 2610.31261); companion tree upper bounds 6n^4 vs 18n^3 |
| evolution-dilation family | 4 | shared arXiv 2501.16314 |
| Chebyshev-center/SDP family | 4 | shared DOI 10.1007/978-3-031-66497-7_1 |
| switched-minimal realization family | 4 | shared DOI 10.1016/j.automatica.2023.111065 |
| harmonic-valence quadratic column | 3 | K3 edge clique (arXiv 2201.00788); copied Statement/Main files |
| tridisc/tetrablock/pentablock | 3 | K3 edge clique; tridisc strengthens tetrablock 4×4 to least 3×3 |
| orthonormal-bases extremal spark | 3 | K3 edge clique |
| triangular/two-paving | 3 | shared DOI 10.7153/oam-04-17 |

**PaperData edge graph:** 206 edges; **113 total connected components = 42 with ≥1 edge + 71 isolated**; 36 of the non-isolated components are complete cliques; 5 edges cross fields (`isoholonomic-exact-minimum`↔`isoholonomic-mixed-tightness`, `circulant-copositive-six-parrilo`↔`copositive-hierarchy-strictness`, `divisible-cptp-intrinsic-time`↔`weyl-divisible-not-generated`, `gaussian-ridge-approximation`↔`ridge-depth-separation`, `matrix-completion-threshold`↔`nuclear-bias-pairs`). Largest clique K13 = 78 edges (38%); K7 = 21 (10%); K6 = 15. “Related N” is a mechanical clique size, not evidence of pairwise substantive dependence.

### 5.2 Pairs/records that look like one project split across catalogue entries

- **Exact-query series (6 records):** one parameter (gap d=4..8) per record, plus `exact-query-all-gaps`; full-text cosine 0.90–0.98 and shared proof architecture. Distinct theorems, one program.
- **bcmp/chromatic-memory (13 records):** distinct games/states, same source paper and repeated BCMP definition/lemma libraries; 4 source authors are credited on all 13.
- **harmonic-interval (7 records):** Erdős 288 series; unit-fraction bound is explicitly replaced by second-floor; value-two-count embeds value-two project.
- **g1 stability (5 records):** g1-absolute (interval) → g1-stability (exact + odd + window); kalman gives period-three obstruction; two zames-falb records share statements.
- **path/tree covers (5 records):** same source 2610.31261; `tree-path-covers` (6n^4 upper, n² lower) and `tree-slides-not-quadratic` (18n^3 upper, cubic lower) are explicitly companion notes; both counted.
- **harmonic-valence (3 records):** `harmonic-valence-column-two` (≥3n), `wilmshurst-column-two-excess` (≥3n+2), and `harmonic-valence-quadratic-pencils` (sharp max + q=iz²/2 bound) share Statement/Main content; all three remain.
- **tridisc/tetrablock (3):** `tetrablock-parrott-four-by-four` (4×4 witness) and `tridisc-tetrablock-least-size-three` (3×3 witness, least size 3 for tetrablock, plus 4×4 tridisc theorem) both remain.
- **Other companions:** `five-point-fuglede`/`bipyramid-fuglede`; `partition-polytope-diameter`/`distances`; `seidel-volume-sampling`/`two-column-equality`/`volume-sampling-gap`; `qubit-mub-blocks`/`qubit-mub-incompatibility`; `switched-lyapunov-ratio`/`pieces`; `gaussian-line-coprime-mappings`/`quadratic-line-coprime-mappings`; `orthonormal-bases-*`.

**Verdict on independence.** 202 is a correct and exact count of catalogue records with distinct titles, statements, PDFs and results. It is **not** a count of 202 independent research projects or independent proof bases: under the broad relation graph it is 109 connected families (66 singleton records); 43 records share Lean files; 5 records share a prior record's Main/Statement-bearing project; 23 December's “18” includes 9 re-releases covering 13 withdrawn entries. Any productivity, corroboration, or “independent results” metric should use the family/duplicate-adjusted denominator and disclose the series structure.

---

## 6. Claim conflicts, supersessions and metadata consistency

### 6.1 Hard contradictions and constants

**No hard mathematical contradiction or conflicting constant was found** among related records or shared sources. Checked clusters and values:

| Topic | Records | Values / claims | Verdict |
|---|---|---|---|
| G1 stability | `g1-absolute-stability-interval`, `g1-stability-and-zames-falb`, `kalman-discrete-period-three`, two zames-falb records | 107/50 lower, 73/34 upper/exact, odd threshold 37/17, window N≥5, κ=2 multiplier exclusion | Consistent; later exact result refines interval; README links earlier bounds/obstruction |
| Harmonic intervals value 1 | `harmonic-interval-unit-fraction`, `harmonic-interval-second-floor` | O(√(log X/loglog X)) replaced by O(loglog X) | Consistent supersession; second-floor README:13 says Theorem 2 replaces bound; old record not marked superseded |
| Harmonic intervals value 2 | `harmonic-interval-value-two`, `harmonic-interval-value-two-count` | Fixed gcd finiteness → B+3loglogX+6 with no gcd restriction | Consistent stronger result; count record embeds earlier Lean project |
| Harmonic valence column | `harmonic-valence-column-two`, `wilmshurst-column-two-excess`, `harmonic-valence-quadratic-pencils` | ≥3n; ≥3n+2 for n≡2 mod 4; sharp max 3n/3n+2; q=iz²/2 gives ≥4n−3 odd / ≥4n−4 even | Consistent; new record sharpens and copies earlier Statements |
| Exact-query gaps | 6 records | max{n−k, k+d}−1 for d=4..8; every even d≥4 reduces to promise problems | Consistent; only README H1 overbroad (“every gap”) vs title/result even gaps |
| Tree slide bounds | `tree-path-covers`, `tree-slides-not-quadratic` | 6n⁴ upper + n² lower vs 18n³ upper + cubic lower | Consistent refinement; summary “subsequent cubic bounds” conflicts with release dates (cubic note dated earlier) |
| Tridisc/tetrablock | `pentablock-rational-dilation`, `tetrablock-parrott-four-by-four`, `tridisc-tetrablock-least-size-three` | 3×3 pentablock failure; 4×4 tetrablock witness; 3×3 tetrablock witness, least size 3 | Consistent; old record does not claim 4 is least |
| bcmp k-series | 12 bcmp + chromatic-memory | Parameter-indexed distinct k/s; shared BCMP definitions | Consistent; no conflicting shared symbol values |
| Source attribution | 37 shared arXiv + 5 shared DOI sources | README text author names | No cross-record attribution contradiction; 2 apparent disjoint author sets were extraction artifacts (co-mention/link association in `cited_author_mentions`) |

### 6.2 Superseded/overlapping records and cross-links

- **Explicit replacement:** `harmonic-interval-second-floor/README.md:13` says its Theorem 2 replaces the earlier O(√…) bound. Both `harmonic-interval-unit-fraction` and `harmonic-interval-second-floor` remain in the catalogue with no supersession label.
- **Refinement with links:** `g1-stability-and-zames-falb` links earlier bounds (`../g1-absolute-stability-interval/`, README:7) and period-three obstruction (`../kalman-discrete-period-three/`); `g1-absolute` links kalman and zames-falb-discrete (README:33). Good practice.
- **Refinement without links:** `harmonic-valence-quadratic-pencils` copies `Main`/`Statement` from `wilmshurst-column-two-excess` and `Statement` from `harmonic-valence-column-two`, but README:11 credits only “SOTA PROJECT” with no link or record id; both old records remain.
- **Embedding with credit:** `exact-query-all-gaps` contains all 25 files of `exact-query-unbalance-eight` and explicitly credits the earlier note at README:17,25 (also links a fixed commit `7ee92fc`); both records remain.
- **Companion/supersession without labels:** `tree-path-covers` summary (root README:276) says “links to the subsequent cubic bounds” though `tree-slides-not-quadratic` is dated 2026-12-04 and `tree-path-covers` 2026-12-11; `tridisc-tetrablock-least-size-three` strengthens `tetrablock-parrott-four-by-four`; `harmonic-valence` consolidation strengthens both current records; none has a supersedes/companion field.
- **Aborted/withdrawn consolidation mapping:** 13 records from `b520eda` withdrawn at `e18ec6c`; 5 restored same-path, 3 consolidated studies cover 8 withdrawn ids, and `tridisc-tetrablock-least-size-three` restructures the 13th. Old vs new Lean blobs are byte-identical/comment-only for restorations (e.g. g1: 73/73 old blobs shared across 3 withdrawn bundles; lundberg cap byte-identical; pair-orbit byte-identical). This is legitimate consolidation of prior standalone work, not duplication of a current record—but the public release log hides the 21 December event.

### 6.3 Title / heading / PDF / date / field discrepancies

- **Catalogue title vs README H1:** 177/202 exact normalized; 25 differ, mostly paraphrase (e.g. `tridisc-tetrablock-least-size-three` title “Minimal counterexamples…” vs H1 result sentence; `harmonic-interval-value-two` title vs H1 gcd clause). One substantive scope overstatement: `exact-query-all-gaps` H1 (`README.md:1`) says “at every gap”, while the record title, summary, and README:3 restrict new reductions to **even gaps d≥4**, with d=2,3,8 established separately.
- **PDF metadata titles:** 202/202 present; 115/202 equal catalogue title normalized, 87 differ; H1 vs PDF exact 125, ≥0.8 Jaccard 146, <0.5 27. Differences are paraphrases/order changes (e.g. `subsampled-gaussian-privacy` H1 “one crossing and the order of remove and add” vs PDF “Two conjectures on the privacy curves…”); no contradiction found. 2–10 pages per note; 807 pages total; 404 PDFs all unique SHA-256.
- **Dates / release:** date buckets 45/50/89/18 match README:11-14 and site releases exactly. But 45 records dated 2026-11-27 were first added in commit `dc2042a` on 2026-12-02 (repository history starts 2 Dec); 5 records dated 2026-12-23 were first added 21 Dec, withdrawn, re-added. The 21 December row (`| 21 December 2026 | 13 | 197 |`) was deleted in `e18ec6c` and is absent from README and site release array. 23 Dec composition: 9 genuinely new + 9 re-releases covering 13 withdrawn entries; the `18` bucket is arithmetically true, novelty implied by “published” is not.
- **Field classification:** TF-IDF nearest-centroid on title+summary puts 52/202 records closer to another field centroid than their own, max margin 0.049; all are short-text boundary topics (e.g. `adversarial-estimation-radius` Control↔Optimal recovery; `copositive-hierarchy-strictness` Moment problems↔Polynomials). The 5 cross-field edges are coherent bridges. **No clear misfielded record found**; do not reassign on these heuristics.
- **Numeric summary vs README:** only 4 records have summary numeric tokens absent verbatim from README (`9/2048`, `2/3`, `1/3`, `1/3`); all are LaTeX fraction-formatting differences; no numeric drift.

### 6.4 Cross-references

**6 unique record-to-record links (7 link instances), all targets exist and claims match:**

| Source | Target | Location | Context |
|---|---|---|---|
| `g1-stability-and-zames-falb` | `g1-absolute-stability-interval` | README:7 | “closes the gap in the earlier bounds” — target proves interval 107/50–73/34 |
| `g1-stability-and-zames-falb` | `kalman-discrete-period-three` | README:7 | “meets the period-three obstruction” — target proves threshold 73/34 |
| `g1-absolute-stability-interval` | `kalman-discrete-period-three` | README:33 | “earlier period-three construction supplies the upper bound” |
| `g1-absolute-stability-interval` | `zames-falb-discrete-no-multiplier` | README:33 | multiplier exclusion at κ=2 |
| `exact-query-all-gaps` | `exact-query-unbalance-eight` | README:17,25 (2 instances) | earlier note proves d=8 theorem; reproduced Theorem 3 |
| `bordered-horn-copositive-six-parrilo` | `circulant-copositive-six-parrilo` | README:9 | “circulant case” different family, level-two certificate |

No relative `../<id>/` link is broken. The larger omission is *missing* links from consolidated/overlapping records listed in §6.2.

---

## 7. Cross-source consistency matrix

Legend: **C** consistent, **P** partial, **I** inconsistent, **?** not directly supported, **N/A** not applicable. Ratings set before populating from the listed artifacts.

| Claim | Site JS / data | Root README | Problem READMEs | Git / source clone | PDF metadata/text | Verdict |
|---|---|---|---|---|---|---|
| 202 distinct records, 10 fields | C (requests/results.js == records.json) | C (202 entries) | C (202 dirs) | C | C (404 PDFs) | **C** |
| 202 independent standalone Lean projects | ? | P (“independent”; projects standalone) | P | **P/I** (nested/copied files) | N/A | **P/I** |
| No duplicate records/PDFs | C | C | C | C (unique blobs) | C (unique sha) | **C** |
| 18 results “published” 23 Dec | C (bucket) | C (bucket) | C (dated) | **P** (9 new + 9 re-releases covering 13 withdrawn) | N/A | **P** |
| 21 Dec release/withdrawal disclosed | **I** (absent) | **I** (row deleted) | N/A | C (commits b520eda/e18ec6c) | N/A | **I** |
| “Lean checked” / workflow builds every project | P (about.html:56) | P (README:3,460) | P | **P** (12 direct, 197 reused, 1 cancelled root) | N/A | **P** |
| Summary/result faithful to README | C | C | C | C | P (87 title diffs, no contradictions) | **C/P** |
| 169 names / 368 assignments | C | C | P (132 credited; 70 uncredited) | C | N/A | **C** (with coverage gap) |
| Related graph substantive | P | — | P | — | N/A | **P** (clique-dominated) |

**Cross-source pass details:** site `results.js` records equal `data/records.json` with 0 title/summary/date/field mismatches; `data/catalogue.json` records equal site records. Root README has 202 entries, 0 title mismatches, 202/202 summaries verbatim. 166/202 READMEs have `## Result`; all 166 equal `papers.result` byte-for-byte. 176/202 `papers.result` strings occur verbatim somewhere in the README; the 26 others are editorial condensations. All 202 `papers.idea` strings are verbatim; 169/202 `papers.question` strings are verbatim (33 paraphrases). Sitemap has 207 URLs = 5 static + 202 research ids, exact set match, 0 duplicates. Invitation page shows 169 names; after excluding the page header item, all 169 names and their count suffixes match the 368 evidence assignments (132 distinct records). No site-vs-data text contradiction was found beyond the release-log/CI issues.

---

## 8. Findings

| ID | Finding | Severity | Confidence |
|---|---|---|---|
| **XR-01** | No literal duplicate records, PDFs, READMEs or Result texts; 202 unique ids/titles/summaries/readmes and 404 unique PDF hashes | info | high |
| **XR-02** | Near-duplicate similarity is concentrated in templated series; exact-query gaps 4–8 have 0.90–0.98 full-text cosine and 0.93 summary Jaccard, all same field/family | info | high |
| **XR-03** | 23 Dec “18 results” = 9 new + 9 re-releases covering 13 withdrawn entries (5 restorations, 3 consolidations of 8, 1 restructured); 21 Dec publication/withdrawal omitted from public log | medium | high |
| **XR-04** | 202 records are not 202 independent Lean projects: 181 duplicate hash groups/436 files, 43 records sharing files, 14 Statement/Main pairs, 5 records embedding a prior project, 3 repeated headline declarations | medium | high |
| **XR-05** | 202 records collapse to 109 connected families under shared source/edge/Lean relations (43 multi clusters/136 records, 66 singletons); 37 shared arXiv clusters/84 records; 106 records share a source URL; author concentration 4 names ×13 records | low | high |
| **XR-06** | Superseded/companion records remain at equal standing; consolidated record lacks cross-links to existing overlapping records; minor chronology wording issue | low | high |
| **XR-07** | Minor title/H1 (25), PDF metadata (87), release-date provenance (45 Nov 27→Dec 2; 5 Dec 23←Dec 21), malformed DOI (5 values/4 records) inconsistencies; no field misclassification or numeric drift found | low | high |
| **XR-08** | Cross-source text/catalogue/sitemap/invitation consistency passes: 202/202 site==data, 166/166 Result sections, 202/202 ideas, 169 names/368 assignments, sitemap 207=202+5; 0 broken cross-record links | info | high |
| **XR-09** | Lean/CI verification evidence partial at pinned commit: 12 direct pinned job successes, 197 ancestor-reused, 1 root only cancelled; latest run cancelled; static scan otherwise clean; no proof falsity claimed | medium | high |

### Finding details and evidence

**XR-01 (pass).** 202 unique ids, normalized titles and summaries; 202 unique README SHA-256; 404 unique PDF SHA-256; 0 exact duplicate `Result` sections; 4,232 `.lean` files with 3,977 unique hashes. Evidence: `data/records.json`, `git ls-tree -r HEAD`, `data/catalogue_integrity.json#CI-09`.

**XR-02 (characterized).** 6 title pairs >0.75 Jaccard; 3 summary pairs >0.75; 26 README cosine >0.75; 73 full-PDF cosine >0.75 (16 >0.9); all same field and accounted for by series families. Exact-query gap records are the densest cluster; harmonic-valence, bcmp, harmonic-interval, gaussian/quadratic, tree, switched, orthonormal, partition pairs follow. Full lists in `data/cross_result_audit.json#near_duplicate_pairs`. Source evidence: `data/records.json`, 202 research PDFs via `pdftotext`, `data/papers.json`.

**XR-03 (warn).** The 18 records dated 2026-12-23 comprise 9 genuinely new (`binary-rota-basis-ranks-four-five`, `depolarizing-threshold-bracket`, `exact-query-all-gaps`, `hadwiger-matching-reduction-plane-seven`, `hamiltonian-cayley-p-times-two`, `lieb-thirring-sum-three`, `mub-ten-six-parity-classes`, `thrackle-pattern-laws-even-eight`, `zaremba-bound-five-powers-of-seven`) and 9 re-releases covering the 13 withdrawn 2026-12-21 ids: 5 same-path restorations (`borcea-one-variance-degree-four`, `bordered-horn-copositive-six-parrilo`, `casas-alvero-support-f1`, `harmonic-interval-value-two-count`, `ppt-squared-four-cptp-bridge`), 3 consolidations (`g1-stability-and-zames-falb` ← `g1-absolute-stability-exact` + `g1-odd-zames-falb-threshold` + `g1-window-hierarchy-reaches-margin`; `harmonic-valence-quadratic-pencils` ← `column-two-pencil-separated-regime` + `lundberg-family-column-two-cap`; `pair-mortality-rational-parameters` ← `pair-mortality-finitely-many-bases` + `pair-mortality-orbit-padic-trap`), and 1 restructured `tridisc-tetrablock-least-size-three` ← `symmetrized-tridisc-parrott-four-by-four`. Old/new Lean blobs are identical or comment-only for restorations; consolidated roots copy old blobs. The 21 Dec row is deleted from README and site releases (`e18ec6c`), though preserved in git history. Evidence: git commits `b520eda`, `e18ec6c`, `00d8007`, `fa9259a`; source README:7-16; `data/source_manifest.json#publication`; `audits/github-history-and-ci.md` §1.3–1.4.

**XR-04 (warn).** 177 cross-problem identical `.lean` hash groups / 428 files; 4 within-problem groups / 8 files; total 181/436; 43 records share at least one Lean file; 88 record pairs; 14 pairs share Statement/Main content (11 both sides); five records embed a prior record's Main/Statement-bearing project: exact-query-all-gaps (25/25), qubit-mub-blocks (21/25), g1-stability-and-zames-falb (18/30), harmonic-interval-value-two-count (9/9), seidel-volume-sampling (7/15). Documented headline declarations: 3 repeated names; lexical scan 2,325 qualified theorem duplicates across 46 records, 4,432 shared short names. CI's own `duplicate_inputs` identifies exact-query-all-gaps/ExactUnbalanceEight = exact-query-unbalance-eight/lean. Evidence: source `git ls-tree -r HEAD`; `data/papers.json#papers.*.declarations`; `data/lean_static_audit.json#ci.summary.duplicate_inputs`; problem paths cited in §4.2.

**XR-05 (characterized).** Union graph: 109 components (43 multi / 136 records; 66 singletons); size distribution 66×1, 24×2, 10×3, 3×4, 2×5, 1×6, 1×7, 1×10, 1×13. Paper graph: 206 edges, 113 total components (42 with edges, 36 cliques, 71 isolated), 5 cross-field edges. Sources: 195 arXiv base ids, 37 shared clusters/84 records, top 2611.10136 (10), 1608.02374 (6), 2303.10935 (6), 2610.31261 (5); 5 shared DOI clusters/13 records; 106 records share an external URL. Authors: 169 names, 368 assignments, 132 credited, 70 uncredited; top 4 each 13, top 10 87/368. Evidence: `data/papers.json`; `data/records.json`; `data/catalogue.json#authors`.

**XR-06 (warn).** See §6.2. Explicit replacement text `harmonic-interval-second-floor/README.md:13` vs half-open supersession; g1 links good; harmonic-valence copied `Main`/`Statement` without linking; exact-query credits earlier note; tree-path summary (`README.md:276`) calls cubic bounds “subsequent” although cubic note date 2026-12-04 precedes 2026-12-11; tridisc strengthens tetrablock 4×4 witness to least 3×3 without supersession field. No mathematical contradiction.

**XR-07 (warn).** 177/202 title==H1 normalized; 25 differ; `exact-query-all-gaps` H1 (`README.md:1`) says every gap vs even gaps (`README.md:3`). PDF metadata title differs from catalogue title for 87/202; H1/PDF <0.5 for 27; all paraphrases. 45 records dated 2026-11-27 first committed 2026-12-02; 5 dated 2026-12-23 first added 2026-12-21 and withdrawn/readded. 5 malformed DOI values in 4 records (`lieb-thirring-sum-three`, `thrackle-pattern-laws-even-eight`, `depolarizing-threshold-bracket` ×2, `odd-coefficient-lehmer-constant`). No clear field misclassification. Evidence: `data/records.json`; `data/citation_verification.json`; source READMEs and PDFs.

**XR-08 (pass).** Full cross-source reconciliation results in §7; 4 summary numeric tokens absent from README resolved as LaTeX fractions; no broken links.

**XR-09 (warn).** `data/lean_static_audit.json#ci`: 15 runs, 210 roots; `direct_pinned_success` 12, `reuse_ancestor_direct` 191, `reuse_recovered_00d8007` 6, `pinned_attempt_cancelled` 1. The cancelled root is `problems/exact-query-all-gaps/lean/ExactGapFamilyTwo` (group 1 cancelled; log shows `ExactGapFamilyTwo.BasePackG5` built in 5,096 s then `BaseH4` started and job cancelled at 08:28:57Z); `no_full_success` contains only that root. Run `51438228280` at HEAD concluded cancelled overall; last success `e18ec6c` built zero; last success with builds `e7d8a14` built 27. README badge “Lean checked” (`README.md:3`), `about.html:56` “builds every project”, and `exact-query-all-gaps/README.md:49` “Lean proves every numbered statement” are not uniformly demonstrated at HEAD. Static scan clean: 0 code sorry/admit/axiom/native_decide; all 210 toolchain `leanprover/lean4:v4.33.1`; single Mathlib rev `0df444a360eaa60ab8c11dca51a86af692955474`; 1,270/1,270 README declaration links resolve. This does not assert any proof is false. Evidence: `data/lean_static_audit.json#ci.*`, `audits/lean-verification.md`, `audits/github-history-and-ci.md`.

---

## 9. Method application log

1. **`critical_review.logical_coherence_review`** — Applied to release arithmetic, hidden premises of “Date/Results published”, supersession chains, cross-record claims. Observations: 45+50+89+18=202 valid; hidden premise “records dated D were newly published on D” fails for 23 Dec (9 new + 9 re-releases covering 13 withdrawn); superseded bounds are monotone, not contradictory. Inference: public release narrative is coherent only as an in-collection snapshot; consolidated/superseded records need explicit markers. Limits: publisher intent unknown. Next check: confirm release-label semantics.
2. **`critical_review.claim_evidence_audit`** — Applied to every numeric/identity/cross-source claim. Each count bound to primary artifacts (git blobs, site JS, READMEs, PDFs, CI snapshot). Evidence strongly supports text/count claims; weaker for “202 independent” and “Lean checked” at HEAD. Limits: heuristic similarity not proof of independence; no kernel builds. Next check: per-root verification status and statement-level duplicate comparison.
3. **`critical_review.statistical_validity_review`** — Applied to similarity thresholds, complete-universe counts and denominators. No sampling/p-values; metrics are descriptive over all 202 records. Observations: exact uniqueness 202; 109 connected clusters under broad relation; automation over full corpus; sensitivity at 0.60/0.80 reported. Limits: 0.75 threshold is conventional; extraction noise. Next check: predefine independence grouping rules if used as a formal KPI.
4. **`osint_integrity.cross_source_corroboration`** — Applied to site JS/data/README/PDF/invitation/sitemap vs source clone and CI receipts. Observations: text/data agree exactly where compared; release-log and CI badge are the two assertions not corroborated by underlying artifacts (withdrawal omitted; one root unbuilt). Inference: hold “18 new” and “all 202 Lean checked” as qualified claims. Limits: snapshot/read-only; no live re-fetch. Next check: reconcile release log and ExactGapFamilyTwo job.
5. **`osint_integrity.dataset_provenance_audit`** — Applied to README→papers.js→results.js→catalogue chain, git history and consolidation mapping. Observations: 202↔202 bijection; 4,232 Lean/404 PDF/210 roots; 13 withdrawn → 9 returned entries; 181 duplicate hash groups; no repo license. Inference: strong text/count provenance, weak independence and reuse-rights provenance; consolidations are legitimate combinations, not duplicate publications, but withdrawal is hidden from public log. Limits: no license/build hashes; private editorial process unknown. Next check: publish license and release/withdrawal log; add supersession metadata.
6. **`research_methods.structured_literature_synthesis`** — Applied to deduplicate sources and cluster records by shared source/Lean/edges. Observations: 37 arXiv clusters/84 records, 5 DOI clusters/13, 4 other URL clusters, 43 multi-record families, 106 records share a source; exact-query cluster densest. Inference: 202 records should not be treated as independent corroboration; series are parameterized programs. Limits: source sharing ≠ theorem dependence; support copies ≠ claim duplication. Next check: manual synthesis of each multi-record family for claim independence.
7. **`research_methods.evidence_grading`** — Applied to artifact quality/relevance: high for git blobs, site data, READMEs/PDFs; medium for CI snapshot and lexical Lean scan; low for intent/similarity-only inference. Composite: high confidence in counts/provenance issues; medium in independence interpretation; no proof-falsity claims. Limits: grade judgments; license/build receipts absent. Next check: fill gaps and re-grade.
8. **`sat.network_analysis`** — Applied to paperData edges, shared-source graph, shared-Lean graph, author-evidence bipartite graph. Observations: 206 edges; 113 total components (42 with edges, 36 cliques, 71 isolated); K13/K7/K6 clique hubs; union graph 109 components/43 multi/66 singleton; no between-family brokers; top author degree 13 (4 names). Inference: graph structure is clique/series-driven, not pairwise intellectual dependence. Limits: edge semantics curated; 23 edges with null URL; prefix families may not be edges. Next check: label relation types and resolve null-URL edges.
9. **`sat.analytic_matrices`** — Populated claim × evidence and family × duplication matrices with fixed legend (C/P/I/?/N/A) before assembly. Pattern: most cross-source cells C; P/I concentrated in release disclosure, CI coverage, nested Lean projects, superseded records; blanks (license, build logs) recorded as gaps. Inference: packaging/provenance inflation rather than mathematical fabrication. Limits: rating thresholds analyst-set; proof truth out of scope. Next check: fill blank cells and re-rate after fixes.

---

## 10. Limitations

- Similarity metrics are heuristic; high similarity in templated series is not proof of duplicate publication or misconduct, and low similarity does not prove independence.
- No Lean kernel builds were run; Lean/CI findings rely on `data/lean_static_audit.json` and supplied CI receipts. Proof truth is out of scope.
- Lexical declaration counts use a line/namespace heuristic (comments/strings may cause small overcounts); documented headline declarations (1,267) are the reliable subset.
- PDF title/text similarity depends on `pdfinfo`/`pdftotext` extraction; exact SHA-256 hashes cover all 404 PDFs.
- Field classification uses title+summary TF-IDF centroids and manual inspection; fields are broad and overlap; no reassignment is asserted.
- CI coverage and coverage dispositions are from the supplied snapshot; live GitHub state may differ. Other audit lanes' files in `audits/` were read only and may be updated independently.
- No statement-level proof equivalence was attempted beyond exact hashes, documented declaration names, and README/result text comparisons.

## 11. Next checks

1. Adopt a catalogue policy for consolidated/companion records: add `supersedes`/`consolidates` metadata or merge entries; link `harmonic-valence-quadratic-pencils` to `harmonic-valence-column-two` and `wilmshurst-column-two-excess`; mark `harmonic-interval-unit-fraction` as replaced by `harmonic-interval-second-floor`.
2. Restore the 21 December publication/withdrawal row to the public log (or explain its omission), distinguish 9 new vs 9 re-releases in the 23 December release, and explain the 27 Nov/2 Dec git date gap for 45 records.
3. Resolve CI coverage for `problems/exact-query-all-gaps/lean/ExactGapFamilyTwo` (complete the cancelled job or publish partial build evidence) and add per-root verification status instead of a single “Lean checked” badge.
4. Reduce copy-paste dependence: deduplicate support libraries via shared Lake dependencies or a canonical upstream project; monitor the 181 duplicate hash groups and 3 repeated headline declarations for drift.
5. Normalize `external_citations.dois` (strip markdown suffix and `.pdf`), add a title/H1 consistency check, and reconcile the `exact-query-all-gaps` H1 “every gap” wording with the even-gap scope.
6. If independence claims are made, perform statement-level comparison for the 14 Statement/Main pairs and the 12 shared-declaration pairs, and consider reporting 109 connected research families (or an explicitly defined grouping) alongside the record count.

## 12. Reproducibility notes

- All metrics were computed read-only with ad-hoc Python over `data/records.json`, `data/papers.json`, `sources/site/*`, `data/lean_static_audit.json`, `data/source_manifest.json`, the source clone's git tree, and 202 PDFs extracted to temporary directories. No repository files other than `data/cross_result_audit.json` and this report were written; no repository gates, formatters, commits, or builds were run.
- Exact counts can be re-derived from the listed inputs: `git ls-tree -r HEAD` blob SHA-256 equality for Lean/PDF/README uniqueness; normalized token sets for title/summary Jaccard; TF-IDF cosine over prose tokens for READMEs; `pdftotext` full text for PDFs; union-find over `data/papers.json` edges + shared normalized arXiv/DOI/URL sets + shared Lean hashes; direct JSON equality for site/data/root-README checks; invitation HTML `<li>` name/count parsing; `data/lean_static_audit.json#ci` for coverage.
- The machine-readable mirror `data/cross_result_audit.json` contains the full lists of >0.75 title/summary/README/PDF pairs, the 14 nested Statement/Main pairs, families, cross-references, metrics, finding evidence refs, method log, and analytic matrices.
