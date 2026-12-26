---
id: ISSUE-113
title: "threshold-entropy-product-measures omits Uyar's 12 December 2026 answer to Shmalo's question with constant 35/4"
severity: medium
priority: P2
category: attribution
labels: ["attribution", "literature"]
confidence: high
submit_ready: true
affected: ["problems/threshold-entropy-product-measures/README.md:3,21,43", "problems/threshold-entropy-product-measures/lean/README.md:3", "README.md:430-431", "https://doi.org/10.5281/zenodo.25126903", "https://aliuyar.dev/math/fourier-entropy-influence-product-spaces/", "commit d4a06d49ec8641a3e308f8447216cdc5d2685bb2"]
source_finding_ids: []
source_candidate_ids: []
---

## Summary

The record at `problems/threshold-entropy-product-measures/README.md:3` presents its Theorem 1 (`C <= 1300`, explicit `C = 2(2c_0+8+16 ln 2+264 ln 4+10)/ln 2 ≈ 1294.6`) as answering Shmalo's §9.2 question "exactly as he posed it", and states that "the uniform constant was not found elsewhere in a search of 24 November 2026". The record's first commit (`99d5fe0`) is dated 5 December 2026.

Ali Uyar's Zenodo record *Fourier Entropy and Influence on Product Spaces: Weighted Thresholds, Transfer, and Spectral-Superset Counterexamples* (v2, DOI `10.5281/zenodo.25126903`, publication date 12 December 2026; author page `https://aliuyar.dev/math/fourier-entropy-influence-product-spaces/`) was posted seven days after the record's first commit and after its 24 November 2026 search cutoff. Its verified description states: "For a regular Boolean function of independent signs, the nonempty variance-corrected Fourier entropy in bits is at most 35/4 times spectral influence minus variance. This includes every weighted threshold and answers Shmalo's question in §9.2 of arXiv:2610.16069v1." The constant `35/4` is far sharper than the record's `≈ 1294.6`, and the source PDF also reports Lean 4.35.0 checks of five results, including the weighted threshold bound, with peer review pending.

This is a literature-status attribution issue, not a priority claim against the record's own theorem. The record's theorem, explicit constant and independent proof remain valid and were produced before Uyar's posting; the defect is that the record's summary, formalization notes and catalogue summary do not mention the 12 December 2026 independent answer. Uyar's work is unrefereed and not independently verified here, so the fix should cite it with that qualification.

## Impact

Readers of `problems/threshold-entropy-product-measures/README.md:3` are told that the record answers Shmalo's question "exactly as he posed it" and that a uniform constant was not found in a 24 November 2026 search, without being told that Uyar posted an independent answer with constant `35/4` on 12 December 2026. Readers of `problems/threshold-entropy-product-measures/lean/README.md:3` see only the question source (Shmalo, arXiv:2610.16069v1, Section 9.2) and no mention of Uyar, and the catalogue summary at `README.md:430-431` likewise reports only `C <= 1300`. The record's own theorem, proof and Lean declarations are unaffected; the omission is incomplete state-of-the-question attribution and a sharper constant known after the record's search cutoff.

## Evidence

