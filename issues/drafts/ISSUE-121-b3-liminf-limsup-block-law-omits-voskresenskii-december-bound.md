---
id: ISSUE-121
title: "b3-liminf-limsup-block-law omits Voskresenskii's 21 December 2026 liminf bound 53/46 and coupling law"
severity: medium
priority: P2
category: attribution
labels: ["attribution", "literature"]
confidence: high
submit_ready: true
affected: ["problems/b3-liminf-limsup-block-law/README.md:31,35", "problems/b3-liminf-limsup-block-law/lean/README.md:27-31", "https://doi.org/10.5281/zenodo.25465347", "commit d4a06d49ec8641a3e308f8447216cdc5d2685bb2"]
source_finding_ids: []
source_candidate_ids: []
---

## Summary

The record (dated 11 December 2026) proves a block law between the lower and upper limits of the counting function of a $`B_3`$ set. At `problems/b3-liminf-limsup-block-law/README.md:31` it states that the block law does not improve the upper bounds of $`l(A)`$ alone, citing Parobek's $`1.199856`$ and the earlier note's $`59/50`$; at `:35` it presents an explicit function $`\varphi(L)`$ with $`\varphi(L)\lt L`$ and $`l(A)\le\varphi(L(A))`$ as the next question, and at `problems/b3-liminf-limsup-block-law/lean/README.md:27-31` it records only O'Bryant's formula-free announcement and an unposted Part III. Aleksei Voskresenskii's Zenodo record *Upper Bounds, Coupling Laws, and First-Moment Barriers for Lower Densities of Infinite $`B_{2k+1}`$ Sets and Sidon Sequences (Erdős Problems #41 and #1191)* (DOI `10.5281/zenodo.25465347`, publication date 21 December 2026; concept DOI `10.5281/zenodo.25465346`) proves `liminf_{N→∞} |A∩[1,N]|/N^{1/3} < 53/46 ≈ 1.152174` and an explicit quantitative `liminf`–`limsup` coupling inequality for every odd $`h=2k+1\ge3`$ that addresses the $`\varphi`$ question and its odd-$`h`$ analogue. This is a literature-status attribution issue: the record's block law, divergence theorem, Helm corollary and Lean formalization remain valid and predate Voskresenskii's posting; Voskresenskii's preprint and claimed Lean formalization are unrefereed and were not rebuilt or independently verified here.

## Impact

Readers of `problems/b3-liminf-limsup-block-law/README.md:31,35` are told that the block law does not improve the upper bounds of $`l(A)`$ and that an explicit $`\varphi(L)`$ is still the next question, without being told that Voskresenskii posted a sharper unconditional bound $`53/46 ≈ 1.152174`$ (against $`1.199856`$ and $`59/50`$) and an explicit quantitative $`\liminf`$–$`\limsup`$ coupling law for all odd $`h\ge3`$ on 21 December 2026. Readers of `problems/b3-liminf-limsup-block-law/lean/README.md:27-31` see only O'Bryant's formula-free announcement and no mention of Voskresenskii. The record's own Theorem 1, Theorem 2, Helm corollary, proof and Lean declarations are unaffected; the omission is incomplete state-of-the-question attribution after the record's 11 December 2026 date.

## Evidence

