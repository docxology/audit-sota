# Chunk 17 audit (10 records)

Structured results: [chunk-17.json](chunk-17.json) · Input data: [data/chunks/chunk-17.json](../../data/chunks/chunk-17.json) · Schema: [AUDIT_SCHEMA.md](../../results/AUDIT_SCHEMA.md)

- Audited: 2026-12-24
- Methods applied: `critical_review.claim_evidence_audit`, `critical_review.citation_integrity_review`, `critical_review.reproducibility_assessment`, `critical_review.logical_coherence_review`, `osint_integrity.claim_provenance_verification`, `research_methods.evidence_grading`, `research_methods.analytic_confidence_assessment`
- Scope: 10 records; all catalogue summaries match README Result and `papers.json` result text. All 86 declaration links resolve at the stated lines (53 in the thrackle record alone). No `sorry`/`admit`/`axiom`/`native_decide` tokens in code; the one `macro` hit is a benign tactic macro (`cyc`). Primary source pages/PDFs for 9 records were live-checked: all arXiv/publisher/title matches held; two Zenodo/Houlberg-related links returned HTTP 403/redirect and quoted Hossain–Trenn passages could not be full-text verified.
- CI: 9 records are `reuse_ancestor_direct` from successful run 48877345746 at `7ee92fc` (unchanged inputs); `thrackle-pattern-laws-even-eight` has a **direct pinned success** at `fa9259a`, run 51438228280 group 3 (the overall run was cancelled only because group 1 timed out). No local kernel build was performed.

| id | verdict | severity | confidence | one-line |
|---|---|---|---|---|
| subsampled-gaussian-privacy | supported_with_caveats | low | high | Both conjectures match source statements and four resolved Lean declarations; mechanism-to-pair reduction and cited-not-read Ehrhard literature are explicitly outside Lean. |
| switched-lyapunov-pieces | supported_with_caveats | low | medium | Sharp piece-to-piece factor theorems match four resolved Lean declarations; problem-source list is unnamed and novelty rests on an unverified dated search. |
| switched-lyapunov-ratio | supported_with_caveats | low | medium | Sharp single-form factor theorems match four resolved Lean declarations; problem list is unnamed, novelty search unverified, and cited literature mostly unlinked. |
| switched-minimal-generic | supported_with_caveats | low | medium | Generic-dimension dichotomy and Example 19 match four resolved Lean declarations; source quotations and priority search remain unverified. |
| switched-minimal-realization | supported_with_caveats | low | medium | Explicit fixed-signal dimensions and open-box theorem match four resolved Lean declarations; Hossain–Trenn quotations unverified and prior-note self-citation unlinked. |
| switched-observability-conjecture | supported | info | high | Both counterexamples refute Engelaar Conjecture 5.4.9, match four resolved Lean declarations, and the thesis text was live-confirmed. |
| ternary-cone-filtrations | supported_with_caveats | low | high | Cone-filtration theorem and decic example match four resolved Lean declarations and the live source; remaining case and general count are outside Lean. |
| tetrablock-parrott-four-by-four | supported_with_caveats | low | high | Explicit 4×4 Parrott triple and all clauses match resolved Lean declarations; operator-space equivalence and several cited works remain outside Lean. |
| thrackle-pattern-laws-even-eight | supported_with_caveats | low | high | Fifty-three declarations resolve for parity laws and figure-eight reduction; source question and direct pinned build are verified, with minor literature caveats. |
| three-position-memory | supported | info | high | Exact one-bit gap, optimality, and sharp 2/3 contraction match resolved Lean declarations and the live source; statements are inline without a dedicated Statement.lean. |

## Notable issues

