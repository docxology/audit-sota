---
id: ISSUE-170
title: "pauli-layer-t-count omits Masoudi's 2026 SFU thesis Theorem 4.3, which already proves the one-operator-layer consecutive-anticommutation Corollary 2 for all n"
severity: medium
priority: P2
category: attribution
labels: ["attribution", "literature", "priority"]
confidence: high
submit_ready: true
affected:
  - "problems/pauli-layer-t-count/README.md:3"
  - "problems/pauli-layer-t-count/lean/README.md:24-29,53-58,63-68"
  - "problems/pauli-layer-t-count/pauli-layer-t-count.pdf p.1 Corollary 2 and p.2 Remark (sources)"
  - "problems/pauli-layer-t-count/GUIDE.pdf p.2 §3 and p.2 §4 (Corollary 2)"
  - "https://summit.sfu.ca/item/40971"
  - "https://summit.sfu.ca/_flysystem/fedora/2026-11/etd24540.pdf"
  - "commit d4a06d49ec8641a3e308f8447216cdc5d2685bb2"
source_finding_ids: []
source_candidate_ids: []
---

## Summary

`problems/pauli-layer-t-count/README.md:3`, `problems/pauli-layer-t-count/lean/README.md:24,63-68`, the note PDF p.2 Remark (sources) and `GUIDE.pdf` p.2 §3 state that for $`n\ge2`$ and at least two nonempty layers no statement was found in the sources read in a 24 November 2026 search; the Lean README also says “No source read asks this question; the formulation is ours.”

Kasra Masoudi's 2026 Simon Fraser University M.Sc. thesis, *The Channel Representation and Non-Clifford Resources* (Summit item 40971; publication date 2026-08-10; PDF posted 2026-11-06), proves Lemma 4.2 and Theorem 4.3 (printed p. 83). Theorem 4.3 states that for $`U=e^{i\phi}R(P_1)\cdots R(P_m)C`$ with $`C\in\mathcal C_n`$, nonidentity Pauli operators $`P_j`$ and consecutive anticommutation $`[P_j,P_{j+1}]\ne0`$, $`T(U)=\operatorname{sde}(\hat U)=m`$. Signs are absorbed into the trailing Clifford, so this is exactly the record's Corollary 2 for all $`n`$ and all signs, and repeating the cyclic chain gives its $`m`$-th-power clause.

The record's general multi-operator linked-layer Theorem 1 and its T-depth clause remain new; the missing attribution concerns the named one-operator-per-layer consecutive-anticommutation Corollary 2 and the overbroad search/no-source wording.

## Impact

Readers and citers are led to believe the $`n\ge2`$ consecutive-anticommutation Corollary 2 and its powers were first proved by this record, although a public 2026 M.Sc. thesis posted before the record's 24 November 2026 search and 4 December 2026 release states the exact T-count theorem for all $`n`$ and signs with the same channel-denominator proof. The target's general multi-operator linked-layer Theorem 1, T-depth result, proofs and Lean declarations are not preempted and remain valid; this is an attribution/priority-scope correction.

## Evidence

