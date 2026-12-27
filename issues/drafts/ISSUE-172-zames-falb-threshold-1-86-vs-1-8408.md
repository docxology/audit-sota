---
id: ISSUE-172
title: "zames-falb-discrete-no-multiplier conflates arXiv v1's κ > 1.86 with IEEE TAC 69 (2024), whose published threshold is κ > 1.8408"
severity: minor
priority: P3
category: citations
labels: ["citations", "literature"]
confidence: high
submit_ready: true
affected:
  - "problems/zames-falb-discrete-no-multiplier/README.md:3"
  - "problems/zames-falb-discrete-no-multiplier/README.md:48"
  - "problems/zames-falb-discrete-no-multiplier/lean/README.md:26-27"
  - "problems/zames-falb-discrete-no-multiplier/lean/README.md:66-69"
  - "problems/zames-falb-discrete-no-multiplier/lean/README.md:73"
source_finding_ids: []
source_candidate_ids: []
---

## Summary

`problems/zames-falb-discrete-no-multiplier/README.md:3` and `problems/zames-falb-discrete-no-multiplier/lean/README.md:26-27` correctly link the $`\kappa>1.86`$, $`N=5`$ claim to arXiv:2210.14992v1, and `README.md:48` / `lean/README.md:73` mention $`\kappa\approx1.8408`$ only as a bound Kharitenko attributes to Kharitenko and Scherer.

However, `lean/README.md:66-69` attaches “(IEEE TAC 69 (2024))” to the arXiv v1 sentence carrying $`\kappa>1.86`$. The published version of record, IEEE Transactions on Automatic Control 69(7):4851-4858 (2024), Section F (Numerical Example), printed p. 4855 (PDF page 6), itself gives $`\kappa\le1.8408`$ and $`\kappa>1.8408`$ for $`N=5`$; only arXiv v1 has $`1.86`$. The record should distinguish the v1 and published values and cite the TAC paper directly for $`1.8408`$.

## Impact

Readers checking the threshold against the cited IEEE TAC paper find a different number from the $`1.86`$ attached to that reference, and the record credits $`1.8408`$ only through a later paper's attribution instead of the published source itself. The mathematical theorem, proof, certificate and Lean declarations are unaffected; this is a citation/version clarification.

## Evidence

- `problems/zames-falb-discrete-no-multiplier/README.md:3` — “Kharitenko and Scherer state without proof, on the evidence of a linear program with $`N=5`$, that no such multiplier exists for slope bounds $`\kappa>1.86`$, and they conjecture that the test is not exact for the original interconnection [Source paper, §4 and §6](https://arxiv.org/abs/2210.14992v1); we prove the case $`\kappa=2`$.” The link is explicitly to v1.
- `problems/zames-falb-discrete-no-multiplier/README.md:48` — “the linear program of Kharitenko and Scherer, which gives no multiplier for $`\kappa>1.86`$ and $`N=5`$, with the Nyquist value $`\kappa=2.17`$; the bound $`\kappa\approx1.8408`$ that Kharitenko attributes to them”.
- `problems/zames-falb-discrete-no-multiplier/lean/README.md:26-27` — “The authors of arXiv:2210.14992v1 (Section 4) state without proof, on the evidence of a linear program with `N = 5`, that no multiplier exists for `κ > 1.86`; `Statement` proves the case `κ = 2`”.
- `problems/zames-falb-discrete-no-multiplier/lean/README.md:66-69` —
  > The class of doubly hyperdominant Toeplitz multipliers (Section 2.4), the plant and the numerical claim that no multiplier exists for `κ > 1.86` (`N = 5`, Section 4), the exactness question (Section 6) and the frequency certificate of Theorem 11 (Proposition 1 of Zhang, Carrasco and Heath, arXiv:2008.11975) with the unbiasedness condition (Section 5.2): Kharitenko and Scherer, arXiv:2210.14992v1 (IEEE TAC 69 (2024)).
- `problems/zames-falb-discrete-no-multiplier/lean/README.md:73` — “The loop transform `G ↦ G - 1/κ` (Section 2.2), the bound `1.8408` attributed to Kharitenko-Scherer, and”.
- `https://arxiv.org/abs/2210.14992v1` (submitted 2022-10-26) Section 4: “there exists some multiplier proving that the interconnection (1) is stable for all $`d`$ if $`\kappa\le1.86`$. However if $`\kappa>1.86`$, then (8) has the optimal value $`t^*=0`$ for $`N=5`$ and hence there exists no corresponding multiplier satisfying (3) for any $`\varepsilon>0`$.”
- `https://doi.org/10.1109/TAC.2024.3362859` — A. Kharitenko and C. W. Scherer, “On the Exactness of a Stability Test for Discrete-Time Lur'e Systems With Slope-Restricted Nonlinearities,” IEEE Transactions on Automatic Control 69(7):4851-4858, 2024 (online 2024-02-06). The TU/e green open-access PDF (file 347501976, labeled Publisher's PDF / Version of Record), PDF page 6 = printed p. 4855, Section F Numerical Example: “The Nyquist value is given by $`\kappa=2.1764`$. Moreover, there exists some multiplier proving that the interconnection (1) is stable for all $`d\in\mathbb N`$ if $`\kappa\le1.8408`$. If $`\kappa>1.8408`$, then (7) has the optimal value $`t^*=0`$ for $`N=5`$.”
- `https://arxiv.org/abs/2607.23599v1` Example 2 states “a Zames-Falb multiplier certifying stability via (2) only exists up to $`\kappa\approx1.8408`$, while instability can be shown using the criterion from [39] for $`\kappa\ge2.1471`$”; its reference [1] is the IEEE TAC 69(7):4851-4858 paper.
- `https://arxiv.org/abs/2612.40107v1` recalls “the upper bound $`k_{\mathrm{OZF}}\approx1.8408<2`$ numerically obtained in [5]”, where [5] is Kharitenko and Scherer, IEEE TAC 69(7):4851-4858 (2024).

