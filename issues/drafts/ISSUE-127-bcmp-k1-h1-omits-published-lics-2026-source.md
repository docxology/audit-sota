---
id: ISSUE-127
title: "bcmp-k1-h1 omits the published LICS 2026 source in which G_1 = H_1 and the two-versus-one memory theorem already appears"
severity: medium
priority: P2
category: attribution
labels: ["attribution", "literature"]
confidence: high
submit_ready: true
affected:
  - "problems/bcmp-k1-h1/README.md:3"
  - "problems/bcmp-k1-h1/lean/README.md:73"
  - "https://doi.org/10.4230/LIPIcs.LICS.2026.21"
  - "https://arxiv.org/abs/2611.10136v1"
  - "https://hdl.handle.net/20.500.11811/14650"
  - "commit d4a06d49ec8641a3e308f8447216cdc5d2685bb2"
source_finding_ids: []
source_candidate_ids: []
---

## Summary

The record proves that a two-state prioritized Borel game $`H_1`$ on the binary tree, with three priorities, $`W_1=2^\omega`$ and $`W_2=\emptyset`$, is won by Eve with two memory states and not with one. `problems/bcmp-k1-h1/README.md:3` says "$`H_1`$ is our two-state variant of their game $`G_1`$, with its two Adam states merged into one" and points only to arXiv:2611.10136v1; `problems/bcmp-k1-h1/lean/README.md:73` repeats the arXiv-v1 sentence "that `H_1` is not in the paper and is a two-state variant of `G_1` with the Adam states `q̂` and `q_1` merged."

The peer-reviewed published version, *Automata for MSO over Infinite Trees with Quantification over Borel Sets of Branches* (Bojańczyk, Casares, Manthe and Parys), LICS 2026, LIPIcs volume 380, pp. 21:1–21:24, published 9 July 2026, DOI `10.4230/LIPIcs.LICS.2026.21`, has in §5.3.2 that $`G_1`$ is exactly the two-state game $`H_1`$, and its Proposition 28 and Lemma 29 already give the two-versus-one memory result. Sven Manthe's doctoral thesis at `https://hdl.handle.net/20.500.11811/14650`, §3.6.2, gives the analogous $`d=1`$ case.

The arXiv revision arXiv:2611.10136v1 (6 November 2026) later redefines the $`G_s`$ games and states in its "Changes from the conference version" that Proposition 41 corresponds to Proposition 28 of the conference version. That explains why the arXiv-v1 phrasing calls $`H_1`$ a variant, but it does not remove the published LICS paper's priority for the two-state statement. The record's own Lean formalization and proof remain valid; the defect is missing attribution to the published source.

## Impact

Readers of `problems/bcmp-k1-h1/README.md:3` and `problems/bcmp-k1-h1/lean/README.md:73` are told only that $`H_1`$ is "our two-state variant of their game $`G_1`$" with no citation to the published LICS 2026 paper, even though the conference version identifies $`G_1`$ with $`H_1`$ and already states the two-versus-one memory theorem. The record's contribution is the precise form it states and its Lean formalization, not the first statement of the two-state result. Readers also cannot tell which numbered statements belong to the published version and which to the arXiv revision.

## Evidence

- `problems/bcmp-k1-h1/README.md:3` — "We prove, in a precise form stated by us, that a prioritized Borel game $`H_1`$ on the binary tree with two states, three priorities, $`W_1=2^\omega`$ and $`W_2=\emptyset`$ is won by Eve with two memory states and not with one. ... $`H_1`$ is our two-state variant of their game $`G_1`$, with its two Adam states merged into one. [Source paper: Conjecture 19, and the games G_s of Proposition 41 that H_1 varies](https://arxiv.org/abs/2611.10136v1)". The citation is only to arXiv:2611.10136v1.
- `problems/bcmp-k1-h1/lean/README.md:73` — "The sentence of Section 2 that `H_1` is not in the paper and is a two-state variant of `G_1` with the Adam states `q̂` and `q_1` merged." The reading note follows arXiv:2611.10136v1 and gives no LICS DOI or thesis reference.
- `https://doi.org/10.4230/LIPIcs.LICS.2026.21` — Mikołaj Bojańczyk, Antonio Casares, Sven Manthe and Paweł Parys, *Automata for MSO over Infinite Trees with Quantification over Borel Sets of Branches*, LICS 2026, LIPIcs volume 380, pp. 21:1–21:24, published 2026-07-09; the DROPS page records `datePublished`/`dateIssued` 2026-07-09 and first page 21:1. Section 5.3.2 has $`G_1=H_1`$ and Proposition 28/Lemma 29 state the two-versus-one memory theorem.
- `https://arxiv.org/abs/2611.10136v1` — arXiv:2611.10136v1, published 6 November 2026, of the same title and authors. Its HTML "Changes from the conference version" says: "We have corrected Proposition 41 (Proposition 28 in the conference version): the game used in the previous proof can in fact be won with two memory states and therefore does not establish the claimed lower bound." The revised §5.3.2 redefines each tree node to have $`2s+1`$ states (contrast the conference-version $`2s`$ states), which is why the revised text calls $`H_1`$ a variant.
- `https://hdl.handle.net/20.500.11811/14650` — Sven Manthe's doctoral thesis, University of Bonn (bonndoc record), §3.6.2 gives the analogous $`d=1`$ case of the two-versus-one memory theorem.
- The record's own README at `problems/bcmp-k1-h1/README.md:3` begins "in a precise form stated by us", which remains accurate; the defect is that the published version's identical game and existing theorem are not cited.

