---
id: ISSUE-140
title: "Seven more BCMP records omit the published LICS 2026 DOI and arXiv v1 correction provenance"
severity: minor
priority: P3
category: citations
labels: ["citations", "literature"]
confidence: high
submit_ready: true
affected:
  - "problems/bcmp-k12-segment-coherence/README.md:3,21"
  - "problems/bcmp-k12-segment-coherence/lean/README.md:6,124-126"
  - "problems/bcmp-k3-theorem-r/README.md:3,30"
  - "problems/bcmp-k3-theorem-r/lean/README.md:84-86"
  - "problems/bcmp-k4-compressed-gs/README.md:3,29"
  - "problems/bcmp-k4-compressed-gs/lean/README.md:108-110"
  - "problems/bcmp-k5-binary-simulation/README.md:3,21,27"
  - "problems/bcmp-k5-binary-simulation/lean/README.md:102-105"
  - "problems/bcmp-k6-profile-tower/README.md:3,31"
  - "problems/bcmp-k6-profile-tower/lean/README.md:109-119,133-147"
  - "problems/bcmp-k7-hs-memory/README.md:3,34"
  - "problems/bcmp-k7-hs-memory/lean/README.md:120-124"
  - "problems/bcmp-k8-residual-index/README.md:3"
  - "problems/bcmp-k8-residual-index/lean/README.md:86-94"
  - "https://doi.org/10.4230/LIPIcs.LICS.2026.21"
  - "https://arxiv.org/abs/2611.10136v1"
  - "commit d4a06d49ec8641a3e308f8447216cdc5d2685bb2"
source_finding_ids: []
source_candidate_ids: []
---

## Summary

The seven BCMP records `bcmp-k3-theorem-r`, `bcmp-k4-compressed-gs`, `bcmp-k5-binary-simulation`, `bcmp-k6-profile-tower`, `bcmp-k7-hs-memory`, `bcmp-k8-residual-index`, and `bcmp-k12-segment-coherence` cite their source paper only as arXiv:2611.10136v1 (or an arXiv HTML anchor) in their root README source sentence and in their Lean READMEs. The published LICS 2026 version of *Automata for MSO over Infinite Trees with Quantification over Borel Sets of Branches* (Mikołaj Bojańczyk, Antonio Casares, Sven Manthe and Paweł Parys), LIPIcs volume 380, pp. 21:1–21:24, published 9 July 2026, DOI `10.4230/LIPIcs.LICS.2026.21` (`https://doi.org/10.4230/LIPIcs.LICS.2026.21`), is absent from those README and Lean README files.

In the conference version the corresponding statements are Proposition 28 and Lemma 29, and the $`G_s`$ game has $`2s`$ states per node; arXiv:2611.10136v1 (6 November 2026) relabels them Proposition 41 and Lemma 42 and changes $`G_s`$ to $`2s+1`$ states per node. Its “Changes from the conference version” section also states that it corrected Remark 25, which contained an incorrect topological claim, and the proof of Proposition 26. These correction disclosures are material to the record set: `bcmp-k6-profile-tower` builds its profile tower on Remark 25 (`README.md:3,31`; `lean/README.md:115,133`), `bcmp-k3-theorem-r` cites the proofs of Propositions 24 and 26 (`README.md:30`; `lean/README.md:85`), and `bcmp-k4-compressed-gs`, `bcmp-k5-binary-simulation` and `bcmp-k7-hs-memory` cite Proposition 41/Lemma 42. None of the seven READMEs or Lean READMEs identifies its quoted numbering or proof dependencies as belonging to the corrected arXiv v1 rather than the published LICS version, and none gives the LICS DOI.

The compiled PDFs of `bcmp-k3-theorem-r`, `bcmp-k5-binary-simulation` and `bcmp-k6-profile-tower` list the LICS DOI in their references, but the README and Lean README files do not; this issue is scoped to those documentation files and does not propose theorem changes.

