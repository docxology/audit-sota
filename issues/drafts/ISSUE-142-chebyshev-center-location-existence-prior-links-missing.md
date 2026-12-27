---
id: ISSUE-142
title: "chebyshev-center-location README proof links omit the existence/prior-separation declarations"
severity: minor
priority: P3
category: statement-fidelity
labels: ["statement-fidelity", "verification"]
confidence: high
submit_ready: true
affected:
  - "problems/chebyshev-center-location/README.md:5,17,19"
  - "problems/chebyshev-center-location/lean/CenterLocation/Basic.lean:251-252,293-294,304-306"
  - "problems/chebyshev-center-location/lean/CenterLocation/Prior.lean:89-94"
  - "problems/chebyshev-center-location/lean/README.md:25,29"
  - "commit d4a06d49ec8641a3e308f8447216cdc5d2685bb2"
source_finding_ids: []
source_candidate_ids: []
---

## Summary

`problems/chebyshev-center-location/README.md:5` states that for every $`\lVert y-(7/4,0)\rVert\le1/100`$, the feasible set has a Chebyshev center and every such center lies outside $`\ker P+\mathop{\mathrm{ran}}\nolimits\Lambda^*`$, the plane $`z=0`$. The root README proof footer at `README.md:19` links only `center_outside_proposed_plane` (`lean/CenterLocation/Basic.lean#L293`) and `squared_worstDistance_improves` (`Basic.lean#L282`). In Lean, `center_outside_proposed_plane` (`Basic.lean:293-294`) is conditional on an existing center (`(c : State) (hc : IsCenter y c)`), and `squared_worstDistance_improves` is the displacement estimate; neither asserts existence. Existence is proved by `exists_center` (`Basic.lean:251-252`), and the combined statement is `counterexample` (`Basic.lean:304-306`), but neither declaration is linked from the root README.

Likewise `README.md:17` states that Lean proves the prior-separation claim: “It also proves that for an oblique projection on a real Hilbert space the norm prior and the distance-to-kernel prior give different sets at every positive radius.” That is proved by `prior_ne_distancePrior` (`Prior.lean:91`, within lines 89-94) and `modelPrior_ne_distancePrior` (`Prior.lean:101`), which are mapped in `lean/README.md:25,29` (`:25` also maps `strict_feasibility`, `compact_fiber` and `exists_center`; `:29` maps the prior-separation declarations), but no `Prior.lean` declaration is linked from the root README.

All named theorems are true and formally proved in Lean; the defect is root proof-link fidelity: a reader following the displayed theorem's links sees only conditional exclusion and the displacement estimate, and the prior-separation result is referenced only from the Lean README table.

## Impact

A reader who follows the root README's Lean links for the displayed statement at `README.md:5` cannot locate the proof of existence of a Chebyshev center or the combined `counterexample` statement, and cannot reach `Prior.lean` from `README.md:19` for the prior-separation claim described at `README.md:17`. The mathematical statements and Lean proofs are unaffected; this is a root-link defect.

## Evidence

