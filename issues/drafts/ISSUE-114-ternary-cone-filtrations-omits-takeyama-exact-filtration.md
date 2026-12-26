---
id: ISSUE-114
title: "ternary-cone-filtrations omits Takeyama's 9-11 December 2026 exact determination of Example 3.2"
severity: medium
priority: P2
category: attribution
labels: ["attribution", "literature"]
confidence: high
submit_ready: true
affected: ["problems/ternary-cone-filtrations/README.md:3,39", "problems/ternary-cone-filtrations/lean/README.md:36-38", "README.md:99-100", "https://doi.org/10.5281/zenodo.25076097", "https://github.com/sntntHb/toric-example32-separations-lean4", "commit d4a06d49ec8641a3e308f8447216cdc5d2685bb2"]
source_finding_ids: []
source_candidate_ids: []
---

## Summary

The record at `problems/ternary-cone-filtrations/README.md:3` states that the note "answers in full the question of their Example 3.2 on ternary decics, 'it is not clear how many of these inclusions are strict and which ones': exactly ten of the eighteen inclusions are strict, namely the last ten", with Corollary 2 at `README.md:39` and the `ExampleStatement` at `problems/ternary-cone-filtrations/lean/README.md:36-38` likewise asserting `C_0 = ... = C_8 = Σ` and strictness for `i = 8, ..., 17` in the decic example. The record's first publication is commit `13e636e` with author date `2026-12-11T18:25:38Z`.

Keito Takeyama's *Exact Cone Filtration of Example 3.2 (Ternary Decics) in Toric Separating Cones (arXiv:2411.06468)* (Zenodo DOI `10.5281/zenodo.25076097`, concept `25076096`, publication date 11 December 2026) and its standalone repository `https://github.com/sntntHb/toric-example32-separations-lean4` (created `2026-12-09T08:27:04Z`, initial commit `0adeccd` at `2026-12-09T08:27:03Z`) already determine the same Example 3.2 filtration and strict-inclusion count. The Zenodo description states: "the filtration satisfies Σ_{3,10} = C₀ = C₁ = … = C₈ ⊊ C₉ ⊊ … ⊊ C₁₈ = P_{3,10}, giving an exact count of 10 strict inclusions and 9 strictly separating intermediate cones C₉, …, C₁₇ (tightening the authors' upper bound of 13)." The GitHub README describes an independent standalone pure Lean 4 development (`v4.36.0`, Init-only, zero external imports, zero custom axioms) proving all ten separations over every ordered field.

This is a literature-status attribution issue. The repository predates the record's first commit by more than two days and the Zenodo deposit by about 16.6 hours, so for the Example 3.2 determination the record is an independent re-proof of an already public result. The record's general Theorem 1 for every monomial order and every `d >= 3` remains distinct and broader than that example; its theorem, Corollary 2 and Lean formalization remain valid.

## Impact

Readers of `problems/ternary-cone-filtrations/README.md:3` read "This answers in full the question of their Example 3.2 on ternary decics" without any indication that Takeyama had already determined the same filtration (`C_0 = ... = C_8 = Σ`, ten strict inclusions) in a public repository two days earlier and in a Zenodo deposit on the same day. Readers of `problems/ternary-cone-filtrations/lean/README.md:36-38` see the `ExampleStatement` attributed only to Example 3.2 of arXiv:2411.06468v1, and the catalogue summary at `README.md:99-100` reports "in the decic example of the source exactly ten of the eighteen inclusions are strict" with no prior attribution. The record's general Theorem 1, its proof and Lean code remain unaffected; the missing attribution affects how the example and corollary are framed in the literature.

## Evidence