## Reproduction

```sh
git clone https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results.git
cd continuable-intelligence-mathematical-results
git checkout d4a06d49ec8641a3e308f8447216cdc5d2685bb2
nl -ba problems/zames-falb-discrete-no-multiplier/README.md | sed -n '3p;48p'
nl -ba problems/zames-falb-discrete-no-multiplier/lean/README.md | sed -n '26,27p;66,69p;73p'
curl -sSL https://arxiv.org/abs/2210.14992v1 | grep -o 'κ[^<]*1\.86[^<]*' | head
# Publisher version of record: DOI 10.1109/TAC.2024.3362859; the TU/e green PDF is linked from
# https://research.tue.nl/en/publications/on-the-exactness-of-a-stability-test-for-discrete-time-lure-syste
# Printed p. 4855 (PDF p. 6), Section F states κ ≤ 1.8408 and κ > 1.8408 for N = 5.
curl -sSL https://arxiv.org/abs/2607.23599v1 | grep -o '1\.8408' | head
```

## Expected vs actual

| | |
|---|---|
| **Expected** | The record labels $`\kappa>1.86`$ explicitly as the arXiv:2210.14992v1 value, cites the published IEEE TAC 69(7):4851-4858 (2024) paper separately for $`\kappa>1.8408`$ (Section F, p. 4855), and attributes $`1.8408`$ directly to the published Kharitenko-Scherer paper rather than only through a later attribution. |
| **Actual** | `lean/README.md:66-69` attaches “(IEEE TAC 69 (2024))” to the arXiv v1 $`\kappa>1.86`$ sentence; `README.md:48` and `lean/README.md:73` mention $`1.8408`$ only as a bound Kharitenko attributes to Kharitenko and Scherer. |

## Proposed fix

Keep Theorem 1, Corollary 2 and all Lean declarations unchanged. In `problems/zames-falb-discrete-no-multiplier/README.md:3` and `lean/README.md:26-27`, label $`\kappa>1.86`$ explicitly as the arXiv:2210.14992v1 value. In `lean/README.md:66-69`, cite arXiv:2210.14992v1 for the $`1.86`$ numerical claim and separately cite the published IEEE TAC 69(7):4851-4858 (2024) paper for $`\kappa>1.8408`$ (Section F, p. 4855). In `README.md:48` and `lean/README.md:73`, state that the published Kharitenko-Scherer TAC paper itself gives $`\kappa\approx1.8408`$ (while retaining the Kharitenko arXiv:2607.23599v1 attribution if desired).

## Acceptance criteria

- [ ] The record explicitly distinguishes arXiv:2210.14992v1's $`\kappa>1.86`$ threshold from the published IEEE TAC 69(7):4851-4858 (2024) threshold $`\kappa>1.8408`$.
- [ ] The published TAC paper is cited directly for $`1.8408`$ (Section F, p. 4855), and `lean/README.md:66-69` no longer attaches “(IEEE TAC 69 (2024))” to the $`1.86`$ sentence without distinguishing the versions.
- [ ] No theorem, proof, certificate or Lean declaration is changed.

## Notes / uncertainty

The arXiv record lists only v1 (submitted 2022-10-26). The published version was verified through the TU/e green open-access PDF, labeled as the Publisher's PDF / Version of Record, and corroborated by later papers citing $`1.8408`$ as the published bound. The discrepancy does not affect the record's theorem, proof or Lean formalization, which concern $`\kappa=2`$.
