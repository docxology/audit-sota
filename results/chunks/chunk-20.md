# Chunk 20 audit — SOTA RESEARCH catalogue

**Data:** [chunk-20.json](../../data/chunks/chunk-20.json) · **Result JSON:** [chunk-20.json](./chunk-20.json) · **Schema:** [AUDIT_SCHEMA.md](../AUDIT_SCHEMA.md)
**Audited:** 2026-12-24 · **Records:** 10 · **Target pin:** `fa9259a13ae1a2f902e2bbe50e4909ff180f4154`

**Methods applied (all 7):** `critical_review.claim_evidence_audit`, `critical_review.citation_integrity_review`, `critical_review.reproducibility_assessment`, `critical_review.logical_coherence_review`, `osint_integrity.claim_provenance_verification`, `research_methods.evidence_grading`, `research_methods.analytic_confidence_assessment`.

## Summary table

| id | verdict | severity | confidence | one-line |
| --- | --- | --- | --- | --- |
| wilmshurst-column-two-excess | supported | info | high | Summary matches README Theorem 1; all four Lean links resolve; proof is formalized; novelty and secondary sources are disclosed and hedged. |
| witsenhausen-cheap-control-rate | supported_with_caveats | low | high | Summary matches two-part theorem with verified Lean links; minor provenance gap: Wu-Verdú attribution lacks a bibliographic link. |
| witte-pgroup-hamiltonian | supported_with_caveats | low | medium | Formalization and credits are solid with four verified Lean links; but the 'no prior Lean formalization' priority search is limited and unverified. |
| word-hankel-rank-one | supported_with_caveats | low | high | Both minima and singular values are Lean-linked with matching summary; gaps are a missing Statement file, mutable mathlib tag, and an uncited background theorem. |
| zames-falb-discrete-no-multiplier | supported | info | high | Exact frequency certificate and no-multiplier theorem are Lean-linked with matching summary; scope (LTI only, robust stability separate) is disclosed. |
| zames-falb-two-frequencies | supported_with_caveats | low | high | Both two-frequency theorems and no-single-frequency results are Lean-linked; citation gap: prior works used to position novelty are named without links. |
| zaremba-bound-five-powers-of-seven | minor_issues | low | high | 18-result Lean package with 63 verified links and direct CI build; catalogue title/summary mismatch narrows scope to Theorem 5, and novelty search is undocumented. |
| zaremba-powers-of-ten | supported | info | high | Summary matches both Lean-proved theorems and scope disclosure; cited-not-read literature is clearly labeled; all four links resolve. |
| zaremba-two-seven-family | supported_with_caveats | low | high | Theorem, corollary and Lean links verified; priority claim that the family is 'ours' rests on an undocumented reading search. |
| zero-diagonal-two-paving | supported_with_caveats | low | medium | Paving theorem is Lean-linked and summary matches; priority/quote claims depend on an unread 2011 sequel and unverified source quotations, with a disclosed 2007 derivation. |

## Chunk totals and cross-cutting observations

- **Verdicts:** 3 `supported`, 6 `supported_with_caveats`, 1 `minor_issues`; no `material_issues` or `unverifiable` records. Highest severity: `low`. Confidence: 8 high, 2 medium (`witte-pgroup-hamiltonian`, `zero-diagonal-two-paving`).
- **Lean linkage:** 97 README declaration links across the 10 records, **all 97 resolve** to existent files, in-range lines and plausible matching declarations (direct line inspection for every target; 63 links in `zaremba-bound-five-powers-of-seven`). Statement files (`def Statement`) exist for 9/10; `word-hankel-rank-one` embeds its two theorems without a separate Statement file.
- **Static trust scan:** no `sorry`, `admit`, `axiom` declaration, `native_decide` or `unsafe` in code for any of the 10 projects (the project-level `decide` occurrences in witte, zaremba-bound-five and zero-diagonal are ordinary kernel reduction). No `#print axioms` commands were found in any of the 10 projects, so README "standard axioms" statements were not machine-attested; kernel builds were not re-run in this audit.
- **CI accounting:** 9/10 projects are **ancestor-reused** — CI run 7 at `7ee92fc` built all 184 projects (5/5 groups success) and their Lean inputs are unchanged to pin. `zaremba-bound-five-powers-of-seven` was **directly verified at `fa9259a`** (selected at pin, built in groups 2–5). The HEAD run was cancelled only in the `ExactGapFamilyTwo` group (`exact-query-all-gaps`), unrelated to this chunk.
- **Disclosure quality:** all 10 READMEs state theorem scope and a "Formal verification" section; 9/10 record an outside-Lean disclosure (`word-hankel-rank-one` lacks an explicit enumeration; `zames-falb-two-frequencies` only notes the note's remark is outside the formal proof). Several records rely on cited-not-read or secondary literature, generally labeled honestly.

## Notable issues

1. **`zaremba-bound-five-powers-of-seven` — catalogue title/summary vs README scope (low).** Catalogue title "Folding continued fractions for Zaremba's conjecture on powers of seven" and summary (junction law only, Theorem 5) do not match README H1 ("Powers of seven with partial quotients at most five: doubling, the odd junction and carried fold systems") or the 18-result package at README:7–24/54–76. Summary is accurate but partial. The broad novelty phrase "absent from the literature we searched" lacks a documented search scope/date.
2. **`zero-diagonal-two-paving` — priority/quote verification (low, medium confidence).** The Weiss–Zarikian open-question quotation (DOI 10.7153/oam-04-17) is not independently verified and the 2011 sequel was not read, although README:3 candidly discloses that the theorem also follows by a short argument from 2007 Theorem 11 of Casazza–Edidin–Kalra–Paulsen.
3. **`witte-pgroup-hamiltonian` — negative priority search (low, medium confidence).** The "no Lean formalization by others" claim relies on a limited search (OpenAlex unread; Semantic Scholar titles only). The formalization itself and credit to Witte are solid; the `CayleyPGroupTimesTwo` library is intentionally shared with sibling record `hamiltonian-cayley-p-times-two` (CI-09).
4. **`word-hankel-rank-one` — reproducibility and reference gaps (low).** No `Statement.lean`; `lakefile.toml` pins mathlib to mutable tag `v4.33.1` instead of commit `0df444a`; build omits `lake exe cache get`; the finite-rank realization theorem is called "cited" with no author/link; outside-Lean scope is implicit.
5. **`witsenhausen-cheap-control-rate`, `zames-falb-two-frequencies` — citation completeness (low).** Wu–Verdú (witsenhausen) and named prior two-frequency works (zames-falb-two-frequencies) are cited in prose without bibliographic links; both records appropriately qualify novelty/attribution.
6. **`zaremba-two-seven-family` — priority wording (low).** "The family and the statement are ours" is qualified by "sources we read" but no search protocol is given; theorem and corollary themselves are fully Lean-linked.
7. **Positive checks:** `zames-falb-discrete-no-multiplier` and `zaremba-powers-of-ten` have exact certificates/certificates kernel-checked, precise scope statements, and clean static audits; `wilmshurst-column-two-excess` cleanly states its refutation scope and discloses secondary reading.

## Gaps common to the chunk

- No independent Lean kernel execution or axiom printout in this audit (static source/metadata checks plus CI receipts only).
- Dataset citation verification did not attempt link resolution (global limitation), so external quotations/source claims remain unverified at the source-text level.
- Several records cite primary literature as "not read" or through secondary reports; these are generally disclosed but limit independent corroboration of contextual claims.