## Impact

Readers of the seven READMEs cannot find the published LICS 2026 DOI, and they cannot tell whether a cited “Proposition 41”, “Lemma 42”, “Remark 25” or “Proposition 26” is from the conference version (where the numbered statements differ) or from the corrected arXiv v1. In particular, `bcmp-k6-profile-tower` relies on corrected Remark 25 and `bcmp-k3-theorem-r` uses the corrected proof of Proposition 26, while `bcmp-k4-compressed-gs`, `bcmp-k5-binary-simulation` and `bcmp-k7-hs-memory` cite Proposition 41/Lemma 42, whose conference version was corrected. The records' own theorem statements, proofs and Lean declarations are unaffected by this citation/provenance fix.

## Evidence

- `problems/bcmp-k12-segment-coherence/README.md:3` — “[Source paper, §4.1 and Conjecture 19](https://arxiv.org/html/2611.10136v1#S4.SS1) · [Manthe’s dissertation, §3.4](https://hdl.handle.net/20.500.11811/14650)”. `:21` — “Manthe’s internal game construction and the profile argument in the source’s Proposition 24 are credited in the research note. ... [Source paper, Proposition 24](https://arxiv.org/html/2611.10136v1#S5.SS2.SSS2)”. `lean/README.md:6` — “Branches*, arXiv:2611.10136v1 (Definitions 1, 10 and 18, the strategies with memory of Section 4.1).” No LICS DOI.
- `problems/bcmp-k3-theorem-r/README.md:3` — “[Source paper: Conjecture 19 and its status for three priorities](https://arxiv.org/abs/2611.10136v1)”. `:30` — “... from the proofs of Propositions 24 and 26 of the source ...”. `lean/README.md:85` — “Kőnig's lemma; the `p`-profile and the worst history of the proof of Proposition 26 (pp. 20–21); the content of the ancillary Lean files”. No LICS DOI or v1 correction note.
- `problems/bcmp-k4-compressed-gs/README.md:3` — “[Source paper: Remark 20, Conjecture 19 and the game G_s of Proposition 41](https://arxiv.org/abs/2611.10136v1)”. `:29` — “Cited from the source and outside Lean: ... Proposition 41 with the definition of $`G_s`$, and Lemma 42; the game $`G_s`$ is theirs.” `lean/README.md:108-110` covers the same source citation without the LICS DOI.
- `problems/bcmp-k5-binary-simulation/README.md:3` — “[Source paper: Section 5.3 and Proposition 41](https://arxiv.org/abs/2611.10136v1)”. `:21` — “Applied to the game $`G_s`$ of the source, on the tree of branching $`2s`$ with $`2s+1`$ states, in which Eve needs exactly $`s+1`$ memory states ...”. `:27` cites Proposition 41 with the game $`G_s`$ and Lemma 42; `lean/README.md:102-105` carries the same arXiv-only citation. No LICS DOI.
- `problems/bcmp-k6-profile-tower/README.md:3` — “... their Remark 25 builds such a set for two priorities and one state. ... [Source paper: Section 5.2.1, Remark 25 and Conjecture 19](https://arxiv.org/abs/2611.10136v1)”. `:31` — “In our reading, witness nodes, the maximal profile at a node, $`W_\sigma`$ and its closedness, and Kőnig's lemma along a branch are taken from the source (Propositions 23 and 24, Remark 25) and from Manthe's thesis ...”. `lean/README.md:115` — “Remark 25 (p. 19: a single state, the lexicographically maximal profile, increases and decreases "from a node to its”; `:133` — “Remark 25, with Cases (1) and (3) of the proof of Proposition 24 (pp. 18-19), from two priorities and one state to three”. No LICS DOI or v1 correction note.
- `problems/bcmp-k7-hs-memory/README.md:3` — “[Source paper: Conjecture 19, Remark 20 and the game G_s of Proposition 41](https://arxiv.org/abs/2611.10136v1)”. `:34` — “... the authors' proof of their Lemma 42 for $`G_s`$ (Claims 43 and 44 and the final play) ...”. `lean/README.md:120-124` cites the same arXiv source. No LICS DOI.
- `problems/bcmp-k8-residual-index/README.md:3` — “[Source paper: Definition 10, Section 4.1 and Conjecture 19](https://arxiv.org/abs/2611.10136v1)”. `lean/README.md:86-94` cites the same arXiv source. No LICS DOI.
- `https://doi.org/10.4230/LIPIcs.LICS.2026.21` — Mikołaj Bojańczyk, Antonio Casares, Sven Manthe and Paweł Parys, *Automata for MSO over Infinite Trees with Quantification over Borel Sets of Branches*, LICS 2026, LIPIcs volume 380, pp. 21:1–21:24, published 2026-07-09. The conference version uses Proposition 28 and Lemma 29, and its $`G_s`$ has $`2s`$ states per node.
- `https://arxiv.org/abs/2611.10136v1` — arXiv:2611.10136v1, published 6 November 2026, same title and authors. Its HTML “Changes from the conference version” states: “We have corrected Proposition 41 (Proposition 28 in the conference version): the game used in the previous proof can in fact be won with two memory states and therefore does not establish the claimed lower bound. We have also corrected Remark 25, which contained an incorrect topological claim, and the proof of Proposition 26.” The revised §5.3.2 changes each tree node to $`2s+1`$ states.
- The compiled PDFs of `bcmp-k3-theorem-r`, `bcmp-k5-binary-simulation` and `bcmp-k6-profile-tower` list the LICS DOI in their references, but the seven README and Lean README files listed above do not.

## Reproduction

```sh
git clone https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results.git
cd continuable-intelligence-mathematical-results
git checkout d4a06d49ec8641a3e308f8447216cdc5d2685bb2

for k in bcmp-k3-theorem-r bcmp-k4-compressed-gs bcmp-k5-binary-simulation bcmp-k6-profile-tower bcmp-k7-hs-memory bcmp-k8-residual-index bcmp-k12-segment-coherence; do
  echo "== $k README line 3 =="
  nl -ba "problems/$k/README.md" | sed -n '3p'
  echo "-- LICS DOI in README and lean README --"
  grep -nE '10\.4230/LIPIcs\.LICS\.2026\.21|LICS' "problems/$k/README.md" "problems/$k/lean/README.md" || echo 'no LICS DOI in README or lean README'
done
nl -ba problems/bcmp-k3-theorem-r/README.md | sed -n '30p'
nl -ba problems/bcmp-k3-theorem-r/lean/README.md | sed -n '84,86p'
nl -ba problems/bcmp-k6-profile-tower/README.md | sed -n '31p'
nl -ba problems/bcmp-k6-profile-tower/lean/README.md | sed -n '109,119p;133,147p'

curl -sL https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.LICS.2026.21 \
  | grep -oE 'DC.Date.(issued|created)"[^>]*content="[^"]+"|citation_firstpage[^>]*content="[^"]+"'
curl -sL https://arxiv.org/html/2611.10136v1 \
  | grep -ioE 'Changes from the conference version|Remark 25|proof of Proposition 26|each tree node has 2s\+1 states' | head
```

The loop shows that all seven source citations point only to arXiv:2611.10136v1 (or its HTML), with no LICS DOI in the README or Lean README files. The DROPS query shows the 9 July 2026 publication date and first page 21:1; the arXiv query shows the correction heading, Remark 25, the Proposition 26 correction and the $`2s+1`$-state definition.

## Expected vs actual

| | |
|---|---|
| **Expected** | All seven root READMEs and their Lean READMEs cite the published LICS 2026 paper with DOI `10.4230/LIPIcs.LICS.2026.21` and date 9 July 2026 alongside arXiv:2611.10136v1, state the conference-version Proposition 28/Lemma 29 to arXiv-v1 Proposition 41/Lemma 42 mapping and the $`G_s`$ $`2s`$-to-$`2s+1`$ change, and disclose the arXiv-v1 corrections to Remark 25 and the proof of Proposition 26, identifying citations to those results as referring to arXiv v1. |
| **Actual** | All seven READMEs and Lean READMEs cite only arXiv:2611.10136v1 (or an arXiv HTML anchor), contain no LICS DOI, and do not state which version the numbering or corrected proofs/Remark 25 come from; the compiled PDFs of `bcmp-k3-theorem-r`, `bcmp-k5-binary-simulation` and `bcmp-k6-profile-tower` list the DOI only in their references. |

## Proposed fix

Preserve every theorem statement, proof, Lean declaration and build instruction.

1. In the source sentence at `README.md:3` of each of the seven records (`bcmp-k3-theorem-r`, `bcmp-k4-compressed-gs`, `bcmp-k5-binary-simulation`, `bcmp-k6-profile-tower`, `bcmp-k7-hs-memory`, `bcmp-k8-residual-index`, `bcmp-k12-segment-coherence`), add the published LICS 2026 citation with authors, title, LIPIcs volume 380, pp. 21:1–21:24, date 9 July 2026, and DOI link `https://doi.org/10.4230/LIPIcs.LICS.2026.21` alongside the existing arXiv link.
2. In the same source/metadata sentence or a nearby citation note, state the version mapping: the conference version's Proposition 28 and Lemma 29 correspond to arXiv:2611.10136v1's Proposition 41 and Lemma 42; arXiv v1 changes $`G_s`$ from $`2s`$ to $`2s+1`$ states per node; and arXiv v1 corrects Remark 25 and the proof of Proposition 26. Identify citations to Proposition 41/Lemma 42, and in particular `bcmp-k6-profile-tower`'s Remark 25 citations and `bcmp-k3-theorem-r`'s Proposition 26 citation, as referring to the corrected arXiv v1.
3. Align the corresponding `lean/README.md` source citations and reading notes (lines listed in affected) with the same DOI and version/correction note, without changing Lean statements or code.
4. Do not alter any theorem statement, proof, Lean declaration or build instruction, and do not imply that the published LICS version and the corrected arXiv v1 state identical numbered results.

## Acceptance criteria

- [ ] All seven root READMEs cite the published LICS 2026 paper with DOI `10.4230/LIPIcs.LICS.2026.21`, volume 380, pages 21:1–21:24, and date 9 July 2026, alongside the arXiv link.
- [ ] Each README states the Proposition 28/Lemma 29 (conference) to Proposition 41/Lemma 42 (arXiv v1) mapping, the $`G_s`$ $`2s`$-to-$`2s+1`$ state change, and the arXiv-v1 corrections to Remark 25 and the proof of Proposition 26.
- [ ] `bcmp-k6-profile-tower` identifies its Remark 25 citations as arXiv v1, and `bcmp-k3-theorem-r` identifies its Proposition 26 citation as arXiv v1; citations to Proposition 41/Lemma 42 are marked as arXiv v1.
- [ ] The corresponding Lean READMEs are aligned with the same DOI and correction provenance.
- [ ] Existing arXiv links, theorem statements, proofs, Lean declarations and build instructions remain intact; no Lean file is modified.

## Notes / uncertainty

The compiled PDFs of `bcmp-k3-theorem-r`, `bcmp-k5-binary-simulation` and `bcmp-k6-profile-tower` already list the LICS DOI in their references, but this issue addresses the README and Lean README citation/provenance files, which omit it and the v1 correction disclosures. The LICS 2026 proceedings date (9 July 2026) precedes arXiv:2611.10136v1 (6 November 2026); arXiv lists v1 as the available revision. The records' mathematical results are unaffected by this citation fix, and no Lean project was rebuilt in this audit.
