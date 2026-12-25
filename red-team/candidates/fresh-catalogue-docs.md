# Fresh catalogue/docs deep-dive — candidates

**Area:** `catalogue-docs` · **Repository:** `continuable-intelligence/continuable-intelligence-mathematical-results` at `fa9259a13ae1a2f902e2bbe50e4909ff180f4154` (fresh read-only clone `/Volumes/GitVault/Local/tmp/sota-live`, clean) · **Date:** 2026-12-25 UTC
**JSON mirror:** `red-team/candidates/fresh-catalogue-docs.json` (13 candidates)

## BLUF

The catalogue data layer is internally consistent: 202/202 root-README entries match `data/catalogue.json` and `results.js` titles/summaries/fields; 166/166 `## Result` sections match `papers.result` byte-for-byte; all 2,094 internal record-README links and 40 Lean-note links exist; 28,693 math expressions parse cleanly with the live KaTeX 0.16.22 asset; and the sitemap is exact (207 = 5 static + 202 research ids). The actionable defects are in **release-history transparency, build recipes, PDF metadata/attribution, self-attribution hedges, and a small set of scope/summary/credit gaps**:

1. **Missing withdrawal + replacement arithmetic (DS-01).** The public log hides the 21 December 2026 publication (13 results) and its withdrawal 5h36m later. The 23 December "18 results" = 9 unrelated new + 9 restorations/consolidations covering all 13 withdrawn entries; 8 withdrawn URLs 404. Arithmetic is correct, composition is opaque.
2. **Backdated first release (DS-02).** 45 records dated 27 November 2026 were all first committed 2 December 2026 (repo created 2 Dec); no public support for 27 Nov.
3. **44 records omit `lake exe cache get` (DS-03)** in both record READMEs and site `papers.js` commands, including `token-sliding-distances`, whose root-README example includes it.
4. **Synthetic PDF dates (DS-04).** 139 notes + 6 guides carry CreationDate=ModDate `Mon Nov 24 08:00:00 2025 PST` (a year before the repo); 45 notes carry `Thu Nov 26 16:00:00 2026 PST`; only 18 notes have real-like timestamps. Fresh `pdfinfo` corrects prior SE-11's year for the 45 notes (2026, not 2025).
5. **Placeholder authorship (DS-05).** "SOTA PROJECT" is the README byline, citation instruction, Author metadata and page-1 byline for all 202 notes; 18 guides carry it, 184 have no Author; 128 Lean READMEs repeat it; project names also split among Continuable Intelligence / SOTA RESEARCH / SOTA PROJECT.
6. **Dropped self-attribution on re-publication (DS-07/08).** Seven re-published entries dropped "precise form/stated by us" (or "we settle/answer") caveats present in withdrawn versions; separately, 68/76 summaries drop the hedge that remains in the README.
7. **Scope overstatement (DS-09).** `binary-rota-basis-ranks-four-five` summary says two occupancy conditions "suffice to settle ... the binary rank-five case", but those are unproved `def ... : Prop` assumptions (`DoublyOccupiedStatement`, `SinglyOccupiedStatement`; `NoFullFlatStatement` is "the one open formula"). `exact-query-all-gaps` H1/PDF says "at every gap" while the record title/result covers even-gap reductions plus d=8/d=2 cases.
8. **Partial summaries (DS-10), missing credits (DS-11), title divergence (DS-06), mirror link (DS-12), formal-notes convention (DS-13).**

## Corrections/refinements to prior audit evidence

- **SE-11 timestamps:** prior wording gave the 45 notes dated 27 Nov as "Thu Nov 26 16:xx **2025**"; fresh `pdfinfo` shows `Thu Nov 26 16:00:00 2026 PST`. The 139 notes dated 2025-11-24 remain 2025.
- **SF-04/GH-06 re-publication drops:** prior reports said four records; diffing all 13 withdrawn `b520eda` READMEs against current `fa9259a` finds seven rewritten entries with dropped ownership/precise-form wording (5 explicit "precise form/stated by us" + `borcea` "We settle" + `bordered-horn` "We answer").
- **CI-04 uncredited records:** prior said 49 uncredited records cite arXiv; fresh `records.json` link-kind check finds **52** (70 records have no credited author). Separately, 12 author-index assignments across 6 records are not named in their record README (DS-11).
- **Title counts:** normalization-dependent; our NFKD-ASCII/punctuation-folded count is 25 catalogue-vs-H1, 91 catalogue-vs-PDF-title, 17 three-way distinct (prior XR-07 used a different normalizer).

