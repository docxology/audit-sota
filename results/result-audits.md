# Per-result audits (202 catalogue records)

Pinned commit: `fa9259a13ae1a2f902e2bbe50e4909ff180f4154` · chunks: 20 · records audited: 202/202 · validation: PASS (0 errors, 0 warnings)

Every record was audited against the pinned README, catalogue summary, site paper text, cited sources, and Lean metadata using seven core CogSecSkills methods. Static audit only: no local Lean kernel rebuild was performed per record.

> **Red-team errata (2026-12-25):** the 20 chunks and this consolidated file retain the original per-result citation-resolution and CI-coverage narratives, plus a few schema/severity/CP-reference values discovered by the adversarial re-verification. Those stale per-result claims and the corrected statuses are documented in [`../ERRATA.md`](../ERRATA.md); machine-readable corrections are in `red-team/CORRECTIONS.json`. This file is regenerated from the chunks without rewriting all 202 records.

## Distribution

| dimension | counts |
|---|---|
| audit verdict | {'supported-with-caveats': 158, 'supported': 28, 'minor-issues': 16} |
| severity | {'low': 142, 'info': 52, 'medium': 8} |
| confidence | {'medium': 116, 'high': 86} |
| summary accuracy | {'match': 191, 'partial': 11} |
| claim verdicts | {'well-supported': 403, 'hedged-adequately': 254, 'not-assessable': 104, 'overclaim': 2, 'unsupported': 1} |
| finding severities | {'info': 489, 'low': 289, 'medium': 9} |

## By field

| field | audit verdicts |
|---|---|
| Combinatorics, graph reconfiguration and polytopes | {'supported-with-caveats': 21, 'minor-issues': 6, 'supported': 2} |
| Control, realization and filtering | {'supported-with-caveats': 23, 'minor-issues': 1, 'supported': 3} |
| Games, decisions and memory | {'supported-with-caveats': 14, 'supported': 6} |
| Learning theory and privacy | {'supported': 6, 'supported-with-caveats': 3} |
| Moment problems and real algebraic geometry | {'supported-with-caveats': 9, 'minor-issues': 1, 'supported': 2} |
| Number theory and additive combinatorics | {'supported-with-caveats': 22, 'minor-issues': 1, 'supported': 1} |
| Operator theory, evolution equations and quantum dynamics | {'supported': 3, 'supported-with-caveats': 24, 'minor-issues': 1} |
| Optimal recovery, approximation and numerical linear algebra | {'supported-with-caveats': 18, 'minor-issues': 3, 'supported': 2} |
| Polynomials, potential theory and Mahler measure | {'minor-issues': 1, 'supported-with-caveats': 7, 'supported': 1} |
| Quantum information and computation | {'supported-with-caveats': 17, 'minor-issues': 2, 'supported': 2} |

## Records with material issues

