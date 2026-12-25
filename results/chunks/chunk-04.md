# Chunk 04 audit — SOTA RESEARCH catalogue

**JSON:** [chunk-04.json](chunk-04.json) · **Schema:** [AUDIT_SCHEMA.md](../AUDIT_SCHEMA.md) · **Audited:** 2026-12-24 · **Records:** 10

All seven core CogSecSkills methods were applied to every record: `critical_review.claim_evidence_audit`, `critical_review.citation_integrity_review`, `critical_review.reproducibility_assessment`, `critical_review.logical_coherence_review`, `osint_integrity.claim_provenance_verification`, `research_methods.evidence_grading`, `research_methods.analytic_confidence_assessment`.

## Summary table

| id | verdict | severity | confidence | one-line |
|---|---|---|---|---|
| `borcea-one-variance-degree-four` | supported_with_caveats | medium | high | Strong Lean-checked quartic proof with valid declarations; caveats are undisclosed 21 Dec withdrawal/republication and three unresolved citations. |
| `bordered-horn-copositive-six-parrilo` | supported_with_caveats | medium | high | Valid Lean equivalence for bordered Horn copositivity and K_6^(1); caveat undisclosed 21 Dec withdrawal/republication and one duplicate citation. |
| `borsuk-projectors-eleven` | supported_with_caveats | low | medium | Lean-checked explicit 11-cell cover of R^4 projector set; 'settle' wording qualified by disclosed earlier certification; all six citation links unresolved. |
| `casas-alvero-support-f1` | supported_with_caveats | medium | high | Uniform Lean proof excluding Casas–Alvero support {2,q,2q−1} at q≥15; caveats undisclosed 21 Dec withdrawal and disclosed prior-manuscript overlap. |
| `cell-gramian-output-control` | supported_with_caveats | low | high | Clean Lean formal-scope reachability and three-qubit invariant; no Statement.lean and CI only ancestor-reused. |
| `chebyshev-center-location` | supported_with_caveats | low | high | Lean formal-scope counterexample forcing Chebyshev centers off subspace; no Statement.lean, CI ancestor-reused, reflection case outside Lean. |
| `chebyshev-center-regularization` | supported_with_caveats | low | high | Lean iff characterization of Chebyshev-center recovery by regularizers; summary compresses Theorem 2 ambiguously and novelty framing is qualified only later. |
| `chowla-cosine-doubling` | supported_with_caveats | low | high | Lean n^(1/3) cosine-sum bounds for structured sets; honest disclosures, but all-set counterexample rests on unbuilt external claim. |
| `chromatic-memory-borel-games` | supported_with_caveats | low | high | Lean exact chromatic-memory threshold for restricted-observation tree games; no Statement.lean, CI ancestor-reused, Witsenhausen attribution uncited. |
| `circulant-copositive-six-parrilo` | supported_with_caveats | low | high | Lean proof that circulant copositive 6×6 unit-diagonal matrices lie in K_6^(2); scope properly restricted, cited-not-read dependencies disclosed. |

## Notable issues

### 1. Release provenance — 3 records are undisclosed 21 December republications (CI-02, medium)

`borcea-one-variance-degree-four`, `bordered-horn-copositive-six-parrilo` and `casas-alvero-support-f1` (all dated 2026-12-23) were first added in `b520eda` (2026-12-21, "Publish 21 December 2026: 13 new result(s)"), deleted in withdrawal commit `e18ec6c`, and re-added in `00d8007`/`fa9259a` on 2026-12-23. `publication_history.withdrawn_then_readded = true` and `first_add_outside_release = true` for each. The site/README 23 December "18 results" release presents them as new and omits the 21 December publication and withdrawal. This is a transparency/provenance defect rather than a mathematical error, and the single common cause of the three `medium` severities in this chunk.

### 2. CI status at pinned HEAD — cancelled workflow, but successful per-group jobs (CI-03 nuance)

The workflow run for pinned `fa9259a` (run `51438228280`) concluded **cancelled**, because the group 1 job was cancelled. However, jobs for groups 2–5 concluded **success**. Consequences for this chunk:

- **Direct pinned job success:** `borcea-one-variance-degree-four` (group 2) and `bordered-horn-copositive-six-parrilo` (group 5) were built successfully at `fa9259a` inside that cancelled run.
- **Ancestor-reused only:** the other eight records have no direct pinned build. Seven reuse run `48877345746` at `7ee92fc` (group 4: borsuk, chowla; group 3: cell-gramian; group 5: chebyshev-center-location, chromatic, circulant; group 2: chebyshev-center-regularization) and `casas-alvero-support-f1` reuses run `50927171072` at `e7d8a` (group 4).

The catalogue-level claim "no successful Lean workflow run covers pinned HEAD" is therefore correct at run level but needs job-level qualification; conversely, "Lean checked" at HEAD is demonstrated only by job-level conclusions and the reuse rule, not by a fresh audit or kernel re-check.

### 3. Lean linkage and static scan — all 10 projects clean; 3 lack Statement.lean

