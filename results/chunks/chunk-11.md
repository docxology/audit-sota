# Chunk 11 audit

Data: [chunk-11.json](../../data/chunks/chunk-11.json) · Structured result: [chunk-11.json](./chunk-11.json) · Audited 2026-12-24.

| id | verdict | severity | confidence | one-line |
|---|---|---|---|---|
| lipsdp-exactness | supported | info | high | Lean-backed exactness theorem for LipSDP-Neuron on balanced weights matches the catalogue summary; all four declaration links resolve. |
| low-rank-kalman-bucy | supported_with_caveats | low | high | Lean-backed counterexample and covariance certificate match the summary; the unformalized decay estimate is disclosed only in Formal scope, and the source link is duplicated. |
| matrix-completion-threshold | supported | info | high | Threshold theorem and Conjecture 1 decision are line-linked in Lean and match the catalogue summary; only literature remarks sit outside Lean. |
| matrix-moments-crossed-lines | supported | info | high | Existence and least-rank theorems are line-linked in Lean and match the summary; cited-not-read background is disclosed. |
| matrix-moments-least-rank | supported | info | high | Least-total-rank formula for singular and positive-definite moment matrices is fully line-linked in Lean and matches the summary. |
| metzler-reachable-reduction | supported_with_caveats | low | high | Row-test criterion and perturbation obstruction are line-linked in Lean; metadata date and duplicate-link caveats are minor. |
| mub-ten-six-parity-classes | supported_with_caveats | low | high | Extensive MUB parity theorems resolve in 26 Lean links; catalogue title differs from README heading, with prior work credited. |
| nuclear-bias-dimension | supported | info | high | Size-two threshold for the nuclear-norm conjecture is line-linked in Lean and matches the catalogue summary. |
| nuclear-bias-pairs | supported | info | high | Measurement-number and matrix-completion thresholds are line-linked in Lean and match the catalogue summary. |
| odd-coefficient-lehmer-constant | supported_with_caveats | low | high | Mahler-measure bound is line-linked in Lean and matches the summary; DOI metadata and catalogue title need minor correction. |

## Coverage and evidence

- Occurs exactly once: 10/10 record ids, titles preserved from the chunk.
- Declaration-link audit: **56/56 links** resolve in the source clone at the stated file and line; all targets are theorem declarations with matching namespaces where a symbol is named; no `body_has_sorry`, and static scan finds zero `sorry`, `admit`, `axiom`, `native_decide`, or other forbidden tokens across the 10 projects. Only benign flags appear: `autoImplicit`, `set_option`, kernel-checked `decide`, and `maxHeartbeats`.
- Build metadata: all 10 records ship README, research PDF, GUIDE.pdf, a Lean project, pinned `leanprover/lean4:v4.33.1` toolchain, and Mathlib pin `0df444a360ea`. Nine have one Lake root; `mub-ten-six-parity-classes` has two (`MubSixMaximum`, `MubTenMaximum`).
- Reproducibility caveat shared by all records: the CI run at pinned HEAD `fa9259a` was cancelled; the latest successful workflow is at ancestor `e18ec6c6a4` (catalogue integrity finding CI-03). Per-record build success at HEAD is therefore not established.
- Priority language across the chunk is consistently hedged (“stated by us”, “in the sources we have read”) with named source papers; no overclaim was found. Where prior results are reused or restated (`mub-ten-six-parity-classes`, the nuclear-bias companion projects, the matrix-moment companion project), the READMEs disclose the credit or copying.

## Notable issues

1. **Low – `low-rank-kalman-bucy` certificate scope.** The finite-horizon certificate requires an exponential decay estimate for the implemented drift that README says “must be established” (README.md:19); `outside_lean_notes` is empty, so the non-formalized dependency is visible only in Formal scope.
2. **Low – provenance metadata for two records.** `low-rank-kalman-bucy` and `metzler-reachable-reduction` carry catalogue release date 2026-11-27 while their repository `first_added_date` is 2026-12-02, consistent with editorial release grouping rather than repository chronology.
3. **Low – title drift.** Catalogue/site titles for `mub-ten-six-parity-classes` and `odd-coefficient-lehmer-constant` are editorial reformulations that differ from the in-repo README H1 headings; summaries and theorem content still match.
4. **Low – citation metadata.** `odd-coefficient-lehmer-constant` has an extracted DOI field `10.5802/jtnb.721.pdf` containing a file suffix; `low-rank-kalman-bucy` and `metzler-reachable-reduction` link the same arXiv URL twice (duplicate-link flags), and `mub-ten-six-parity-classes` has two duplicate external link forms.
5. **Info – cited-not-read disclosures.** `matrix-moments-crossed-lines`, `matrix-moments-least-rank`, `mub-ten-six-parity-classes`, and `odd-coefficient-lehmer-constant` explicitly mark secondary or unread sources; citation resolution was not attempted in the audit dataset, so those links remain unverified rather than confirmed.

## Method notes

Each record was assessed with `critical_review.claim_evidence_audit`, `critical_review.citation_integrity_review`, `critical_review.reproducibility_assessment`, `critical_review.logical_coherence_review`, `osint_integrity.claim_provenance_verification`, `research_methods.evidence_grading`, and `research_methods.analytic_confidence_assessment`. Verdicts are based on static evidence (README claims, declaration-link resolution, static token scan, citation metadata, repository history); no Lean build or mathematical proof adjudication was performed by this chunk.
