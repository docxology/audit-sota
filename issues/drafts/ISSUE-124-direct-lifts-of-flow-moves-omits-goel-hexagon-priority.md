---
id: ISSUE-124
title: "direct-lifts-of-flow-moves omits Goel's Hexagon arbitrary-c lift criterion and k = 6 connectivity theorem"
severity: medium
priority: P2
category: attribution
labels: ["attribution", "literature"]
confidence: high
submit_ready: true
affected: ["problems/direct-lifts-of-flow-moves/README.md:8,20", "problems/direct-lifts-of-flow-moves/lean/README.md:53,58", "https://hexagonmath.org/2611.00521v1", "commit d4a06d49ec8641a3e308f8447216cdc5d2685bb2"]
source_finding_ids: []
source_candidate_ids: []
---

## Summary

The record (dated 27 November 2026) states a direct-lift criterion for cycle moves modulo $`k`$ at `problems/direct-lifts-of-flow-moves/README.md:3-6`, exhibits for each $`k\ge6`$ a loopless graph on $`4k+3`$ vertices with adjacent modular flows whose integer lifts have minimum distance two at `:8`, and links only Goel's rounding and small-modulus results (arXiv:2610.40863v2) at `:20`. Its Lean README says at `lean/README.md:53` that "Proposition 1 extends Goel's direct lifting analysis of Lemmas 7.5–7.6 to arbitrary c" and at `:58` that "The next question is the general connectivity implication for k ≥ 6". Dave Goel's Hexagon preprint *Integer and modular flow reconfiguration: the moduli up to six, chords, and large moduli* (`hexagon:2611.00521v1`, first version 23 October 2026, Hexagon version 1 dated 16 November 2026) proves for $`k=2,3,4,5,6`$ and every finite multigraph that reduction modulo $`k`$ induces a bijection between the connected components of $`\mathcal I_k(G)`$ and $`\mathcal M_k(G)`$ (Theorem 1.1(a), Theorem 2.1), and Lemma 3.3 gives the arbitrary-$`c`$ direct-lift criterion in cut form equivalent to the record's selector conditions. Goel's posting precedes the record's 27 November 2026 date; the defect is omitted prior criterion/$`k=6`$ connectivity and a stale next-question. The record's line 8 $`4k+3`$-vertex family (minimum distance two, requiring a detour) is not contradicted by Goel's $`k=6`$ connectivity result, and the record's own theorem, proof and Lean formalization remain valid.

## Impact

Readers of `problems/direct-lifts-of-flow-moves/README.md:8,20` and `problems/direct-lifts-of-flow-moves/lean/README.md:53,58` are not told that Goel's earlier Hexagon preprint already proves the arbitrary-$`c`$ direct-lift criterion (Lemma 3.3) and the component/connectivity correspondence for $`k\le6`$ on every finite multigraph (Theorem 1.1(a)/Theorem 2.1), and the Lean README presents $`k=6`$ as part of an open connectivity question. This is incomplete priority and status attribution; the record's family of $`4k+3`$-vertex detour witnesses, its Lean formalization and its own results are unaffected. The published next question should be narrowed to the remaining moduli, in particular $`k\ge7`$ on arbitrary graphs beyond Goel's extra moduli, not $`k\ge6`$.

## Evidence

