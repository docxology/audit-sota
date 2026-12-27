---
id: ISSUE-144
title: "copositive-hierarchy README r=0 strictness is absent from linked StatementAll/main_all"
severity: minor
priority: P3
category: statement-fidelity
labels: ["statement-fidelity", "verification"]
confidence: high
submit_ready: true
affected:
  - "problems/copositive-hierarchy-strictness/README.md:20,44,46"
  - "problems/copositive-hierarchy-strictness/lean/CopositiveHierarchy/Statement.lean:51-54"
  - "problems/copositive-hierarchy-strictness/lean/CopositiveHierarchy/Main.lean:12-21"
  - "problems/copositive-hierarchy-strictness/lean/README.md:30-37"
  - "commit d4a06d49ec8641a3e308f8447216cdc5d2685bb2"
source_finding_ids: []
source_candidate_ids: []
---

## Summary

`problems/copositive-hierarchy-strictness/README.md:20` states Theorem 1(c) as strictness of `𝒦_n^(r) ⊂ 𝒦_n^(r+1)` for every `n ≥ 5` and every `r ≥ 0`, and `README.md:44` repeats “for every $`r\ge0`$”. The root README footer link “Strictness for every n ≥ 5” (`README.md:46`) points to `CopositiveHierarchy.main_all` (`lean/CopositiveHierarchy/Main.lean:21`), whose type is `StatementAll`. `Statement.lean:51-54` defines `StatementAll` with the quantifier `∀ r : ℕ, 1 ≤ r → parrilo n r ⊂ parrilo n (r + 1)`, so the linked declaration covers only `r ≥ 1` and omits `r = 0`.

The full `r ≥ 0` statement is proved by `CopositiveHierarchy.ssubset_all` (`Main.lean:12-13`), whose docstring says “All inclusions are strict, `r = 0` included.” `lean/README.md:37` maps Theorem 1(c) to both `ssubset_all` and `main_all`, and `lean/README.md:30-31` accurately describes `StatementAll` as quantifying `r ≥ 1`; the root README footer names only `main_all`.

## Impact

A reader or verifier following the root README's link “Strictness for every n ≥ 5” lands on `main_all`, whose statement is strictly weaker than Theorem 1(c): it assumes `r ≥ 1` and does not cover the `r = 0` step. The missing case is already proved in `ssubset_all` and `main_all` is obtained from it, so the theorem itself is true and formally verified; the defect is the weaker linked statement type and the root README's omission of the `r = 0` declaration.

## Evidence

- `problems/copositive-hierarchy-strictness/README.md:20` — “- (c) $`\mathcal K_n^{(r)}\subsetneq\mathcal K_n^{(r+1)}`$ for every $`n\ge5`$ and every $`r\ge0`$.”
- `problems/copositive-hierarchy-strictness/README.md:44` — “and $`\mathcal K_n^{(r)}\subsetneq\mathcal K_n^{(r+1)}`$ for all $`n\ge5`$, for every $`r\ge0`$ and so in the range $`r\ge1`$ of the question.”
- `problems/copositive-hierarchy-strictness/README.md:46` — “[Strictness for every n ≥ 5](lean/CopositiveHierarchy/Main.lean#L21 "CopositiveHierarchy.main_all")”.
- `problems/copositive-hierarchy-strictness/lean/CopositiveHierarchy/Statement.lean:51-54` — docstring “For `n ≥ 5` the inclusion `K_n^{(r)} ⊂ K_n^{(r+1)}` is strict for every `r ≥ 1`” followed by `def StatementAll : Prop := ∀ n : ℕ, 5 ≤ n → ∀ r : ℕ, 1 ≤ r → parrilo n r ⊂ parrilo n (r + 1)`.
- `problems/copositive-hierarchy-strictness/lean/CopositiveHierarchy/Main.lean:12-13` — `/-- All inclusions are strict, `r = 0` included. -/ theorem ssubset_all {n : ℕ} (hn : 5 ≤ n) (r : ℕ) : parrilo n r ⊂ parrilo n (r + 1) := by`.
- `problems/copositive-hierarchy-strictness/lean/CopositiveHierarchy/Main.lean:21` — `theorem main_all : StatementAll := fun _ hn r _ => ssubset_all hn r`.
- `problems/copositive-hierarchy-strictness/lean/README.md:30-31` — “`StatementAll` says that `parrilo n r ⊂ parrilo n (r + 1)` for `n ≥ 5` and `r ≥ 1`.”
- `problems/copositive-hierarchy-strictness/lean/README.md:37` — table row `| `thm:main` (c) | `CopositiveHierarchy.ssubset_all`, `CopositiveHierarchy.main_all` |`.

## Reproduction

```sh
git clone https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results.git
cd continuable-intelligence-mathematical-results
git checkout d4a06d49ec8641a3e308f8447216cdc5d2685bb2
nl -ba problems/copositive-hierarchy-strictness/README.md | sed -n '16,21p;44,46p'
nl -ba problems/copositive-hierarchy-strictness/lean/CopositiveHierarchy/Statement.lean | sed -n '51,54p'
nl -ba problems/copositive-hierarchy-strictness/lean/CopositiveHierarchy/Main.lean | sed -n '12,21p'
nl -ba problems/copositive-hierarchy-strictness/lean/README.md | sed -n '30,37p'
```

## Expected vs actual

| | |
|---|---|
| **Expected** | The root README footer's link for part (c) points to a declaration proving `𝒦_n^(r) ⊂ 𝒦_n^(r+1)` for every `r ≥ 0` (or links both `ssubset_all` and `main_all` with the `r ≥ 0` scope visible). |
| **Actual** | The footer names only `main_all`, whose type `StatementAll` quantifies `1 ≤ r` and omits `r = 0`, although `ssubset_all` proves the `r ≥ 0` statement. |

## Proposed fix

Either strengthen `StatementAll` in `Statement.lean` to `∀ n r : ℕ, 5 ≤ n → parrilo n r ⊂ parrilo n (r + 1)` so that `main_all` matches Theorem 1(c), or change the root README footer at `README.md:46` (and any catalogue declaration list mirroring it) to link `CopositiveHierarchy.ssubset_all` as the `r ≥ 0` statement alongside `main_all`. If `StatementAll` changes, also update the description at `lean/README.md:30-31` and the witness declarations. No mathematical proof changes are needed because `ssubset_all` already proves the full statement.

## Acceptance criteria

- [ ] The root README link for Theorem 1(c) resolves to a statement covering every `r ≥ 0`, or links `CopositiveHierarchy.ssubset_all` with its `r ≥ 0` scope.
- [ ] `StatementAll`/`main_all` and `lean/README.md` descriptions agree with the README's `r ≥ 0` claim (or the README/footer distinguishes the linked `r ≥ 1` declaration from `ssubset_all`).
- [ ] No theorem, proof, or Lean source is changed beyond aligning the statement packaging/links if strengthening is chosen.

## Notes / uncertainty

The theorem is true and formally proved; this is a statement-packaging and link-fidelity defect for the `r = 0` clause of Theorem 1(c). It expands public issue #20 to this clause and record. No proof step is missing.