- 44/44 README declaration links resolve to existing files with lines in range and matching names/namespaces.
- All 10 projects have `forbidden_token_total = 0`: no `sorry`, `admit`, `axiom`, `native_decide`, `unsafe`, or `run_cmd` in code; all pin `leanprover/lean4:v4.33.1` and Mathlib `0df444a`. `decide` counts (2–11) occur on fixed/small checks (e.g., bordered-horn `Fin 5`/`Fin 6` tables).
- **Statement files present (7):** borcea, bordered-horn, borsuk, casas-alvero, chebyshev-center-regularization, chowla, circulant.
- **No dedicated Statement.lean (3):** `cell-gramian-output-control`, `chebyshev-center-location`, `chromatic-memory-borel-games`. All three are labelled "Formal scope" rather than "Formal verification", and their README links point directly to theorem declarations inside proof files; this is a disclosed structural limitation, not a mismatch.
- One heuristic static mismatch — `ChowlaDoubling.Smoothing.core` in `chowla-cosine-doubling` — is a false positive: the declaration is `theorem Smoothing.core` inside `namespace ChowlaDoubling` (`Core.lean:14,169,358`), so the README title is the exact full name.
- No kernel rebuild or `#print axioms` was performed by this audit. The README claims "Lean proves every numbered statement ... using only `propext`, `Classical.choice` and `Quot.sound`" are consistent with the clean static scan and CI job results but remain unverified at kernel level here.

### 4. Summary accuracy — 9 match, 1 partial

All summaries are faithful condensations except `chebyshev-center-regularization`, rated **partial**: its clause "the same holds for a fixed observation map and all orthogonal projections" omits Theorem 2's actual condition that **Λ is a scaled projection** (README:17). The cell-gramian summary's "at every amplitude" is not in the README prose but is supported by the Lean theorem `real_two_channel_actual_observable_invariant` quantifying over all real amplitude functions (`ObservableInvariant.lean:81`).

### 5. Citations — mostly resolved, with clustered unresolved external claims and disclosed secondary citations

- **Resolved with matching authors:** cell-gramian (2/2 arXiv, same source paper), chebyshev-center-location (1/1 DOI, Foucart–Liao), chromatic (1/1 arXiv), chebyshev-center-regularization (2/3 arXiv, dossier unresolved), circulant (2/2 arXiv), bordered-horn (4/4 unique arXiv; one repeated link), chowla (2/4 arXiv; erdosproblems and GitHub repo unresolved), casas (2/5 arXiv resolved; 1 not attempted and 2 GitHub unresolved), borcea (3/6 resolved; Schubr Zenodo and two GitHub links unresolved), borsuk (**0/6 resolved** — OpenAI preprint, erdosproblemaday certification, two numerical-cover repos, verification bundle, Kalai blog).
- Heuristic flags are not substantive defects: borcea link text names authors + "Conjecture 1" rather than paper title; casas link text "centred normal form of Marashdeh" vs paper title; chowla year mismatch compares quoted Chowla 1965 with Bedert 2025.
- **Cited-not-read** disclosed: borsuk 1 (Grinsztajn, Walkup), chowla 3 (Chowla 1965 via Bedert, Gowers, Balog–Szemerédi), circulant 2 (Dickinson et al. and scaling results via Laurent–Vargas). The lean READMEs for casas and chebyshev-center-regularization add further cited-not-read notes outside the record README.
- CP-07's catalogue-only link for bordered-horn appears to be a URL-normalization artifact: README:9 contains the same circulant GitHub URL.

### 6. Priority and novelty wording — qualified, with two headline tensions

- `borsuk-projectors-eleven`: "We settle the case of the upper bound, for one set, of the question that OpenAI leave open" is immediately qualified in the same paragraph by disclosure that eleven had been reported numerically and certified earlier by a computer-assisted exact computation; the contribution is the explicit-inequality Lean-checked cover.
- `chebyshev-center-regularization`: "We answer the two questions ... as remaining" is qualified at README:32 by the concessions that the first "no" follows from the dossier's own example and the positive half of Theorem 2 gives no new answer, only a different proof; the necessity halves are hedged by a dated search.
- `circulant-copositive-six-parrilo`: "We settle the case of circulant matrices of Question 5.1" is bounded to the circulant subcase, with the restriction proven proper and the source's quantifier prefix explicitly attributed.
- `chowla-cosine-doubling` frames its results as "a precise form, stated by us" for structured classes; `borcea` and `casas` say "independent" and disclose stronger/overlapping results. No record claims mathematical priority over established results; the two headline tensions above are low-severity framing issues, not overclaims of theorem truth.

### 7. Catalogue-wide caveats affecting this chunk

- No repository license (CI-07) applies to all 10 records' PDFs and Lean sources.
- The 23 December release-count composite (CI-02) affects the three republished records listed above.
- External specialist proof validity was not adjudicated; all verdicts here are based on static source inspection, README/paper text, publication metadata, and the supplied audit datasets.