- `problems/direct-lifts-of-flow-moves/README.md:3-6` (commit d4a06d49ec8641a3e308f8447216cdc5d2685bb2) — "Consider a cycle move between nowhere-zero flows modulo $`k`$ on a finite loopless oriented graph that may have parallel edges, with $`k\ge 2`$. Orient the cycle along its traversal, let $`r`$ be the vector of canonical residues, and let $`c\in\{1,\ldots,k-1\}`$ be the increment. Write $`B`$ for the incidence matrix. The move lifts to **one** integer cycle move exactly when a binary selector $`y`$ with $`By=Br/k`$ satisfies at least one condition below. - $`y_e=1`$ at every cycle edge with $`r_e+c\gt k`$. ... - $`y_e=0`$ at every cycle edge with $`r_e+c\lt k`$. ..."
- `problems/direct-lifts-of-flow-moves/README.md:8` — "For each $`k\ge 6`$, a loopless graph on $`4k+3`$ vertices has adjacent modular flows whose integer lifts have minimum distance two. In the connectivity problem of Esperet, Hendrey, Lagoutte, Marseloo, Norin and Steiner, this identifies a family of modular edges that require a detour and gives a shortest integer route for each witness." This statement is a minimum-distance/detour claim, not a connectivity-implication claim; Goel's $`k=6`$ connectivity theorem does not contradict it.
- `problems/direct-lifts-of-flow-moves/README.md:20` — "[Source question](https://arxiv.org/abs/2512.17342v4) · [Goel’s rounding and small-modulus results](https://arxiv.org/abs/2610.40863v2)". Only the companion paper is linked; Hexagon `2611.00521v1` is not cited.
- `problems/direct-lifts-of-flow-moves/lean/README.md:46-48,52-54` — cites Esperet et al. Problem 2.6 (line 52), Goel Lemma 7.2 (line 46), Goel Lemmas 7.5–7.6 direct lifting for modular steps of signed value one or two (line 47), and Goel Proposition 7.7 small-modulus connectivity implication (line 54). Line 53: "The lift form F = r − ky with y ∈ {0,1}^E and By = Br/k is the residue representation of Goel, Lemma 7.3; Proposition 1 extends Goel's direct lifting analysis of Lemmas 7.5–7.6 to arbitrary c (Section 1)." Line 58: "The next question is the general connectivity implication for k ≥ 6 (last paragraph of Section 2)." No mention of the Hexagon preprint's arbitrary-$`c`$ Lemma 3.3 or its $`k=6`$ result.
- `https://hexagonmath.org/2611.00521v1` — Dave Goel, *Integer and modular flow reconfiguration: the moduli up to six, chords, and large moduli*, Hexagon preprint `hexagon:2611.00521v1`, version 1 dated 16 November 2026 (JSON-LD `dateCreated` 2026-11-16 12:20:44, `datePublished` 2026-11-16T20:09:10.358Z), page author comments "First version: October 23, 2026"; PDF at `https://hexagonmath.org/pdf/2611.00521v1` headed "Version 1.20, October 23, 2026." Author: Dave Goel (ORCID 0009-0008-7568-1943); license CC BY-SA 4.0. Abstract: "We prove it for $`k=2,3,4,5,6`$ and every graph, in a stronger form: reduction modulo $`k`$ induces a bijection between the components of $`\mathcal I_k(G)`$ and of $`\mathcal M_k(G)`$." The abstract adds that the bijection holds for $`k=8,9,12,16,18,36`$ as well, and "For the other $`k\ge7`$ this paper does not settle the question on arbitrary graphs."
- `https://hexagonmath.org/pdf/2611.00521v1`, Theorem 2.1 — "For every finite multigraph $`G`$ and every $`k\in\{2,3,4,5,6\}`$, reduction modulo $`k`$ induces a bijection between the connected components of $`\mathcal I_k(G)`$ and $`\mathcal M_k(G)`$." Its proof says for $`k=6`$ the increments $`1,-1,2,-2`$ are handled by Corollary 4.2 while the remaining residue $`3=k/2`$ is handled by Lemma 5.1.
- `https://hexagonmath.org/pdf/2611.00521v1`, Lemma 3.3 — "Fix a legal step $`f\to f+c\chi_C`$, where $`c`$ is represented by an integer in $`\{1,\ldots,k-1\}`$. Choose reference directions along $`C`$, and let $`r(e)\in\{1,\ldots,k-1\}`$ represent $`f`$. Put $`b=\operatorname{div}(r)/k`$, $`H=\{e\in E(C):r(e)\gt k-c\}`$, $`L=\{e\in E(C):r(e)\lt k-c\}`$. ... Every integer lift of $`f`$ is $`r-kz`$, with $`z`$ a $`0/1`$ map of divergence $`b`$. Lemma 3.3. A lift accepting the integer increment $`c`$ exists if and only if $`b(U)\le|\delta^+(U)|-|H\cap\delta^-(U)|`$ for every $`U`$. A lift accepting $`c-k`$ exists if and only if $`b(U)\le|\delta^+(U)\setminus L|`$ for every $`U`$. If neither exists, no direct integer lift of the step exists." The proof pins $`z=1`$ on $`H`$ for increment $`c`$ and $`z=0`$ on $`L`$ for increment $`c-k`$, i.e. the same arbitrary-$`c`$ selector constraints as the record's criterion.
- `https://hexagonmath.org/pdf/2611.00521v1`, Theorem 1.1(a) and abstract — Goel also proves the component bijection for $`k=8,9,12,16,18,36`$ and gives partial/chord/large-modulus results; $`k=7`$ and other moduli above six remain unsettled on arbitrary graphs by this paper. The page provenance states: "This work was done overwhelmingly by AI models and supervised by the author. The models were Anthropic's Claude and OpenAI's ChatGPT. The author takes full responsibility for the paper." and "Some parts of this contribution, but not all, have been checked and understood by a human."
- Chronology: the record is dated 27 November 2026; Goel's Hexagon v1 is dated 16 November 2026 (11 days earlier), and the author comments/PDF header date the first version 23 October 2026 (35 days earlier). The record's own README already cites Goel's arXiv:2610.40863v2 companion at line 20, so Goel's work was known; the omission is the Hexagon preprint's broader arbitrary-$`c`$ and $`k=6`$ results.

