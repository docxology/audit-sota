# SOTA catalogue dataset summary

**BLUF.** 202 records were normalized from the pinned source tree `fa9259a13ae1a2f902e2bbe50e4909ff180f4154` and the site snapshot (`results.js` commit `fa9259a13ae1a2f902e2bbe50e4909ff180f4154`). README, research PDF and guide PDF exist for every record; all 202 ids are unique and covered once by 20 chunks.

## Coverage

| measure | value |
|---|---|
| records | 202 |
| unique ids | 202 |
| duplicate ids | 0 |
| fields | 10 |
| releases | 4 |
| records with README | 202 |
| records with research PDF | 202 |
| records with guide PDF | 202 |
| records with lean dir | 202 |
| records with papers entry | 202 |

## Records by field

| index | field | records |
|---|---|---|
| 0 | Operator theory, evolution equations and quantum dynamics | 28 |
| 1 | Moment problems and real algebraic geometry | 12 |
| 2 | Optimal recovery, approximation and numerical linear algebra | 23 |
| 3 | Control, realization and filtering | 27 |
| 4 | Games, decisions and memory | 20 |
| 5 | Combinatorics, graph reconfiguration and polytopes | 29 |
| 6 | Quantum information and computation | 21 |
| 7 | Number theory and additive combinatorics | 24 |
| 8 | Learning theory and privacy | 9 |
| 9 | Polynomials, potential theory and Mahler measure | 9 |

## Records by release

| date | label | site count | records | commits |
|---|---|---|---|---|
| 2026-11-27 | 27 November 2026 | 45 | 45 | dc2042a |
| 2026-12-04 | 4 December 2026 | 50 | 50 | 99d5fe0 |
| 2026-12-11 | 11 December 2026 | 89 | 89 | 13e636e |
| 2026-12-23 | 23 December 2026 | 18 | 18 | 00d8007, fa9259a |

## Missing files

None: every record has README.md, `<id>.pdf`, GUIDE.pdf and `lean/`.

## README extraction flags

| measure | value |
|---|---|
| README characters | 1493339 |
| README lines | 10127 |
| markdown links | 2457 |
| links by kind | arxiv=269, crossref=4, declaration=1270, doi=37, pdf=407, url=470 |
| declaration links | 1270 |
| broken declaration links | 0 |
| declaration links out of file range | 0 |
| DOI citations (unique per record) | 43 |
| arXiv citations (unique per record) | 273 |
| external URLs (unique per record) | 349 |
| priority-claim sentences | 848 |
| records with priority-claim sentences | 191 |
| cited author/reference mentions | 518 |
|   author mentions | 251 |
|   reference mentions | 267 |
| outside-Lean notes | 141 |
| records with outside-Lean notes | 119 |

Trigger frequency in priority-claim sentences:

| trigger | sentences |
|---|---|
| we did not find | 13 |
| to our knowledge | 0 |
| stated by us | 67 |
| precise form | 76 |
| open question | 3 |
| conjecture | 251 |
| answer(s) | 99 |
| first | 158 |
| new | 19 |
| novel | 0 |
| we prove | 92 |
| we show | 0 |
| we establish | 0 |
| we construct | 2 |
| counterexample | 45 |
| settles | 41 |
| resolves | 3 |
| checked in Lean | 11 |
| outside Lean | 119 |
| cited | 203 |
| not read | 130 |

## Lean extraction

| measure | value |
|---|---|
| lean files | 4232 |
| lean lines | 1421763 |
| statement files (theorem/lemma declarations) | 3795 |
| lakefiles | lean=2, toml=208 |
| toolchain versions (records) | leanprover/lean4:v4.33.1 (202) |
| records with lean/README.md | 202 |
| records with nested lake roots | 7 |

| forbidden token | occurrences | records |
|---|---|---|
| sorry | 0 | 0 |
| admit | 0 | 0 |
| axiom | 0 | 0 |
| opaque | 0 | 0 |
| unsafe | 0 | 0 |
| implemented_by | 0 | 0 |
| native_decide | 0 | 0 |
| #exit | 0 | 0 |
| run_cmd | 1 | 1 |
| elab | 0 | 0 |
| macro | 1 | 1 |

