# Chunk 14 audit — sotaresearch.org catalogue (10 records)

- **Audit date:** 2026-12-24
- **Source pin:** `fa9259a13ae1a2f902e2bbe50e4909ff180f4154` (`continuable-intelligence/continuable-intelligence-mathematical-results`)
- **Detailed JSON:** [chunk-14.json](chunk-14.json)
- **Methods applied:** all seven core CogSecSkills methods — `critical_review.claim_evidence_audit`, `critical_review.citation_integrity_review`, `critical_review.reproducibility_assessment`, `critical_review.logical_coherence_review`, `osint_integrity.claim_provenance_verification`, `research_methods.evidence_grading`, `research_methods.analytic_confidence_assessment`.

## Summary table

| id | verdict | severity | confidence | one-line |
|---|---|---|---|---|
| prescribed-unobservable-kernel | supported_with_caveats | low | high | Criterion and five-state example are Lean-linked and accurate; complexity/minimal-realization claims are note-only, disclosed only in Lean README; citations otherwise verified. |
| projected-competitive-spectral-radius | supported | info | high | Hilbert-mesh bound and fine-grid counterexample match README and Lean declarations; source interpolation question verified; CI build evidence is ancestor-reused. |
| psd-tar-hamilton-cycle | supported_with_caveats | low | medium | Hamilton cycle and capped obstructions are Lean-linked and accurate; source question attribution plausible but source full text unverified; CI ancestor-reused. |
| quadratic-line-coprime-mappings | supported_with_caveats | low | high | Theorem, corollary and nine fields match Lean links; source §5 prediction quote verified; scope wording relies on disclosed reading of source; CI ancestor-reused. |
| quantum-reset-speed-limit | supported_with_caveats | low | high | Reachability and spectral infimum theorems match Lean links; classical case, Theorem 8 and quotation verified; limited novelty search undocumented; CI ancestor-reused. |
| qubit-mub-blocks | supported_with_caveats | low | high | BlockThree theorem and qMUB value match Lean links and verified source; scope excludes non-block pairs and duplicates QubitMub files; CI ancestor-reused. |
| qubit-mub-incompatibility | supported | info | high | d=3 least-robustness theorem and two-class lower bounds match Lean links; source conjecture quote verified; d>=4 open is explicit; CI ancestor-reused. |
| qubit-ppt-no-symmetric-extension | supported_with_caveats | low | high | Explicit PPT state, certificate and padding match Lean links and arithmetic; cited lemmas/source quotes verified; novelty search unarchived; CI ancestor-reused. |
| qutrit-superactivation-certificate | supported_with_caveats | low | high | Channel, coherent/private information bounds and integer inequality match Lean links; source example quote verified; 'smallest known' is dated; CI ancestor-reused. |
| rational-plateau-gap | supported_with_caveats | low | high | Height/exclusion theorem matches Lean links; Morris-Sidorov and Hare et al. sources verified; endpoint identification and next step outside Lean, disclosed; CI ancestor-reused. |

## Notable issues and observations

1. **Pinned-commit CI caveat (all 10).** Every project has static Lean linkage (`declaration_links` found, lines in range, theorem bodies without `sorry`; forbidden-token counts zero) and successful ancestor/reused build evidence from workflow run 48877345746 at `7ee92fce` (initial run 46982714685 at `dc2042a` also built the three 27 Nov projects). No successful workflow run exists at the pinned commit `fa9259a` — run 51438228280 was cancelled. No independent Lean build was executed in this audit; mathematical proof correctness beyond static linkage remains not independently assessed.

2. **Non-Lean qualifications can sit only in the Lean README.** `prescribed-unobservable-kernel` README:23 mentions polynomial-time bit-complexity, rational-to-real feasibility and minimal-realization arguments without flagging that only `finite_test`/related algebraic identities are Lean-checked; disclosure is in `lean/README.md`. `rational-plateau-gap` similarly discloses the Morris–Sidorov endpoint identification and the abstract next-step argument as outside Lean (README:37) — good disclosure, but the catalogue summary's plateau-denominator framing is narrower than the wider-data theorem (README:17). `qubit-mub-blocks` has no Outside-the-Lean section in `lean/README.md`; its cited-not-formalised list is only in README:28.

