---
id: ISSUE-184
title: "vicinal-prefix-counting README drops the existential quantifier in the extremal half-graph statement"
severity: minor
priority: P3
category: statement-fidelity
labels: ["documentation", "statement-fidelity"]
confidence: high
submit_ready: true
affected:
  - "problems/vicinal-prefix-counting/README.md:13"
  - "problems/vicinal-prefix-counting/vicinal-prefix-counting.pdf, Theorem 1 (p. 1)"
  - "problems/vicinal-prefix-counting/lean/VicinalCapacity/HalfGraphs.lean:15,195-216"
  - "problems/vicinal-prefix-counting/lean/VicinalCapacity/Exponent.lean:20-56"
  - "commit d4a06d49ec8641a3e308f8447216cdc5d2685bb2"
source_finding_ids: []
source_candidate_ids: []
---

## Summary

`problems/vicinal-prefix-counting/README.md:13` says: “For $`r\ge1`$ and $`L\ge2`$, a graph of Dilworth number $`d=2r`$ on $`n=2rL`$ vertices has exactly $`(L+1)^r`$ maximal vectors. Each selects $`k=rL`$ vertices, and all belong to one token-jumping component.” The note's Theorem 1 and the Lean development state an **existential/construction** claim for the disjoint union of half-graphs; they do not claim this for every graph with the same order and Dilworth number. The README omission makes the statement false.

## Impact

The README sentence asserts a universal extremal count over all graphs with fixed order and Dilworth number, which is false (a disjoint union of $2r$ copies of $K_2$ is a counterexample). This can mislead readers and makes the proof outline look stronger than the actual theorem. The formal theorem is true for the constructed half-graph family; this is a README statement-fidelity defect.

## Evidence

- `problems/vicinal-prefix-counting/README.md:13`: the quoted universal sentence.
- `problems/vicinal-prefix-counting/vicinal-prefix-counting.pdf`, Theorem 1 (p. 1): “there is a graph on $`n=2rL`$ vertices of Dilworth number $`d=2r`$, with $`(L+1)^r`$ maximal prefix vectors.”
- `problems/vicinal-prefix-counting/README.md:19` explains the construction: “Take $`r`$ disjoint half-graphs with $`L`$ vertices on each side.”
- `problems/vicinal-prefix-counting/lean/VicinalCapacity/HalfGraphs.lean:15,195-216` defines `halfGraph` and proves `half_cap_count`/`half_cap_total` for `Cap (halfGraph r L) n`; `Exponent.lean:20-56` proves the counts for that constructed graph, not an arbitrary graph.

Counterexample: let $r=1$, $L=2$ and $G=2K_2$ on four vertices. Its Dilworth number is $d=2$ (the two vertices in each $K_2$ are vicinal comparable; vertices in different components are incomparable), its order is $4=2rL$, but it has only one maximal prefix vector, not $(L+1)^r=3$.

## Reproduction

```sh
git clone https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results.git
cd continuable-intelligence-mathematical-results
git checkout d4a06d49ec8641a3e308f8447216cdc5d2685bb2
nl -ba problems/vicinal-prefix-counting/README.md | sed -n '7,23p'
nl -ba problems/vicinal-prefix-counting/lean/VicinalCapacity/HalfGraphs.lean | sed -n '1,30p;185,225p'
nl -ba problems/vicinal-prefix-counting/lean/VicinalCapacity/Exponent.lean | sed -n '18,60p'
```

## Expected vs actual

| | |
|---|---|
| **Expected** | The README states: for every $r\ge1$ and $L\ge2$ **there is a graph** (specifically the disjoint union of $r$ half-graphs with $L$ vertices on each side) of order $n=2rL$ and Dilworth number $d=2r$ with exactly $(L+1)^r$ maximal prefix vectors, as in the note and Lean. |
| **Actual** | The README says every graph with those order and Dilworth parameters has exactly $(L+1)^r$ maximal vectors. |

## Proposed fix

Rewrite `problems/vicinal-prefix-counting/README.md:13` to add “there is a graph” and name the half-graph disjoint-union construction, matching Theorem 1 and `halfGraph`; no Lean changes are needed.

## Acceptance criteria

- [ ] README line 13 states the existential/constructed graph claim, not a universal claim over all graphs with $d=2r$ and $n=2rL$.
- [ ] The construction is identified as the disjoint union of $r$ half-graphs with $L$ vertices on each side.
- [ ] No theorem statement or proof changes.