All post-comment/string occurrences:

- `run_cmd` unitary-evolution-dilations:UnitaryDilation.lean:12 `run_cmd do`
- `macro` thrackle-pattern-laws-even-eight:ConwayThrackle/RankParitySum.lean:228 `macro "cyc" : tactic => `(tactic|`

## papers.js coverage

| measure | value |
|---|---|
| records with paper entry | 202 |
| declarations listed | 1267 |
| records with evidence author | 132 |
| evidence author links | 368 |
| records with edges | 131 |
| edges in papers.js | 206 |
| edge endpoints attached to records | 412 |
| records with contribution text | 18 |
| declarations whose path is missing from the tree | 0 |
| declaration lines past end of file | 0 |

## Publication history

| measure | value |
|---|---|
| records with git history | 202 |
| first-add commits | 00d8007=10, 13e636e=89, 99d5fe0=50, b520eda=5, dc2042a=45, fa9259a=3 |
| release-consistent last add | 202 |
| withdrawn in the 2026-12-21 commit | 13 |
| withdrawn then re-added | 5 |
| withdrawn and never republished | 8 |
| first add outside date release | 5 |

Withdrawn-then-re-added ids: `borcea-one-variance-degree-four`, `bordered-horn-copositive-six-parrilo`, `casas-alvero-support-f1`, `harmonic-interval-value-two-count`, `ppt-squared-four-cptp-bridge`.

First add outside the release matching the catalogue date: `borcea-one-variance-degree-four`, `bordered-horn-copositive-six-parrilo`, `casas-alvero-support-f1`, `harmonic-interval-value-two-count`, `ppt-squared-four-cptp-bridge`.

## Extraction limitations

- Sentences are split on terminal punctuation outside backticked code spans, with an abbreviation/initial guard; priority and outside-Lean counts are lexical indicators, not semantic proof of priority.
- Trigger matching is case-insensitive, so `new` also fires in `New York`; `we show`, `we establish`, `novel` and `to our knowledge` do not occur in the corpus.
- Cited author/reference mentions use regexes over the containing sentence plus 200 characters before the citation link, with a journal/venue stoplist; residual false positives are possible and the list is illustrative, not exhaustive.
- Lean token counts blank comments, docstrings, strings and character literals with a single-pass scanner (nested block comments handled); the scan is lexical, and `#exit`/`run_cmd`/`macro` are reported as found, not judged.
- `statement_files` counts files containing at least one `theorem`/`lemma` declaration after stripping; it is not a count of top-level results.
- Release attribution uses the four `catalogueData.releases` dates; git batches are matched by cumulative counts. The 2026-11-27 release was first committed 2026-12-02, and the 13 records published then withdrawn on 2026-12-21 are flagged per record (5 re-added on 2026-12-23).
- `papers.js` evidence covers 132 of 202 records and the author map 132 ids; absence is not evidence that no source is cited.
- PDF/README checksums were taken from a clean checkout at the pinned commit; `validate_dataset.py --deep` re-hashes them from the clone.
- `records.json` and the chunks deliberately duplicate the per-record bodies; chunks are contiguous alphabetical slices sized 11, 11, then 10.

## Anomalies recorded during extraction

- Lean tokens surviving comment/string stripping: run_cmd=1, macro=1
- `run_cmd` in `unitary-evolution-dilations` at `problems/unitary-evolution-dilations/lean/UnitaryDilation.lean:12`
- `macro` in `thrackle-pattern-laws-even-eight` at `problems/thrackle-pattern-laws-even-eight/lean/ConwayThrackle/RankParitySum.lean:228`
- 70 records have no evidence-author entry in papers.js

## Reproducibility

Rebuild with `python3 scripts/build_dataset.py`; validate with `python3 checks/validate_dataset.py` (`--deep` re-reads the source clone). Outputs contain no build timestamps.
