---
id: ISSUE-092
title: "barrier-degree-margin novelty claim omits prior barrier-degree-vs-margin preprints"
severity: medium
priority: P2
category: attribution
labels: ["attribution", "citations", "priority"]
confidence: high
submit_ready: true
affected: ["problems/barrier-degree-margin/README.md:3", "https://arxiv.org/abs/2612.07542", "https://arxiv.org/abs/2612.03890", "commit d4a06d49ec8641a3e308f8447216cdc5d2685bb2"]
source_finding_ids: []
source_candidate_ids: []
---

## Summary

The 11 December 2026 barrier-degree-margin record says that it found no source asking for a lower bound on the degree of a barrier in terms of the margin, and that the statements are its own. Two preprints by Yuxiang Zhao, Tianqi Zhao and Ting Gan, posted on 4 December and 2 December 2026, address worst-case polynomial degree for barrier certificates and converse Lyapunov certificates as a robustness or decay parameter shrinks. The blanket no-prior-source sentence is therefore inaccurate as written. The record's particular planar linear-field dilate-separation theorem, with its $c\sqrt{\log(1/\delta)/\log\log(1/\delta)}$ lower bound, may still be distinct from those preprints; the issue is the unqualified priority claim and the missing citations.

## Impact

Readers may think the question of bounding barrier degree against a safety margin was unasked and that the contribution had no prior degree-complexity context, missing the two earlier December preprints. The record's own theorem and Lean formalization are not challenged.

## Evidence

- `problems/barrier-degree-margin/README.md:3` — "The problem comes from a list of open problems drawn from the research literature; we found no source that asks for a lower bound of the degree of a barrier in terms of the margin, and the statements are ours." The record's catalogue date is 2026-12-11; the sentence currently cites only the related setting arXiv:1308.6833v1.
- `https://arxiv.org/abs/2612.07542` — Yuxiang Zhao, Tianqi Zhao and Ting Gan, "Sharp Degree Bound of Polynomial Barrier Certificates under Additive Disturbances", submitted 4 December 2026. The abstract states that the authors establish the sharp universal worst-case polynomial degree $\Theta(\varepsilon^{-1})$ as the disturbance radius $\varepsilon\downarrow0$ across discrete-time polynomial maps and continuous-time polynomial ODEs, records explicit families requiring degree $\Omega(\varepsilon^{-1})$ and $\Omega(\varepsilon^{-1/2})$ for planar linear rotations, and studies barrier certificates directly.
- `https://arxiv.org/abs/2612.03890` — Yuxiang Zhao, Tianqi Zhao and Ting Gan, "Limits of Polynomial Converse Lyapunov Theory: Global Nonexistence and Exponential Degree Complexity", submitted 2 December 2026. The abstract proves a worst-case minimum polynomial Lyapunov degree $\exp(\Theta(\chi))$ in two dimension-degree classes, where $\chi=L/\lambda$ is the Lipschitz-to-decay ratio, with a matching lower bound for every strict polynomial Lyapunov function. This is adjacent degree-complexity context rather than a barrier result, and does not by itself contradict the barrier-specific wording.
- Both preprints predate the record's 11 December 2026 date, and neither appears in the record's introduction or formalization notes.

## Reproduction

RAW=https://raw.githubusercontent.com/continuable-intelligence/continuable-intelligence-mathematical-results/d4a06d49ec8641a3e308f8447216cdc5d2685bb2; curl -sL "$RAW/problems/barrier-degree-margin/README.md" | nl -ba | sed -n '3p'; curl -sL https://arxiv.org/abs/2612.07542 | grep -oE '<title>[^<]*|Submitted on[^<]*|Theta\([^)]*\)|Omega\([^)]*\)' | head -8; curl -sL https://arxiv.org/abs/2612.03890 | grep -oE '<title>[^<]*|Submitted on[^<]*|exp\([^)]*\)' | head -6

## Expected vs actual

| | |
|---|---|
| **Expected** | The record should cite Zhao, Zhao and Gan, arXiv:2612.07542 (4 December 2026) and arXiv:2612.03890 (2 December 2026), describe their degree-complexity questions accurately, and replace the blanket "no source that asks" sentence with a dated, scoped statement that preserves any genuinely distinct planar irrational-slope result. |
| **Actual** | Line 3 says no source asks for a lower bound of the degree of a barrier in terms of the margin and that the statements are the record's own, while citing only arXiv:1308.6833v1 and omitting both earlier December preprints. |

## Proposed fix

Add the two preprints to the introduction of `problems/barrier-degree-margin/README.md` (and to any literature list in the formalization notes), and rewrite the priority sentence in line 3 so it no longer claims no source asks the question. For example, state that the planar irrational-slope dilate-separation formulation was not found elsewhere, while noting Zhao, Zhao and Gan's degree-vs-disturbance barrier bounds (arXiv:2612.07542, 4 December 2026) and converse-Lyapunov degree-complexity results (arXiv:2612.03890, 2 December 2026). Keep the record's distinct theorem claim intact.

## Acceptance criteria

- [ ] `problems/barrier-degree-margin/README.md:3` no longer asserts unconditionally that no source asks for a lower bound of barrier degree in terms of the margin.
- [ ] The introduction cites arXiv:2612.07542 (submitted 4 December 2026) and arXiv:2612.03890 (submitted 2 December 2026) with accurate one-line descriptions.
- [ ] Any remaining novelty wording is scoped to the record's specific planar linear-field dilate-separation theorem and does not imply the general degree-complexity question was unasked.