- `problems/chebyshev-center-location/README.md:5` — “For every $`\lVert y-(7/4,0)\rVert\le1/100`$, this set has a Chebyshev center and every such center lies outside $`\ker P+\mathop{\mathrm{ran}}\nolimits\Lambda^*`$, the plane $`z=0`$.”
- `problems/chebyshev-center-location/README.md:17` — “Lean verifies the model maps, strict feasibility, existence of a center and the quantitative displacement estimate. It also proves that for an oblique projection on a real Hilbert space the norm prior and the distance-to-kernel prior give different sets at every positive radius.”
- `problems/chebyshev-center-location/README.md:19` — “[Exclusion of every center from the proposed plane in Lean](lean/CenterLocation/Basic.lean#L293) · [Strict improvement in squared worst-case radius](lean/CenterLocation/Basic.lean#L282)”.
- `problems/chebyshev-center-location/lean/CenterLocation/Basic.lean:293-294` — `theorem center_outside_proposed_plane (y : Report) (hy : ‖y - datum‖ ≤ 1 / 100) (c : State) (hc : IsCenter y c) : c ∉ modelProjection.ker ⊔ observation.adjoint.range := by`. The exclusion is conditional on `hc : IsCenter y c`.
- `problems/chebyshev-center-location/lean/CenterLocation/Basic.lean:251-252` — `theorem exists_center (y : Report) (hy : ‖y - datum‖ ≤ 1 / 100) : ∃ c : State, IsCenter y c := by`. This is the existence declaration, not linked from the root README.
- `problems/chebyshev-center-location/lean/CenterLocation/Basic.lean:304-306` — declares `counterexample`, which combines `exists_center` with the exclusion statement; it is not linked from the root README.
- `problems/chebyshev-center-location/lean/CenterLocation/Prior.lean:89-94` — `prior_ne_distancePrior` (at line 91): `theorem prior_ne_distancePrior (P : E →L[ℝ] E) (hP : P.comp P = P) (hobl : ContinuousLinearMap.adjoint P ≠ P) {ε : ℝ} (hε : 0 < ε) : {f : E | ‖P f‖ ≤ ε} ≠ {f : E | infDist f (P.ker : Set E) ≤ ε} :=`. `Prior.lean:101` declares the model-specific `modelPrior_ne_distancePrior`.
- `problems/chebyshev-center-location/lean/README.md:25` — “| strict_feasibility, compact_fiber, exists_center | Every datum within distance 1/100 of the reference datum has a strictly feasible point, a compact feasible set, and a Chebyshev center. |”. `lean/README.md:29` maps the prior-separation declarations; neither declaration is linked from the root README.

## Reproduction

```sh
git clone https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results.git
cd continuable-intelligence-mathematical-results
git checkout d4a06d49ec8641a3e308f8447216cdc5d2685bb2

nl -ba problems/chebyshev-center-location/README.md | sed -n '5p;17p;19p'
nl -ba problems/chebyshev-center-location/lean/CenterLocation/Basic.lean | sed -n '251,252p;293,294p;304,306p'
nl -ba problems/chebyshev-center-location/lean/CenterLocation/Prior.lean | sed -n '89,94p;101p'
nl -ba problems/chebyshev-center-location/lean/README.md | sed -n '25p;29p'
grep -nE 'exists_center|prior_ne_distancePrior|modelPrior_ne_distancePrior|Basic\.lean#L304|Prior\.lean' problems/chebyshev-center-location/README.md \
  || echo 'no links to exists_center, counterexample, or Prior declarations in root README'
```

The record commands show that the footer's two links cover only the conditional exclusion and displacement estimate, while `exists_center` and `counterexample` are unlinked in the root README and `Prior.lean` declarations are absent from it.

## Expected vs actual

| | |
|---|---|
| **Expected** | The root README links the displayed existence/exclusion statement to `exists_center` and `counterexample`, and links the prior-separation sentence to `prior_ne_distancePrior` and `modelPrior_ne_distancePrior`; existing exclusion/improvement links remain as secondary links. |
| **Actual** | `README.md:19` links only `center_outside_proposed_plane` (conditional on `hc : IsCenter y c`) and `squared_worstDistance_improves`; the root README has no link to `exists_center`, `counterexample`, `prior_ne_distancePrior` or `modelPrior_ne_distancePrior`. |

## Proposed fix

Do not change any theorem statement, proof or Lean declaration.

1. In `problems/chebyshev-center-location/README.md:19` (or a small declaration table immediately after the displayed theorem), add links for the missing claims: existence `[Existence of a center](lean/CenterLocation/Basic.lean#L251)` (`exists_center`), the combined statement `[Existence and exclusion throughout the data disc](lean/CenterLocation/Basic.lean#L304)` (`counterexample`), and prior separation `[Norm prior differs from the distance-to-kernel prior](lean/CenterLocation/Prior.lean#L91)` (`prior_ne_distancePrior`) and `[Model-specific prior separation](lean/CenterLocation/Prior.lean#L101)` (`modelPrior_ne_distancePrior`). Keep the existing exclusion and improvement links, optionally labelling `center_outside_proposed_plane` as conditional on `IsCenter`.
2. Keep `README.md:5,17` and all Lean declarations unchanged; only links are added.

## Acceptance criteria

- [ ] `problems/chebyshev-center-location/README.md` links `exists_center` (`Basic.lean:251-252`) and `counterexample` (`Basic.lean:304-306`) for the existence/exclusion statement at line 5, and `prior_ne_distancePrior` (`Prior.lean:91`) and `modelPrior_ne_distancePrior` (`Prior.lean:101`) for the prior-separation claim at line 17.
- [ ] The existing links to `center_outside_proposed_plane` and `squared_worstDistance_improves` remain, with the exclusion clearly conditional on an existing center.
- [ ] No theorem statement, proof, Lean source or build instruction is changed.

## Notes / uncertainty

The theorems are true and formally proved in Lean; this is a documentation/root-link defect, not a falsity. `counterexample` at `Basic.lean:304-306` combines `exists_center` with the exclusion result, and `modelPrior_ne_distancePrior` at `Prior.lean:101` supplies the model-specific prior separation; both were identified by static source inspection. No Lean rebuild was performed in this audit. The `Prior.lean:89-94` affected range covers `prior_ne_distancePrior` at line 91; the model-specific declaration is at `Prior.lean:101`.
