---
id: ISSUE-133
title: "seidel-volume-sampling omits The Blank Beyond's earlier proof of the sharp R(4,2) inequality"
severity: medium
priority: P2
category: attribution
labels: ["attribution", "literature"]
confidence: high
submit_ready: true
affected:
  - "problems/seidel-volume-sampling/README.md:3,18,22-24"
  - "README.md:144-145"
  - "https://doi.org/10.5281/zenodo.24876046"
  - "https://doi.org/10.5281/zenodo.24886911"
  - "commit d4a06d49ec8641a3e308f8447216cdc5d2685bb2"
source_finding_ids: []
source_candidate_ids: []
---

## Summary

`problems/seidel-volume-sampling/README.md:3` states that the record settles the `n=4, k=2` case and says: “The lower bound $`R_{4,2}\ge6/(3+\sqrt5)`$ is due to S. Holden, and the inequality over all spectra is added here.” The catalogue summary at `README.md:145` likewise credits only Holden's lower bound and describes the all-spectra inequality as this record's contribution. It omits an earlier public preprint that proves the same sharp all-spectra constant.

The Blank Beyond, “A sharp volume-sampling comparison for the best column pair under worst orientation in real dimension four,” Zenodo DOI `10.5281/zenodo.24876046`, published 28 November 2026, Theorem 1.1 proves for every positive spectrum `λ ∈ R⁴` that `x₂(λ) > ((3+√5)/6) y₂(λ)` and that `inf_{λ>0} x₂(λ)/y₂(λ) = (3+√5)/6`. Equivalently, `sup y₂/x₂ = 6/(3+√5)`, the headline constant claimed by the target record, whose first commit is 11 December 2026. The prior paper credits Holden's lower bound and presents the matching global inequality as its contribution. A 6 December 2026 follow-up, Zenodo DOI `10.5281/zenodo.24886911`, also cites the 28 November paper for `C_{4,2}=(3+√5)/6`.

The target record retains distinct contributions: its equality characterization for every `k`, its inverse-block condition for `k=n-2`, and its distinct-spectrum equality results. The defect is the unqualified claim that the all-spectra `R(4,2)` inequality is “added here” and the omission of the earlier public proof of the sharp constant.

## Impact

Readers evaluating priority for the headline `R(4,2)` result are not told that the same sharp global comparison was proved in a public preprint 13 days before the target record's first commit. The target's Lean proof and its equality results are unaffected, but the priority framing and the catalogue summary overstate the novelty of the all-spectra inequality.

## Evidence

- `problems/seidel-volume-sampling/README.md:3` — “We settle the case $`n=4`$, $`k=2`$ of Problem 4.7 of the Simons workshop report. … The lower bound $`R_{4,2}\ge6/(3+\sqrt5)`$ is due to S. Holden, and the inequality over all spectra is added here.”
- `problems/seidel-volume-sampling/README.md:9` — Theorem (the value of `R_{4,2}`) states $`R_{4,2}=6/(3+\sqrt5)`$, equivalently $`x_2(\lambda)\ge((3+\sqrt5)/6)y_2(\lambda)`$ for every positive `λ ∈ (0,∞)^4`, with sharp constant.
- `problems/seidel-volume-sampling/README.md:22-24` — “The remarks on the literature are outside Lean. They cover Holden's submissions and their bounds on `R_{n,k}`, Guruswami–Sinop, Deshpande et al., Barrett–Butler–Hall and Mandal–Mehatari.” No Blank Beyond reference appears.
- `README.md:145` — “Holden gave the lower bound, and the inequality over all spectra comes from a one-parameter rotation and five polynomial inequalities.” No earlier all-spectra proof is cited.
- The Blank Beyond, Zenodo `10.5281/zenodo.24876046` (publication date 2026-11-28), Theorem 1.1 (PDF p. 2): for every positive `λ ∈ R⁴`, `x₂(λ) > ((3+√5)/6) y₂(λ)` and `inf_{λ>0} x₂(λ)/y₂(λ) = (3+√5)/6`; the abstract gives the same infimum. The paper's introduction credits Holden for the lower-bound family and states that its contribution is the matching global bound and rigidity.
- The GitHub repository `TheBlankBeyond/sharp-volume-sampling` has first commit `ca0abbeafc0d51528dd15640389b133ece2b1229` dated `2026-11-28T22:34:03Z` (message: “Publish The Price of Choosing Two”), and Zenodo record metadata gives publication date 2026-11-28. The target record's first commit is `13e636e` on 2026-12-11.
- Zenodo follow-up `10.5281/zenodo.24886911` (“Volume Sampling Under Spectral Reorientation: Sharp Constants and Asymptotic Reductions,” published 2026-12-06) cites the 28 November paper for `C_{4,2}=(3+√5)/6`, corroborating the earlier result.

