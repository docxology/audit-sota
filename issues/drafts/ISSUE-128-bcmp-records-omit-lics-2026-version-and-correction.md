---
id: ISSUE-128
title: "Five bcmp records cite only arXiv:2611.10136v1 and omit the published LICS 2026 DOI and its version correction"
severity: minor
priority: P3
category: citations
labels: ["citations", "literature"]
confidence: high
submit_ready: true
affected:
  - "problems/bcmp-k1-h1/README.md:3"
  - "problems/bcmp-k2-gs-memory/README.md:3"
  - "problems/bcmp-k10-reset-uniformisation/README.md:3"
  - "problems/bcmp-k11-landing-ambiguity/README.md:3"
  - "problems/bcmp-k14-public-bound/README.md:3"
  - "https://doi.org/10.4230/LIPIcs.LICS.2026.21"
  - "https://arxiv.org/abs/2611.10136v1"
  - "commit d4a06d49ec8641a3e308f8447216cdc5d2685bb2"
source_finding_ids: []
source_candidate_ids: []
---

## Summary

The five records `bcmp-k1-h1`, `bcmp-k2-gs-memory`, `bcmp-k10-reset-uniformisation`, `bcmp-k11-landing-ambiguity` and `bcmp-k14-public-bound` all cite their source paper only as arXiv:2611.10136v1, *Automata for MSO over Infinite Trees with Quantification over Borel Sets of Branches*, by Bojańczyk, Casares, Manthe and Parys. Their source links at `README.md:3` point to `https://arxiv.org/abs/2611.10136v1` (or, for `bcmp-k14-public-bound`, `https://arxiv.org/html/2611.10136v1#S5.SS3.SSS2`).

The same paper is published in the 41st Annual Symposium on Logic in Computer Science (LICS 2026), Leibniz International Proceedings in Informatics, volume 380, pp. 21:1–21:24, DOI `10.4230/LIPIcs.LICS.2026.21` (`https://doi.org/10.4230/LIPIcs.LICS.2026.21`), published 9 July 2026. The arXiv version v1 (6 November 2026) includes a "Changes from the conference version" section: it corrects Proposition 28 of the conference version and relabels it Proposition 41, with Lemma 29 corresponding to Lemma 42, and it redefines the $`G_s`$ games from $`2s`$ to $`2s+1`$ states. The records' citations therefore neither identify the peer-reviewed version nor state which version the proposition and lemma numbers come from.

This is a citation-consistency and provenance fix; the records' theorem statements, proofs and Lean declarations remain valid.

## Impact

Readers of the five READMEs cannot find the published LICS 2026 DOI, and they cannot tell whether a cited "Proposition 41" or "Lemma 42" is from the conference version (where the corresponding statements are Proposition 28 and Lemma 29) or from the revised arXiv version. In particular, `bcmp-k1-h1` and `bcmp-k2-gs-memory` rely on the revised Proposition 41/Lemma 42 numbering, while the published LICS paper's numbering is different and its game has $`2s`$ states rather than the revised $`2s+1`$ states. The records' own results are unaffected.

## Evidence

- `problems/bcmp-k1-h1/README.md:3` — "We prove, in a precise form stated by us, that a prioritized Borel game $`H_1`$ ... [Source paper: Conjecture 19, and the games G_s of Proposition 41 that H_1 varies](https://arxiv.org/abs/2611.10136v1)". No LICS DOI.
- `problems/bcmp-k2-gs-memory/README.md:3` — "We prove ... for every $`s\ge1`$ Eve wins the game $`G_s`$ of Bojańczyk, Casares, Manthe and Parys ... (a parenthesis in the text of their Proposition 41) ... their Lemma 42 ... [Source paper: Proposition 41, Lemma 42 and the game G_s](https://arxiv.org/abs/2611.10136v1)". No LICS DOI.
- `problems/bcmp-k10-reset-uniformisation/README.md:3` — "... [Source paper: Definitions 10 and 18, Section 4.1, Conjecture 19 and Remark 20](https://arxiv.org/abs/2611.10136v1)". No LICS DOI.
- `problems/bcmp-k11-landing-ambiguity/README.md:3` — "... [Source paper: Definition 18, Section 4.1, Conjecture 19 and Remark 20](https://arxiv.org/abs/2611.10136v1)". No LICS DOI.
- `problems/bcmp-k14-public-bound/README.md:3` — "... [Source paper: Proposition 41 and Lemma 42](https://arxiv.org/html/2611.10136v1#S5.SS3.SSS2)". No LICS DOI.
- `problems/bcmp-k10-reset-uniformisation/README.md:41` and `problems/bcmp-k11-landing-ambiguity/README.md:32` and `problems/bcmp-k2-gs-memory/README.md:34` also refer to the source statements and the authors' proof; none names the LICS 2026 DOI.
- `https://doi.org/10.4230/LIPIcs.LICS.2026.21` — Mikołaj Bojańczyk, Antonio Casares, Sven Manthe and Paweł Parys, *Automata for MSO over Infinite Trees with Quantification over Borel Sets of Branches*, LICS 2026, LIPIcs volume 380, pp. 21:1–21:24, published 2026-07-09. The DROPS page records `datePublished` 2026-07-09 and `citation_firstpage` 21:1.
- `https://arxiv.org/abs/2611.10136v1` — arXiv:2611.10136v1, published 6 November 2026, same title and authors. Its HTML contains the heading "Changes from the conference version" and the sentence: "We have corrected Proposition 41 (Proposition 28 in the conference version): the game used in the previous proof can in fact be won with two memory states and therefore does not establish the claimed lower bound." The revised §5.3.2 states "Each tree node has 2s+1 states", changing the game from the conference version's state count.
- The records' Lean READMEs also cite arXiv:2611.10136v1 (for example `problems/bcmp-k1-h1/lean/README.md:65,67,74`, `problems/bcmp-k2-gs-memory/lean/README.md:73,78`, `problems/bcmp-k10-reset-uniformisation/lean/README.md:90-92`, `problems/bcmp-k11-landing-ambiguity/lean/README.md:116,128`, `problems/bcmp-k14-public-bound/lean/README.md:125-128`). They should be kept consistent if the main READMEs are updated.