## Reproduction

```sh
git clone https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results.git
cd continuable-intelligence-mathematical-results
git checkout d4a06d49ec8641a3e308f8447216cdc5d2685bb2

nl -ba problems/direct-lifts-of-flow-moves/README.md | sed -n '3,8p;20p'
nl -ba problems/direct-lifts-of-flow-moves/lean/README.md | sed -n '44,58p'

# Record history/date (record is dated 27 November 2026)
gh api 'repos/continuable-intelligence/continuable-intelligence-mathematical-results/commits?path=problems/direct-lifts-of-flow-moves/README.md&per_page=100' --jq '.[-1] | [.sha[0:7], .commit.author.date, .commit.message] | @tsv'

# Goel Hexagon metadata and primary text
curl -sL https://hexagonmath.org/2611.00521v1 | grep -oE '"headline":"[^"]+|"identifier":"[^"]+|"dateCreated":"[^"]+|"datePublished":"[^"]+|First version: [^<]+' | head -10
curl -sL https://hexagonmath.org/pdf/2611.00521v1 -o goel-hexagon.pdf
pdftotext goel-hexagon.pdf - | grep -n -A22 -B8 'Lemma 3.3'
pdftotext goel-hexagon.pdf - | grep -n -A6 -B4 'Theorem 2.1'
```

The repository commands show the record's selector criterion, its $`4k+3`$-vertex detour family, its link to the companion arXiv paper only, and the Lean README's "extends ... to arbitrary c" and "next question ... for k ≥ 6" sentences. The Hexagon page and PDF extraction show the earlier dates, the component bijection for $`k\le6`$ (including $`k=6`$), and Lemma 3.3's arbitrary-$`c`$ cut criterion.

## Expected vs actual

| | |
|---|---|
| **Expected** | `problems/direct-lifts-of-flow-moves/README.md:8,20` and `problems/direct-lifts-of-flow-moves/lean/README.md:53,58` disclose Goel's Hexagon preprint `hexagon:2611.00521v1` (first version 23 October 2026; v1 16 November 2026), which precedes the record's 27 November 2026 date: Lemma 3.3 gives the arbitrary-$`c`$ direct-lift criterion, and Theorem 1.1(a)/Theorem 2.1 prove the component bijection and hence the connectivity implication for $`k=2,3,4,5,6`$ (including $`k=6`$) on every finite multigraph (with extra moduli 8, 9, 12, 16, 18, 36). The record's arbitrary-$`c`$ selector criterion is presented as an independent reformulation/formalization of an already public criterion; the next question is narrowed to the remaining moduli ($`k\ge7`$ beyond the settled cases) on arbitrary graphs; the line 8 $`4k+3`$-vertex detour family is preserved and noted as not contradicted. |
| **Actual** | `README.md:20` links only Goel's arXiv:2610.40863v2 companion; `README.md:8` makes no prior-attribution statement; `lean/README.md:53` says Proposition 1 "extends Goel's direct lifting analysis of Lemmas 7.5–7.6 to arbitrary c" without the earlier Hexagon Lemma 3.3; `lean/README.md:58` lists "the general connectivity implication for k ≥ 6" as the next question although Goel proves it for $`k=6`$ (and $`k\le6`$). |

## Proposed fix

Update the two record READMEs; leave all theorem statements, definitions, proofs, Lean declarations, build instructions and the existing source/companion links unchanged.

