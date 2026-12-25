# Chunk 19 audit — SOTA Research catalogue

- Audited: 2026-12-24
- Records: 10 (all covered exactly once)
- Machine-readable result: [chunk-19.json](chunk-19.json)
- Schema: [../AUDIT_SCHEMA.md](../AUDIT_SCHEMA.md)
- Methods applied: `critical_review.claim_evidence_audit`, `critical_review.citation_integrity_review`, `critical_review.reproducibility_assessment`, `critical_review.logical_coherence_review`, `osint_integrity.claim_provenance_verification`, `research_methods.evidence_grading`, `research_methods.analytic_confidence_assessment`

## Summary table

| id | verdict | severity | confidence | one-line |
|---|---|---|---|---|
| two-colour-rado-numbers | supported_with_caveats | info | medium | Lean declarations match both theorems and priority is anchored to the named conjectures; no kernel build or external source retrieval was performed. |
| two-column-equality | supported_with_caveats | low | medium | Statements match the n>=5 equality theorem and priority is carefully hedged; unlinked earlier-work names and absent kernel verification are the caveats. |
| two-moves-on-bipartite-polytopes | supported_with_caveats | low | medium | Correctness and complexity claims are formalized and scope is explicit; README links omit timing theorems, build recipe skips cache retrieval, and no kernel check ran. |
| unitary-evolution-dilations | supported_with_caveats | info | medium | Criterion and counterexample are formalized with matching statements and a benign axiom-audit run_cmd; named question is clear, but no kernel build was performed. |
| varopoulos-quadratic-constant | supported_with_caveats | low | medium | Three-part constant theorem matches formal statements and prior attribution is transparent; the cited Gupta–Ray version conflict and no kernel build remain open. |
| vertex-cover-reconfiguration-kernel | supported_with_caveats | low | medium | Kernel theorem formalizes both move rules and exact bounds; open-problem framing is explicit, but DOI source was not retrieved and verification is static. |
| vicinal-prefix-counting | supported_with_caveats | low | medium | Upper bound, exact count and single-component attainment are formalized and the FPT question is left open; build skips cache retrieval and no kernel check ran. |
| volume-sampling-gap | supported_with_caveats | low | medium | Exact double-spectrum formula and strict gap are formalized with matching statements; summary numbers check out, but outside-Lean metadata is incomplete and no kernel build ran. |
| weyl-divisible-not-generated | supported_with_caveats | low | medium | Theorems and explicit channel are formalized and attribution is carefully bounded; external literature and a mis-mapped derived mention are minor caveats. |
| wigner-dilation-bounds | supported_with_caveats | low | medium | Almost-sure interval, d>=17 separation and fixed-level convergence are formalized; summary's directed-gap formula is from note/Lean, and no kernel build ran. |

## Notable issues and summary

**Overall.** All ten records pass static linkage checks: **28/28 README declaration links resolve** to lines in the source clone whose Lean declarations match the link labels, and all ten formal statements match the stated README results (`StatementSquare`, `StatementProduct`, `TwoColumnEquality.Statement`, `VaropoulosConstant.Statement`, `WeylDivisible.Statement`, and theorem-level statements elsewhere). Static scan of the ten projects finds **no `sorry`, `admit`, `axiom`, `opaque`, `unsafe`, or `native_decide`**. All ten summaries match the README Result and site `papers.result`; no overclaiming priority language was found.

**Verification caveat (all records).** CI at pinned commit `fa9259a13ae1a2f902e2bbe50e4909ff180f4154` was cancelled (run `51438228280`); earlier repo-level runs succeeded on 12-05, 12-11 and 12-22, but no per-record kernel build was run in this audit. Verdicts therefore rely on static statement/declaration checks, not independent Lean compilation; confidence is medium throughout.

**Lean-specific observations.**
- `unitary-evolution-dilations` has one `run_cmd` static flag at `lean/UnitaryDilation.lean:12–31`; it is a benign transitive-axiom audit (allowed `propext`, `Classical.choice`, `Quot.sound`), not a proof bypass.
- `two-moves-on-bipartite-polytopes` complexity claims (O(n(n+m)) time, O(n+m) space) are formalized at `Timing.lean:92,102,139` but only the two `RouteCorrectness` declarations are linked from the README.
- `vicinal-prefix-counting` exact count and single-component connectivity are formalized at `Exponent.lean:22` (`half_component_card`) while the README links only `half_exponent_attained` at L31.
- `varopoulos-quadratic-constant`: `Core.lean#L65` `three_pairs` is a `lemma` (link kind metadata says theorem).

