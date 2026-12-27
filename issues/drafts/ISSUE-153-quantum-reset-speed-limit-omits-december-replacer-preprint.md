---
id: ISSUE-153
title: "quantum-reset-speed-limit omits the 18 December 2026 replacer-Lindbladian preprint"
severity: minor
priority: P3
category: attribution
labels: ["attribution", "literature"]
confidence: high
submit_ready: true
affected:
  - "problems/quantum-reset-speed-limit/README.md:3,39"
  - "problems/quantum-reset-speed-limit/quantum-reset-speed-limit.pdf p.3 Section 5"
  - "problems/quantum-reset-speed-limit/lean/README.md:72-75"
  - "https://arxiv.org/abs/2612.31474v1"
  - "commit d4a06d49ec8641a3e308f8447216cdc5d2685bb2"
source_finding_ids: []
source_candidate_ids: []
---

## Summary

`problems/quantum-reset-speed-limit/README.md:3` says that “[i]n the sources we read we found neither the quantum question for this class of generators nor the formula.” The record is dated 11 December 2026, and the note at p. 3, Section 5 states that the announced follow-up paper by the authors of [3] “was not available to us.” On 18 December 2026—after the record but before the 24 December 2026 public snapshot at commit `d4a06d4`—arXiv:2612.31474v1, *On Lindblad dynamics under normalized generators*, appeared by the same four authors (A. Fernández de Bobadilla, M. Hontarenko, G. Müller-Rigat and K. Życzkowski; the authors of [3]).

In its Example “Replacer dynamics” (between Eqs. (7) and (8), Eq. (8)), that preprint considers a time-independent replacer Lindbladian $`L(\rho)=\kappa(\xi-\rho)`$ at unit strength $`\kappa=1`$ and displays

$$T(\rho,\sigma)=\log\frac{|\rho-\xi|}{|\sigma-\xi|}=\log\lambda_{\max}(\sigma^{-1/2}\rho\sigma^{-1/2}),$$

identifying the minimum conversion time for that constant-replacement subclass with the max-relative entropy (footnote 1). The displayed formula uses $`\sigma^{-1/2}`$, so it concerns invertible $`\sigma`$ (or a support-qualified reading) and does not cover all singular states as the record's Theorem 1 does. It does not prove the record's finite-time reachability criterion $`\sigma`$ reachable in time $`T`$ iff $`e^{-T}\rho\le\sigma`$ for arbitrary time-dependent channels and Borel rates, nor the free-Hamiltonian spectral infimum of Theorem 2. This is a post-record literature overlap and disclosure gap, not a pre-record priority defect or a theorem overlap; the preprint is unrefereed.

## Impact

The summary sentence and the literature remark give the impression that no quantum counterpart or formula was available through the record's snapshot, whereas a 18 December preprint by the same authors as the classical source explicitly computes the max-relative-entropy minimum time for the unit-strength replacer Lindbladian subclass (with invertible target). Readers cannot see the post-record overlap or its narrower scope. The record's theorems remain unaffected, and this issue asks only for an updated literature disclosure.

## Evidence

