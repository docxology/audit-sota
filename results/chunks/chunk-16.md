# Chunk 16 audit (10 records)

Structured results: [chunk-16.json](chunk-16.json) · Input data: [data/chunks/chunk-16.json](../../data/chunks/chunk-16.json) · Schema: [AUDIT_SCHEMA.md](../../results/AUDIT_SCHEMA.md)

- Audited: 2026-12-24
- Methods applied: `critical_review.claim_evidence_audit`, `critical_review.citation_integrity_review`, `critical_review.reproducibility_assessment`, `critical_review.logical_coherence_review`, `osint_integrity.claim_provenance_verification`, `research_methods.evidence_grading`, `research_methods.analytic_confidence_assessment`
- Scope: 10 records; all README result statements match the catalogue summaries, all declaration links resolve at the stated lines, and no `sorry`/`admit`/`axiom`/`native_decide` tokens were found. No per-record CI group result is available at the pinned commit (run at `fa9259a`: group 1 cancelled, groups 2–5 success).

| id | verdict | severity | confidence | one-line |
|---|---|---|---|---|
| sinkhorn-uniform-contraction | supported_with_caveats | low | medium | Summary and theorem match; four Lean links resolve; novelty rests on an unverified dated search and unformalized cited literature. |
| small-maximal-sidon-sets | supported_with_caveats | low | medium | Four code and Sidon theorems match Lean declarations; priority attribution to Struik's unlinked 1994 thesis and a cited-not-read chain remain unverified. |
| small-noise-recovery | supported_with_caveats | low | medium | Counterexample and minimax error match Lean and the proof sketch; identifying them with the source's sufficient condition relies on note-level correspondence. |
| sparse-moment-extensions | supported_with_caveats | low | medium | Restriction theorems and two boundary examples match Lean declarations; the 'known closure identity' is invoked without a named prior source. |
| spider-path-covers | supported | info | high | Theorems, lower-bound exponent, Lean declarations, and scope hedging align; no material issue found. |
| ssm-function-composition | supported | info | high | Six theorems match Lean declarations and proof sketch; priority phrasing is bounded by the named source and stated reading. |
| ssm-one-family | supported | info | high | One-family theorems match Lean declarations; existence of K(r), depth-dependent constant, and deterministic scope are fully disclosed. |
| ssm-one-family-explicit | supported | info | high | Explicit K(r) recursion and closed bound match Lean declarations; limitations and relation to the earlier note are disclosed. |
| stabilizer-rank-galois | supported_with_caveats | low | high | Rank values and proof match Lean declarations; prior values and citation limits are disclosed, though most literature mentions are unlinked. |
| subdivided-trees-e-positivity | supported | info | high | Theorems, coefficient formula, and examples match Lean declarations; the source conjecture is linked and scope is correctly limited. |

## Notable issues

- **Priority provenance loose (low).** `small-maximal-sidon-sets` attributes priority to Struik's 1994 thesis and an Etzion–Mounits question without links or DOIs; `sinkhorn-uniform-contraction` reports only an author-run search (`README:31`); `sparse-moment-extensions` calls the closure identity "known" without naming its source (`README:5`).
- **Unlinked literature (low).** `stabilizer-rank-galois` names several relevant works (Qassim et al., Peleg et al., Labib–Russo, stabrank repository, QIQC Zoo) while recording only one external scholarly link; `ssm-one-family` and `subdivided-trees-e-positivity` likewise have unlinked named mentions.
- **Outside-Lean bridges (low).** `small-noise-recovery` bases its identification with the Foucart–Liao sufficient condition on a note-level notation correspondence (`README:25`); `stabilizer-rank-galois` argues Clifford equivalence to the source's `|H>` state outside Lean. Both are disclosed.
- **CI evidence (info).** All records have statements and build instructions, but no group-level success evidence at pinned commit `fa9259a` is attached to individual records.
- **No material/critical defects found.** All 10 records are assessed as supported or supported with caveats; independent external-source resolution was not attempted in `data/citation_verification.json`, so external citation observations should be read as provenance gaps rather than defects.

## Per-record notes

- **sinkhorn-uniform-contraction** — 4 declarations; 11 files/1172 lines; 9 statement files; outside-Lean Birkhoff/Sinkhorn/Dobrushin citation disclosed.
- **small-maximal-sidon-sets** — 4 declarations; 13 files/1833 lines; 11 statement files; priority source unlinked, cited-not-read chain disclosed.
- **small-noise-recovery** — 1 declaration (null auto symbol, manually resolved at `Basic.lean:464`); 4 files/695 lines; source-condition translation outside Lean.
- **sparse-moment-extensions** — 1 declaration (null auto symbol, manually resolved at `ExactExtension.lean:16`); 54 files/7379 lines; two Lake libraries; "known" closure source absent.
- **spider-path-covers** — 4 declarations; 11 files/2824 lines; 9 statement files; scope caveat and source quote explicit.
- **ssm-function-composition** — 5 declarations; 26 files/4995 lines; 22 statement files; limitations on N/L disclosed.
- **ssm-one-family** — 4 declarations; 14 files/2304 lines; 12 statement files; existential K disclosed; companion explicit record exists.
- **ssm-one-family-explicit** — 4 declarations; 15 files/2511 lines; 13 statement files; explicit recursion and closed bound.
- **stabilizer-rank-galois** — 5 declarations; 10 files/1662 lines; 8 statement files; prior values/exhaustive certifications disclosed.
- **subdivided-trees-e-positivity** — 4 declarations; 8 files/1506 lines; 6 statement files; conjecture source linked and scoped.
