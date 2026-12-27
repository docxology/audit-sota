---
id: ISSUE-192
title: "pair-mortality-rational-parameters cites Quartz et al. only for the Section 5.1 invariant and leaves the 1999 Mortality(2) status unqualified although that preprint resolves Mortality(2)"
severity: minor
priority: P3
category: attribution
labels: ["attribution", "literature"]
confidence: high
submit_ready: true
affected:
  - "problems/pair-mortality-rational-parameters/README.md:11"
  - "problems/pair-mortality-rational-parameters/GUIDE.pdf, Section 3 (Parts I and II) and Section 8"
  - "problems/pair-mortality-rational-parameters/pair-mortality-rational-parameters.pdf, Part I Section 1 remark and Part II Section 1 remark; references [4]"
  - "problems/pair-mortality-rational-parameters/lean/PairMortalityOrbit/README.md:60-77"
  - "problems/pair-mortality-rational-parameters/lean/PairMortalityFinite/README.md:58-72"
  - "commit d4a06d49ec8641a3e308f8447216cdc5d2685bb2"
source_finding_ids: []
source_candidate_ids: ["W17-R03-02"]
---

## Summary

The record's guide, note and Lean READMEs continue to quote the 1999 Bournez–Branicky open-problem statement that “the general complexity of Mortality(2) … remains unknown” and cite Quartz, Shevchenko, De Sterck and Liu (arXiv:2611.06562v1, 4 November 2026) only for its Section 5.1 valuation invariant (and Section 3 projective reduction), without noting that the same preprint proves mortality undecidable for $2\times2$ integer matrices (families of 5,799 matrices) and therefore resolves the general Mortality(2) problem quoted from 1999/2014.

## Impact

Quartz–Shevchenko–De Sterck–Liu appeared on 4 November 2026, before the record's 23 December 2026 date, and is already in the record's reference list. Their abstract and Corollary 1.2 state that mortality is undecidable for families of 5,799 distinct $2\times2$ integer matrices, resolving the dimension-2 integer mortality problem that the record still reproduces in the 1999 quotation and that Cassaigne et al. call open for $M_2(k+1)/M_2(\infty)$. The record's own structured family $\{A_\rho, B_H\}$ and its $3\times3$ rational-parameter question, as well as the separately quoted $M_3(2)/R_2(2)$ open questions, are unaffected; the defect is the unqualified stale status and the omission of the cited paper's headline theorem.

## Evidence

