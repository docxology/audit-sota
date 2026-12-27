---
id: ISSUE-148
title: "harmonic-cubic-chebyshev Lean READMEs still call Hsiang attainment a next question after Del Gobbo's December counterexample claim"
severity: minor
priority: P3
category: attribution
labels: ["attribution", "literature"]
confidence: medium
submit_ready: true
affected:
  - "problems/harmonic-cubic-chebyshev-four/lean/README.md:76-77"
  - "problems/harmonic-cubic-chebyshev-ratio/lean/README.md:64-65"
  - "problems/harmonic-cubic-chebyshev-four/harmonic-cubic-chebyshev-four.pdf p. 5 further-questions paragraph"
  - "problems/harmonic-cubic-chebyshev-ratio/harmonic-cubic-chebyshev-ratio.pdf p. 3 further-questions paragraph"
  - "problems/harmonic-cubic-chebyshev-four/GUIDE.pdf p. 5 Section 8"
  - "problems/harmonic-cubic-chebyshev-ratio/GUIDE.pdf p. 5 Section 8"
  - "https://doi.org/10.5281/zenodo.25476676"
  - "commit d4a06d49ec8641a3e308f8447216cdc5d2685bb2"
source_finding_ids: []
source_candidate_ids: []
---

## Summary

Both sibling records in the harmonic-cubic Chebyshev pair present attainment of `κ_n` by a Hsiang cubic for every `n` — the second question of Tkachev's Problem 11.2 — as an open “next question” in their Lean READMEs, research notes, and guides. A later Zenodo preprint by Daniele Del Gobbo, dated 21 December 2026 (version 1.0, DOI `10.5281/zenodo.25476676`, concept DOI `10.5281/zenodo.25476675`), claims an explicit ten-dimensional harmonic cubic with ratio `560/81`, strictly below `70/9` attained by every nontrivial Hsiang cubic there, and says this disproves the proposed universal minimizing property of Hsiang cubics. Neither record cites it.

The preprint postdates both records — the four-dimensional record was first added on 4 December 2026 and the three-variable companion on 11 December 2026, while the preprint is dated 21 December 2026 — so this is not a priority omission; it also corroborates the records' `35/9` and `32/9` theorem. It is nonetheless an unrefereed, GPT-assisted preprint whose proof has not been independently verified, whose non-polar `n = 10` exclusion relies on Tkachev arXiv:1009.5409v2 Table 1 outside Lean, and whose external Lean/FLINT/Arb archive was not independently rebuilt. The issue is that the present-tense open-question wording is stale and omits the later claim and its qualifications.

## Impact

Readers of both Lean READMEs, notes, and `GUIDE.pdf` files are told that the Hsiang-attainment question for every `n` is currently open as the next question, without any mention of Del Gobbo's later dimension-ten counterexample claim or its substantial caveats. The records' formal theorems and their pre-existing priority are unaffected; the defect is stale scope/state-of-question attribution at the headline and formalization-note level.

## Evidence

- `problems/harmonic-cubic-chebyshev-four/lean/README.md:76-77` — “The second question of Problem 11.2 of the source (attainment of `κ_n` by a Hsiang cubic for every `n`) is the next question, and the question of Remark 6.6 of the source is a further question.”
- `problems/harmonic-cubic-chebyshev-ratio/lean/README.md:64-65` — “The rest of Problem 11.2 of Tkachev (whether `κ_n` is attained by a Hsiang cubic for every `n`, and if so by the one maximizing `tr K`) is the next question.”
- `problems/harmonic-cubic-chebyshev-four/harmonic-cubic-chebyshev-four.pdf` p. 5, “Further questions” — “The next question is the rest of Problem 11.2 of [5]: ‘Is `κ_n` attained by a Hsiang cubic for every `n`? If so, by the one maximizing `tr K` among the Hsiang cubics in `R^n`?’”
- `problems/harmonic-cubic-chebyshev-ratio/harmonic-cubic-chebyshev-ratio.pdf` p. 3, “Further questions” — “The next question is the rest of Problem 11.2 of [5]: ‘Is `κ_n` attained by a Hsiang cubic for every `n`? If so, by the one maximizing `tr K` among the Hsiang cubics in `R^n`?’”
- `problems/harmonic-cubic-chebyshev-four/GUIDE.pdf` p. 5 Section 8 — “Further questions. (1) The rest of Problem 11.2: ‘Is `κ_n` attained by a Hsiang cubic for every `n`? If so, by the one maximizing `tr K` among the Hsiang cubics in `R^n`?’”
- `problems/harmonic-cubic-chebyshev-ratio/GUIDE.pdf` p. 5 Section 8 — “Further questions. … (2) The rest of Problem 11.2 of the source: ‘Is `κ_n` attained by a Hsiang cubic for every `n`? If so, by the one maximizing `tr K` among the Hsiang cubics in `R^n`?’”
- Del Gobbo, *Reconstructing Hsiang Cubics from Their Maxima: Volume Quadrature, Two Sharp Chebyshev Minima and a Counterexample in Dimension Ten*, version 1.0, 21 December 2026, DOI `10.5281/zenodo.25476676` (concept DOI `10.5281/zenodo.25476675`) — abstract: “An explicit ten-dimensional harmonic cubic attains the ratio 560/81, strictly below the value 70/9 attained by every nontrivial Hsiang cubic in the same dimension, according to the existing classification. This result disproves the proposed universal minimizing property of Hsiang cubics and reveals a distinction between the minimal-cone equation and global Chebyshev optimality.” The abstract also reports exact minima `35/9` in dimension 3 and `32/9` in dimension 4 with equality cases. The claimed counterexample is developed in Section 1.1 and Theorems 4–5 (pp. 15, 18), with Table 1 on p. 19; p. 20 discloses GPT assistance.
- Qualifications: the preprint is unrefereed and its proof has not been independently verified; the non-polar `n = 10` exclusion relies on Tkachev arXiv:1009.5409v2 Table 1 outside Lean, and the external Lean/FLINT/Arb archive was not independently rebuilt.