## Candidates

| ID | Severity | Category | Title | Submit-ready |
|---|---|---|---|---|
| FRESH-CATALOGUE-DOCS-01 | medium | release-history | Publication log omits the withdrawn 21 December release and presents replacements as 18 new results | yes |
| FRESH-CATALOGUE-DOCS-02 | minor | release-history | 27 November 2026 release date predates the public repository by five days | yes |
| FRESH-CATALOGUE-DOCS-03 | medium | docs | 44 record READMEs and site commands omit the required lake exe cache get build step | yes |
| FRESH-CATALOGUE-DOCS-04 | medium | metadata | Note PDF metadata timestamps are synthetic and 139 notes/6 guides are dated 24 November 2025 | yes |
| FRESH-CATALOGUE-DOCS-05 | medium | attribution | Replace placeholder "SOTA PROJECT" author attribution across README, citation instructions, PDF metadata and formalization notes | yes |
| FRESH-CATALOGUE-DOCS-06 | minor | metadata | Record titles diverge across catalogue, README H1 and PDF metadata for 25/91 records; define one canonical title | yes |
| FRESH-CATALOGUE-DOCS-07 | medium | attribution | Re-published records dropped ownership/"precise form" caveats present in the withdrawn 21 December versions | yes |
| FRESH-CATALOGUE-DOCS-08 | medium | attribution | Root/site summaries drop the "stated by us"/"precise form" hedge in 68 of 76 records where the README states it | yes |
| FRESH-CATALOGUE-DOCS-09 | medium | statement-fidelity | Public summaries overstate scope: binary rank-five case treated as settled via unproved statements; exact-query H1 says "every gap" | yes |
| FRESH-CATALOGUE-DOCS-10 | minor | docs | Catalogue summaries omit major stated theorems in 11 records (partial summaries) | yes |
| FRESH-CATALOGUE-DOCS-11 | medium | attribution | README question attributions omit authors credited by the note PDFs and 169-name author index | yes |
| FRESH-CATALOGUE-DOCS-12 | minor | site | Root README links the website through the web.app mirror instead of the canonical sotaresearch.org origin | yes |
| FRESH-CATALOGUE-DOCS-13 | minor | verification | Formalization notes are non-uniform: 45/202 records have no Statement.lean, 6 lean READMEs omit literature notes, 2 multi-root projects lack local notes | no |

## Detail and evidence (fresh probes)

### DS-01 — omitted 21 Dec withdrawal / 18-result composition (medium)
`README.md:11-14` and `about.html:43-46` show 27 Nov 45, 4 Dec 50, 11 Dec 89, 23 Dec 18 = 202, with no 21 Dec row. Git:
- `b520eda` (2026-12-21T13:56:17-08:00) adds 13 dirs: `borcea-one-variance-degree-four`, `bordered-horn-copositive-six-parrilo`, `casas-alvero-support-f1`, `column-two-pencil-separated-regime`, `g1-absolute-stability-exact`, `g1-odd-zames-falb-threshold`, `g1-window-hierarchy-reaches-margin`, `harmonic-interval-value-two-count`, `lundberg-family-column-two-cap`, `pair-mortality-finitely-many-bases`, `pair-mortality-orbit-padic-trap`, `ppt-squared-four-cptp-bridge`, `symmetrized-tridisc-parrott-four-by-four`.
- `e18ec6c` (2026-12-21T19:32:39-08:00) deletes exactly those 13.
- `00d8007` (2026-12-23) adds 10 dirs (9 unrelated new + `tridisc-tetrablock-least-size-three`, which restructures `symmetrized-tridisc-parrott-four-by-four`).
- `fa9259a` (2026-12-23) adds 8 dirs: 5 same-id restorations + 3 new consolidated ids (`g1-stability-and-zames-falb`, `harmonic-valence-quadratic-pencils`, `pair-mortality-rational-parameters`).
Thus 23 Dec "18" = 9 unrelated new + 9 entries covering all 13 withdrawn ids. The 8 absent withdrawn URLs return 404 live (checked all 8). The arithmetic 45+50+89+18=202 is right; the defect is hidden retraction and unexplained replacement.

