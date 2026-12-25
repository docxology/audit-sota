# Chunk 15 audit — SOTA RESEARCH catalogue

**Records:** 10 · **Audited:** 2026-12-24 · **Machine-readable result:** [chunk-15.json](chunk-15.json)

**Methods applied to every record:** `critical_review.claim_evidence_audit`, `critical_review.citation_integrity_review`, `critical_review.reproducibility_assessment`, `critical_review.logical_coherence_review`, `osint_integrity.claim_provenance_verification`, `research_methods.evidence_grading`, `research_methods.analytic_confidence_assessment`.

## Summary table

| id | verdict | severity | confidence | one-line |
| --- | --- | --- | --- | --- |
| reachable-predecessors | supported_with_caveats | low | medium | Accurate summary and clean Lean links; caveats are cancelled HEAD CI, no kernel check here, missing Statement.lean, and no catalogue credit for Bouyer et al. |
| real-complex-output-feedback | supported_with_caveats | low | medium | Claims match README and linked Lean theorems; caveats are cancelled HEAD CI, no kernel check, and catalogue credit missing for Rosenthal and Sottile. |
| ridge-depth-separation | supported_with_caveats | info | medium | Theorem and scope match README/Lean statements and static scan is clean; proof is not kernel-checked and source quote is not independently retrieved. |
| root-lines-grothendieck | supported_with_caveats | low | medium | Formalized theorems and summary align; unverified source-contrast claim, missing Pokutta credit, outside-Lean equality remark, and cancelled HEAD CI remain caveats. |
| scalar-target-sdp | supported_with_caveats | info | medium | Accurate condensation with verified minimax triple and sound scoped refutation; caveats are no Statement.lean, cancelled HEAD CI, and no kernel rerun. |
| sector-three-by-three-excess | supported_with_caveats | low | medium | Certificate and data reproduced numerically; Lean links and disclosures are sound; caveats are duplicate link, outside-Lean size argument, and cancelled HEAD CI. |
| sector-two-by-two-constant | supported_with_caveats | low | medium | Scoped 'settles' claim matches Lean statement and README; caveats are duplicate link, missed outside-Lean extraction, and cancelled HEAD CI. |
| sectorial-product-eigenvalues | supported_with_caveats | low | medium | Seven-part theorem and constants align with README and Lean statements; caveats are attribution gap, missed outside-Lean extraction, and cancelled HEAD CI. |
| seidel-volume-sampling | supported_with_caveats | low | medium | Summary and Lean statements align with reported constant and attribution; caveats are missing report/Holden credit, loose 'shifted Seidel' wording, and cancelled HEAD CI. |
| sharp-sdp-regularizer | supported_with_caveats | low | medium | Factor-two bound and sharpness match README and Lean link; caveats are outside-Lean tangency scope, no Statement.lean, and cancelled HEAD CI. |

## Notable issues

### Cross-record

- **CI at pinned HEAD is cancelled for every record.** All 10 projects carry the disposition `reuse_ancestor_direct` from successful run `48877345746` at `7ee92fce` (11 Dec); the run for `fa9259a` concluded `cancelled`. No direct kernel verification at HEAD is available from CI. No forbidden token (`sorry`, `admit`, `axiom`, `native_decide`) was found in any project; static scans are otherwise clean.
- **No kernel build was executed in this chunk audit.** Main theorem claims are therefore marked `not-assessable` for proof validity, while statement existence, link targets, statement-file presence and scope disclosures were checked directly. All declaration links (31/31 across the 10 records) resolve to declarations at the cited lines with `body_has_sorry=false`.
- **Catalogue attribution gaps (CI-04 pattern).** Four records cite named authors but appear with no credited name in `sources/site/assets/papers.js`: `reachable-predecessors` (Bouyer, Fijalkow, Randour, Vandenhove), `real-complex-output-feedback` (Rosenthal, Sottile), `sectorial-product-eigenvalues` (Drury, Lin, Mao, Qiu, Ringh, Wang), and `seidel-volume-sampling` (Simons report authors / S. Holden). `root-lines-grothendieck` lists five of six named authors and omits **S. Pokutta**.
- **Outside-Lean extraction misses "Not claimed in Lean" phrasing.** `sector-two-by-two-constant` (README:37) and `sectorial-product-eigenvalues` (README:32) explicitly scope out results with "Not claimed in Lean", and `scalar-target-sdp` / `sharp-sdp-regularizer` carry outside-Lean sections only in `lean/README.md`; the dataset's `outside_lean_notes` field is empty for all four. Disclosures are present in the source documents, so this is an extraction/catalogue gap, not an undisclosed claim.
- **No external citation was resolved or retrieved.** Link resolution was not attempted in the citation dataset; all attribution and "as quoted in the source" judgments rest on the README's own links and quotations.
- **Three records have no `Statement.lean`:** `reachable-predecessors`, `scalar-target-sdp`, `sharp-sdp-regularizer`; their statements are inline in the linked Lean files. Seven records have `Statement.lean`.

