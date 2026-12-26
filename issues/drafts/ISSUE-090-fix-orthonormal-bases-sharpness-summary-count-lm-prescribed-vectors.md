---
id: ISSUE-090
title: "Fix orthonormal-bases-sharpness summary count: Lm prescribed vectors, not m"
severity: minor
priority: P3
category: statement-fidelity
labels: ["documentation", "statement-fidelity"]
confidence: high
submit_ready: true
affected: ["README.md:155", "problems/orthonormal-bases-sharpness/README.md:11,16,18", "problems/orthonormal-bases-sharpness/lean/BasesSharp/Necessity.lean:105-120", "https://sotaresearch.org/assets/results.js (orthonormal-bases-sharpness summary)", "commit d4a06d49ec8641a3e308f8447216cdc5d2685bb2"]
source_finding_ids: []
source_candidate_ids: ["FRESH-SUM-W2-03"]
---

## Summary

The root summary says "successive reflections place `m` prescribed vectors with cross inner products `-mu` into flat finite-field bases." The record's construction uses `Lm` vectors `s_{l,j}` (m in each of the L bases) with cross-block inner product `-1/((L-1)m) = -mu`; the summary drops the factor `L` and conflates the m stages with the number of vectors.

## Impact

The catalogue summary miscounts the construction's prescribed vectors. The surrounding description of the sharpness construction is otherwise consistent; the equality-case clause "every shortest dependence" is mathematically valid and is not part of this finding.

## Evidence

- `README.md:155` — "A sum of squares forces every shortest dependence to take the same number $m$ of columns from each basis, and successive reflections place $m$ prescribed vectors with cross inner products $-\mu$ into flat finite-field bases."
- `problems/orthonormal-bases-sharpness/README.md:11` — "In the case of equality the spark is $Lm$, and the proof shows that a shortest dependence takes exactly $m$ columns from each basis."
- `problems/orthonormal-bases-sharpness/README.md:16` — "For $m\ge1$ explicit real numbers $\beta$ give $Lm$ vectors $s_{l,j}$ that are orthonormal inside each block $l$, have the inner product $-\frac1{(L-1)m}$ across blocks and sum to zero."
- `problems/orthonormal-bases-sharpness/README.md:18` — "After $m$ stages ... the $Lm$ vectors $s_{l,j}$ are a dependence ...".
- `problems/orthonormal-bases-sharpness/lean/BasesSharp/Necessity.lean:105-120` — `exists_of_attains` derives `μ * m l = 1 / ((L : ℝ) - 1)` for every block l of any shortest dependence, confirming the equality-case wording.

## Reproduction

git clone https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results.git
cd continuable-intelligence-mathematical-results
git checkout d4a06d49ec8641a3e308f8447216cdc5d2685bb2
nl -ba README.md | sed -n '155p'
nl -ba problems/orthonormal-bases-sharpness/README.md | sed -n '11p;16p;18p'
nl -ba problems/orthonormal-bases-sharpness/lean/BasesSharp/Necessity.lean | sed -n '105,120p'

## Expected vs actual

| | |
|---|---|
| **Expected** | The summary describes `Lm` prescribed vectors, `m` in each of the `L` bases, with cross inner products `-mu`. |
| **Actual** | The summary says `m` prescribed vectors, omitting the factor `L`. |

## Proposed fix

In `README.md:155` (and regenerate the site summary), replace "successive reflections place $m$ prescribed vectors with cross inner products $-\mu$ into flat finite-field bases" with "successive reflections place $Lm$ prescribed vectors ($m$ in each of the $L$ bases) with cross inner products $-\mu$ into flat finite-field bases". Keeping "every shortest dependence" is mathematically valid; alternatively align verbatim with the record's "in the case of equality a shortest dependence takes ...".

## Acceptance criteria

- [ ] Root README and public site summary state `Lm` prescribed vectors (m in each of L bases).
- [ ] The equality-case shortest-dependence wording remains mathematically valid.
- [ ] The record README and Lean files are unchanged.

## Notes / uncertainty

A preliminary complaint about "every shortest dependence" was rejected on revalidation: the equality case and Lean `exists_of_attains` force equal block sizes for every shortest dependence. Only the vector-count error is reported.