- `problems/threshold-entropy-product-measures/README.md:3` (commit d4a06d49ec8641a3e308f8447216cdc5d2685bb2) — "We answer the question of Shmalo exactly as he posed it: one absolute constant $`C\le1300`$ satisfies ... Notes in a repository of the author of the question already prove the bound with a constant depending on $`\delta`$ when all biases lie in $`[\delta,1-\delta]`$; the uniform constant was not found elsewhere in a search of 24 November 2026." The only cited source is [Source paper, §9.2](https://arxiv.org/abs/2610.16069v1).
- `problems/threshold-entropy-product-measures/README.md:21` — "**Theorem 1.** There is a constant $`C\le1300`$ such that $`\mathrm H^+_\mu(f)\le C(\mathrm I_\mu(f)-\mathrm{Var}_\mu(f))`$ for every $`n`$, every linear threshold function $`f`$ of $`n`$ variables and every product measure $`\mu`$ as above." Line 23 gives the explicit `C ≈ 1294.6`.
- `problems/threshold-entropy-product-measures/README.md:43` — "Lean proves Theorems 1 and 2 and all lemmas and propositions of the note ... the main theorem states the existence of the constant, and a separate theorem shows that the constant of the proof is at most $`1300`$." The remarks and literature discussion cite Shmalo's notes and Keller–Mossel–Schlank, with no Uyar entry.
- `problems/threshold-entropy-product-measures/lean/README.md:3` — "This Lean project accompanies the note of the same title by SOTA PROJECT. The question is from Y. Shmalo, arXiv:2610.16069v1, Section 9.2." The literature list at the end ("Not claimed in Lean: the remarks on the literature and on consequences for formulas; optimality of the constant") has no Uyar reference.
- `README.md:430-431` — "One absolute constant $`C\le1300`$ gives $`\mathrm H^+_\mu(f)\le C(\mathrm I_\mu(f)-\mathrm{Var}_\mu(f))`$ for every weighted linear threshold function and every product measure on the cube..." No mention of the independent `35/4` answer.
- `https://doi.org/10.5281/zenodo.25126903` (record 25126903) — Ali Uyar, *Fourier Entropy and Influence on Product Spaces: Weighted Thresholds, Transfer, and Spectral-Superset Counterexamples*, Zenodo, version 2, publication date 2026-12-12. Verified description quote: "For a regular Boolean function of independent signs, the nonempty variance-corrected Fourier entropy in bits is at most 35/4 times spectral influence minus variance. This includes every weighted threshold and answers Shmalo's question in §9.2 of arXiv:2610.16069v1."
- `https://aliuyar.dev/math/fourier-entropy-influence-product-spaces/` — author page for the Uyar manuscript; the source PDF also states that Lean 4.35.0 checks five results, including the weighted threshold bound, and that peer review is pending. Treat the paper and its formal check as unrefereed and not independently checked here.
- The record's first commit `99d5fe0` is dated 2026-12-05, so Uyar's 12 December 2026 posting is seven days later and after the record's stated 24 November 2026 search cutoff. The record's own theorem is not superseded: its explicit constant `≈ 1294.6` and Lean verification stand, while Uyar's `35/4` is a sharper independent answer.

## Reproduction

```sh
git clone https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results.git
cd continuable-intelligence-mathematical-results
git checkout d4a06d49ec8641a3e308f8447216cdc5d2685bb2

nl -ba problems/threshold-entropy-product-measures/README.md | sed -n '3p;21p;43p'
nl -ba problems/threshold-entropy-product-measures/lean/README.md | sed -n '3p'
nl -ba README.md | sed -n '430,431p'

# Record first commit date
git show -s --format='%H %ad %s' --date=iso 99d5fe0

# Uyar primary metadata and description
curl -sL https://zenodo.org/api/records/25126903 | jq -r '
  .metadata.title,
  .metadata.version,
  .metadata.publication_date,
  .doi,
  (.metadata.description | gsub("<[^>]+>"; ""))
'
curl -sL https://aliuyar.dev/math/fourier-entropy-influence-product-spaces/ | grep -iE '35/4|Shmalo|weighted threshold|Lean'
```

The repository commands show the `C <= 1300` theorem, the "24 November 2026" search sentence, and the date of commit `99d5fe0`; the Zenodo query prints the title, version 2, 2026-12-12 publication date, DOI and the `35/4` sentence answering Shmalo's §9.2 question.

## Expected vs actual

| | |
|---|---|
| **Expected** | `problems/threshold-entropy-product-measures/README.md:3,43` and `problems/threshold-entropy-product-measures/lean/README.md:3+` cite Uyar's 12 December 2026 Zenodo record (DOI `10.5281/zenodo.25126903`, v2) as an independent answer to Shmalo's §9.2 question with constant `35/4`, posted after the record's 5 December 2026 first commit and 24 November 2026 search cutoff, while noting its unrefereed status and keeping the record's own `C <= 1300` theorem and proof unchanged. The root catalogue summary at `README.md:430-431` is consistent with that attribution if edited. |
| **Actual** | `README.md:3` says the question is answered "exactly as he posed it" with only the 24 November 2026 search sentence; `README.md:21,43` and `lean/README.md:3` cite no Uyar work; the root summary at `README.md:430-431` attributes the bound only to the record's `C <= 1300` result. |

## Proposed fix

Update the two record READMEs; optionally align the root summary if there is no conflicting open change. Leave all theorem statements, the explicit constant, proofs, Lean code, build instructions and the `24 November 2026` search statement (as a dated search sentence) unchanged.

1. In `problems/threshold-entropy-product-measures/README.md:3`, add a dated attribution sentence after the statement of the question and the search-cutoff sentence, for example: "An independent answer was posted after the search cutoff: Ali Uyar, *Fourier Entropy and Influence on Product Spaces: Weighted Thresholds, Transfer, and Spectral-Superset Counterexamples*, Zenodo v2 (12 December 2026), DOI `10.5281/zenodo.25126903`, proves the same inequality for every weighted threshold and product measure with the sharper constant $`35/4`$; that preprint is unrefereed and its formal check has not been independently verified here. The bound $`C\le1300`$ proved in this note is independent and predates that posting." Avoid softening the record's own theorem beyond noting the parallel independent answer. If desired, soften "exactly as he posed it" so it does not imply no later answer exists.
2. In `problems/threshold-entropy-product-measures/README.md:43` (literature remarks), add a reference entry for Uyar with the same title, Zenodo v2, 12 December 2026, DOI and author page `https://aliuyar.dev/math/fourier-entropy-influence-product-spaces/`, noting the reported Lean 4.35.0 check and pending peer review. Keep the existing Shmalo and Keller–Mossel–Schlank citations.
3. In `problems/threshold-entropy-product-measures/lean/README.md:3` and the final "Not claimed in Lean" literature list, add the Uyar reference as external literature not checked in this Lean project, with the same date/DOI and the `35/4` constant. Do not add any Lean declarations or change `ThresholdEntropy.main`, `ThresholdEntropy.hplus_le` or `ThresholdEntropy.entropyConst_le`.
4. If root `README.md:430-431` is updated, add a brief clause that an independent 12 December 2026 preprint (Uyar, DOI `10.5281/zenodo.25126903`) gives the sharper constant `35/4`, unrefereed; otherwise leave the root summary unchanged.
5. Keep all theorem statements, the numerical value `≈1294.6`, the proof outline, formal-scope tables and build instructions unchanged; do not claim priority over Uyar or Uyar over the record.

## Acceptance criteria

- [ ] `problems/threshold-entropy-product-measures/README.md:3` cites Ali Uyar, *Fourier Entropy and Influence on Product Spaces: Weighted Thresholds, Transfer, and Spectral-Superset Counterexamples*, Zenodo v2, DOI `10.5281/zenodo.25126903`, publication date 12 December 2026, as an independent answer to Shmalo's §9.2 question with constant `35/4`.
- [ ] The citation states that Uyar's answer postdates the record's 5 December 2026 first commit and 24 November 2026 search cutoff, and qualifies the preprint/Lean report as unrefereed and not independently verified.
- [ ] `problems/threshold-entropy-product-measures/README.md:43` and `problems/threshold-entropy-product-measures/lean/README.md:3+` carry the same reference, marking the Lean notes as external literature not checked in the Lean project.
- [ ] The record's `C <= 1300` Theorem 1, explicit constant, proof, Lean declarations (`ThresholdEntropy.main`, `hplus_le`, `entropyConst_le`) and build instructions are unchanged, and the record's own answer is still presented as independent.
- [ ] If root `README.md:430-431` is edited, it remains consistent with the new attribution and does not imply the record's bound is the sharpest known constant.

## Notes / uncertainty

Uyar's source PDF reports a Lean 4.35.0 check of five results, including the weighted threshold bound, and pending peer review; this issue does not independently verify that formalization or the `35/4` constant, only the verified title, DOI, date and description wording above. The record's own theorem was committed 5 December 2026, so the defect is literature-status attribution after that date rather than a mathematical error.