- `problems/ternary-cone-filtrations/README.md:3` (commit d4a06d49ec8641a3e308f8447216cdc5d2685bb2) — "We settle the case of ternary forms of degree $`2d\ge6`$ of the question of Goel, Hess and Kuhlmann ... This answers in full the question of their Example 3.2 on ternary decics, 'it is not clear how many of these inclusions are strict and which ones': exactly ten of the eighteen inclusions are strict, namely the last ten. [Source paper, Example 3.2](https://arxiv.org/abs/2411.06468v1)".
- `problems/ternary-cone-filtrations/README.md:17` — Corollary 2: "In the example of the source ($`d=5`$, the monomials compared first by $`\alpha_0+\alpha_1`$ and then by $`\alpha_0`$, the cones $`C_0\subseteq\dots\subseteq C_{18}`$ indexed as there) one has $`C_0=\dots=C_8=\Sigma`$, and the ten inclusions $`C_8\subsetneq C_9\subsetneq\dots\subsetneq C_{18}`$ are strict."
- `problems/ternary-cone-filtrations/README.md:39` — "The bound of at most 13 cones strictly between $`\Sigma`$ and the nonnegative forms in the example is from the source; Corollary 2 gives exactly 9." No mention of Takeyama's prior exact determination or its own Lean repository.
- `problems/ternary-cone-filtrations/lean/README.md:36-38` — "`ExampleStatement`: for `d = 5`, the order that compares `α₀ + α₁` and then `α₀`, and the varieties `V_0, ..., V_18` of Example 3.2 of arXiv:2411.06468v1 (filtration (8)), the cones `C_0, ..., C_8` are the sums of squares and `C_i ⊂ C_{i+1}` is strict for `i = 8, ..., 17`." No prior work is cited for this statement.
- `README.md:99-100` — same commit: "...Separating forms come from lattice triangles of Motzkin type, a Chebyshev construction and one explicit nonnegative form, and in the decic example of the source exactly ten of the eighteen inclusions are strict." No prior attribution.
- `https://doi.org/10.5281/zenodo.25076097` — Keito Takeyama, *Exact Cone Filtration of Example 3.2 (Ternary Decics) in Toric Separating Cones (arXiv:2411.06468)*, Zenodo DOI `10.5281/zenodo.25076097` (concept `25076096`), publication date 2026-12-11. Verified description quote: "the filtration satisfies Σ_{3,10} = C₀ = C₁ = … = C₈ ⊊ C₉ ⊊ … ⊊ C₁₈ = P_{3,10}, giving an exact count of 10 strict inclusions and 9 strictly separating intermediate cones C₉, …, C₁₇ (tightening the authors' upper bound of 13)."
- `https://github.com/sntntHb/toric-example32-separations-lean4` — repository created `2026-12-09T08:27:04Z`, initial commit `0adeccd` dated `2026-12-09T08:27:03Z`. Its README describes an independent standalone pure Lean 4 development (`v4.36.0`, Init-only, zero external imports, zero custom axioms) giving the exact determination of all ten separations over every ordered field.
- Chronology: the record was first published in commit `13e636e` with author date `2026-12-11T18:25:38Z`. Takeyama's repository initial commit predates it by more than two days, and the Zenodo deposit (publication date 11 December 2026) precedes it by about 16.6 hours. The record's general Theorem 1 for all monomial orders and `d >= 3` remains distinct from Takeyama's Example 3.2 determination.

## Reproduction

```sh
git clone https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results.git
cd continuable-intelligence-mathematical-results
git checkout d4a06d49ec8641a3e308f8447216cdc5d2685bb2

nl -ba problems/ternary-cone-filtrations/README.md | sed -n '3p;17p;39p'
nl -ba problems/ternary-cone-filtrations/lean/README.md | sed -n '36,38p'
nl -ba README.md | sed -n '99,100p'

# Record first publication date
git show -s --format='%H %aI %s' 13e636e

# Takeyama Zenodo metadata and description
curl -sL https://zenodo.org/api/records/25076097 | jq -r '
  .metadata.title,
  .metadata.publication_date,
  .doi,
  (.metadata.description | gsub("<[^>]+>"; ""))
'

# Takeyama public repository chronology and README claims
git clone https://github.com/sntntHb/toric-example32-separations-lean4.git takeyama-toric-example32
git -C takeyama-toric-example32 log --reverse --format='%H %aI %s' | head -1
grep -nEi 'Init-only|zero external imports|zero custom axioms|ordered field|v4\.36' takeyama-toric-example32/README.md
```

The repository commands show the ten-strict-inclusions claim and `ExampleStatement` without a prior citation and the `13e636e` commit date; the Zenodo and Takeyama commands show the 11 December 2026 exact count and a public initial commit dated 9 December 2026.

## Expected vs actual

| | |
|---|---|
| **Expected** | `problems/ternary-cone-filtrations/README.md:3,39` and `problems/ternary-cone-filtrations/lean/README.md:36-38` cite Keito Takeyama's Zenodo record (DOI `10.5281/zenodo.25076097`, 11 December 2026) and GitHub repository (`sntntHb/toric-example32-separations-lean4`, initial commit `0adeccd`, 9 December 2026) as prior/public determinations of the Example 3.2 filtration and its ten strict inclusions, describe Corollary 2 and the `ExampleStatement` as an independent re-proof of that example (with the record's general Theorem 1 for all monomial orders and `d >= 3` retained as the broader new result), and keep the record's theorem, proof and Lean code unchanged. The catalogue summary at `README.md:99-100` is consistent with the attribution if edited. |
| **Actual** | `README.md:3` says the note "answers in full the question of their Example 3.2" with no prior citation; `README.md:39` and `lean/README.md:36-38` cite only arXiv:2411.06468v1; `README.md:99-100` attributes the exact ten strict inclusions to the record alone. |