## Reproduction

```sh
git clone https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results.git
cd continuable-intelligence-mathematical-results
git checkout d4a06d49ec8641a3e308f8447216cdc5d2685bb2

nl -ba problems/seidel-volume-sampling/README.md | sed -n '1,26p'
nl -ba README.md | sed -n '144,146p'
git log --reverse --format='%h %ad %s' --date=iso -- problems/seidel-volume-sampling/README.md | head -1

# Prior public records:
# https://doi.org/10.5281/zenodo.24876046
# https://doi.org/10.5281/zenodo.24886911
# https://api.github.com/repos/TheBlankBeyond/sharp-volume-sampling/commits?per_page=100
```

## Expected vs actual

| | |
|---|---|
| **Expected** | The record README and catalogue summary cite The Blank Beyond's 28 November 2026 preprint for the sharp all-spectra `R_{4,2}` inequality, qualify the record's contribution as an independent Lean proof plus its equality characterization, and keep Holden's lower-bound credit. |
| **Actual** | The record says the all-spectra inequality “is added here” and its literature paragraph omits The Blank Beyond; the catalogue credits only Holden and the one-parameter rotation. |

## Proposed fix

1. In `problems/seidel-volume-sampling/README.md:3`, credit The Blank Beyond's earlier public preprint (Zenodo `10.5281/zenodo.24876046`, 28 November 2026) for the sharp all-spectra inequality, and replace “the inequality over all spectra is added here” with wording such as: “The sharp `n=4, k=2` inequality was proved earlier by The Blank Beyond (unrefereed preprint); this record gives an independent Lean-checked proof and adds the equality characterization for all `k` and the `n-2` distinct-spectrum results.”
2. Add the prior preprint (and optionally the 6 December follow-up `10.5281/zenodo.24886911`) to the literature remarks at lines 22-24 and to `README.md:145`, while retaining the accurate credits for Holden, Guruswami–Sinop, Deshpande et al., Barrett–Butler–Hall, and Mandal–Mehatari.
3. Do not alter the Lean theorem statements, proofs, or equality results; the record's equality characterization remains a distinct contribution.

## Acceptance criteria

- [ ] `problems/seidel-volume-sampling/README.md` and `README.md:145` cite The Blank Beyond, Zenodo `10.5281/zenodo.24876046` (28 November 2026), for the sharp all-spectra `R_{4,2}` inequality.
- [ ] The “added here” wording is replaced by an accurate priority statement that preserves the record's distinct equality contributions.
- [ ] Holden's lower-bound credit and the existing literature citations remain accurate.
- [ ] No Lean source, theorem statement, proof, or numerical claim is changed.

## Notes / uncertainty

The Blank Beyond item is an unrefereed AI-assisted preprint; its proof was not independently kernel-checked here. The comparison is based on the public Zenodo metadata/PDF, the public GitHub commit date, and the cited follow-up. The target record may still have distinct contributions in the equality characterization, which the proposed wording preserves. The target record's date is its first commit (11 December 2026); the prior paper's Zenodo publication date is 28 November 2026 and its GitHub repository first commit is 28 November 2026.

