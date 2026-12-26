---
id: ISSUE-067
title: "Correct foguel-hankel-car-bound summary from 'row-bounded' to an l2-contractive family"
severity: medium
priority: P2
category: statement-fidelity
labels: ["statement-fidelity", "documentation", "summary"]
confidence: high
submit_ready: true
affected: ["README.md:75", "https://sotaresearch.org/assets/results.js (foguel-hankel-car-bound summary)", "problems/foguel-hankel-car-bound/README.md:3,13,15", "problems/foguel-hankel-car-bound/lean/FoguelHankel/Statement.lean:38-41", "commit d4a06d49ec8641a3e308f8447216cdc5d2685bb2"]
source_finding_ids: []
source_candidate_ids: ["DEEP-OUT-03"]
---

## Summary

The root/site summary says 'For row-bounded Foguel-Hankel operators with finite weighted coefficient energy B^2...'. The record defines the needed hypothesis as an l2-contractive family ||sum b_k C_k|| <= ||b||_2 (Pisier condition (1.5)) and states Theorem (a) under 'C be l2-contractive'. Lean's definition is named IsRow but its docstring explicitly says it is not the row condition sum C_k C_k* <= 1. 'Row-bounded' is undefined and is not the hypothesis proved.

## Impact

Readers may apply the theorem to row-bounded operators under a different hypothesis or misinterpret the Lean definition name; the catalogue summary misstates the scope of the theorem.

## Evidence

- `README.md:75` — 'For row-bounded Foguel-Hankel operators with finite weighted coefficient energy B^2, similarity to a contraction costs at most 2B+sqrt(1+4B^2). Finite canonical anticommutation families yield the lower bound B/2.'
- `problems/foguel-hankel-car-bound/README.md:3,13,15` — Line 3 assumes ||sum b_k C_k|| <= ||b||_2; line 13 defines 'l2-contractive' by that inequality; line 15 Theorem (a) says 'Let C be l2-contractive'; 'row-bounded' does not occur in the record README.
- `problems/foguel-hankel-car-bound/lean/FoguelHankel/Statement.lean:38-41` — def IsRow ... := forall s b, ||sum k in s, b k C k||^2 <= sum k in s, ||b k||^2; docstring: 'Pisier's condition (1.5): ... i.e. e_k -> C_k is a contraction from l^2 (not the row condition sum C_k C_k* <= 1).'
- `https://sotaresearch.org/assets/results.js` — The live public summary contains the same 'For row-bounded Foguel-Hankel operators' sentence.

## Reproduction

RAW=https://raw.githubusercontent.com/continuable-intelligence/continuable-intelligence-mathematical-results/d4a06d49ec8641a3e308f8447216cdc5d2685bb2; curl -sL "$RAW/README.md" | nl -ba | sed -n '75p'; curl -sL "$RAW/problems/foguel-hankel-car-bound/README.md" | nl -ba | sed -n '3p;13p;15p'; curl -sL "$RAW/problems/foguel-hankel-car-bound/lean/FoguelHankel/Statement.lean" | nl -ba | sed -n '34,42p'; curl -sL https://sotaresearch.org/assets/results.js | grep -oE 'For row-bounded Foguel[^"]*' | head -1

## Expected vs actual

| | |
|---|---|
| **Expected** | The summary should state the actual hypothesis, an l2-contractive family of operators C_k (Pisier condition (1.5)), or state and prove a separate row-bounded version; it should not translate the Lean name IsRow into a mathematically different hypothesis. |
| **Actual** | Root README and public site summary say 'row-bounded Foguel-Hankel operators', while the theorem and Lean definition require l2-contractivity; the Lean docstring explicitly disclaims the row condition. |

## Proposed fix

Change the summary text to 'For an l2-contractive family of operators C_k in a Foguel-Hankel operator with finite weighted coefficient energy B^2...' in README.md:75 and ask maintainers to regenerate the public site summary/PDF. Optionally rename Lean's IsRow to IsL2Contractive or keep the docstring warning; no theorem statement change is needed.

## Acceptance criteria

- [ ] Root README and public site summary for foguel-hankel-car-bound state the l2-contractive hypothesis and do not call the operators row-bounded.
- [ ] The record README and Lean comment remain consistent with the summary.
- [ ] No summary claims a row-bounded application that the theorem does not cover.