3. **Priority/novelty wording is generally scoped and attributed, with two residual search gaps.**
   - `quadratic-line-coprime-mappings`: source prediction and quote verified in the Zenodo paper; “exactly as they posed it” depends on the authors' disclosed reading (README:30).
   - `quantum-reset-speed-limit`: classical case, Theorem 8/Corollary 8.1 and the “quantum counterpart of the problem” quotation verified in arXiv:2609.38382v1, but the limited novelty statement “in the sources we read” has no search log.
   - `qubit-ppt-no-symmetric-extension`: novelty is appropriately limited to a recorded 11 December 2026 search whose coverage is described (README:63), but no query/result log is archived.
   - `qutrit-superactivation-certificate`: “smallest known” is quoted from the 2013 source and not revalidated for 2026; optimality/minimality are expressly disclaimed.

4. **Citation metadata and quoted claims were checked where sources were accessible.** All 18 per-record external links (16 arXiv link entries across 14 unique arXiv IDs, plus 2 DOIs) resolved; authors/titles match. Content checks confirmed: Cortese et al. Proposition 3; Akian et al. §VI question to avoid full interpolation; Curtis–Flagg–Hogben DOI metadata (full text unavailable); Carlos et al. §5 prediction quote; Fernández de Bobadilla et al. Theorem 8/Corollary 8.1 and quote; Designolle–Farkas–Kaniewski §IV.C.2 conjecture, Eq. (80) and quote; Paddock–Chen Lemma 3 and Doherty–Parrilo–Spedalieri hierarchy quote; Ozols–Smith–Smolin quoted example; Hare et al. §9 Questions 2–3 and Morris–Sidorov Theorem 2.3(ii)–(iii)/Corollary 6.6. No fabricated or distorted citations were found.

5. **Direct arithmetic spot checks passed.** `qubit-ppt-no-symmetric-extension`: `sum c_p m_p = -52` and all coefficients of `q(z)x(z)` positive with minimum `4823/16` (README:46–52). `qutrit-superactivation-certificate`: table sum 381 and `1143(I_B-I_E) ≥ log 32` imply the stated `3/1000`/`3/2000` bounds; the inequality is kernel-checked by `decide +kernel`. `rational-plateau-gap`: slope 2/5 value ≈0.7494 and `H = 1042568^5`. `psd-tar-hamilton-cycle`: displayed cycle has 22 distinct sets with closing repeat.

6. **Specific record caveats.**
   - `psd-tar-hamilton-cycle` confidence is medium because the Springer article full text could not be retrieved, so the §4.1 existence-question attribution remains unverified.
   - `qubit-mub-blocks` copies 22 `QubitMub` Lean files unchanged from `qubit-mub-incompatibility` (three extras omitted); shared files are identical, but the duplication is a maintenance/drift risk (also noted in catalogue-integrity CI-09).
   - `qubit-ppt-no-symmetric-extension` summary wording “rules out a nonnegative extension diagonal” is imprecise; the proof uses only the diagonal entries of a putative extension.
   - `qutrit-superactivation-certificate` catalogue summary omits the private-information ≥3/1000 clause proved in the theorem.
   - `qubit-mub-incompatibility` summary compresses the numeric overlap thresholds 697/1000 and 681/1000 into “at most one or two large overlaps”.

## Strengths across the chunk

- All 10 records have README, research PDF, GUIDE.pdf, Lean project, Lean README, pinned Lean `v4.33.1` toolchain and one Lake root; all 31 checked declaration links resolve at the stated lines and are theorems with no `sorry`-containing bodies.
- All records link their central theorem to a named Lean declaration and the non-Lean/cited material is either disclosed in README or (for the three 27 Nov records) in `lean/README.md`.
- Source quotations in the READMEs checked against available PDFs are accurate and in context; the numeric certificates checked independently agree.

## Gaps across the chunk

- No direct successful Lean build at the pinned commit; proof validity beyond static checks and CI ancestor evidence is unverified in this audit.
- Several primary-source full texts (notably the Curtis–Flagg–Hogben journal article) were not accessible; some named references in `qubit-ppt-no-symmetric-extension` lack URLs/DOIs.
- Novelty/literature-search claims in `quantum-reset-speed-limit` and `qubit-ppt-no-symmetric-extension` lack archived search logs; `qutrit-superactivation-certificate`'s “smallest known” is time-sensitive.
- Duplicated `QubitMub` Lean library files across two projects risk future drift.