- **Source provenance gaps (low).** `switched-lyapunov-pieces` and `switched-lyapunov-ratio` attribute the problem to an unnamed "list of open problems in the research literature" with no link, and both novelty claims rest on an unreported 24 November 2026 search (`README:3,34`). `ternary-cone-filtrations` and `tetrablock-parrott-four-by-four` similarly rely on recorded searches, though their source questions are named and verified live. The self-cited "earlier note of ours" in `switched-minimal-realization` has no identifier.
- **Unverified source quotations (low).** `switched-minimal-generic` and `switched-minimal-realization` quote Hossain and Trenn on their belief about generic minimality and on uniqueness; the DOI resolves live and OpenAlex confirms Hossain–Trenn, *Automatica* 2023, but full text was not retrieved, so both quotations remain `not-assessable`.
- **Outside-Lean bridges disclosed (low).** `subsampled-gaussian-privacy` leaves the mechanism-to-pairs reduction outside Lean (measure-pair theorems are formalized); `ternary-cone-filtrations` leaves the `x1^3 < x0x2^2` case and general strict-inclusion count to the note using Hilbert's cited-not-read theorem; `tetrablock-parrott-four-by-four` leaves the operator-space form of Proposition 2 outside Lean; `thrackle-pattern-laws-even-eight` relies on Filković and Lovász–Pach–Szegedy results outside Lean. All are explicitly disclosed.
- **Literature framing caveat (low).** `thrackle-pattern-laws-even-eight` states the "best refereed" bound as Xu (1.393) and mentions Houlberg's unrefereed 29/24 claim, but omits the 2026 4/3 announcements by Simon and Tomar that the cited Filković paper itself discusses (`arXiv:2612.01414v1`); the Zenodo DOI returned HTTP 403 to the live probe. The duplicate-link flag for `arXiv:2612.01414v1` (README lines 5 and 31) is benign.
- **Static/Lean observations (info).** No code `sorry`/`admit`/`axiom`/`native_decide` anywhere; benign `decide` uses (up to 304 in thrackle) and one tactic macro (`cyc`, `ConwayThrackle/RankParitySum.lean:228`) are the only static flags. `three-position-memory` has no dedicated `Statement.lean` (one of 45 such problems; statements are inline and mapped in `lean/README.md`) and its two README declaration links lack symbol titles. No local kernel rebuild was performed for any record.
- **No material/critical defects found.** No declaration link is broken or line-mismatched; every primary source that was live-retrievable matched its cited identity, and no source claim contradicts the formal or prose statements.

## Per-record notes

- **subsampled-gaussian-privacy** — 4 declarations; 21 files/3102 lines; source Conjecture 4.3, Theorem 4.2 and Conjecture 12 verified in live arXiv PDFs; cited-not-read Ehrhard/Latała/Borell/Van Handel disclosed; mechanism reduction unformalized.
- **switched-lyapunov-pieces** — 4 declarations; 15 files/2260 lines; sharp ceil(m/m′) factor; motivating open-problem list unnamed; dated search unverified.
- **switched-lyapunov-ratio** — 4 declarations; 11 files/1875 lines; factor min(m,n); open question recorded from note page 3; open-problem list unnamed.
- **switched-minimal-generic** — 4 declarations; 14 files/3342 lines; analytic generic profile and Example 19 formalized; Hossain–Trenn quotations unverified without full text.
- **switched-minimal-realization** — 4 declarations; 12 files/2486 lines; explicit d_k formula and open-box theorem formalized; earlier-note self-citation unlinked.
- **switched-observability-conjecture** — 4 declarations; 5 files/923 lines; live thesis PDF confirms Conjecture 5.4.9 and that no proof/counterexample was then known; strongest provenance in chunk.
- **ternary-cone-filtrations** — 4 declarations; 14 files/3184 lines; source Example 3.2 question verified live; remaining-case/general-count argument note-only with Hilbert cited-not-read.
- **tetrablock-parrott-four-by-four** — 4 declarations; 13 files/2202 lines; explicit witness and quantitative bounds formalized; live source Theorem 0.1 matches; operator-space remark outside Lean.
- **thrackle-pattern-laws-even-eight** — 53 declarations; 143 files/31386 lines; live Filković question/Lemma 3.3/Theorem 1.1 verified; direct pinned CI build success (group 3); literature-framing omission noted.
- **three-position-memory** — 2 declarations; 10 files/1859 lines; live source Appendix C Proposition 3/equation (22) verified; inline statements with no dedicated Statement.lean; exact full-endpoint gap proven.
