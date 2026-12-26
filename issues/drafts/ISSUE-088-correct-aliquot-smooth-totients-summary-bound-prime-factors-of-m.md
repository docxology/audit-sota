---
id: ISSUE-088
title: "Correct aliquot-smooth-totients summary: bound prime factors of M, not phi(M)"
severity: medium
priority: P2
category: statement-fidelity
labels: ["documentation", "statement-fidelity"]
confidence: high
submit_ready: true
affected: ["README.md:400", "problems/aliquot-smooth-totients/README.md:3", "problems/aliquot-smooth-totients/lean/AliquotSmooth/Statement.lean:12-15", "https://sotaresearch.org/assets/results.js (aliquot-smooth-totients summary)", "commit d4a06d49ec8641a3e308f8447216cdc5d2685bb2"]
source_finding_ids: []
source_candidate_ids: ["FRESH-SUM-W2-01"]
---

## Summary

The root README summary defines `A_eta` as "the set of totients phi(M) whose prime factors are at most phi(M)^eta". The record opening and the Lean definition instead define `A_eta` as the set of values phi(M) for which every prime factor of `M` (the argument of phi) is at most phi(M)^eta. These conditions define different sets.

## Impact

The catalogue summary states a different hypothesis from the theorem actually proved and formalized in Lean. The density theorem itself is not questioned; the public entry misdefines its set `A_eta`.

## Evidence

- `README.md:400` — "If ${\mathcal A_\eta}$ is the set of totients $\varphi(M)$ whose prime factors are at most $\varphi(M)^\eta$ ...".
- `problems/aliquot-smooth-totients/README.md:3` — "if ${\mathcal A_\eta}$ is the set of the values $\varphi(M)$ for which every prime factor of $M$ is at most $\varphi(M)^\eta$ ...".
- `problems/aliquot-smooth-totients/lean/AliquotSmooth/Statement.lean:12-15` — the docstring says "The values `φ(M)` ... at positive integers `M` all of whose prime factors are at most `φ(M) ^ η`", and `smoothTotients` requires `∀ p ∈ M.primeFactors, (p : ℝ) ≤ (m : ℝ) ^ η` where `Nat.totient M = m`.
- Witness: at `eta = 0.8`, `phi(11) = 10` has prime factors `2` and `5`, both at most `10^0.8 ≈ 6.31`, so `10` is in the summary's set; but `phi^{-1}(10) = {11, 22}`, and both arguments have prime factor `11 > 6.31`, so `10` is not in the record/Lean set.

## Reproduction

git clone https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results.git
cd continuable-intelligence-mathematical-results
git checkout d4a06d49ec8641a3e308f8447216cdc5d2685bb2
nl -ba README.md | sed -n '400p'
nl -ba problems/aliquot-smooth-totients/README.md | sed -n '3p'
nl -ba problems/aliquot-smooth-totients/lean/AliquotSmooth/Statement.lean | sed -n '12,15p'

## Expected vs actual

| | |
|---|---|
| **Expected** | The summary defines `A_eta` using prime factors of `M`, matching the record and Lean statement. |
| **Actual** | The summary bounds prime factors of `phi(M)` (the totient value), not of `M`. |

## Proposed fix

Replace the definition in `README.md:400` (and regenerate the public site summary) with: "If ${\mathcal A_\eta}$ is the set of the values $\varphi(M)$ for which every prime factor of $M$ is at most $\varphi(M)^\eta$, the upper density of the $n$ with $s(n)=\sigma(n)-n\in\mathcal A_\eta$ tends to $0$ as $\eta\to0$ ..."; the remainder of the entry can stay unchanged.

## Acceptance criteria

- [ ] Root README and public site summary define `A_eta` using prime factors of `M` bounded by `phi(M)^eta`.
- [ ] Wording matches the record README and Lean `smoothTotients` definition.
- [ ] The theorem statement and Lean files are unchanged.

## Notes / uncertainty

Found by a root-summary versus record-README audit of all 202 records; independently confirmed against the Lean definition and the explicit witness at eta=0.8.
