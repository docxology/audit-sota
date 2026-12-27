---
id: ISSUE-177
title: "kalman-discrete-period-three still calls uniform robust stability for κ < 73/34 the next question although g1-stability-and-zames-falb proves it"
severity: minor
priority: P3
category: attribution
labels: ["documentation", "literature", "statement-fidelity"]
confidence: high
submit_ready: true
affected:
  - "problems/kalman-discrete-period-three/lean/README.md:71-73"
  - "problems/kalman-discrete-period-three/README.md:3,23"
  - "problems/g1-stability-and-zames-falb/README.md:3,7,13-15,33"
  - "problems/g1-stability-and-zames-falb/lean/G1Window/G1AbsExact/Statement.lean:33-34"
  - "problems/g1-stability-and-zames-falb/lean/G1Window/G1AbsExact/Main.lean:22-31"
  - "commit d4a06d49ec8641a3e308f8447216cdc5d2685bb2"
source_finding_ids: []
source_candidate_ids: []
---

## Summary

`problems/kalman-discrete-period-three/lean/README.md:71-73` lists as the next question the matching lower bound: robust stability for `κ < 73/34` with the gain uniform over the class. The same-collection record `g1-stability-and-zames-falb` proves that exact statement for the same plant, feedback convention, slope class and uniform-gain definition: its README states that robust stability holds exactly when `κ < 73/34` (`problems/g1-stability-and-zames-falb/README.md:13-15`), and its Lean declaration `G1AbsExact.main` proves `(∀ κ : ℝ, RobustlyStable κ ↔ κ < 73 / 34) ∧ kappaAbs = 73 / 34` (`problems/g1-stability-and-zames-falb/lean/G1Window/G1AbsExact/Statement.lean:33-34`, `Main.lean:29-31`). The Kalman record already supplies the period-three upper obstruction and explicitly notes that its weaker φ-dependent stability notion is implied by the uniform notion (`problems/kalman-discrete-period-three/README.md:3,23`); it has not been updated to point to the companion that supplies the matching direction.

## Impact

Readers of the Kalman record are told that the uniform lower-bound/stability side remains open, when a companion record in the same collection proves it. This misstates the state of the problem and hides the relationship between the two records. The period-three obstruction theorem and its formal proof remain valid; this is a documentation/state-of-question correction.

## Evidence

- `problems/kalman-discrete-period-three/lean/README.md:71-73`:

  > ### Scope
  > * Robust stability for `κ < 73/34` (the matching lower bound), with the gain uniform over the class as in arXiv:2607.23599, is the next question.

- `problems/kalman-discrete-period-three/README.md:23` says its stability notion lets constants depend on `φ`, is weaker than Kharitenko's uniform notion, and that failure of the weaker notion is also failure of the uniform notion.
- `problems/g1-stability-and-zames-falb/README.md:13-15` defines robust stability with one uniform gain for the class and states: “For `κ>0`, robust stability holds exactly when `κ<73/34`.” Lines 7 and 33 state that the gap in the earlier bounds is closed and the absolute-stability margin equals `73/34`.
- `problems/g1-stability-and-zames-falb/lean/G1Window/G1AbsExact/Statement.lean:33-34`:
  `def Statement : Prop := (∀ κ : ℝ, RobustlyStable κ ↔ κ < 73 / 34) ∧ kappaAbs = 73 / 34`
- `problems/g1-stability-and-zames-falb/lean/G1Window/G1AbsExact/Main.lean:22-31` proves `robustlyStable_of_lt` for every `κ < 73/34` and `main : Statement`.

## Reproduction

```sh
git clone https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results.git
cd continuable-intelligence-mathematical-results
git checkout d4a06d49ec8641a3e308f8447216cdc5d2685bb2
nl -ba problems/kalman-discrete-period-three/lean/README.md | sed -n '66,80p'
nl -ba problems/kalman-discrete-period-three/README.md | sed -n '3p;23p'
nl -ba problems/g1-stability-and-zames-falb/README.md | sed -n '3,15p;29,34p'
nl -ba problems/g1-stability-and-zames-falb/lean/G1Window/G1AbsExact/Statement.lean | sed -n '30,35p'
nl -ba problems/g1-stability-and-zames-falb/lean/G1Window/G1AbsExact/Main.lean | sed -n '22,31p'
```

## Expected vs actual

| | |
|---|---|
| **Expected** | The Kalman record's README/Lean README note that `g1-stability-and-zames-falb` proves the uniform robust-stability threshold `κ < 73/34` for the same plant (`G1AbsExact.main`/`Statement`) and link the companion; the period-three obstruction remains the Kalman record's own contribution. |
| **Actual** | The Lean README still presents uniform robust stability for `κ < 73/34` as the next question and neither README points to the exact companion result. |

## Proposed fix

In `problems/kalman-discrete-period-three/lean/README.md` lines 71-73, replace the “next question” bullet with a cross-reference noting that `g1-stability-and-zames-falb` proves robust stability for every `κ < 73/34` with a uniform gain (`G1AbsExact.main`, `G1AbsExact.Statement`), and add a matching note and link in the root `problems/kalman-discrete-period-three/README.md` near the period-three theorem/remark. Keep the Kalman theorem, Lean files, and historical derivation unchanged.

## Acceptance criteria

- [ ] The Kalman Lean README no longer calls uniform robust stability for `κ < 73/34` open.
- [ ] The Kalman root README and Lean README link the same-collection companion `g1-stability-and-zames-falb` and its `G1AbsExact.main`/`Statement` result.
- [ ] The scope distinction between the period-three obstruction and the uniform stability theorem is stated accurately; no theorem statement, proof, or Lean source changes.
