---
id: ISSUE-125
title: "copositive-hierarchy-strictness omits the Omega Institute trureturing Lean proof posted 1 December 2026"
severity: medium
priority: P2
category: attribution
labels: ["attribution", "literature"]
confidence: high
submit_ready: true
affected:
  - "problems/copositive-hierarchy-strictness/README.md:3,44"
  - "problems/copositive-hierarchy-strictness/lean/README.md:68-69"
  - "https://github.com/the-omega-institute/trureturing/blob/cc976ad60867f5f3a2e084801b8028b25f50b7ad/Blueprint/D5/S3/QuadraticForms/HornOrbitLevels.md"
  - "https://github.com/the-omega-institute/trureturing/blob/cc976ad60867f5f3a2e084801b8028b25f50b7ad/D5/S3/QuadraticForms/HornOrbitLevels.lean"
  - "https://github.com/the-omega-institute/trureturing/issues/36580"
  - "commit d4a06d49ec8641a3e308f8447216cdc5d2685bb2"
source_finding_ids: []
source_candidate_ids: []
---

## Summary

The record proves that Parrilo's sum-of-squares hierarchy over the copositive cone is strict at every level for $`n\ge5`$ and that the entry level of a scaled Horn matrix attains every positive integer, answering the questions of Shen and Zhong and of Gulati, Nechita and Park. Its main README says the questions are answered "exactly as they posed them" (`problems/copositive-hierarchy-strictness/README.md:3`) and lists the literature outside Lean at line 44, and the Lean README's literature list at `problems/copositive-hierarchy-strictness/lean/README.md:68-69` ends with Shen and Zhong's arXiv:2608.27743v1 and "the archive of their later article". Neither file mentions the Omega Institute's public `trureturing` repository.

