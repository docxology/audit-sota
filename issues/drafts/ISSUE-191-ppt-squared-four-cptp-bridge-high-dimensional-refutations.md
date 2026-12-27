---
id: ISSUE-191
title: "ppt-squared-four-cptp-bridge omits the autumn-2026 high-dimensional refutations of the unrestricted PPT-squared conjecture while presenting Conjecture IV.1 and Conjecture I.1 as open targets"
severity: minor
priority: P3
category: attribution
labels: ["attribution", "literature"]
confidence: high
submit_ready: true
affected:
  - "problems/ppt-squared-four-cptp-bridge/README.md:3,32"
  - "problems/ppt-squared-four-cptp-bridge/lean/README.md:60-62,85-91"
  - "problems/ppt-squared-four-cptp-bridge/lean/CptpBridgeFour/Statement.lean:6-17"
  - "problems/ppt-squared-four-cptp-bridge/ppt-squared-four-cptp-bridge.pdf, Sections 1 and 4"
  - "problems/ppt-squared-four-cptp-bridge/GUIDE.pdf, Sections 3 and 8"
  - "commit d4a06d49ec8641a3e308f8447216cdc5d2685bb2"
source_finding_ids: []
source_candidate_ids: ["W17-R03-01"]
---

## Summary

The record presents the unrestricted PPT-squared pair question (Christandl–Müller-Hermes–Wolf Conjecture IV.1) and the single-map square version (Conjecture I.1) as open targets, and its scope/README paragraphs say only that the $d=4$ answer is “the next question”/“a further question”, without noting that the unrestricted conjecture has been refuted in higher dimensions. It cites Correia's v3.0 preprint (11 December 2026) solely for Theorem D and does not mention the September 2026 OpenAI dimension-10 pair counterexample or the dimension-21/14 single-channel counterexamples.

## Impact

This is a stale state-of-question/attribution gap, not a false Lean theorem. OpenAI's 27 September 2026 preprint constructs two PPT maps on $M_{10}(\mathbb C)$ whose composition is not entanglement breaking (Theorem 1.2) and a trace-preserving PPT channel on $M_{21}(\mathbb C)$ whose square is not entanglement breaking (Theorem 1.3), disproving the unrestricted pair conjecture. Correia's 11 December 2026 preprint — already cited by this record — states explicitly that these high-dimensional counterexamples refute Christandl's unrestricted PPT2 conjecture in local dimension 10 for map pairs and dimension 14 for single trace-preserving channels, leaving complex $d=4$ as the first open dimension. The record's $d=4$ equivalence theorem is unaffected, and the $d=4$ instance is correctly left open; the defect is that its unqualified “Conjecture IV.1”/“Conjecture I.1” framing and “next question” scope omit the known refutations.

## Evidence