- `problems/pair-mortality-rational-parameters/GUIDE.pdf`, Section 3 — “There ‘Unless otherwise noted, all matrices are assumed to have integer-valued entries’, and ‘the general complexity of Mortality(2) and Pair-Mortality(n), n < 27, remains unknown’ (Pair-Mortality(n): two n×n matrices). … Cassaigne, Halava, Harju and Nicolas (Section 5.1): ‘… The decidabilities of the latter two problems remain open.’”
- `problems/pair-mortality-rational-parameters/README.md:11` — “The technique of a common invariant defined by valuations appears for a fixed finite family in the work of Quartz, Shevchenko, De Sterck and Liu ([Section 5.1](https://arxiv.org/abs/2611.06562v1)).”
- `problems/pair-mortality-rational-parameters/lean/PairMortalityOrbit/README.md:60-64` — “The definition of a mortal set, the problems Mortality(n, m) and Pair-Mortality(n) for integer matrices, and the sentence "the general complexity of Mortality(2) and Pair-Mortality(n), n < 27, remains unknown": O. Bournez and M. Branicky, … 1999, Section 1.1 (author copy).”
- `problems/pair-mortality-rational-parameters/lean/PairMortalityOrbit/README.md:76-77` — “… and the proofs of Theorems 5.2 and 5.3 in Appendix C: T. Quartz, I. O. Shevchenko, H. De Sterck and J. Liu, arXiv:2611.06562v1 (preprint with a Lean formalization; not built or run here).”
- `problems/pair-mortality-rational-parameters/pair-mortality-rational-parameters.pdf`, references [4] — “[4] T. Quartz, I. O. Shevchenko, H. De Sterck and J. Liu, Mortality is undecidable for 2 × 2 integer matrices, arXiv:2611.06562v1, 2026.”
- External primary records:
  - T. Quartz, I. O. Shevchenko, H. De Sterck and J. Liu, “Mortality Is Undecidable for 2 × 2 Integer Matrices”, arXiv:2611.06562v1, submitted 4 November 2026 — “Mortality is trivially decidable in dimension one and has been known to be undecidable for integer matrices in dimensions three and higher since 1970; only the problem in dimension 2 is left open. We resolve this problem by proving that mortality is undecidable for families of 5,799 distinct 2×2 integer matrices. … Corollary 1.2 … mortality is undecidable for families of exactly 5,799 two-by-two integer matrices.” <https://arxiv.org/abs/2611.06562>
  - J. Cassaigne, V. Halava, T. Harju and F. Nicolas, “Tighter undecidability bounds for matrix mortality, zero-in-the-corner problems, and more”, arXiv:1404.0644v3, Section 5.1 — “However, the decidabilities of M2(k + 1), Z2(k), and R2(k) remain open for 2 ≤ k ≤ ∞. … The decidabilities of the latter two problems [M3(2) and R2(2)] remain open.” <https://arxiv.org/abs/1404.0644>

## Reproduction

```sh
git clone https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results.git
cd continuable-intelligence-mathematical-results
git checkout d4a06d49ec8641a3e308f8447216cdc5d2685bb2
nl -ba problems/pair-mortality-rational-parameters/README.md | sed -n '8,14p'
nl -ba problems/pair-mortality-rational-parameters/lean/PairMortalityOrbit/README.md | sed -n '58,78p'
pdftotext problems/pair-mortality-rational-parameters/GUIDE.pdf - | grep -n -A4 'Mortality(2)'
```

## Expected vs actual

| | |
|---|---|
| **Expected** | The GUIDE, note, README and Lean READMEs note that Quartz, Shevchenko, De Sterck and Liu, arXiv:2611.06562v1 (4 November 2026), prove mortality undecidable for families of 5,799 $2\times2$ integer matrices, resolving the general Mortality(2) problem quoted from 1999/2014, while leaving $M_3(2)$, $R_2(2)$, the record's structured family and the $3\times3$ rational question unaffected. |
| **Actual** | The record quotes the 1999 “remains unknown” statement and cites Quartz et al. only for the Section 5.1 valuation invariant, without noting that the cited preprint resolves Mortality(2). |

## Proposed fix

In GUIDE Section 3 (both Parts I and II), the note's Section 1 remarks, `README.md:11` and the two Lean READMEs' literature sections, add a dated sentence: “Quartz, Shevchenko, De Sterck and Liu, arXiv:2611.06562v1 (4 November 2026), prove that mortality is undecidable for families of 5,799 $2\times2$ integer matrices, resolving the general Mortality(2)=M2 problem quoted from Bournez–Branicky (1999) and Cassaigne et al. (2014); this does not settle $M_3(2)$, $R_2(2)$, the present structured family $\{A_\rho, B_H\}$, or the decidability of mortality for pairs of $3\times3$ rational matrices.” Keep the record's theorems, Lean declarations and the historical quotations (qualified as 1999/2014 status) unchanged.

## Acceptance criteria

- [ ] The GUIDE, note, README and Lean READMEs note that Quartz et al. arXiv:2611.06562 prove mortality undecidable for families of 5,799 $2\times2$ integer matrices and resolve the quoted Mortality(2) open problem.
- [ ] The text distinguishes this from the unaffected $M_3(2)$, $R_2(2)$, structured-family and $3\times3$ rational questions.
- [ ] No theorem, Lean declaration, or proof is changed.

## Notes / uncertainty

Quartz et al.'s Lean companion was not built or run, and the record itself only read it; the external status evidence is the arXiv abstract, Theorem 1.1/Corollary 1.2 and Section 5.1 text. The record's structured family and its own theorems are unaffected by the cited preprint's resolution of the general $2\times2$ integer problem.