## Reproduction

```sh
git clone https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results.git
cd continuable-intelligence-mathematical-results
git checkout d4a06d49ec8641a3e308f8447216cdc5d2685bb2

nl -ba problems/bcmp-k1-h1/README.md | sed -n '3p'
nl -ba problems/bcmp-k1-h1/lean/README.md | sed -n '73p'
grep -n 'LICS\|10.4230\|14650' problems/bcmp-k1-h1/README.md \
  problems/bcmp-k1-h1/lean/README.md || echo 'no LICS or thesis reference'

curl -sL https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.LICS.2026.21 \
  | grep -oE 'DC.Date.(issued|created)"[^>]*content="[^"]+"|citation_firstpage[^>]*content="[^"]+"'
curl -sL https://arxiv.org/abs/2611.10136v1 \
  | grep -oE '<meta name="citation_(title|author|date)" content="[^"]+"'
curl -sL https://arxiv.org/html/2611.10136v1 \
  | grep -ioE 'Changes from the conference version|Proposition 28 in the conference version|each tree node has 2s\+1 states' | head
curl -sIL https://hdl.handle.net/20.500.11811/14650 | grep -iE '^HTTP|^location' | head
```

The record commands show that both files point only to arXiv:2611.10136v1, with no LICS DOI or thesis. The DOI and arXiv commands show the 9 July 2026 publication, the LICS record, and the arXiv revision's correction statement and game-size change; the handle resolves the thesis record.

## Expected vs actual

| | |
|---|---|
| **Expected** | `problems/bcmp-k1-h1/README.md:3` and `problems/bcmp-k1-h1/lean/README.md:73` cite the published LICS 2026 paper, DOI `10.4230/LIPIcs.LICS.2026.21` (9 July 2026), noting that its §5.3.2 has $`G_1=H_1`$ and that Proposition 28/Lemma 29 already give the two-versus-one memory theorem; and cite Manthe's thesis §3.6.2 for the analogous $`d=1`$ case. They retain the arXiv-v1 description only as the revised version's notation. |
| **Actual** | Both files cite only arXiv:2611.10136v1 and describe $`H_1`$ as "our two-state variant of their game $`G_1`$" with no mention of the published LICS 2026 paper, its identical $`G_1=H_1`$ sentence, Proposition 28/Lemma 29, or the thesis. |

## Proposed fix

Preserve the theorem statements, proof, Lean declarations, build instructions and the "in a precise form stated by us" caveat.

1. In `problems/bcmp-k1-h1/README.md:3`, replace the arXiv-only attribution with a version-qualified attribution. For example: cite the published LICS 2026 paper DOI `10.4230/LIPIcs.LICS.2026.21` (2026-07-09), note that its §5.3.2 identifies $`G_1`$ with $`H_1`$ and its Proposition 28/Lemma 29 state the two-versus-one memory theorem, and note that arXiv:2611.10136v1 later redefines the games (each node with $`2s+1`$ states) and labels the revised statements Proposition 41/Lemma 42. State that the note's contribution is the precise form and Lean formalization.
2. In `problems/bcmp-k1-h1/lean/README.md:73`, add the published LICS citation and make clear that the sentence "not in the paper ... two-state variant" is reading only of arXiv:2611.10136v1, not of the published LICS version.
3. Add Sven Manthe's thesis `https://hdl.handle.net/20.500.11811/14650` §3.6.2 as external literature for the analogous $`d=1`$ case in both files, clearly marked as external and not checked in Lean.
4. Do not claim priority over the published LICS result or the thesis; keep all soft "precise form stated by us" language.

## Acceptance criteria

- [ ] `problems/bcmp-k1-h1/README.md:3` cites the published LICS 2026 paper with DOI `10.4230/LIPIcs.LICS.2026.21` and date 9 July 2026.
- [ ] The README states that the published version §5.3.2 has $`G_1=H_1`$ and that Proposition 28/Lemma 29 already give the two-versus-one memory theorem.
- [ ] `problems/bcmp-k1-h1/lean/README.md:73` carries the same published-source qualification and does not present the arXiv-v1 variant sentence as the published paper's statement.
- [ ] Both files cite Manthe's thesis `https://hdl.handle.net/20.500.11811/14650` §3.6.2 for the analogous $`d=1`$ case, marked as external literature.
- [ ] The record's theorem, proof, Lean declarations and "precise form stated by us" caveat are preserved.

## Notes / uncertainty

The published LICS paper is peer-reviewed; the arXiv revision is the version the record currently cites. The version correction is included here to explain why the arXiv text says $`H_1`$ is a variant, not to dispute the record's theorem. The record's Lean proof was not re-run in this audit.
