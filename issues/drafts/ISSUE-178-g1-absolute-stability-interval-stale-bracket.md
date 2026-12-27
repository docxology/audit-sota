---
id: ISSUE-178
title: "g1-absolute-stability-interval still advertises the 107/50–73/34 bracket after g1-stability-and-zames-falb proved the exact 73/34 margin"
severity: minor
priority: P3
category: attribution
labels: ["documentation", "literature", "statement-fidelity"]
confidence: high
submit_ready: true
affected:
  - "problems/g1-absolute-stability-interval/README.md:1,3,27,29,31"
  - "problems/g1-absolute-stability-interval/lean/README.md:1,25-31,37,76"
  - "problems/g1-stability-and-zames-falb/README.md:3,7,13-15,33"
  - "problems/g1-stability-and-zames-falb/lean/G1Window/G1AbsExact/Statement.lean:33-34"
  - "problems/g1-stability-and-zames-falb/lean/G1Window/G1AbsExact/Main.lean:22-40"
  - "commit d4a06d49ec8641a3e308f8447216cdc5d2685bb2"
source_finding_ids: []
source_candidate_ids: []
---

## Summary

`g1-absolute-stability-interval` still presents its two-sided bracket `107/50 ≤ κ_abs(G₁) ≤ 73/34` as the current answer in its title and abstract (`problems/g1-absolute-stability-interval/README.md:1,3`), in its Lean README (`lean/README.md:1,25-31,37`), and in its theorem/scope wording. A same-collection companion, `g1-stability-and-zames-falb`, proves the exact margin `κ_abs(G₁) = 73/34` and uniform robust stability for every `κ < 73/34`; its README says “The exact threshold is 73/34” and “A family of certificates with rational coefficients proves stability for every slope bound in [107/50,73/34). This closes the gap in the earlier bounds” (`problems/g1-stability-and-zames-falb/README.md:3,7`), and Lean proves `G1AbsExact.main` (`(∀ κ, RobustlyStable κ ↔ κ < 73/34) ∧ kappaAbs = 73/34`; `lean/G1Window/G1AbsExact/Statement.lean:33-34`, `Main.lean:29-31`).

The earlier record's Theorem 1(a)-(c) remains a true historical theorem about its certificate at `107/50` and the period-three obstruction; the defect is that its public-facing summary still treats the interval as the current sharp result without disclosing that the companion closes it.

## Impact

Readers and catalogue users may cite or use the old bracketed result as the current answer, missing the exact margin and the companion's rational certificate family. The record's formal proof of its own theorem is not wrong; this is a literature/state-of-question update. The existing cross-record shared-file issue does not cover the public title/abstract supersession and the pointer to `G1AbsExact.main`.

## Evidence

- `problems/g1-absolute-stability-interval/README.md:1,3`: title and abstract say the margin “lies between 107/50 and 73/34” and conclude `107/50 ≤ κ_abs(G₁) ≤ 73/34`.
- `problems/g1-absolute-stability-interval/lean/README.md:1` repeats the bracketed title; lines 25-31 list the interval and line 37 says `Statement` proves robust stability through `107/50` and the interval `[107/50, 73/34]`.
- `problems/g1-stability-and-zames-falb/README.md:3,7,15`: “The exact threshold is `73/34`”; rational certificates prove `[107/50, 73/34)`; robust stability holds exactly when `κ < 73/34` under the same uniform-gain notion.
- `problems/g1-stability-and-zames-falb/lean/G1Window/G1AbsExact/Statement.lean:33-34` and `Main.lean:22-40` prove `robustlyStable_of_lt` for every `κ < 73/34` and the exact `Statement`.
- The exact companion already links back to the earlier bounds (`problems/g1-stability-and-zames-falb/README.md:7`); the earlier record has no reciprocal pointer to the exact result.

## Reproduction

```sh
git clone https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results.git
cd continuable-intelligence-mathematical-results
git checkout d4a06d49ec8641a3e308f8447216cdc5d2685bb2
nl -ba problems/g1-absolute-stability-interval/README.md | sed -n '1,3p;25,31p'
nl -ba problems/g1-absolute-stability-interval/lean/README.md | sed -n '1p;25,31p;37p'
nl -ba problems/g1-stability-and-zames-falb/README.md | sed -n '3,15p;29,34p'
nl -ba problems/g1-stability-and-zames-falb/lean/G1Window/G1AbsExact/Statement.lean | sed -n '30,35p'
nl -ba problems/g1-stability-and-zames-falb/lean/G1Window/G1AbsExact/Main.lean | sed -n '22,40p'
```

## Expected vs actual

| | |
|---|---|
| **Expected** | Both README surfaces of `g1-absolute-stability-interval` identify the `107/50 ≤ κ_abs ≤ 73/34` bracket as an earlier result, add a top-level supersession/companion note linking `g1-stability-and-zames-falb` and `G1AbsExact.main`/`Statement`, and state that the exact margin is `73/34` (while preserving the record's historical theorem and certificate). |
| **Actual** | The title, abstract, Lean README title, and theorem summary present the bracket as the current result and have no pointer to the exact companion. |

## Proposed fix

Add a short “Sharpened by companion record” note at the top of `problems/g1-absolute-stability-interval/README.md` and its `lean/README.md`, linking `../g1-stability-and-zames-falb/` and `G1AbsExact.main`/`G1AbsExact.Statement`, explaining that the companion's rational certificate family proves stability for every `κ < 73/34` and hence `κ_abs(G₁)=73/34`; adjust the title/abstract (or clearly label them as the predecessor bracket) without changing Theorem 1 or the Lean files. Add the reciprocal link from the companion's README if not already present.

## Acceptance criteria

- [ ] The earlier record's README title/abstract clearly identify the bracket as an earlier result sharpened by the companion, or present the exact margin with the historical result retained.
- [ ] Both the root README and Lean README link `g1-stability-and-zames-falb` and `G1AbsExact.main`/`Statement`.
- [ ] The companion's README links back to the earlier record; no theorem statement, certificate, or Lean source is changed.