## Reproduction

```sh
git clone https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results.git
cd continuable-intelligence-mathematical-results
git checkout d4a06d49ec8641a3e308f8447216cdc5d2685bb2

for k in bcmp-k1-h1 bcmp-k2-gs-memory bcmp-k10-reset-uniformisation bcmp-k11-landing-ambiguity bcmp-k14-public-bound; do
  echo "== $k README line 3 =="
  nl -ba "problems/$k/README.md" | sed -n '3p'
  grep -n '10\.4230/LIPIcs\.LICS\.2026\.21\|LICS' "problems/$k/README.md" || echo 'no LICS reference'
done

curl -sL https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.LICS.2026.21 \
  | grep -oE 'DC.Date.(issued|created)"[^>]*content="[^"]+"|citation_firstpage[^>]*content="[^"]+"'
curl -sL https://arxiv.org/html/2611.10136v1 \
  | grep -ioE 'Changes from the conference version|Proposition 28 in the conference version|each tree node has 2s\+1 states' | head
```

The loop shows that all five source citations point only to arXiv:2611.10136v1 and that no LICS reference is present. The DROPS query prints the 2026-07-09 publication date and first page 21:1; the arXiv query prints the correction heading, the Proposition 28/41 mapping and the $`2s+1`$-state definition.

## Expected vs actual

| | |
|---|---|
| **Expected** | Each of the five READMEs cites the published LICS 2026 paper with DOI `10.4230/LIPIcs.LICS.2026.21` (published 9 July 2026), in addition to arXiv:2611.10136v1, and states that the conference version's Proposition 28/Lemma 29 correspond to the revised arXiv version's Proposition 41/Lemma 42 and that the revised game has $`2s+1`$ states rather than $`2s`$. |
| **Actual** | All five READMEs cite only arXiv:2611.10136v1 (or the arXiv HTML anchor), omit the LICS 2026 DOI and do not mention the conference-version numbering or the $`2s`$-to-$`2s+1`$ game revision. |

## Proposed fix

Preserve every theorem statement, proof, Lean declaration and build instruction.

1. In `problems/bcmp-k1-h1/README.md:3`, `problems/bcmp-k2-gs-memory/README.md:3`, `problems/bcmp-k10-reset-uniformisation/README.md:3`, `problems/bcmp-k11-landing-ambiguity/README.md:3` and `problems/bcmp-k14-public-bound/README.md:3`, add the published LICS 2026 citation with authors, title, LIPIcs volume 380, pages 21:1–21:24, publication date 9 July 2026, and DOI link `https://doi.org/10.4230/LIPIcs.LICS.2026.21`, alongside the existing arXiv link.
2. In the same source sentence or a nearby citation note, state the version mapping: in the conference version the results are Proposition 28 and Lemma 29, while arXiv:2611.10136v1 corrects and relabels them Proposition 41 and Lemma 42, and redefines the $`G_s`$ game from $`2s`$ to $`2s+1`$ states. Where a record cites "Proposition 41" or "Lemma 42", make clear it is citing arXiv:2611.10136v1.
3. Optionally align the corresponding `lean/README.md` source citations with the same DOI and version note, without changing Lean statements or code.
4. Do not alter any mathematical claim or imply that the arXiv revision and the LICS version state identical numbered results.

## Acceptance criteria

- [ ] All five READMEs at line 3 cite the published LICS 2026 paper with DOI `10.4230/LIPIcs.LICS.2026.21` and date 9 July 2026.
- [ ] Each README states that the conference version's Proposition 28/Lemma 29 correspond to arXiv:2611.10136v1's Proposition 41/Lemma 42 and that the arXiv revision changes the $`G_s`$ game from $`2s`$ to $`2s+1`$ states.
- [ ] References to "Proposition 41" and "Lemma 42" in the affected records are identified as referring to the arXiv revision.
- [ ] The existing arXiv link, theorem statements, proofs, Lean declarations and build instructions remain intact.
- [ ] Any aligned Lean README citations are consistent with the main README citations.

## Notes / uncertainty

The LICS 2026 proceedings date is 9 July 2026, earlier than the arXiv v1 posting on 6 November 2026; the arXiv record lists v1 as the only arXiv version. The records' mathematical results are unaffected by this citation fix, and the Lean projects were not rebuilt in this audit. No priorities other than the published LICS DOI and the arXiv version correction are asserted.