- `problems/pauli-layer-t-count/README.md:3` — “For one layer the T-count is Lemma 2.4 of [Kliuchnikov](https://arxiv.org/abs/2202.04163v1); for $`n\ge2`$ and at least two nonempty layers the statement was not found in the sources read in a search of 24 November 2026.”
- `problems/pauli-layer-t-count/lean/README.md:24` — “No source read asks this question; the formulation is ours.”
- `problems/pauli-layer-t-count/lean/README.md:67-68` — “no statement of Theorem 1 for `n ≥ 2` and at least two nonempty layers was found in the sources read (search of 24 November 2026).”
- `problems/pauli-layer-t-count/pauli-layer-t-count.pdf` p.1 Corollary 2 states the all-$`n`$ consecutive-anticommutation T-count $`N`$ and cyclic-power $`mN`$ claims; p.2 Remark (sources) states that Corollary 2 for $`n=1`$ is the induction in Gosset et al. and that for $`n\ge2`$ no statement of Theorem 1 was found in the 24 November 2026 search.
- `problems/pauli-layer-t-count/GUIDE.pdf` p.2 §3 repeats that for $`n\ge2`$ and two or more nonempty layers it was not found in a search of 24 November 2026; §4 states Corollary 2 for one-operator layers without crediting Masoudi.
- `https://summit.sfu.ca/item/40971` and `https://summit.sfu.ca/_flysystem/fedora/2026-11/etd24540.pdf` — Kasra Masoudi, “The Channel Representation and Non-Clifford Resources,” M.Sc. thesis, Simon Fraser University, Summer 2026; publication date 2026-08-10; PDF Last-Modified 2026-11-06.
- Thesis Lemma 4.2 (printed p. 81-83) proves $`\operatorname{sde}(V_m)=m`$ for $`V_m=R(P_1)\cdots R(P_m)`$ with $`P_j\in\mathcal P_n\setminus\{I\}`$ and consecutive anticommutation. Theorem 4.3 (printed p. 83) gives $`T(U)=\operatorname{sde}(\hat U)=m`$ for $`U=e^{i\phi}R(P_1)\cdots R(P_m)C`$ with $`C\in\mathcal C_n`$. Thesis lines near p. 27 note $`R(-P)=R(P)e^{i\pi P/4}`$ with $`e^{i\pi P/4}`$ Clifford, so signs are absorbed into the trailing Clifford; Corollary 4.4 gives a large family of such sequences.
- The record was first added by commit `99d5fe0` (2026-12-04/05); the thesis PDF existed on 2026-11-06, before the 24 November 2026 search and the release.

## Reproduction

```sh
git clone https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results.git
cd continuable-intelligence-mathematical-results
git checkout d4a06d49ec8641a3e308f8447216cdc5d2685bb2
nl -ba problems/pauli-layer-t-count/README.md | sed -n '3p'
nl -ba problems/pauli-layer-t-count/lean/README.md | sed -n '22,30p;63,69p'
pdftotext -layout problems/pauli-layer-t-count/pauli-layer-t-count.pdf - | sed -n '30,72p'
curl -sSL https://summit.sfu.ca/item/40971 | grep -i -E 'citation_publication_date|Masoudi|Title'
curl -sSI https://summit.sfu.ca/_flysystem/fedora/2026-11/etd24540.pdf | grep -i 'Last-Modified'
curl -sSL https://summit.sfu.ca/_flysystem/fedora/2026-11/etd24540.pdf -o masoudi.pdf
pdftotext -layout masoudi.pdf - | rg -n 'Theorem 4\.3|Lemma 4\.2|sde'
```

## Expected vs actual

| | |
|---|---|
| **Expected** | The README, note Remark (sources), GUIDE §3/§4 and Lean README literature list cite Masoudi's 2026 SFU thesis Lemma 4.2 and Theorem 4.3 as the prior source for the all-$`n`$ consecutive-anticommutation Corollary 2 and its cyclic powers, distinguish the remaining new part (general multi-operator linked-layer Theorem 1 and T-depth), and qualify the 24 November 2026 search/no-source wording accordingly. |
| **Actual** | The record credits only the $`n=1`$ Corollary 2 to Gosset et al. and states that no statement was found for $`n\ge2`$ and at least two nonempty layers, with no mention of Masoudi or the thesis; `lean/README.md:24` says no source read asks the question. The main Theorem 1 and Lean declarations remain correct and are not preempted. |

## Proposed fix

Update only attribution/status prose in `problems/pauli-layer-t-count/README.md:3`, the PDF Remark (sources)/Corollary 2 discussion, `lean/README.md:24-29,53-58,63-68`, and `GUIDE.pdf` p.2 §3/§4. Cite Kasra Masoudi, “The Channel Representation and Non-Clifford Resources,” M.Sc. thesis, Simon Fraser University, Summer 2026 (Summit item 40971; publication date 2026-08-10; PDF posted 2026-11-06), Lemma 4.2 and Theorem 4.3, for the all-$`n`$ consecutive-anticommutation T-count $`N`$ and cyclic $`m`$-th-power clauses that are Corollary 2 (all signs absorbed into the trailing Clifford). Replace the blanket “no source read asks this question”/“not found for $`n\ge2`$ and at least two nonempty layers” wording with a dated, scoped attribution stating that the remaining new part is Theorem 1 for general multi-operator linked layers and the T-depth clause. Keep every theorem, proof, certificate, note result and Lean declaration unchanged.

## Acceptance criteria

- [ ] `README.md:3`, the note PDF Remark (sources)/Corollary 2 discussion, `GUIDE.pdf` p.2 §3/§4 and `lean/README.md:24-29,63-68` credit Masoudi's thesis Lemma 4.2/Theorem 4.3 with Summit item 40971, publication date 2026-08-10 and PDF posting 2026-11-06.
- [ ] The documents present Corollary 2 and its cyclic powers as the one-operator-per-layer special case already covered by Masoudi Theorem 4.3 for all $`n`$ and signs, while retaining the general multi-operator linked-layer Theorem 1 and T-depth as the remaining new contribution.
- [ ] No theorem statement, proof, Lean declaration, certificate or build instruction is changed.

## Notes / uncertainty

The thesis is a master's thesis, not a peer-reviewed journal article, but it is public (posted 2026-11-06, before the record's 24 November 2026 search and 4 December 2026 release) and its Theorem 4.3 statement applies exactly to the one-operator layered Corollary 2. Main Theorem 1 (multi-operator layers) and the T-depth result are not preempted; this is why severity is medium/P2 rather than major. If maintainers treat Corollary 2 as a minor corollary only, minor/P3 would be an acceptable downgrade.
