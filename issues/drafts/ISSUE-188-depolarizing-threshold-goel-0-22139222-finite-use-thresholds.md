---
id: ISSUE-188
title: "depolarizing-threshold-bracket README and Lean README omit Goel's claimed 0.22139222 positive-capacity lower bound used in the record's own note and guide, and the December finite-use quadratic thresholds"
severity: medium
priority: P2
category: attribution
labels: ["attribution", "literature"]
confidence: high
submit_ready: true
affected:
  - "problems/depolarizing-threshold-bracket/README.md:3,13"
  - "problems/depolarizing-threshold-bracket/lean/README.md:94"
  - "problems/depolarizing-threshold-bracket/depolarizing-threshold-bracket.pdf (Section 3, p. 3)"
  - "problems/depolarizing-threshold-bracket/GUIDE.pdf (Section 9 item 1, p. 5)"
  - "commit d4a06d49ec8641a3e308f8447216cdc5d2685bb2"
source_finding_ids: []
source_candidate_ids: ["W17-R01-01"]
---

## Summary

`problems/depolarizing-threshold-bracket/README.md:3,13` and `lean/README.md:94` present 0.2029161 as the published lower bound for the depolarizing threshold and cite Goel only for the Schwarz criterion and one-use value, omitting both that Goel's cited record claims positive capacity for all $0 \le p \le 11069611/50000000 = 0.22139222$ and that the finite-use quadratic test has since been pinned at $q_3 = q_4 = 0.221392221577\ldots$ and $q_5 < 0.221494976$. The record's own research note Section 3 and GUIDE Section 9 already acknowledge Goel's claimed bound and the guide's next-question argument conditions on it, so the READMEs lag the record's other documents.

## Impact

Readers of the root README and Lean README are given a stale state-of-the-question for the depolarizing threshold and a narrower attribution to Goel than the record's own note and guide use. A fixed lower bound of 0.2196699 (requested in the existing December lower-bound issue) would still omit the stronger, unrefereed 0.22139222 claim and the exact finite-use thresholds. This is a stale lower-bound/attribution framing and an internal README-vs-note inconsistency; the record's proved bracket $8/100 \le p_{\mathrm{th}} \le 1/4$ and all Lean theorems are unaffected.

## Evidence