### Per-record highlights

- **reachable-predecessors** — Direct Lean link at `ProgressFibers/Basic.lean:415`; summary matches README; no Statement.lean; Bouyer et al. uncredited in catalogue; synthesis complexity explicitly left open.
- **real-complex-output-feedback** — Four resolving links (`main`, `hasGapOf_iff`, `IsHurwitz.two`, `plant_three`); n=3 polynomial example checked algebraically; literature remarks outside Lean disclosed; citation credit missing.
- **ridge-depth-separation** — Statement.lean matches Theorem 1/3 quantifiers; outside-Lean earlier-work remark disclosed with Daniely cited-not-read; "settles" scoped to depths 2/3 and polynomial radius; summary slightly compresses "at most C d^3".
- **root-lines-grothendieck** — Theorems 1–2 formalized; k=3 values checked (L1=6, Q=8, ratio 4/3); unverified claim that Theorem 2 for d=8 contradicts Designolle–Vértesi–Pokutta; Pokutta missing from evidence map; outside-Lean equality remark disclosed.
- **scalar-target-sdp** — Summary is a non-verbatim editorial condensation with ambiguous "exceeds its square"; feasible triple (25,5,5/6) and F(u) minimum checked numerically; no Statement.lean; scope limited to real planar scalar example.
- **sector-three-by-three-excess** — Independent numerical reproduction of the certificate: B Hermitian, sector inclusion margins 0.7046/0.6893, norm gap 3.41740 > 3.41221, ratio 1.578398, tau=0.1989 < tan(pi/16); exact inequality uses kernel `decide +kernel` (not `native_decide`); duplicate arXiv link; outside-Lean broader-size argument disclosed.
- **sector-two-by-two-constant** — Scoped "settles" claim for the printed formula only; four resolving links; sample values at pi/8 and pi/4 endpoint consistent; duplicate arXiv link; "Not claimed in Lean" missed by extractor.
- **sectorial-product-eigenvalues** — Seven-part theorem and Statement.lean; special-case alpha=beta=pi/6 constants check (4/9, 4); search-dated novelty hedge; attribution map empty despite named related sources; "Not claimed in Lean" missed by extractor.
- **seidel-volume-sampling** — R(4,2)=1.1459 and q=3 bound 1.051 checked; attribution to Holden and Simons workshop explicit in README but absent from catalogue map; "shifted Seidel" paraphrase loose; outside-Lean literature remark disclosed.
- **sharp-sdp-regularizer** — `factor_two` link resolves; summary accurate condensation; tangency argument for individually-strict case disclosed only in `lean/README.md` ("Argued in the note"); no Statement.lean; authors credited and DOI question linked.

## Overall

All 10 records are **supported_with_caveats** on the available evidence: summaries align with README/site text, formal statements and declaration links are present and internally consistent, and scope/outside-Lean disclosures are generally careful. The main remaining uncertainty is verification-level (cancelled pinned-HEAD CI and no kernel rerun in this audit) plus metadata-level issues (attribution gaps, extraction misses, duplicate links, missing `Statement.lean` in three projects, and unresolved external sources). No mathematical claim is flagged as false or as an overclaim without evidence; specialist proof validity remains `not-assessable` here.
