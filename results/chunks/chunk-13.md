# Chunk 13 audit

Records audited: 10 · date: 2026-12-24 · data: [chunk-13.json](chunk-13.json)

| id | verdict | severity | confidence | one-line |
|---|---|---|---|---|
| pauli-layer-t-count | supported_with_caveats | info | high | Precise theorem matched by four resolved Lean anchors and honest outside-Lean notes; sources and kernel build not independently checked. |
| pentablock-rational-dilation | supported_with_caveats | info | high | Strong and weak theorems plus obstruction are formally anchored; source quote and cited-not-read Arveson dependency are not independently verified. |
| pointwise-noise-multipliers | supported_with_caveats | info | high | Exact LMI equivalence and explicit independence-counterexamples are precisely stated and Lean-anchored; only external quote remains unverified. |
| polyak-target-misspecification | supported_with_caveats | info | high | Sharp radius/contraction theorem with attainment and dimension caveat is formally anchored and carefully hedged; citations remain unverified. |
| positive-polynomial-adiabatic-reductions | supported_with_caveats | low | medium | Clear formal scope and large Lean development, but only one unlabeled declaration anchor and no source verification limit confidence. |
| positive-realization-order | supported_with_caveats | info | medium | Boundary criterion and explicit family jump are precisely stated and Lean-anchored; only one unlabeled link and unverified source limit confidence. |
| posterior-compression-regret | supported_with_caveats | info | medium | Sharp asymptotic theorem and explicit bounds are internally coherent and Lean-linked; single file, unlabeled link and unverified source are caveats. |
| power-domination-reconstruction | supported_with_caveats | low | medium | Formal rigidity theorem covers labeled parts >=3, but the headline full classification relies on cited unformalized literature. |
| ppt-squared-four-cptp-bridge | supported_with_caveats | low | high | Detailed formalization with seven verified theorem anchors; no clean CI evidence for this record and external attributions remain unverified. |
| prescribed-rates-range | supported_with_caveats | info | high | Explicit counterexample, necessary condition and Lean anchors are precise; Táfula source and novelty answer remain unverified. |

## Notable issues and summary

- **Overall:** all ten catalogue summaries track the corresponding README "Result"/"Formal scope" text. Every record carries at least one Lean theorem anchor that exists at the stated line with no `sorry`/`admit`/`axiom`/`native_decide` flags in its project; external citations were not resolved (`not_attempted` in `data/citation_verification.json`), so cited-source wording could not be independently confirmed.
- **Formal coverage vs. headline claim (power-domination-reconstruction):** the Lean theorem `PowerDominationRigidity.rigid_of_equal_PD_family` covers labeled bipartitions of size at least three, while the full classification settling the conjecture relies on the published TAR relabeling theorem and small cases that are not formalized. The README discloses this, so the claim is adequately scoped rather than unsupported.
- **Lean anchor granularity (positive-polynomial-adiabatic-reductions, positive-realization-order, posterior-compression-regret, power-domination-reconstruction):** each has a single declaration link without a symbol label, unlike the more complete per-theorem tables in the quantum and polyak records. Static audit confirms the declarations are theorems, but subclaim mapping is implicit.
- **CI caveat:** the pinned-commit run `fa9259a` completed with group 1 cancelled and groups 2–5 successful (`data/lean_static_audit.json`). Records added 2 December (`dc2042a`) have a successful all-group ancestor run; records added 4 December (`99d5fe0`) and 11 December (`13e636e`) rely on later all-success ancestor commits (`497661c`, `7ee92fc`). `ppt-squared-four-cptp-bridge` was added at `b520eda`, whose run had failures/cancellations, and its group membership in the pinned run is unknown → recorded as `no success evidence`.
- **Citation integrity:** priority claims for pentablock, pauli, prescribed-rates, polyak, pointwise and power-domination are appropriately hedged and name their sources; pentablock explicitly marks Arveson as cited-not-read. No source quotes were contradicted, but none were retrieved for verification.
- **No mathematical falsehoods were asserted or inferred**; specialist proof validity beyond static Lean-link checks is not assessed (`not-assessable` where appropriate).