- `problems/quantum-reset-speed-limit/README.md:3` — “In the sources we read we found neither the quantum question for this class of generators nor the formula; the replacement path used for sufficiency appears, without optimality, in the proof of Theorem 4.3 of [Cai, Govindarajan and Junge](https://arxiv.org/abs/2504.04883v2).”
- `problems/quantum-reset-speed-limit/quantum-reset-speed-limit.pdf` p. 3, Section 5 — “A further paper, ‘Reachable sets under Lindblad dynamics in the set of quantum states’ by the authors of [3], is announced there and in Prośniak and Życzkowski [8], who treat unitarily invariant norms of the generator; it was not available to us. In the sources we read we found neither the quantum question of the minimum time for this class of generators nor the formula, nor the inequality of Theorem 1(c) for matrices; the formulation is ours.”
- `problems/quantum-reset-speed-limit/README.md:39` — “The results quoted in the remark on the literature, including the classical case, are cited, not formalized; the readings of the cited normalisations and of the classical case as the diagonal case of Theorem 1 are ours.”
- `problems/quantum-reset-speed-limit/lean/README.md:72-75` — “the announced paper on Lindblad dynamics was not available.” and “The quantum question with this normalisation was not found in the sources cited in the note; its classical case is arXiv:2609.38382v1 (cited there), and the formulation is ours.”
- `https://arxiv.org/abs/2612.31474v1` — arXiv citation date 2026-12-18; title “On Lindblad dynamics under normalized generators”; authors Alfonso Fernández de Bobadilla, Guillem Müller-Rigat, Mykhailo Hontarenko, Karol Życzkowski (same four as [3]); unrefereed preprint.
- `https://arxiv.org/pdf/2612.31474v1`, Example “Replacer dynamics”, Eqs. (7)-(8) and footnote 1 — “A replacer Lindbladian [7, 31] with steady state ξ and strength κ is a purely dissipative generator of the form L(ρ) = κ(ξ − ρ)”; “If we consider dynamics due to unit-strength replacer generators – rather than arbitrary bounded Lindbladians – the minimum-time function (4) has an explicit form”; Eq. (8): “T(ρ, σ) = log (|ρ − ξ|/|σ − ξ|) = log λmax(σ−1/2 ρσ−1/2)”; footnote 1: “the max-relative entropy T(ρ, σ) = log λmax(σ−1/2 ρσ−1/2).”

## Reproduction

```sh
git clone https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results.git
cd continuable-intelligence-mathematical-results
git checkout d4a06d49ec8641a3e308f8447216cdc5d2685bb2

nl -ba problems/quantum-reset-speed-limit/README.md | sed -n '3p;39p'
nl -ba problems/quantum-reset-speed-limit/lean/README.md | sed -n '68,75p'
pdftotext problems/quantum-reset-speed-limit/quantum-reset-speed-limit.pdf - | sed -n '/A further paper/,+4p'

# Public source:
curl -sSL https://arxiv.org/abs/2612.31474 | grep -E 'citation_date|citation_title|Authors:'
curl -sSL https://arxiv.org/pdf/2612.31474v1 | pdftotext - - | grep -n -A12 'Replacer dynamics'
```

## Expected vs actual

| | |
|---|---|
| **Expected** | The literature remarks disclose the 18 December 2026 arXiv:2612.31474v1 preprint with the matching four authors and its limited Eq. (8) result: unit-strength ($`\kappa=1`$) time-independent replacer Lindbladians with invertible $`\sigma`$ (support-qualified), identifying the minimum time with max-relative entropy; state that the record's Theorems 1 and 2 add the finite-time reachability criterion for arbitrary channels/rates and the free-Hamiltonian theorem; qualify it as an unrefereed preprint and as post-record, not a priority claim. |
| **Actual** | `README.md:3` still says no source read contains the quantum question or formula; the note p. 3 §5 and `lean/README.md:73` say the announced paper was not available; no mention of arXiv:2612.31474v1, its 18 December date, or its replacer-Lindbladian subclass result. |

## Proposed fix

Update the literature remarks in `README.md` (line 3 and the note/Section 5 wording where applicable) and the outside-Lean literature list in `lean/README.md:72-75` to add arXiv:2612.31474v1 (18 December 2026), Example “Replacer dynamics”, Eqs. (7)-(8) and footnote 1. State that it is an unrefereed preprint by the same four authors as [3] that postdates the 11 December record (but precedes the 24 December snapshot); that Eq. (8) gives the max-relative-entropy minimum time only for unit-strength ($`\kappa=1`$) time-independent replacer Lindbladians (constant replacement channels) with invertible target $`\sigma`$ (or support-qualified reading), a subclass of the present model; and that the present Theorems 1 and 2 add the finite-time reachability criterion, arbitrary time-dependent channels and rates bounded by $`\kappa_t\le1`$, and the free-Hamiltonian theorem. Do not claim priority over the record and do not alter any theorem, proof, or Lean source.

## Acceptance criteria

- [ ] `README.md:3` and the literature remark disclose arXiv:2612.31474v1 with its 18 December 2026 date, title, and four matching authors.
- [ ] The disclosure states the unit-strength ($`\kappa=1`$) time-independent replacer-Lindbladian subclass and invertible-$`\sigma`$/support qualification of Eq. (8), and distinguishes it from the record's finite-time reachability criterion and free-Hamiltonian theorem.
- [ ] The disclosure notes that the preprint postdates the 11 December record but precedes the 24 December snapshot, is unrefereed, and makes no priority claim.
- [ ] `lean/README.md:72-75` is updated consistently (or clearly tied to the record's 11 December search); no theorem, proof, or Lean source is changed.

## Notes / uncertainty

This is a post-record literature update, not a pre-record priority finding and not a duplicate of the record's theorems. The announced title quoted in the record's note (“Reachable sets under Lindblad dynamics in the set of quantum states”) differs from the 18 December arXiv title; the authors are the same four, and the issue is limited to disclosing the actual available preprint and its exact Eq. (8) scope. Eq. (8) uses $`\sigma^{-1/2}`$; the paper does not state the singular-$`\sigma`$ case in that displayed formula, so phrase the target condition as invertible/$`\sigma`$ with suitable support qualification rather than claiming the full state space.
