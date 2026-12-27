---
id: ISSUE-147
title: "exact-query-all-gaps credits only gap eight while four same-collection records settle gaps four through seven"
severity: minor
priority: P3
category: attribution
labels: ["attribution", "literature"]
confidence: high
submit_ready: true
affected:
  - "problems/exact-query-all-gaps/README.md:3,17,35"
  - "problems/exact-query-all-gaps/exact-query-all-gaps.pdf (Section 5 item 3, p. 4)"
  - "problems/exact-query-all-gaps/GUIDE.pdf (Section 9 item 3, p. 5)"
  - "problems/exact-query-unbalance-four/README.md:3"
  - "problems/exact-query-unbalance-five/README.md:3"
  - "problems/exact-query-unbalance-six/README.md:3"
  - "problems/exact-query-unbalance-seven/README.md:3"
  - "commit d4a06d49ec8641a3e308f8447216cdc5d2685bb2"
source_finding_ids: []
source_candidate_ids: []
---

## Summary

The 23 December 2026 `exact-query-all-gaps` record says at `problems/exact-query-all-gaps/README.md:3` that it “proves laws of the recursion of Ambainis, Iraids and Nagaj that reduce the column of every even gap $`d\ge4`$ to finitely many promise problems.” `README.md:17` credits the earlier gap-eight note for `d = 8` (Theorem 3) and credits Ambainis–Iraids–Nagaj, Yao–Ye and the semidefinite characterization, but does not mention the four same-collection records `exact-query-unbalance-four`, `-five`, `-six` and `-seven`, dated 11 December 2026. `README.md:35` then says that the lower bound holds for every gap, “the matching algorithm is Theorem 3 at $`d=8`$; Section 5 of the note states, for the other gaps, the column statements from which the conjecture follows, each with its opening step.” The research note's Section 5 item 3 (p. 4) and `GUIDE.pdf` Section 9 item 3 (p. 5) list `∀d ∈ {4,5,6,7}: Col(d)` as an open step to be supplied.

However, those four 11 December 2026 records already settle the gaps `d = 4, 5, 6, 7` for all `n` and `k`. Each proves the exact statement `Q_E(EXACT^n_{k,k+d}) = max{n-k, k+d} - 1` for all `k + d ≤ n` (`Statement` at `Statement.lean:50-52`, `main` at `Main.lean:77` for gap four and `:79` for gaps five through seven), and each `Chain.lean` proves `Col(d)`, i.e. `∀ j ≥ 0 : U(d + 2j, d + j - 1)` in every sign model, via `U_even`/`U_odd` (and `U_chain`). Those gaps are therefore fully resolved, not merely reduced to promise problems; the all-gaps reduction laws remain applicable to the remaining even gaps.

## Impact

Readers of `exact-query-all-gaps` see only the gap-eight companion credited, and the note and guide place `Col(4)`, `Col(5)`, `Col(6)` and `Col(7)` among the open statements with opening steps, omitting four earlier records in the same collection that already prove them for all `n` and `k`. The package's own reduction theorems are unaffected and still useful for remaining gaps, but its background/credit list and state-of-the-question are incomplete.

## Evidence