- `problems/depolarizing-threshold-bracket/README.md:3` — “they prove $`p_{\mathrm{th}}\ge0.2029161`$, and the upper end $`p_{\mathrm{th}}\le\frac14`$ is the no-cloning bound … This package proves in the Lean kernel three negative theorems that locate where certificates of zero capacity stop below $`\frac14`$.”
- `problems/depolarizing-threshold-bracket/README.md:13` — “The Schwarz criterion, claimed by Goel (Zenodo [10.5281/zenodo.25162752](https://doi.org/10.5281/zenodo.25162752), 13 December 2026, before the proof here; Theorem 3 and Proposition 4 coincide with that claim)”
- `problems/depolarizing-threshold-bracket/lean/README.md:94` — “The question (the threshold `p_th` "is not known exactly", p. 1), the bracket `0.2029161 ≤ p_th ≤ 1/4`, the hashing bound `0.18929`: R. G. Ahmed, … arXiv:2609.39747v3.”
- `problems/depolarizing-threshold-bracket/depolarizing-threshold-bracket.pdf`, Section 3 — “The published bracket is 0.2029161 ≤ pth ≤ 1/4 … Unrefereed records claim positive capacity for p < p∗ [11] and for p ≤ 11069611/50000000 ≈ 0.22139, together with the Schwarz criterion [8]; Theorem 3 and Proposition 4 coincide with claims of [8], dated before the proofs here.”
- `problems/depolarizing-threshold-bracket/GUIDE.pdf`, Section 9 item 1 — “If the positive capacity for p ≤ 11069611/50000000 claimed by Goel holds, such a p0 lies in [11069611/50000000, 1/4).”
- External primary records (unrefereed):
  - Dave Goel, Hexagon `2612.01781v1` / Zenodo `10.5281/zenodo.25162753`, 13 December 2026 — “we prove exact one- and two-qubit obstructions at and above the one-use error threshold p_0 ≈ 0.2196699141 …, then surpass p_0 using a three-use witness via a W-state quintic (p ≤ 0.221389949561205) and an explicit integer witness certifying Q(D_p) > 0 for all 0 ≤ p ≤ 11069611/50000000 = 0.22139222.” <https://hexagonmath.org/2612.01781v1>
  - Mikita Aharodni, “Quadratic thresholds for four and five uses of the qubit depolarizing channel”, 21 December 2026 — “We give a computer-assisted proof that q4 = q3 = 0.221392221577 … and q5 < 0.221494976 … The exact five-use threshold and the threshold for positive quantum capacity remain open.” <https://mikitaaharodni.com/papers/depolarizing-threshold/2026-12-21/quadratic.pdf>
  - Ruiqing Yan and Ting Gan, Hexagon `2612.06437v1`, 23 December 2026 — “Goel’s three-use quadratic witness at q = 0.22139222 and the proposed transfer to positive capacity … The exact unassisted threshold remains open.” <https://hexagonmath.org/pdf/2612.06437v1>
  - Open Quantum Problems C11 catalogue entry — “the value lies below Goel’s claimed 0.22139222.” <https://openquantumproblems.com/p/C11>

## Reproduction

```sh
git clone https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results.git
cd continuable-intelligence-mathematical-results
git checkout d4a06d49ec8641a3e308f8447216cdc5d2685bb2
nl -ba problems/depolarizing-threshold-bracket/README.md | sed -n '1,16p'
nl -ba problems/depolarizing-threshold-bracket/lean/README.md | sed -n '90,98p'
pdftotext problems/depolarizing-threshold-bracket/depolarizing-threshold-bracket.pdf - | grep -n -A4 'published bracket'
pdftotext problems/depolarizing-threshold-bracket/GUIDE.pdf - | grep -n -A3 '11069611'
```

## Expected vs actual

| | |
|---|---|
| **Expected** | The README and Lean README carry a dated, qualified status note: the existing December lower-bound update to 0.2196699, Goel's unrefereed claim of positive capacity up to $p \le 0.22139222$, Aharodni's $q_3=q_4$ and $q_5$ thresholds, and Yan–Gan's qualification that the transfer to positive capacity is “proposed”, all marked unrefereed/unverified. |
| **Actual** | The READMEs present 0.2029161 as the published lower bound and cite Goel only for the Schwarz criterion and one-use value, omitting the 0.22139222 claim and the December finite-use thresholds, although the note and guide already use the stronger claim. |

## Proposed fix

In `problems/depolarizing-threshold-bracket/README.md:3,13` and `lean/README.md:94`, after the 0.2029161 citation, add a dated, qualified status note: (i) the December lower-bound update to 0.2196699 (Yu, 12 December 2026, Zenodo `10.5281/zenodo.25136213`; Ahmed et al., 21 December 2026, arXiv:2612.35474); (ii) Goel (Hexagon `2612.01781v1` / Zenodo `10.5281/zenodo.25162753`, 13 December 2026, unrefereed) claims positive capacity for all $0 \le p \le 11069611/50000000 = 0.22139222$, together with the Schwarz criterion; (iii) Aharodni (21 December 2026, unrefereed) proves $q_3 = q_4 = 0.221392221577\ldots$ and $q_5 < 0.221494976$ for the symmetrized quadratic test while stating the positive-capacity threshold remains open; (iv) Yan–Gan (23 December 2026) call the transfer to positive capacity “proposed” and the exact threshold open. Qualify all unrefereed claims as unverified here and keep the record's proved bracket and Lean declarations unchanged; align the guide and note citations with the README.

## Acceptance criteria

- [ ] `README.md:3,13` and `lean/README.md:94` mention Goel's unrefereed $0.22139222$ claim, the December finite-use quadratic thresholds, and the existing 0.2196699 update with dates and unrefereed qualification.
- [ ] The README no longer implies 0.2029161 is the latest lower bound without qualification.
- [ ] The record's proved bracket and all Lean statements and proofs are unchanged.

## Notes / uncertainty

The external December claims are unrefereed; Goel's record, Aharodni's note and Yan–Gan's note were verified from their public abstracts/PDFs only. Neither Goel's transfer to positive quantum capacity nor Aharodni's computer-assisted thresholds were independently reproduced, so the wording must label them unrefereed/unverified rather than endorsing 0.22139222 as established. This issue extends, but does not replace, the existing December lower-bound update to 0.2196699.