The `trureturing` repository at merge commit `cc976ad60867f5f3a2e084801b8028b25f50b7ad` (1 December 2026, PR #37609, "Prove every positive Parrilo level occurs on the unshifted Horn orbit") contains a blueprint and Lean file whose stated results are the same three-part theorem: every positive Parrilo level is attained on a rational scaling of the unshifted five-dimensional Horn matrix (Theorem 1.1, Lean declaration `HornOrbitLevels.result`), and adjacent inclusions are strict in every dimension $`n\ge5`$ (Theorem 1.2, Lean declaration `HornOrbitLevels.adjacent_strict`). Both declarations are marked machine-checked in the blueprint. The public repository issue #36580 (opened 30 November 2026) preregisters the source questions and records review and CI status.

This is a literature-status attribution issue, not a mathematical correction. The record's own proof, explicit constructions and Lean verification stand; the defect is that the README and Lean notes do not disclose an earlier public, machine-checked proof of the same statement. The `trureturing` proof is public but unrefereed, and it has not been rebuilt here.

## Impact

Readers of `problems/copositive-hierarchy-strictness/README.md:3` are told that the questions are answered "exactly as they posed them" with no mention of an earlier public Lean proof of the same three-part result, and readers of the literature list at line 44 and `problems/copositive-hierarchy-strictness/lean/README.md:68-69` see only Parrilo, Laurent–Vargas, Dickinson–Dür–Gijben–Hildebrand, Schweighofer–Vargas, Shen–Zhong and Gulati–Nechita–Park. Provenance is incomplete: the record's own theorem and Lean declarations remain valid and independently checked, but the earlier public formal proof should be disclosed with its date and unrefereed status.

## Evidence

- `problems/copositive-hierarchy-strictness/README.md:3` — "We prove that every inclusion $`\mathcal K_n^{(r)}\subseteq\mathcal K_n^{(r+1)}`$ of Parrilo's sum-of-squares hierarchy over the copositive cone is strict for all $`n\ge5`$ and $`r\ge0`$, and that the entry level of the scaled Horn matrix takes every positive integer value, which answers the questions of Shen and Zhong and of Gulati, Nechita and Park exactly as they posed them. ... [Source paper, Remark 8.2](https://arxiv.org/abs/2608.27743v1), and Gulati, Nechita and Park ask ... [Source paper, Question 8.21](https://arxiv.org/abs/2509.15201v4); Britz and Laurent repeat the question." No other source or prior Lean proof is cited.
- `problems/copositive-hierarchy-strictness/README.md:44` — "Cited from the literature, outside Lean: the hierarchy of Parrilo and his result $`H\in\mathcal K_5^{(1)}`$ (cited, not read); Theorem 3.8 of Laurent and Vargas ...; the theorems of Dickinson, Dür, Gijben and Hildebrand and of Schweighofer and Vargas ...; Theorems 8.1, 3.1, 4.1 and 5.1 of Shen and Zhong, with strictness for $`r=1,2,3`$ and for infinitely many $`r`$, and the archive of their later article; and the consequences that Gulati, Nechita and Park derive from an affirmative answer ... The closedness of these cones was formalized before, independently, in another public Lean repository." No Omega/trureturing entry.
- `problems/copositive-hierarchy-strictness/lean/README.md:68-69` — "Theorems 8.1, 3.1, 4.1 and 5.1 of Shen and Zhong (arXiv:2608.27743v1) and the archive of their later article." No Omega/trureturing entry in the cited-literature section.
- `https://github.com/the-omega-institute/trureturing/blob/cc976ad60867f5f3a2e084801b8028b25f50b7ad/Blueprint/D5/S3/QuadraticForms/HornOrbitLevels.md` — Omega Institute blueprint "Every positive Parrilo level on the Horn orbit", theorem 1.1: "$\forall r \in \mathbb{N}, 1 \leq r \implies \exists t \in \mathbb{Q}, 1 \leq t \land M(t) \in (K_{5})^{r} \land \neg (M(t) \in (K_{5})^{r-1})$", proof "Machine-checked in Lean as `D5/S3/QuadraticForms/HornOrbitLevels.result` (`✓ std3`)"; theorem 1.2: "$\forall n, r \in \mathbb{N}, 5 \leq n \implies ((K_{n})^{r} \subseteq (K_{n})^{r+1} \land (K_{n})^{r} \neq (K_{n})^{r+1})$", proof "Machine-checked in Lean as `D5/S3/QuadraticForms/HornOrbitLevels.adjacent_strict` (`✓ std3`)". It cites Shen–Zhong arXiv:2608.27743v1 and Gulati–Nechita–Park arXiv:2509.15201v4.
- `https://github.com/the-omega-institute/trureturing/blob/cc976ad60867f5f3a2e084801b8028b25f50b7ad/D5/S3/QuadraticForms/HornOrbitLevels.lean` — the Lean file at the same commit, with the declarations named in the blueprint.
- The merge commit `cc976ad60867f5f3a2e084801b8028b25f50b7ad` has author/committer date 2026-12-01T13:42:09Z and subject "Merge pull request #37609 from the-omega-institute/lane/math/horn-orbit-levels-01a22cac / Prove every positive Parrilo level occurs on the unshifted Horn orbit"; it predates the record's 4 December 2026 date.
- `https://github.com/the-omega-institute/trureturing/issues/36580` — "Preregister: GNP 2509.15201v4 Question 8.21 strictness at every Parrilo SOS level", opened 2026-11-30T18:38:21Z, state open; the issue records the source questions and the repository review/CI status.
- `https://github.com/the-omega-institute/trureturing/blob/cc976ad60867f5f3a2e084801b8028b25f50b7ad/Problems/shen-zhong-2026-horn-orbit-entry-levels.md` — the repository's problem entry for the Shen–Zhong question, present in the same merge commit.

## Reproduction

```sh
git clone https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results.git
cd continuable-intelligence-mathematical-results
git checkout d4a06d49ec8641a3e308f8447216cdc5d2685bb2

nl -ba problems/copositive-hierarchy-strictness/README.md | sed -n '3p;44p'
nl -ba problems/copositive-hierarchy-strictness/lean/README.md | sed -n '68,69p'
grep -n 'trureturing\|Omega\|HornOrbitLevels' problems/copositive-hierarchy-strictness/README.md \
  problems/copositive-hierarchy-strictness/lean/README.md || echo 'no Omega reference'

git clone https://github.com/the-omega-institute/trureturing.git
cd trureturing
git checkout cc976ad60867f5f3a2e084801b8028b25f50b7ad
git show -s --format='%H %ci %s' cc976ad60867f5f3a2e084801b8028b25f50b7ad
nl -ba Blueprint/D5/S3/QuadraticForms/HornOrbitLevels.md | sed -n '1,60p'
nl -ba D5/S3/QuadraticForms/HornOrbitLevels.lean | sed -n '1,40p'
gh api repos/the-omega-institute/trureturing/issues/36580 \
  --jq '{title,state,created_at,html_url}'
```

The record commands show the "exactly as they posed them" sentence and the cited-literature list with no Omega reference. The `trureturing` commands show the two theorem statements, the "Machine-checked in Lean" proofs, the 1 December 2026 merge commit and the preregistration issue.

## Expected vs actual

| | |
|---|---|
| **Expected** | `problems/copositive-hierarchy-strictness/README.md:3,44` and `problems/copositive-hierarchy-strictness/lean/README.md:68-69` cite the Omega Institute `trureturing` blueprint and Lean file `HornOrbitLevels` at commit `cc976ad60867f5f3a2e084801b8028b25f50b7ad` (1 December 2026) as an earlier public, machine-checked proof of the same three-part theorem, and qualify it as unrefereed and not rebuilt in this record. |
| **Actual** | The record's main README and Lean README cite only Parrilo, Laurent–Vargas, Dickinson–Dür–Gijben–Hildebrand, Schweighofer–Vargas, Shen–Zhong and Gulati–Nechita–Park; no Omega/trureturing source is mentioned, despite the public merge commit predating the record's 4 December 2026 date. |

## Proposed fix

Preserve the record's theorem statements, proofs, constructions, Lean code and build instructions.

1. In `problems/copositive-hierarchy-strictness/README.md:3`, add a dated, qualified sentence after the statement of the two answered questions, for example: "An earlier public Lean proof of the same three-part statement is the Omega Institute `trureturing` blueprint and Lean file `HornOrbitLevels` at commit `cc976ad60867f5f3a2e084801b8028b25f50b7ad` (1 December 2026); that public formal proof is unrefereed and is not rebuilt here." Name the two declared results (`HornOrbitLevels.result` and `HornOrbitLevels.adjacent_strict`) and link the blueprint and Lean file.
2. In `problems/copositive-hierarchy-strictness/README.md:44`, add the same `trureturing` reference to the "Cited from the literature, outside Lean" list, with the commit hash, date, unrefereed status and the repository issue #36580 note on review/CI.
3. In `problems/copositive-hierarchy-strictness/lean/README.md:68-69`, add the `trureturing` blueprint and Lean file to the "Cited from the literature" list as external public Lean not checked in this Lean project, noting the unrefereed status.
4. Do not claim priority for either formalization over the other; keep the record's "exactly as they posed them" formulation and all existing citations intact.

## Acceptance criteria

- [ ] `problems/copositive-hierarchy-strictness/README.md:3` cites the Omega Institute `trureturing` blueprint and `HornOrbitLevels.lean` at commit `cc976ad60867f5f3a2e084801b8028b25f50b7ad` (1 December 2026) as an earlier public Lean proof of the same three-part theorem.
- [ ] The citation states that the `trureturing` proof is public, unrefereed and not rebuilt here, and identifies `HornOrbitLevels.result` and `HornOrbitLevels.adjacent_strict`.
- [ ] `problems/copositive-hierarchy-strictness/README.md:44` and `problems/copositive-hierarchy-strictness/lean/README.md:68-69` carry the same reference, marked as external Lean not checked in this project.
- [ ] The record's theorem statements, proof outline, Lean declarations and build instructions remain unchanged and are still presented as the record's own verified result.
- [ ] No statement asserts priority of the record over the `trureturing` proof or vice versa beyond the observed dates.

## Notes / uncertainty

The `trureturing` repository is public but unrefereed; its Lean proof has not been rebuilt or independently checked in this audit. The burden of the issue is only that the blueprint and Lean declarations exist at the stated commit with the stated theorem statements and date. The record's own 4 December 2026 date is the date stated in the assignment and is not re-derived here because this audit does not run git commands in the target worktrees.
