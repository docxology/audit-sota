---
id: ISSUE-083
title: "Align the Casas-Alvero catalogue summary notation with the record README (`a,b,c\\ne0`)"
severity: minor
priority: P3
category: statement-fidelity
labels: ["documentation", "statement-fidelity", "metadata"]
confidence: high
submit_ready: true
affected: ["README.md:444 (d4a06d4)", "problems/casas-alvero-support-f1/README.md:7 (d4a06d4)", "https://sotaresearch.org/assets/results.js:1389"]
source_finding_ids: []
source_candidate_ids: ["W2-MATH-02"]
---

## Summary

The root README summary and live site results.js state the Casas-Alvero family hypothesis as `abc\ne0`, while the record README states `a,b,c\ne0`. Over an algebraically closed field of characteristic zero the two conditions are equivalent for nonzero scalars, so this is a displayed-notation/transcription inconsistency rather than a false theorem.

## Impact

Readers comparing the record theorem with the catalogue summary see different hypotheses and notation; aligning them avoids ambiguity about whether `abc` is a product or a typo.

## Evidence

- `README.md:444` — For $`q\ge15`$ and $`abc\ne0`$ over an algebraically closed field of characteristic zero, $`X^{2q}+aX^{2q-2}+bX^q+cX`$ has no root in common with at least one of its nonconstant derivatives.
- `problems/casas-alvero-support-f1/README.md:7` — We give an independent Lean proof ... with $`a,b,c\ne0`$.
- `https://sotaresearch.org/assets/results.js:1389` — summary: For $`q\ge15`$ and $`abc\ne0`$ over an algebraically closed field of characteristic zero, ...

## Reproduction

git clone https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results.git
cd continuable-intelligence-mathematical-results
sed -n '444p' README.md
sed -n '7p' problems/casas-alvero-support-f1/README.md
curl -s https://sotaresearch.org/assets/results.js | sed -n '1389p'

## Expected vs actual

| | |
|---|---|
| **Expected** | All summary surfaces use the record notation `a,b,c\ne0` (or explicitly define `abc` as the product). |
| **Actual** | Root README and live results.js use `abc\ne0`; record README uses `a,b,c\ne0`. |

## Proposed fix

Change `abc\ne0` to `a,b,c\ne0` in the catalogue summary source/root README and regenerate results.js so all surfaces match the record README.

## Acceptance criteria

- [ ] README.md:444 and results.js use `a,b,c\ne0` matching problems/casas-alvero-support-f1/README.md:7.
- [ ] No mathematical or numeric claim changes; equivalence is noted only in the issue.