- `problems/exact-query-all-gaps/README.md:3` — “This package proves laws of the recursion of Ambainis, Iraids and Nagaj that reduce the column of every even gap $`d\ge4`$ to finitely many promise problems”.
- `problems/exact-query-all-gaps/README.md:17` — “The case $`d=8`$ for all $`n`$ and $`k`$ (Theorem 3) is proved in an earlier note of the same authors,” followed by credits to Ambainis–Iraids–Nagaj, Yao–Ye and the semidefinite characterization; `exact-query-unbalance-four/-five/-six/-seven` are absent.
- `problems/exact-query-all-gaps/README.md:35` — “Of the two demands of the conjecture, the lower bound holds for every gap in the two halves of Theorem 2, and the matching algorithm is Theorem 3 at $`d=8`$; Section 5 of the note states, for the other gaps, the column statements from which the conjecture follows, each with its opening step.”
- `problems/exact-query-all-gaps/exact-query-all-gaps.pdf` Section 5 item 3, p. 4 — “3. ∀d ∈ {4,5,6,7}: Col(d). Step: for even d, the finitely many promise problems of Proposition 12(d); for odd d, starting subroutines R(m,γ,T) with γ > 0 and exact rational data.”
- `problems/exact-query-all-gaps/GUIDE.pdf` Section 9 item 3, p. 5 — “3. ∀d ∈ {4,5,6,7}: Col(d). Opening step: for even d, the promise problems of Proposition 12 on at most d²/2 signs; for odd d, starting subroutines R(m,γ,T) with γ > 0 in exact rational data.”
- `problems/exact-query-unbalance-four/README.md:3` — “for all $`n`$ and $`k`$ with $`k+4\le n`$, $`Q_E(\mathrm{EXACT}^n_{k,k+4})=\max\{n-k,k+4\}-1`$.” Its `Statement.lean:50-52` defines `Statement`, `Main.lean:77` proves `theorem main : Statement`, and `Chain.lean:141-142` proves `U_even ... (hp : 2 ≤ p) : U χ f (2 * p) (p + 1)`, which at `p = 2 + j` is `U χ f (4 + 2*j) (3 + j)` for every `j ≥ 0`, i.e. `Col(4)`.
- `problems/exact-query-unbalance-five/README.md:3` — “for all $`n`$ and $`k`$ with $`k+5\le n`$, the exact quantum query complexity of $`\mathrm{EXACT}^n_{k,k+5}`$, the symmetric Boolean function that is $`1`$ exactly when the input has $`k`$ or $`k+5`$ ones, is $`\max\{n-k,k+5\}-1`$.” Its `Statement.lean:50-52` defines `Statement`, `Main.lean:79` proves `theorem main : Statement`, and `Chain.lean:1061-1062` proves `U_odd ... (hp : 2 ≤ p) : U χ f (2 * p + 1) (p + 2)`, which at `p = 2 + j` is `U χ f (5 + 2*j) (4 + j)`, i.e. `Col(5)`.
- `problems/exact-query-unbalance-six/README.md:3` — “for all $`n`$ and $`k`$ with $`k+6\le n`$, of the question of Ambainis, Iraids and Nagaj on the exact quantum query complexity of $`\mathop{\mathrm{EXACT}}\nolimits^n_{k,l}`$, the symmetric Boolean function that is $`1`$ exactly when the input has $`k`$ or $`l`$ ones: $`Q_E(\mathop{\mathrm{EXACT}}\nolimits^n_{k,k+6})=\max\{n-k,k+6\}-1`$.” Its `Statement.lean:50-52` defines `Statement`, `Main.lean:79` proves `theorem main : Statement`, and `Chain.lean:1148-1149` proves `U_even ... (hp : 3 ≤ p) : U χ f (2 * p) (p + 2)`, which at `p = 3 + j` is `U χ f (6 + 2*j) (5 + j)`, i.e. `Col(6)`.
- `problems/exact-query-unbalance-seven/README.md:3` — “for all $`n`$ and $`k`$ with $`k+7\le n`$, of the question of Ambainis, Iraids and Nagaj on the exact quantum query complexity of $`\mathop{\mathrm{EXACT}}\nolimits^n_{k,l}`$, the symmetric Boolean function that is $`1`$ exactly when the input has $`k`$ or $`l`$ ones: $`Q_E(\mathop{\mathrm{EXACT}}\nolimits^n_{k,k+7})=\max\{n-k,k+7\}-1`$.” Its `Statement.lean:50-52` defines `Statement`, `Main.lean:79` proves `theorem main : Statement`, and `Chain.lean:498-499` proves `U_odd ... (hp : 3 ≤ p) : U χ f (2 * p + 1) (p + 3)`, which at `p = 3 + j` is `U χ f (7 + 2*j) (6 + j)`, i.e. `Col(7)`.