### DS-02 — 27 Nov predates repository (minor)
45/45 records dated 2026-11-27 have `publication_history.first_added_date=2026-12-02` and commit `dc2042a` (2026-12-02T14:01:36-08:00, initial commit). Repo metadata `created_at=2026-12-02T22:11:43Z`. No public artifact on 27 Nov.

### DS-03 — missing cache-get (medium)
Root `README.md:464-471` gives clone → `cd .../token-sliding-distances/lean` → `lake exe cache get` → `lake build` and says run the same for any result. `grep -L 'cache get' problems/*/README.md` returns 44: 36 `## Check the proof` records + 8 `## Build` records (`three-position-memory`, `token-sliding-distances`, `two-moves-on-bipartite-polytopes`, `vertex-cover-reconfiguration-kernel`, `vicinal-prefix-counting`, `volume-sampling-gap`, `wigner-dilation-bounds`, `word-hankel-rank-one`). The same 44 `papers.js` `command` fields omit `cache get`; 158 include it. Lean package READMEs for some of the 44 explicitly say `lake exe cache get` "can download available precompiled Mathlib files".

### DS-04 — synthetic PDF timestamps (medium)
`pdfinfo` across 202 notes + 202 guides:
- 139 notes = all 50 dated 2026-12-04 and all 89 dated 2026-12-11: CreationDate=ModDate `Mon Nov 24 08:00:00 2025 PST`.
- 45 notes = all dated 2026-11-27: `Thu Nov 26 16:00:00 2026 PST`.
- 18 notes = 2026-12-23: real-like Dec 22–23 2026 times.
- 6 guides also `2025-11-24 08:00:00`: `balanced-nyman-positive-gain`, `exact-query-unbalance-five`, `harmonic-interval-region`, `harmonic-interval-second-floor`, `quadratic-line-coprime-mappings`, `tree-path-covers`.
All 202 notes have CreationDate=ModDate. 2025-11-24 predates the repo/publication by a year. Fresh probe corrects prior SE-11's "Nov 26 2025" for the 45 notes (it is 2026).

### DS-05 — SOTA PROJECT placeholder (medium)
`README.md:5` `**SOTA PROJECT**`; `README.md:475` "Cite the research note by SOTA PROJECT under its title..."; `problems/balanced-nyman-positive-gain/README.md:44` ("earlier unpublished work by SOTA PROJECT"); `problems/g1-stability-and-zames-falb/README.md:27` (byline inside Formal verification); `problems/harmonic-valence-quadratic-pencils/README.md:11` ("due to SOTA PROJECT"). PDFs: 202/202 note Author=`SOTA PROJECT`, 202/202 visible page-1 byline; 18/202 guides Author=`SOTA PROJECT` (list in JSON), 184/202 no Author, 17/202 visible byline. 128 `problems/*/lean/README.md` mention SOTA PROJECT. Site wordmark SOTA RESEARCH / body "Continuable Intelligence" / "Cite the paper by SOTA PROJECT"; README H1 "Continuable Intelligence: Mathematical Results". No defined collective/legal author or contact for citation.

### DS-06 — title divergence (minor)
NFKD-ASCII normalized comparison: catalogue title vs README H1 differs in 25/202; catalogue vs note PDF metadata Title in 91/202; H1 vs PDF in 83/202; all three differ in 17. Complete ID lists are embedded in JSON affected. Substantive examples: `depolarizing-threshold-bracket` (catalogue "Limits of zero-capacity certificates..." vs H1/PDF "The qubit depolarizing threshold... bracket 8/100 ≤ p_th ≤ 1/4"), `tridisc-tetrablock-least-size-three`, `zaremba-bound-five-powers-of-seven`, `harmonic-valence-column-two`, `odd-coefficient-lehmer-constant`, `circulant-copositive-six-parrilo`. README:475 cites "under its title" without defining canonical title. Prior XR-07 counts differ slightly by normalizer.