- `problems/ppt-squared-four-cptp-bridge/README.md:3` — “The [PPT squared question for pairs](https://arxiv.org/abs/1807.01266v2) asks whether the composition of two completely positive, completely copositive maps must break entanglement. On complex $`4\times4`$ matrices, does it matter if both maps must also preserve the trace?”
- `problems/ppt-squared-four-cptp-bridge/README.md:32` — “The theorem lets either form serve as the target at $`d_1=d_2=d_3=4`$. It concerns pairs of maps; the single map composed with itself, Conjecture I.1 of Christandl, Müller-Hermes and Wolf, is a further question.”
- `problems/ppt-squared-four-cptp-bridge/ppt-squared-four-cptp-bridge.pdf`, Section 4 — “Theorem 1 lets either form serve as the target at d1 = d2 = d3 = 4. The answer at (4, 4, 4), in either form, is the next question.”
- `problems/ppt-squared-four-cptp-bridge/lean/README.md:85-91` — “`Statement` relates the two forms at `d1 = d2 = d3 = 4`; the answer at `(4, 4, 4)`, in either form, is the next question. … `Statement` is about pairs of maps; the single map composed with itself (Conjecture I.1 of arXiv:1807.01266v2) is a further question.”
- `problems/ppt-squared-four-cptp-bridge/lean/CptpBridgeFour/Statement.lean:6-17` — quotes “Conjecture IV.1 (PPT squared conjecture – Version 2)” and compares it with Conjecture IV.1 at `d1 = d2 = d3 = 4`.
- External primary records:
  - OpenAI Math Release, “Entanglement with zero distillable secret key in local dimension ten”, preprint dated 27 September 2026 (public in `openai/math` 6 October 2026), Theorems 1.2–1.3 — “Theorem 1.2. There are explicitly specified PPT maps $\Phi_1, \Phi_2 : M_{10}(\mathbb C) \to M_{10}(\mathbb C)$ … [whose composition is not entanglement breaking]. … Theorem 1.3. There is an explicitly specified trace-preserving PPT channel $\Theta : M_{21}(\mathbb C) \to M_{21}(\mathbb C)$ whose square $\Theta \circ \Theta$ is not entanglement breaking. … The pair in Theorem 1.2 gives a negative answer to the unrestricted two-map PPT-composition conjecture of Christandl, Müller-Hermes, and Wolf [16, Conjecture IV.1].”
  - T. Correia, “Open-neighborhood Clifford-symplectic theorems for Christandl's complex PPT2 conjecture in dimension four”, Zenodo preprint v3.0, 11 December 2026 (already cited by the record) — “Although recent high-dimensional counterexamples refute Christandl’s unrestricted positive-partial-transpose squared (PPT2) conjecture in local dimension ten for map pairs and dimension fourteen for single trace-preserving channels, complex local dimension four remains the first open dimension.” <https://doi.org/10.5281/zenodo.25098858>
  - T. Correia and I. Faisal, “Disproving the $\mathrm{PPT}^k$ Conjecture for Every $k$: No Fixed Power Breaks Entanglement for All PPT Channels”, arXiv:2612.27195v1, 16 December 2026 — “Recently, OpenAI disproved the conjecture with a PPT channel in dimension 21 whose square is not entanglement breaking … The four-dimensional case remains under study.” <https://arxiv.org/abs/2612.27195>

## Reproduction

```sh
git clone https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results.git
cd continuable-intelligence-mathematical-results
git checkout d4a06d49ec8641a3e308f8447216cdc5d2685bb2
nl -ba problems/ppt-squared-four-cptp-bridge/README.md | sed -n '1,6p;28,34p'
nl -ba problems/ppt-squared-four-cptp-bridge/lean/README.md | sed -n '58,64p;83,93p'
nl -ba problems/ppt-squared-four-cptp-bridge/lean/CptpBridgeFour/Statement.lean | sed -n '1,20p'
```

## Expected vs actual

| | |
|---|---|
| **Expected** | The README, note, guide and Lean README add a dated, qualified status sentence: the unrestricted two-map conjecture is false in dimension 10, trace-preserving single-channel squares fail in dimensions 14–21, and the $d=4$ case in either pair form remains the first open dimension. |
| **Actual** | The record presents Conjecture IV.1 and Conjecture I.1 as open targets and the $d=4$ answer as the next question, omitting the September 2026 high-dimensional refutations and the December 2026 follow-up. |

## Proposed fix

Add a dated, qualified status sentence to `README.md:3` and `:32`, the note's Sections 1/4, the guide's Sections 3/8, `lean/README.md:85-91` and the `Statement.lean` docstring: cite OpenAI's 27 September 2026 manuscript (Theorems 1.2–1.3; public 6 October 2026) and Correia's v3.0 (11 December 2026) / Correia–Faisal arXiv:2612.27195 (16 December 2026); state that the unrestricted two-map conjecture is false in dimension 10, that trace-preserving single-channel squares fail in dimensions 14–21, and that the $d=4$ case in either pair form remains the first open dimension. Keep all Lean statements and proofs unchanged.

## Acceptance criteria

- [ ] The README, note, guide and Lean README mention the September 2026 high-dimensional refutations and the December 2026 follow-up.
- [ ] The text distinguishes the unrestricted high-dimensional question (refuted) from the $d=4$ question (open).
- [ ] No Lean statement or proof is changed.

## Notes / uncertainty

The high-dimensional disproof statements were verified from the published preprint abstracts/Theorem statements and from the record's already-cited Correia v3.0 abstract; OpenAI's Galois certificate and Lean companion were not independently rerun. This is a state-of-question/attribution gap, not a mathematical defect in the record's $d=4$ theorem.