- `problems/b3-liminf-limsup-block-law/README.md:31` (commit d4a06d49ec8641a3e308f8447216cdc5d2685bb2) — "It does not improve the upper bounds of $`l(A)`$ alone: Parobek proves $`l(A)\le3^{1/3}`$, in Lean, and $`l(A)\le1.199856`$, and an earlier note of ours proves $`l(A)\le59/50`$." No later bound or Voskresenskii reference.
- `problems/b3-liminf-limsup-block-law/README.md:35` — "By Theorem 1, $`l(A)`$ lies in $`\Lambda(L)=\{x\in[0,L]:\ x=0\ \text{or}\ x^3S_I(L/x)\le6\ \text{for all}\ I\}`$ with $`L=L(A)`$. An explicit function $`\varphi`$ with $`\varphi(L)\lt L`$ for every $`L\gt 0`$ and $`l(A)\le\varphi(L(A))`$ for every infinite $`B_3`$ set is the next question; so is the analogue for odd $`h\ge5`$, ..." No mention of a known coupling law.
- `problems/b3-liminf-limsup-block-law/lean/README.md:27-31` — line 27: "Axioms of both: `propext`, `Classical.choice`, `Quot.sound`."; lines 29-31: "The question in the sources is Erdős Problem 41 (is `l = 0` for every infinite `B₃` set?). O'Bryant (arXiv:2607.23795v2, Section 5.2) announces for a Part III a bound of the lower limit in terms of the upper limit for odd `h`, without a formula; Part III is not posted. No read source asks for the block law or for the divergence of `S_I(1)`; both statements are ours." No Voskresenskii reference in lines 27-31 or in the literature list at lines 51-80.
- `https://doi.org/10.5281/zenodo.25465347` (Zenodo record 25465347) — Aleksei Voskresenskii, *Upper Bounds, Coupling Laws, and First-Moment Barriers for Lower Densities of Infinite B_{2k+1} Sets and Sidon Sequences (Erdos Problems #41 and #1191)*, preprint, publication date 2026-12-21, created 2026-12-20T22:40:07.122249+00:00, DOI `10.5281/zenodo.25465347`, concept DOI `10.5281/zenodo.25465346`. Verified description quotes: "(1) Coupling law and impossibility of positive regular growth for all odd B_{2k+1} sets (Erdos #41): ... we prove a quantitative coupling inequality between m = liminf A(x)/x^{1/h} and M = limsup A(x)/x^{1/h} for every odd h = 2k+1 >= 3 that blows up logarithmically as m/M -> 1^-, ruling out lim_{N->infty} |A cap [1, N]| / N^{1/h} = c > 0 for every odd h >= 3"; and "(2) Unconditional upper bound liminf_{N->infty} |A cap [1, N]| / N^{1/3} < 53/46 for infinite B_3 sets (Erdos #41): ... we prove liminf_{N->infty} |A cap [1, N]|^3 / N < 1529/1000 < (53/46)^3, hence liminf_{N->infty} |A cap [1, N]| / N^{1/3} < 53/46 approx 1.152174, improving the previously known finite-B_3 ceiling (<= 1.5155, cubic density approx 3.480) by more than 2.28x on the cubic scale." The description also states the work is "accompanied by exact rational certificates over Q and a zero-sorry Lean 4 formalization (Mathlib v4.37.0)".
- `https://zenodo.org/records/25465347/files/main.tex?download=1` — Voskresenskii's Theorem "Coupling Law and Regular-Growth Impossibility for Odd B_{2k+1} Sets" (labelled `thm:coupling` in the source) states: for $`0<m_-<m\le M<M_+`$ and $`\rho=(m_-/M_+)^h\in(0,1)`$, $`m_-^h\,\Gamma(1+1/h)^h / (\Gamma(p/h)\Gamma(q/h))\,I_{p/h}(\rho)\le 2p!q!`$, with $`I_\beta(\rho)=\sum_{n\ge0}\rho^n(1/(n+\beta)+1/(n+1-\beta))\ge (2/\rho)\ln(1/(1-\rho))`$; it notes that when $`0<m<M`$ one may let $`m_-\uparrow m`$ and $`M_+\downarrow M`$ to obtain the inequality with $`m`$ and $`r=(m/M)^h`$. The Theorem "Unconditional liminf Upper Bound for Infinite B_3 Sets" (labelled `thm:b3_bound`) states $`\liminf_{N\to\infty}|A\cap[1,N]|^3/N\le\inf_{0<\lambda\le1}3(1+\lambda)/(J+\int_1^\infty H_\lambda(t^3-1)\,dt)<1529/1000<(53/46)^3`$, hence $`\liminf_{N\to\infty}|A\cap[1,N]|/N^{1/3}<53/46\approx1.1521739`$.
- Chronology: the record is dated 11 December 2026; the Zenodo record was created 20 December 2026 and published 21 December 2026, ten days later. The paper's own date is "December 21, 2026" and its PDF/TeX title page lists Aleksei Voskresenskii (Alex Wold), ORCID 0009-0001-8385-9704.
- `https://github.com/patators-commits/erdos-41-1191-densities` — repository named in Voskresenskii's paper for the claimed Apache-2.0 Lean 4 formalization; not cloned, built or checked here.

## Reproduction

```sh
git clone https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results.git
cd continuable-intelligence-mathematical-results
git checkout d4a06d49ec8641a3e308f8447216cdc5d2685bb2

nl -ba problems/b3-liminf-limsup-block-law/README.md | sed -n '31p;35p'
nl -ba problems/b3-liminf-limsup-block-law/lean/README.md | sed -n '27,33p;51,80p'

# Record history/date (record is dated 11 December 2026)
gh api 'repos/continuable-intelligence/continuable-intelligence-mathematical-results/commits?path=problems/b3-liminf-limsup-block-law/README.md&per_page=100' --jq '.[-1] | [.sha[0:7], .commit.author.date, .commit.message] | @tsv'

# Primary Zenodo metadata and description
curl -sL https://zenodo.org/api/records/25465347 | jq -r '
  .metadata.title,
  .metadata.creators[0].name,
  .metadata.publication_date,
  .created,
  .doi,
  (.metadata.description | gsub("<[^>]+>"; ""))
'

# Inspect the coupling and 53/46 statements in the archived TeX source
curl -sL 'https://zenodo.org/records/25465347/files/main.tex?download=1' -o main.tex
grep -nE '53/46|1529/1000|I_\\beta|I_\{p/h\}|Coupling Law|thm:coupling|thm:b3_bound' main.tex | head -30
```

The repository commands show the record's upper-bound comparison at `README.md:31` and the open $`\varphi`$ question at `:35`, and the absence of Voskresenskii from `lean/README.md:27-31` and its literature list. The Zenodo query and TeX inspection show Voskresenskii's title, creator, 2026-12-21 publication date, DOI, quantitative coupling law and explicit `< 53/46` bound.

## Expected vs actual

| | |
|---|---|
| **Expected** | `problems/b3-liminf-limsup-block-law/README.md:31,35` and `problems/b3-liminf-limsup-block-law/lean/README.md:27-31` cite Aleksei Voskresenskii's Zenodo record (DOI `10.5281/zenodo.25465347`, 21 December 2026) as an independent later result: the unconditional bound $`\liminf_{N\to\infty}|A\cap[1,N]|/N^{1/3}<53/46\approx1.152174`$ and an explicit quantitative $`\liminf`$–$`\limsup`$ coupling inequality for every odd $`h=2k+1\ge3`$ that answers the $`\varphi`$ question and its odd-$`h`$ analogue, while noting that the record (11 December 2026) predates the posting and that Voskresenskii's preprint/Lean report is unrefereed and not independently verified here. The record's own block law and proof stay unchanged and are still presented as independent. |
| **Actual** | `README.md:31` says the block law "does not improve the upper bounds of $`l(A)`$ alone" and cites only Parobek's $`1.199856`$ and the earlier note's $`59/50`$; `README.md:35` presents an explicit $`\varphi(L)`$ and the odd-$`h`$ analogue as the next question; `lean/README.md:27-31` records only O'Bryant's formula-free announcement and unposted Part III; neither README nor the Lean literature list mentions Voskresenskii. |

## Proposed fix

Update the two record READMEs; leave all theorem statements, definitions, proofs, Lean declarations, build instructions and the record's own priority statements unchanged. Present Voskresenskii's work as an independent later posting (21 December 2026) after the record's 11 December 2026 date, with an unrefereed qualification.

1. In `problems/b3-liminf-limsup-block-law/README.md:31`, keep the statement that Theorem 1 itself does not improve the upper bounds of $`l(A)`$ and keep Parobek's $`1.199856`$ and the earlier note's $`59/50`$. Add a dated sentence: "After this record, Aleksei Voskresenskii, *Upper Bounds, Coupling Laws, and First-Moment Barriers for Lower Densities of Infinite $`B_{2k+1}`$ Sets and Sidon Sequences (Erdős Problems #41 and #1191)*, Zenodo (21 December 2026), DOI `10.5281/zenodo.25465347`, proves unconditionally $`\liminf_{N\to\infty}|A\cap[1,N]|/N^{1/3}<53/46\approx1.152174`$ for every infinite $`B_3`$ set; this preprint is unrefereed and its claimed Lean formalization was not independently checked here. The block law of this note remains independent and predates that posting."
2. In `problems/b3-liminf-limsup-block-law/README.md:35`, after the sentence posing the explicit $`\varphi`$ and odd-$`h`$ questions, add a dated note that Voskresenskii's 21 December 2026 preprint gives an explicit quantitative $`\liminf`$–$`\limsup`$ coupling for every odd $`h=2k+1\ge3`$ (state the inequality or the $`I_{p/h}`$ form briefly), so the $`\varphi`$ question and its odd-$`h`$ analogue are addressed there; qualify as unrefereed and not independently verified here. Do not rewrite the record's Theorem 1 or its $`\Lambda(L)`$ formulation.
3. In `problems/b3-liminf-limsup-block-law/lean/README.md:27-31`, add a dated sentence that Voskresenskii's 21 December 2026 Zenodo record (same title/DOI) proves the explicit coupling law for all odd $`h\ge3`$ and the bound $`<53/46`$, as external literature not checked in this Lean project. Also add a matching bullet under "Cited from the literature" (lines 51-80) with author, title, Zenodo DOI, publication date 21 December 2026, the unrefereed qualification, and the note that its claimed Lean 4 formalization (Mathlib v4.37.0) was not rebuilt here. Keep the existing O'Bryant and Helm/Parobek entries.
4. Keep `README.md` Theorem 1, Theorem 2, the Helm corollary, the $`\Lambda(L)`$ definition, the proof outline, all Lean declarations (`BThreeBlockLaw.main`, `BThreeBlockLaw.main_divergence`, etc.), the formal-scope table and build instructions unchanged. Do not claim priority of the record over Voskresenskii or vice versa.

## Acceptance criteria

- [ ] `problems/b3-liminf-limsup-block-law/README.md:31,35` cite Aleksei Voskresenskii, *Upper Bounds, Coupling Laws, and First-Moment Barriers for Lower Densities of Infinite $`B_{2k+1}`$ Sets and Sidon Sequences (Erdős Problems #41 and #1191)*, Zenodo DOI `10.5281/zenodo.25465347`, publication date 21 December 2026.
- [ ] The citation records the sharper bound $`\liminf |A\cap[1,N]|/N^{1/3}<53/46\approx1.152174`$ and the explicit quantitative $`\liminf`$–$`\limsup`$ coupling for every odd $`h=2k+1\ge3`$ answering the $`\varphi`$ question and its odd-$`h`$ analogue.
- [ ] The text notes that the record is dated 11 December 2026, that Voskresenskii's 21 December 2026 Zenodo posting is later, and that Voskresenskii's preprint and claimed Lean formalization are unrefereed and not independently verified/rebuilt here.
- [ ] `problems/b3-liminf-limsup-block-law/lean/README.md:27-31` and its "Cited from the literature" list carry the same reference as external literature not checked in this Lean project.
- [ ] The record's Theorem 1, Theorem 2, Helm corollary, $`\Lambda(L)`$ definition, proof outline, Lean declarations, formal-scope table and build instructions are unchanged; no Lean file is modified.

## Notes / uncertainty

Voskresenskii's Zenodo record is an unrefereed preprint; its description claims a zero-`sorry` Lean 4 formalization (Mathlib v4.37.0) at `https://github.com/patators-commits/erdos-41-1191-densities`, but that formalization was not rebuilt or independently checked here, and the `53/46` bound and coupling inequality were not independently re-proved here. The record's date (11 December 2026) precedes Voskresenskii's Zenodo creation/publication (20/21 December 2026), so the issue asks for a dated later-literature disclosure, not a priority claim against the record's own block law.