### DS-07 — re-published self-attribution dropped (medium)
Commit `b520eda` (withdrawn) vs current:
- `casas-alvero-support-f1` old L3: "We prove, in a precise form that we state..." → current L3 "The Casas–Alvero conjecture asks..."
- `harmonic-interval-value-two-count` old L3: "We prove, in a precise form that we state, two theorems..." → current L3 "Erdős and Graham asked..."
- `ppt-squared-four-cptp-bridge` old L3: "We prove, in a precise form that we state..." → current L3 "The PPT squared question for pairs..."
- `g1-absolute-stability-exact` old L3: "We prove a precise form, stated by us..." → `g1-stability-and-zames-falb` current L3 "How steep can a static nonlinearity be..."
- `pair-mortality-finitely-many-bases` old L3: "We prove, in a precise form that we state..." → `pair-mortality-rational-parameters` current L3 "Fix a rational 2×2 matrix H..."
- `borcea-one-variance-degree-four` old L3 "We settle the case..." → current L3 "How far can a zero..." (reframed).
- `bordered-horn-copositive-six-parrilo` old L3 "We answer ... in the affirmative..." → current L3 "Laurent and Vargas ... ask..."
Prior GH-06/SF-04 reported 4; fresh diff finds 7 (5 explicit "precise form/stated by us", 2 reframings).

### DS-08 — summary layer drops hedge in 68/76 (medium)
76 records have "precise form"/"stated by us" in README (76/66 phrase files); only 8 summaries retain it: `kuramoto-four-cluster-saddle`, `qutrit-superactivation-certificate`, `aliquot-smooth-totients`, `b3-lower-limit`, `chowla-cosine-doubling`, `harmonic-interval-comparable`, `harmonic-interval-connected`, `totient-pair-omega`. The other 68 are listed in JSON. Example: `almost-periodic-cesaro/README.md:3` "We prove a precise form, stated by us, of the question when..." vs root summary at `README.md:45` flat result. Prior CR-12/SF-04 overlap.

### DS-09 — scope wording (medium)
- `README.md:261-262` summary for binary-rota: "Two conditions on the occupancy of codimension-two flats suffice to settle the remaining frames and hence the binary rank-five case." `problems/binary-rota-basis-ranks-four-five/README.md:3` says "reduce binary rank five to two statements"; `:36` Theorem 6 conditional; Lean `RotaBinary/OccupancySplit.lean:41,50` define unproved `def DoublyOccupiedStatement : Prop` and `def SinglyOccupiedStatement : Prop`; `RotaBinary/FullFlat.lean:13` says `NoFullFlatStatement` "is the one open formula of the step" (defined line 43; theorem at line 49 takes it as hypothesis). No proof of the two occupancy defs exists.
- `problems/exact-query-all-gaps/README.md:1` H1/PDF title: "Toward the exact quantum query complexity of EXACT at every gap: laws of the recursion..." vs root catalogue title `README.md:326` "Finite reductions for exact quantum queries at even Hamming-weight gaps"; Result Theorem 2 gives lower bound for all gaps, Theorem 3 d=8, Theorem 14 k=2, no all-gap resolution.

### DS-10 — 11 partial summaries (minor)
166/166 Result-bearing READMEs equal `papers.result` exactly; the issue is summary omission. The 11 affected (complete list) with omitted main theorem:
- `lieb-thirring-sum-three`: omits Theorem 1 (KI(N) ⇒ Σ(V) ≤ L∫V^{5/2}); summary has only two consequences.
- `barrier-degree-margin`: omits Theorem 2 (finite-dimensional non-separation) and Theorem 3 (λ irrational iff no polynomial separates for all small δ).
- `depolarizing-threshold-bracket`: omits Theorem 1 (capacity positive for p∈[0,8/100], zero for p∈[1/4,1]) and the cited bracket.
- `exact-query-all-gaps`: omits Theorem 2 lower bound, Theorem 3 d=8, Theorem 14 k=2 family.
- `harmonic-interval-value-two-count`: omits Theorem 2 (convergents of coth 1 limit law) and Theorem 11.
- `harmonic-interval-value-two`: omits Corollary 2 (gcd divides length; every length occurs).
- `borcea-one-variance-degree-four`: omits Theorem 2 (real-rooted extreme zero).
- `gaussian-ridge-approximation`: omits Theorem 2, Corollary 3(b) r≥2^{d−2}, Corollary 5 ReLU.
- `hadwiger-matching-reduction-plane-seven`: omits Theorems 9–18 class/plane results; only matching certificate + one arc equivalence.
- `mub-ten-six-parity-classes`: omits Theorem 1 N(d)≥3 construction, parity laws, triple reduction.
- `harmonic-interval-second-floor`: only count O(log log X); omits Theorem 1 explicit convergent conditions.