| record | verdict | severity | confidence | one-line |
|---|---|---|---|---|
| `lieb-thirring-sum-three` | supported_with_caveats | medium | medium | Detailed, well-hedged statements and clean static Lean links, but summary omits the conditional main theorem and no CI success exists for LiebThirringSum. |
| `foguel-hankel-car-bound` | minor_issues | low | medium | Theorem and Lean links match; summary's 'row-bounded' mislabels the l2-contractive hypothesis; citations unlinked/unread; build unverified. |
| `cone-filtrations-general` | minor_issues | low | high | Lean anchors and attribution are sound, but catalogue summary drops the nonnegativity condition on the residual Gram form. |
| `orthonormal-bases-dimensions` | minor_issues | low | medium | Formal theorem and four declarations match README; priority claim properly scoped; named prior results lack citation links in README. |
| `orthonormal-bases-spark` | minor_issues | low | medium | All three theorem parts formalized; priority hedged with search date; literature remark outside Lean not captured in dataset; Zhang–Ge mention unlinked. |
| `orthonormal-bases-sharpness` | minor_issues | low | medium | Theorem formalized and linked; summary compresses block-vector count; 'later report' quote unlinked; Stage.step flag is checker artifact. |
| `pair-mortality-rational-parameters` | minor_issues | low | medium | Fifteen declarations match README Parts I–II; finiteness and bounds formalized; CI run-level evidence weak at HEAD; question source only in Lean comments. |
| `binary-rota-basis-ranks-four-five` | supported_with_caveats | medium | high | Ranks <=4 and rank-5 reduction match 86 Lean links, but no CI success evidence exists for its 36k-line root and the catalogue summary understates conditionality and omits ranks <=4. |
| `path-cover-route-search` | minor_issues | low | medium | Theorem 1 and reachability criterion formalized; cost-model caveat disclosed; companion work unlinked; CI ancestor-reused. |
| `graph-complement-nu` | minor_issues | low | medium | Theorems and links resolve, but 'We settle' case (A) sits uneasily beside the disclosed one-line derivation already in Holden's manuscript, and two claimed Lean theorems are unlinked. |
| `partition-polytope-distances` | minor_issues | low | medium | Theorems 1–3 formalized and linked; scope honestly limited to pairs; secondary citations disclosed but unnamed texts and note-only lower-bound argument. |
| `bipartite-three-moves` | minor_issues | low | high | Theorems 1-3 match 4/4 Lean links and source attribution, but the catalogue summary mischaracterizes the criterion's roof/zigzag tests and omits the declared-round cost definition. |
| `arborescence-exchange-distances` | minor_issues | low | medium | Summary matches formalized search and additivity, but README omits explicit statement/Result section, symbols, and DOI unresolved. |
| `partition-polytope-diameter` | minor_issues | low | medium | Theorems 1–2 formalized with matching statements; priority hedged; two unreviewed texts unnamed and several sources cited not read. |
| `depolarizing-threshold-bracket` | minor_issues | medium | high | Static anchors and credits are strong, but no confirmed CI success covers the record and the catalogue summary omits its headline bracket. |
| `exact-query-all-gaps` | supported_with_caveats | medium | medium | Summary matches finite-reduction results; 30 Lean links resolve, but core ExactGapFamilyTwo root has no successful CI build and title differs from README H1. |
| `exact-query-unbalance-eight` | minor_issues | low | medium | Summary and gap-eight theorem match README; four Lean links resolve; title differs from README H1 and the project is duplicated in exact-query-all-gaps. |
| `zaremba-bound-five-powers-of-seven` | minor_issues | low | high | 18-result Lean package with 63 verified links and direct CI build; catalogue title/summary mismatch narrows scope to Theorem 5, and novelty search is undocumented. |
| `harmonic-valence-quadratic-pencils` | minor_issues | medium | high | Sharp-family and 4n lower-bound results backed by 18 verified Lean declarations; attribution uses unresolved 'SOTA PROJECT' placeholder and outside-Lean boundary is under-disclosed. |
| `borcea-one-variance-degree-four` | supported_with_caveats | medium | high | Strong Lean-checked quartic proof with valid declarations; caveats are undisclosed 21 Dec withdrawal/republication and three unresolved citations. |
| `casas-alvero-support-f1` | supported_with_caveats | medium | high | Uniform Lean proof excluding Casas–Alvero support {2,q,2q−1} at q≥15; caveats undisclosed 21 Dec withdrawal and disclosed prior-manuscript overlap. |
| `bordered-horn-copositive-six-parrilo` | supported_with_caveats | medium | high | Valid Lean equivalence for bordered Horn copositivity and K_6^(1); caveat undisclosed 21 Dec withdrawal/republication and one duplicate citation. |

## High-signal findings across records

| record | severity | finding | evidence |
|---|---|---|---|
| — | — | — | — |

## Chunk files

Per-chunk Markdown reports live in `results/chunks/chunk-01.md` … `chunk-20.md`; raw JSON is in `results/chunks/chunk-01.json` … `chunk-20.json`. Consolidated machine-readable data: `results/result-audits.json` and `results/result-flags.json`.