**Build recipe differences.** `two-column-equality` has two libraries (`SeidelVolumeSampling`, `TwoColumnEquality`) and `vertex-cover-reconfiguration-kernel` has two (`ResidualFlow`, `VertexCoverKernel`). Five records omit `lake exe cache get` from their build recipe (`two-moves-on-bipartite-polytopes`, `vertex-cover-reconfiguration-kernel`, `vicinal-prefix-counting`, `volume-sampling-gap`, `wigner-dilation-bounds`); the other five include it.

**Citation / provenance issues.**
- `varopoulos-quadratic-constant`: README:17 transparently flags that Gupta–Ray v3 Remark 3.6 reports an unpublished lower bound 1.2323 incompatible with c* < 1.2314, while v2 prints 1.2313; the conflict is unresolved because neither paper version was retrieved. Number/lower bound are credited to Grinshpan et al. Remark 6.2; upper bound is claimed as added.
- `weyl-divisible-not-generated`: README correctly links Davalos–Ziman–Pineda / Theorem 4 to arXiv:1812.11437v4, but derived `cited_author_mentions` metadata assigns that name and reference to arXiv:2009.06666v3. Five literature names at README:43 (Johansen and Ramsey; Robert; Baake and Sumner; Sadri et al.; Shahbeigi et al.) have no identifiers. Priority disclaimers ("question of Caro and Graswald is not answered here") are exemplary.
- `two-column-equality`: earlier-work names at README:25 (Holden; Mandal–Mehatari; a companion note) lack identifiers.
- `volume-sampling-gap`: structured `outside_lean_notes` is empty although README:25,29 explicitly states the arbitrary-dimensional determinant-weighted identity is supplied in the research note and scopes other spectra outside the formula (metadata extraction gap, not a record defect).
- `two-colour-rado-numbers`: literature Theorems 3.5/3.6 and Banerjee's bound are text-only mentions; source paper link exists.
- `wigner-dilation-bounds`: summary's directed-gap bound `(sqrt(d)/4 - 1)/sqrt(d)` is absent from README Result but matches research note Theorem 3 and Lean `GUEExactInterval.lean:30–31`; verified consistent. Dataset "first" priority triggers are lexical false positives.

**Priority claims.** Eight records frame answers/contributions relative to named sources (Rado, two-column, two-moves, unitary, Varopoulos, vertex-cover, volume-sampling-gap, Weyl); `vicinal-prefix-counting` explicitly leaves the FPT question open, and `wigner-dilation-bounds` makes no novelty claim. All are well-supported or appropriately hedged; none overclaims priority.

## Per-record next checks

- **two-colour-rado-numbers** — Build under v4.33.1 at fa9259a; `#print axioms` for `main_square` and `main_product`.
- **two-column-equality** — Fetch arXiv:2602.05394v3 §4.2/Problem 4.7 to confirm question wording; build at fa9259a.
- **two-moves-on-bipartite-polytopes** — `lake exe cache get && lake build`; compare `Timing.lean` bounds with README claims.
- **unitary-evolution-dilations** — Build and confirm `run_cmd` axiom audit prints only `propext`, `Classical.choice`, `Quot.sound`.
- **varopoulos-quadratic-constant** — Fetch arXiv:1611.06726 v2/v3 and arXiv:1208.2288 Remark 6.2; resolve 1.2323/1.2313 conflict; build.
- **vertex-cover-reconfiguration-kernel** — Resolve DOI `10.4230/LIPIcs.STACS.2026.19` §1; build `VertexCoverKernel` at fa9259a.
- **vicinal-prefix-counting** — `lake exe cache get && lake build`; inspect `Exponent.lean:22,31` against README:13.
- **volume-sampling-gap** — Build at fa9259a; verify `Scaling.lean` closed forms; repair outside-Lean metadata extraction.
- **weyl-divisible-not-generated** — Build and inspect axioms; resolve arXiv:2009.06666v3 §5 and arXiv:1812.11437v4 Theorem 4; correct derived mention mapping.
- **wigner-dilation-bounds** — `lake exe cache get && lake build`; inspect axioms for `ae_gue_exact_dilation_interval` and `ae_half_gue_matrixRange_hausdorff`.
