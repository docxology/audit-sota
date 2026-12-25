# Chunk 18 audit — 10 records

Machine-readable output: [chunk-18.json](chunk-18.json) · Schema: [AUDIT_SCHEMA.md](../AUDIT_SCHEMA.md) · Audited 2026-12-24 · Pinned commit `fa9259a13ae1a2f902e2bbe50e4909ff180f4154`

All seven core methods were applied to every record (claim-evidence audit, citation integrity, reproducibility assessment, logical coherence, claim provenance, evidence grading, analytic confidence).

## Summary table

| id | verdict | severity | confidence | one-line |
| --- | --- | --- | --- | --- |
| threshold-entropy-product-measures | supported_with_caveats | low | high | Summary matches README; four Lean links valid with no forbidden tokens; two named sources lack citations and source quote not compared. |
| toeplitz-splitting-explicit | supported_with_caveats | low | high | Summary matches five-part theorem; four Lean links clean; one linked DOI, but many named literature results lack links and source passages are unread. |
| token-sliding-distances | supported_with_caveats | low | high | Summary largely matches README; two Lean links valid with zero forbidden tokens; scope narrows a broader open question and operation count is non-Lean. |
| totient-pair-omega | supported_with_caveats | low | high | Explicit bound matches README and four Lean theorems; transparently hedges open Problem 1003 and relies on unrefereed/unread reports for context. |
| tree-cover-degeneracy | supported_with_caveats | low | high | Summary matches theorem; four Lean links clean; source conjecture quote verified in Crossref metadata; several literature remarks lack links and are cited not read. |
| tree-path-covers | supported_with_caveats | low | high | Summary matches 6n^4 theorem and quadratic lower bound; three Lean links clean; companion cubic note not linked and literature outside Lean. |
| tree-slides-not-quadratic | supported_with_caveats | low | high | Summary matches cubic lower bound and 18n^3 upper bound; four Lean links clean; literature outside Lean mostly unlinked. |
| triangular-two-paving | supported_with_caveats | low | medium | Summary matches three-part theorem; four Lean links clean; source DOI unresolved (HTTP 429), companion record and several works unlinked. |
| triangular-two-paving-limit | supported_with_caveats | low | medium | Summary matches limit theorem and three-block construction; four Lean links clean; source DOI unresolved and companion record unlinked. |
| tridisc-tetrablock-least-size-three | supported | info | high | Summary matches five theorems; 36 Lean links resolve (35 theorems, 1 def) with zero forbidden tokens and direct pinned CI success; provenance detailed. |

**Counts:** 10 records; 9 `supported_with_caveats`, 1 `supported`; 9 low severity, 1 info; 8 high confidence, 2 medium; all 10 summaries `match`.

## Cross-cutting issues

- **Citation existence vs content.** `data/citation_verification.json` marks scholarly resolution `not attempted` for all links, while `data/citation_cache.json` (later 2026-12-25 snapshot) resolves arXiv metadata, Crossref DOI metadata and HTTP HEAD status for most URLs. Across the chunk, source existence and authorship generally check out, but no quoted passage (Shmalo §9.2, Hoang §6, Weiss–Zarikian Remark 1.4.6, Erdős Problem a Day report, Barioli et al. §4, Pal Example 5.11) was retrieved and compared against the README wording.
- **Unresolved DOI for the two paving records.** `10.7153/oam-04-17` (Weiss–Zarikian) returned HTTP 429 in the citation cache; both records quote Remark 1.4.6 and their priority attribution rests on that unverified passage, hence medium confidence for those two.
- **CI coverage at the pinned commit.** Nine of the ten Lean projects were verified at `7ee92fc` (run 7) and reused byte-identically at `fa9259a`; `tridisc-tetrablock-least-size-three` was directly rebuilt successfully at `fa9259a` (run 15 group 5) after the 00d8007 lint failure. The overall pinned run was cancelled on the unrelated `ExactGapFamilyTwo` project, and the workflow does not run an independent kernel recheck (`leanchecker: false`). No `sorry`, `admit`, `axiom` or `native_decide` appears in any of the ten projects (all 90+ linked declarations resolve).
- **Literature without links.** Most records name prior works without URLs/identifiers: threshold (O'Donnell–Tan; Keller–Mossel–Schlank), toeplitz (Roch–Silbermann, Böttcher–Grudsky and others), totient (Tao comment; Kinlaw slides), tree-cover (Hall, Holden, Lovász–Saks–Schrijver, Mitchell), tree-path/tree-slides (Demaine et al., Hoang–Suzuki–Yagita, Hoang 2023), paving (Schmidt–Weiss–Zarikian, Casazza et al.), tridisc (Meyer 2001, Bisai–Pal, Costara). These are contextual (outside Lean) and generally disclosed rather than load-bearing; all main theorems have Lean declarations with build evidence.
- **Priority/no-novelty handles.** Every record making a named-answer claim quotes and links the source question (Shmalo, Hoang twice, Barioli et al., Weiss–Zarikian twice, Pal); no priority overclaim was found. `token-sliding-distances` makes no priority claim, and its intro juxtaposes a broader threshold-signed-graph question with a complete-half-graph result (full class recorded open).

## Record-specific issues

- **threshold-entropy-product-measures** — Two named sources (O'Donnell–Tan; Keller–Mossel–Schlank) and Shmalo repository notes are unlinked; arXiv cache confirms only title/author, not §9.2 wording. Strictly speaking the summary's `O(1+log(1+n))` matches Theorem 2.
- **toeplitz-splitting-explicit** — Only one linked DOI (Böttcher–Grudsky–Kozak) among six named prior-art works; cited-not-read and outside-Lean status transparently disclosed; no sharpness claimed.
- **token-sliding-distances** — README links only two declarations, but `SettledStates.lean:33-70` (and `HalfGraph.lean:357`) actually formalize the summary's `2^k−1` and distance-ordered-search claims; the `O(nk^2+k^2+1)` operation count is written analysis, not Lean; scope is complete half-graphs while the motivating question concerns threshold signed graphs.
- **totient-pair-omega** — Priority context relies on a non-refereed Erdős Problem a Day report and cited-not-read sources; README hedges with "in our reading", the catalogue summary drops that hedge; Tao comment and Kinlaw slides unlinked.
- **tree-cover-degeneracy** — Conjecture attribution and DOI match Crossref metadata (Barioli–Fallat–Mitchell–Narayan); a different "conjecture of Barioli, Fallat, Gupta and Li" is named at line 25 without distinction; `cited_author_mentions` is empty and `evidence_authors` mixes two author sets.
- **tree-path-covers** — The companion note supplying the `18n^3`/cubic bounds behind the exponent-3 corollary is invoked but not linked; the separate catalogue record `tree-slides-not-quadratic` matches it; no declaration link for the Theorem 2 lower bound.
- **tree-slides-not-quadratic** — Priority attribution to Hoang §6 is properly quoted and matches arXiv metadata; known-results account mostly unlinked; companion record not cross-linked.
- **triangular-two-paving** / **triangular-two-paving-limit** — Source DOI unresolved (429); companion records not cross-linked despite explicit reliance; outside-Lean works named without links; first/second question answers split across the two records.
- **tridisc-tetrablock-least-size-three** — Strongest record in the chunk: 36/36 declaration links resolve (one intentionally a `def Statement`), direct pinned CI success, detailed version-history provenance matching arXiv cache (including "Incomplete" comment on 1610.00425v2). Minor: duplicate URL flag for `2609.39711v1` (intentional), README H1 differs from catalogue title, Meyer (2001) and Bisai–Pal (2021) unlinked.
