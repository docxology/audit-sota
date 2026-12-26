---
id: ISSUE-068
title: "Correct the 'trivial case d=2 (one basis taken twice)' claim in orthonormal-bases-dimensions"
severity: medium
priority: P2
category: statement-fidelity
labels: ["documentation", "formal-verification-description", "orthonormal-bases"]
confidence: high
submit_ready: true
affected: ["problems/orthonormal-bases-dimensions/README.md:27", "problems/orthonormal-bases-dimensions/lean/BasesDim/Statement.lean:30-31,42-53", "problems/orthonormal-bases-dimensions/lean/BasesDim/Main.lean:69-71,310-324", "problems/orthonormal-bases-dimensions/lean/BasesDim/Good.lean:148", "commit d4a06d49ec8641a3e308f8447216cdc5d2685bb2"]
source_finding_ids: []
source_candidate_ids: ["DEEP-C03-01"]
---

## Summary

The README formal-verification paragraph describes d=2 as 'the trivial case d=2 (one basis taken twice)'. Taking one basis twice makes columns (0,i) and (1,i) have inner product 1, so the union has coherence 1, not the theorem's target 1/((d-1)m)=1/m for m>1. The Lean proof does not use a duplicate-basis d=2 branch; BasesDim.main proves every d with 2 <= d through attains_of_good and exists_good.

## Impact

Readers and verifiers are given an incorrect description of how the d=2 case is proved and may try a construction that cannot attain the stated coherence for m>1.

## Evidence

- `problems/orthonormal-bases-dimensions/README.md:27` — The paragraph says 'Lean proves both parts of the theorem for every d>=2 and m>=1, the trivial case d=2 (one basis taken twice), ...'.
- `problems/orthonormal-bases-dimensions/lean/BasesDim/Statement.lean:30-31,42-53` — IsCoherence is the greatest modulus of an inner product of two different columns; Attains/Statement require mu*z = 1 + 1/(d-1) and describe target coherence 1/((d-1)m), which is 1/m for d=2.
- `problems/orthonormal-bases-dimensions/lean/BasesDim/Main.lean:69-71,310-324` — attains_of_good has hypothesis hd : 2 <= d and main invokes it uniformly for every d with 2 <= d; no d=2 duplicate-basis branch occurs.
- `problems/orthonormal-bases-dimensions/lean/BasesDim/Good.lean:148` — exists_good supplies flat bases for all sufficiently large even dimensions for the same construction.

## Reproduction

Set d=2 and m=2. If the two bases are identical copies, columns (0,i) and (1,i) have inner product 1, so IsCoherence gives mu=1, while Statement.lean:44,49-53 requires mu=1/2. Commands: RAW=https://raw.githubusercontent.com/continuable-intelligence/continuable-intelligence-mathematical-results/d4a06d49ec8641a3e308f8447216cdc5d2685bb2; curl -sL "$RAW/problems/orthonormal-bases-dimensions/README.md" | nl -ba | sed -n '27p'; curl -sL "$RAW/problems/orthonormal-bases-dimensions/lean/BasesDim/Statement.lean" | nl -ba | sed -n '28,54p'; curl -sL "$RAW/problems/orthonormal-bases-dimensions/lean/BasesDim/Main.lean" | nl -ba | sed -n '69,71p;310,324p'

## Expected vs actual

| | |
|---|---|
| **Expected** | The README either restricts the duplicate-basis triviality to m=1 (the coherence-1 boundary case), or describes d=2 as an instance of the uniform flat-basis/Good construction used by Lean. |
| **Actual** | README.md:27 describes d=2 for all m>=1 as trivial by taking one basis twice, which gives the wrong coherence for m>1 and misstates the Lean proof. |

## Proposed fix

Replace 'the trivial case d=2 (one basis taken twice)' with wording that d=2 is included in the uniform Good/attains_of_good construction, and separately note that duplicating a basis realizes only the m=1, coherence-1 boundary case. No Lean proof changes are needed.

## Acceptance criteria

- [ ] README.md no longer claims one basis taken twice realizes the target coherence for all m>=1.
- [ ] The README description of d=2 matches BasesDim.main/attains_of_good.
- [ ] If the m=1 duplicate-basis case is mentioned, it is explicitly restricted to m=1.
