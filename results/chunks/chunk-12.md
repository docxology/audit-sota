# Chunk 12 audit — results

**JSON:** [results/chunks/chunk-12.json](chunk-12.json)  
**Audited:** 2026-12-24 · **Records:** 10 · **Source pin:** `fa9259a13ae1a2f902e2bbe50e4909ff180f4154`  
**Methods:** critical_review.claim_evidence_audit · citation_integrity_review · reproducibility_assessment · logical_coherence_review · osint_integrity.claim_provenance_verification · research_methods.evidence_grading · analytic_confidence_assessment

## Summary table

| id | verdict | severity | confidence | one-line |
|---|---|---|---|---|
| oja-subspace-tracking | supported_with_caveats | info | medium | Lean theorem matches README on uniform tracking; summary faithful; minor metadata gaps (uniqueness note-only, duplicated source link); all static checks clean. |
| order-convexity-of-exact-masses | supported_with_caveats | info | medium | Lean spectral criterion matches README classification; executable decision formalized; summary faithful; only external attribution unresolved; static checks clean. |
| orthonormal-bases-dimensions | minor_issues | low | medium | Formal theorem and four declarations match README; priority claim properly scoped; named prior results lack citation links in README. |
| orthonormal-bases-sharpness | minor_issues | low | medium | Theorem formalized and linked; summary compresses block-vector count; 'later report' quote unlinked; Stage.step flag is checker artifact. |
| orthonormal-bases-spark | minor_issues | low | medium | All three theorem parts formalized; priority hedged with search date; literature remark outside Lean not captured in dataset; Zhang–Ge mention unlinked. |
| pair-mortality-rational-parameters | minor_issues | low | medium | Fifteen declarations match README Parts I–II; finiteness and bounds formalized; CI run-level evidence weak at HEAD; question source only in Lean comments. |
| partition-polytope-diameter | minor_issues | low | medium | Theorems 1–2 formalized with matching statements; priority hedged; two unreviewed texts unnamed and several sources cited not read. |
| partition-polytope-distances | minor_issues | low | medium | Theorems 1–3 formalized and linked; scope honestly limited to pairs; secondary citations disclosed but unnamed texts and note-only lower-bound argument. |
| passive-projection-products | supported_with_caveats | info | medium | Lean proves continuous passive path, product limits and no strong limit; summary faithful; earlier comparison unlinked; static checks clean. |
| path-cover-route-search | minor_issues | low | medium | Theorem 1 and reachability criterion formalized; cost-model caveat disclosed; companion work unlinked; CI ancestor-reused. |

## Notable issues

- **No material or high-severity issues in this chunk.** All 10 records have matching Lean theorem declarations at the linked README lines (50 declaration links total checked, 0 broken, 0 line-range errors), statement files present, and **0** forbidden tokens (`sorry`/`admit`/`axiom`/`native_decide` etc.). Latest-success CI coverage is ancestor-reused for 9 records (built at run 7, `7ee92fc`); `pair-mortality-rational-parameters` has no run-level success at pinned HEAD (run 15 cancelled; PairMortalityFinite job succeeded inside it, PairMortalityOrbit reused from run 10).
- **Summary accuracy:** 9 match; `orthonormal-bases-sharpness` is `partial` — its summary says "m prescribed vectors" where the construction places Lm block vectors (m per basis), and turns README's "a shortest dependence" into "every shortest dependence". The three READMEs without a `## Result` heading (oja, order-convexity, passive) are CI-08 editorial condensations but faithful to the README text.
- **Citation/provenance gaps (low):**
  - `orthonormal-bases-dimensions`: Gribonval–Nielsen bound, earlier `(q^{2t},q+1)` constructions, and Yang–Zhang–Wen–Feng are named without links or references.
  - `orthonormal-bases-sharpness`: quote attributed to an unidentified "later report" has no citation; Shen et al. prior scope is worded slightly differently than in `orthonormal-bases-spark`.
  - `orthonormal-bases-spark`: Zhang–Ge Problem 1 mention in the outside-Lean literature remark is unlinked.
  - `partition-polytope-diameter` / `partition-polytope-distances`: two "unreviewed texts" are unnamed; several bounds are cited, not read, without links; note-only lower-bound/`c=0` arguments depend on unformalized source lemmas. Disclosed as secondary reliance but not labeled outside Lean.
  - `pair-mortality-rational-parameters`: motivating Bournez–Branicky Problem 14 source appears only in Lean Statement comments, not README; "statement is ours" novelty line also only in Lean comments.
  - `passive-projection-products`: Matolcsi–Shvidkoy comparison unlinked.
  - `path-cover-route-search`: "companion work on the number of slides" is unlinked and unidentifiable from the record.
- **Lean linkage notes:** the `orthonormal-bases-sharpness` `Stage.step` entry in the dataset's README-link mismatch list is a false positive of short-name comparison: the declaration's full name `BasesSharp.Stage.step` matches the link title. `passive-projection-products` has a `null` per-project static-scan entry because it contains no scanned option tokens, not because of a missing project.
- **Outside-Lean metadata capture:** oja, spark, passive, diameter and distances describe note/guide-only material in prose but the dataset's `outside_lean_notes` fields are empty; dims, sharpness and path-cover are captured correctly.
- **CI caveat (catalogue-wide, CI-03/GH-01):** the run at pinned HEAD `fa9259a` was cancelled (group 1 timeout on `ExactGapFamilyTwo`); per-record verification relies on content-addressed ancestor reuse. No independent kernel re-check was performed in this audit.

## Cross-record observation

`orthonormal-bases-dimensions`, `orthonormal-bases-sharpness` and `orthonormal-bases-spark` form a mutually cross-referencing companion group on the Gribonval–Nielsen spark bound; `partition-polytope-diameter` and `partition-polytope-distances` share source arXiv:2507.12748v2. Their claims are consistent, except the minor wording difference in how the two spark-bound records describe the scope of the Shen et al. prior result (flagged above).