1. In `problems/direct-lifts-of-flow-moves/README.md:20`, add Goel's Hexagon preprint citation alongside the source-question and companion links: Dave Goel, *Integer and modular flow reconfiguration: the moduli up to six, chords, and large moduli*, Hexagon preprint `hexagon:2611.00521v1`, `https://hexagonmath.org/2611.00521v1` (first version 23 October 2026; Hexagon version 1 dated 16 November 2026), with a note that it is unrefereed/AI-assisted per the Hexagon page and not independently verified here.
2. In `problems/direct-lifts-of-flow-moves/README.md:8` (or immediately around it), add a dated attribution note before or after the $`4k+3`$-vertex family sentence: Goel's Hexagon preprint Lemma 3.3 gives the arbitrary-$`c`$ direct-lift criterion in cut-inequality form, and Theorem 1.1(a)/Theorem 2.1 prove the component bijection and connectivity implication for $`k=2,3,4,5,6`$ on every finite multigraph; state explicitly that the record's $`4k+3`$-vertex minimum-distance-two detour family is not contradicted by that connectivity theorem, and that the record's theorem, witness and Lean formalization remain its own. Also note Goel settles $`k=8,9,12,16,18,36`$ but leaves other $`k\ge7`$ open on arbitrary graphs.
3. In `problems/direct-lifts-of-flow-moves/lean/README.md:53`, qualify the claim: acknowledge Goel's Hexagon Lemma 3.3 already treats arbitrary $`c`$ in cut form, and present the record's Proposition 1 and Lean selector criterion (`directLift_iff`, etc.) as an independent formulation/formalization of that criterion rather than the first extension to arbitrary $`c`$. Keep the arXiv:2610.40863v2 citations for Lemmas 7.2, 7.3, 7.5–7.6 and Proposition 7.7.
4. In `problems/direct-lifts-of-flow-moves/lean/README.md:58`, replace "the general connectivity implication for k ≥ 6" with the remaining status after Goel's Hexagon preprint: connectivity implication settled for $`k\le6`$ (and $`k=8,9,12,16,18,36`$ on every graph) by Goel; the next question is the remaining moduli, in particular $`k\ge7`$ beyond those settled cases, on arbitrary graphs. Keep the record's own scope and Lean declarations unchanged.
5. Do not change Theorem 2, the $`4k+3`$-vertex family, the cut obstructions, the bypass flows, any Lean statement/proof or build instructions. Do not claim Goel's theorem contradicts the record's minimum-distance-two family or that the record's Lean code was rebuilt here.

## Acceptance criteria

- [ ] `problems/direct-lifts-of-flow-moves/README.md:8,20` cite Dave Goel, *Integer and modular flow reconfiguration: the moduli up to six, chords, and large moduli*, Hexagon `hexagon:2611.00521v1`, with the URL, first-version date 23 October 2026 and Hexagon v1 date 16 November 2026, qualifying it as unrefereed/AI-assisted and not independently verified.
- [ ] The README states that Goel's Lemma 3.3 gives the arbitrary-$`c`$ direct-lift criterion and Theorem 1.1(a)/Theorem 2.1 give the $`k\le6`$ component/connectivity result, while explicitly preserving the line 8 $`4k+3`$-vertex minimum-distance-two family as not contradicted.
- [ ] `problems/direct-lifts-of-flow-moves/lean/README.md:53` cites Hexagon Lemma 3.3 and no longer presents Proposition 1 as the first extension of Goel's analysis to arbitrary $`c`$; `lean/README.md:58` no longer lists $`k=6`$ as open and narrows the next question to the remaining moduli beyond Goel's settled cases.
- [ ] The record's Theorem 2, $`4k+3`$-vertex family, cut obstructions, bypass flows, proof outline, Lean declarations and build instructions are unchanged; no Lean file is modified.
- [ ] Existing citations to the source question arXiv:2512.17342v4 and Goel's companion arXiv:2610.40863v2 remain intact.

## Notes / uncertainty

The Hexagon record page (`https://hexagonmath.org/2611.00521v1`) gives version 1 dated 16 November 2026, `dateCreated` 2026-11-16 12:20:44 and `datePublished` 2026-11-16T20:09:10.358Z, and its author comments and PDF header date the first version to 23 October 2026; the record is dated 27 November 2026. Goel's Hexagon page labels the text "A mix of human-written and AI-generated" with "some parts" checked and understood by a human, and the provenance statement says the work was done overwhelmingly by AI models under author supervision. Goel's proofs and the record's Lean project were not independently verified or rebuilt here. The line 8 family's minimum-distance-two property is compatible with Goel's $`k=6`$ connectivity because connectivity can be achieved through a longer detour; Goel's Theorem 1.1(a) and abstract settle $`k\le6`$ and six further moduli but leave other $`k\ge7`$ unsettled on arbitrary graphs.