## Proposed fix

Update the two record READMEs; optionally align the root summary if there is no conflicting open change. Leave all theorem statements, definitions, proofs, Lean declarations, build instructions and the source-upper-bound discussion unchanged.

1. In `problems/ternary-cone-filtrations/README.md:3`, qualify "This answers in full the question of their Example 3.2 on ternary decics" with a dated attribution: "The Example 3.2 filtration and strict-inclusion count were determined earlier by Keito Takeyama, *Exact Cone Filtration of Example 3.2 (Ternary Decics) in Toric Separating Cones (arXiv:2411.06468)*, Zenodo (11 December 2026), DOI `10.5281/zenodo.25076097`, with a public standalone Lean development at `https://github.com/sntntHb/toric-example32-separations-lean4` (initial commit `0adeccd`, 9 December 2026); Corollary 2 gives an independent re-proof of that same example." Retain the general Theorem 1 claim for every monomial order and `d >= 3`.
2. In `problems/ternary-cone-filtrations/README.md:39`, add a sentence noting Takeyama's exact count of ten strict inclusions and nine strictly separating intermediate cones (tightening the source's bound of 13) and that the record's Corollary 2 independently recovers it; keep the existing wording about Goel–Hess–Kuhlmann and Blekherman–Smith–Velasco.
3. In `problems/ternary-cone-filtrations/lean/README.md:36-38`, add a note after `ExampleStatement` citing Takeyama's Zenodo record and repository for the same Example 3.2 filtration/count, state that `TernaryCones.ExampleStatement` and `TernaryCones.example_main` are an independent Lean proof of an already public determination, and keep the line that the count of strict inclusions is outside the main `Statement`. Do not alter `TernaryCones.Statement`, `TernaryCones.main` or `TernaryCones.example_main`.
4. If root `README.md:99-100` is edited, add a brief clause that the decic example determination was already made public by Takeyama (Zenodo DOI `10.5281/zenodo.25076097`; GitHub repository, 9 December 2026) and that this record's general Theorem 1 and Corollary 2 are independent; otherwise leave it unchanged.
5. Keep the record's broader Theorem 1 claim, Corollary 2, proof outline, Lean declarations, formal-scope table, build instructions and arXiv:2411.06468v1 citations unchanged. Attribute Takeyama's work as prior/public rather than implying the record originated the example count.

## Acceptance criteria

- [ ] `problems/ternary-cone-filtrations/README.md:3` cites Keito Takeyama, *Exact Cone Filtration of Example 3.2 (Ternary Decics) in Toric Separating Cones (arXiv:2411.06468)*, Zenodo DOI `10.5281/zenodo.25076097` (11 December 2026), and the repository `sntntHb/toric-example32-separations-lean4` (initial commit `0adeccd`, 9 December 2026), as prior determination of the Example 3.2 filtration and ten strict inclusions, while retaining the general Theorem 1 claim.
- [ ] `problems/ternary-cone-filtrations/README.md:39` notes Takeyama's exact count (10 strict inclusions, 9 strictly separating intermediate cones) and presents Corollary 2 as an independent re-proof of the example.
- [ ] `problems/ternary-cone-filtrations/lean/README.md:36-38` cites the same Zenodo record and repository for `ExampleStatement` and states that `TernaryCones.ExampleStatement`/`example_main` independently re-prove an already public determination, without changing Lean declarations.
- [ ] If root `README.md:99-100` is edited, it remains consistent with the prior attribution for the decic example.
- [ ] The record's general Theorem 1, Corollary 2, definitions, proofs, Lean code, build instructions and arXiv:2411.06468v1 source citations are unchanged.

## Notes / uncertainty

Takeyama's Zenodo publication date and repository initial commit are observed from the primary pages; the record's first-publication date is the author date of commit `13e636e` (`2026-12-11T18:25:38Z`). This issue does not independently check Takeyama's Lean development or the mathematical content of either proof; it records the public chronology and asks for dated attribution while keeping the record's broader theorem and its independent Example 3.2 formalization intact.