## Reproduction

```sh
git clone https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results.git
cd continuable-intelligence-mathematical-results
git checkout d4a06d49ec8641a3e308f8447216cdc5d2685bb2
nl -ba problems/exact-query-all-gaps/README.md | sed -n '3p;17p;35p'
pdftotext -f 4 -l 4 -raw problems/exact-query-all-gaps/exact-query-all-gaps.pdf - | grep -n -A2 '4,5,6,7'
pdftotext -f 5 -l 5 -raw problems/exact-query-all-gaps/GUIDE.pdf - | grep -n -A2 '4,5,6,7'
for spec in four:ExactUnbalance five:ExactUnbalanceFive six:ExactUnbalanceSix seven:ExactUnbalanceSeven; do
  d=${spec%%:*}; ns=${spec#*:}
  echo "== $d =="
  nl -ba problems/exact-query-unbalance-$d/README.md | sed -n '3p'
  nl -ba problems/exact-query-unbalance-$d/lean/$ns/Statement.lean | sed -n '50,52p'
  nl -ba problems/exact-query-unbalance-$d/lean/$ns/Main.lean | sed -n '77,80p'
done
nl -ba problems/exact-query-unbalance-four/lean/ExactUnbalance/Chain.lean | sed -n '141,142p'
nl -ba problems/exact-query-unbalance-five/lean/ExactUnbalanceFive/Chain.lean | sed -n '1061,1062p'
nl -ba problems/exact-query-unbalance-six/lean/ExactUnbalanceSix/Chain.lean | sed -n '1148,1149p'
nl -ba problems/exact-query-unbalance-seven/lean/ExactUnbalanceSeven/Chain.lean | sed -n '498,499p'
```

## Expected vs actual

| | |
|---|---|
| **Expected** | The README, research note and guide credit the four 11 December 2026 same-collection records and state that gaps `4, 5, 6, 7` are already settled (both exact statements and `Col(d)`), presenting the all-gaps reduction laws for the remaining even gaps. |
| **Actual** | Only the gap-eight companion is credited (`README.md:17`); `README.md:35`, the note's Section 5 item 3 and the GUIDE's Section 9 item 3 list `∀d ∈ {4,5,6,7}: Col(d)` as open/opening steps with no mention of the four earlier records. |

## Proposed fix

Add `exact-query-unbalance-four`, `-five`, `-six` and `-seven` (11 December 2026) to the background/credit list at `README.md:17` (and to `README.md:3`/`:35` as appropriate), stating that their `Statement`/`main` and `Chain.lean` (`U_even`/`U_odd`/`U_chain`) prove both the exact gap-`d` statements and `Col(d)` for `d = 4, 5, 6, 7`. Update the research note's Section 5 item 3 and `GUIDE.pdf` Section 9 item 3 to cite those records and mark gaps 4-7 as already established rather than open opening steps; present the all-gaps laws as reducing the remaining even gaps to promise problems. No theorem, proof, or Lean source change is required.

## Acceptance criteria

- [ ] `problems/exact-query-all-gaps/README.md` credits `exact-query-unbalance-four/-five/-six/-seven` with their dates and states that gaps 4-7 are settled for all `n` and `k`.
- [ ] `exact-query-all-gaps.pdf` Section 5 item 3 and `GUIDE.pdf` Section 9 item 3 reflect that `Col(4)` through `Col(7)` are already proved in those companion records.
- [ ] The package's own reduction laws and all theorems, proofs, and Lean sources are unchanged.

## Notes / uncertainty

The defect is a disclosure/state-of-the-question attribution gap, not a mathematical error in the all-gaps reduction theorem: reducing a gap's column to finitely many promise problems remains true, and the package's laws still apply to the remaining even gaps. The four companion records are dated 11 December 2026, before this 23 December 2026 record. No theorem changes are requested.