## Reproduction

```sh
git clone https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results.git
cd continuable-intelligence-mathematical-results
git checkout d4a06d49ec8641a3e308f8447216cdc5d2685bb2
nl -ba problems/harmonic-cubic-chebyshev-four/lean/README.md | sed -n '73,78p'
nl -ba problems/harmonic-cubic-chebyshev-ratio/lean/README.md | sed -n '61,66p'
pdftotext -f 5 -l 5 problems/harmonic-cubic-chebyshev-four/harmonic-cubic-chebyshev-four.pdf - | tail -20
pdftotext -f 3 -l 3 problems/harmonic-cubic-chebyshev-ratio/harmonic-cubic-chebyshev-ratio.pdf - | tail -20
pdftotext -f 5 -l 5 problems/harmonic-cubic-chebyshev-four/GUIDE.pdf - | grep -A4 -i 'Further questions'
pdftotext -f 5 -l 5 problems/harmonic-cubic-chebyshev-ratio/GUIDE.pdf - | grep -A5 -i 'Further questions'

# Public source:
# https://doi.org/10.5281/zenodo.25476676
```

## Expected vs actual

| | |
|---|---|
| **Expected** | Both sibling records' Lean READMEs, note “Further questions” paragraphs, and `GUIDE.pdf` Section 8 disclose Del Gobbo's later 21 December 2026 unrefereed counterexample claim with its date, DOI, and caveats, while preserving the records' theorems and priority. |
| **Actual** | Both Lean READMEs, both notes, and both guides still present Hsiang attainment for every `n` as the open “next question” and mention no Del Gobbo preprint. |

## Proposed fix

Update the `### Scope` bullets in both Lean READMEs, the “Further questions” paragraphs in both research notes, and the “Further questions” items in both `GUIDE.pdf` files to cite Daniele Del Gobbo, DOI `10.5281/zenodo.25476676` (21 December 2026), as a later unrefereed, GPT-assisted claim of an explicit non-polar ten-dimensional harmonic cubic with ratio `560/81 < 70/9`, which challenges universal Hsiang attainment. State explicitly that the preprint postdates the records (4 December and 11 December 2026) and is not a priority claim; keep its proof qualifications (not independently verified; non-polar `n = 10` exclusion relies on Tkachev arXiv:1009.5409v2 Table 1 outside Lean; external Lean/FLINT/Arb archive not independently rebuilt). Retain any genuinely open parts of Problem 11.2/Remark 6.6 without asserting the preprint settles them. Do not alter any theorem, proof, or Lean source.

## Acceptance criteria

- [ ] Both Lean README Scope bullets cite Del Gobbo (21 December 2026, DOI `10.5281/zenodo.25476676`) and no longer present Hsiang attainment for every `n` as an unqualified current open question.
- [ ] Both research notes' “Further questions” paragraphs and both `GUIDE.pdf` Section 8 items contain the same citation and qualification.
- [ ] The disclosure states that the preprint postdates the records (not priority), is unrefereed and GPT-assisted, that its non-polar `n = 10` exclusion relies on Tkachev arXiv:1009.5409v2 Table 1 outside Lean, and that its external Lean/FLINT/Arb archive was not independently rebuilt.
- [ ] No theorem, proof, Lean source, or priority claim is changed.

## Notes / uncertainty

Confidence is medium because the Del Gobbo preprint is unrefereed and its proof has not been independently verified; this issue asks for qualified disclosure and updated open-question wording, not for treating the dimension-ten claim as established or as preempting either record. Both records predate the preprint (4 December and 11 December 2026 versus 21 December 2026), and the preprint's reported `35/9` and `32/9` minima corroborate their theorem.