### DS-11 — missing README author credits (medium)
Word-boundary check of 169 author-map assignments against READMEs finds 12 assignments across 6 records where the credited surname is absent from the README but present in the note PDF/guide: `orthonormal-bases-sharpness` (T. Zhang; note cites Zhang & Ge Problem 1/arXiv:2401.15571; README only Gribonval/Nielsen); `pair-mortality-rational-parameters` (M. Branicky, O. Bournez; note cites Bournez–Branicky and Problem 14; current README omits, withdrawn b520eda README had it); `switched-minimal-realization` (M. Engelaar); `tree-slides-not-quadratic` (A. Suzuki); `exact-detours` (A. Suzuki, D. A. Hoang); `two-moves-on-bipartite-polytopes` (A. Suzuki, K. Mann, T. Suzuki, X. Zhou, Y. Tamura; README says "Cardinal and coauthors"). Broader: 70/202 records have no credited author; 52 of them link an arXiv paper (prior CI-04 said 49).

### DS-12 — web.app mirror link (minor)
`README.md:18` links `https://sotaresearch-org.web.app/catalogue.html`; `results.js.origin`, `sitemap.xml` (207 URLs), site wordmark use `https://sotaresearch.org`. Live curl: both 200 with identical etag `8dc9e8e3ce3cb79ff969f525163ada9aa39f469b4eb27e2799b6c41cde2d23ae`. Prior CI-10 overlap.

### DS-13 — formal-notes convention (minor, submit_ready false)
45/202 records have no `Statement.lean` (the 44 no-cache records + `unitary-evolution-dilations`); none of those READMEs references Statement.lean. All 202 records have `lean/README.md`; 2 roots (`g1-stability-and-zames-falb/lean/G1Odd`, `G1Window`) lack local READMEs (parent covers both). 6 lean READMEs lack literature/outside wording despite `README.md:460` claim: `binary-rota-basis-ranks-four-five`, `exact-query-all-gaps`, `mub-ten-six-parity-classes`, `qubit-mub-blocks`, `spider-path-covers`, `thrackle-pattern-laws-even-eight`. All 40 internal links in lean READMEs resolve; all 202 package-level notes exist.

## What was checked and found clean

- **Counts/arithmetic**: 202 root-README entries = 202 unique ids = 202 catalogue records = 202 results.js records; 10 field counts (28,12,23,27,20,29,21,24,9,9) sum 202; 45+50+89+18=202 and cumulative 45/95/184/202 correct.
- **Summary/title sync**: 202/202 root summaries == catalogue summaries == site summaries; 202/202 root titles == catalogue titles; 166/166 `## Result` sections == `papers.result` byte-for-byte.
- **Links**: 2,094 internal links in record READMEs + 40 in lean READMEs all resolve; no out-of-range `#L` line or PDF `#page` anchor; no duplicate-link defects beyond benign repeated `lean/README.md`/`GUIDE.pdf`/external references.
- **Markdown/LaTeX/KaTeX**: 28,693 math items (inline + display) parsed with site KaTeX 0.16.22 (`throwOnError:true`); 0 errors (4 initial flags were regex extraction artifacts around indented fences). No pipe-in-table or unbalanced-brace math issues found.
- **Typo/grammar scan**: repeated-word, spacing, double-period, a/an checks on root README and 202 summaries found no concrete typo candidate (placeholders/branding in DS-05 are attribution, not spelling).
- **Sitemap/catalogue**: sitemap 207 = 5 static + 202 `/research/<id>/` exact set, 0 duplicates/omissions; withdrawn URLs 404 as expected (DS-01).
- **PDF metadata**: all 202 notes have Title and visible title (6 substantial metadata/visible differences only in formula glyph extraction); Creator uniform `LaTeX with hyperref`, Producer `pdfTeX-1.40.26`; guides `xdvipdfmx (20240305)`. Timestamps/Author/title issues are DS-04/05/06.
- **Site snapshot**: 202 entries and assets match fresh clone at fa9259a; live probes for `/`, `/catalogue.html`, `/research/<current-id>/` all 200.

## Limitations

Proof truth/Lean validity was not adjudicated here (separate lanes). Summary-completeness (DS-10) and formal-notes conventions (DS-13) involve editorial judgment; counts/evidence are reproducible and matches are listed. Title counts depend on normalization. PDF timestamps are metadata observations; generation intent is not asserted. No live GitHub/site/private writes were performed.
