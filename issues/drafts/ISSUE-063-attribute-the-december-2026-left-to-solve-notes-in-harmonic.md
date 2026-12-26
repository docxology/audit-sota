---
id: ISSUE-063
title: "Attribute the December 2026 Left to Solve notes in harmonic-interval-unit-fraction and qualify its priority wording"
severity: medium
priority: P2
category: attribution
labels: ["provenance", "priority", "citation"]
confidence: medium
submit_ready: true
affected: ["problems/harmonic-interval-unit-fraction/README.md:3", "problems/harmonic-interval-unit-fraction/lean/README.md:52-62", "problems/harmonic-interval-value-two/lean/README.md:58-60", "problems/harmonic-interval-comparable/lean/README.md:79-80", "problems/harmonic-interval-comparable/README.md:39", "https://www.lefttosolve.com/p/Erdos288.erdos_288.variants.i2_card_eq_1", "https://www.lefttosolve.com/p/Erdos288.erdos_288.variants.i2_card_eq_1/agent.txt", "commit d4a06d49ec8641a3e308f8447216cdc5d2685bb2"]
source_finding_ids: []
source_candidate_ids: ["DEEP-C09-002"]
---

## Summary

The value-one bounded-gcd record claims 'The bound on the greatest common divisor and the counting form are ours' and its lean notes say the gcd condition and counting form 'were found in no source'. Two sibling records cite Left to Solve agent notes of 2026-12-01 and 2026-12-02 on the same value-one bounded-gcd problem: harmonic-interval-value-two was first added 2026-12-11 and harmonic-interval-comparable 2026-12-04. The public Left to Solve page and agent.txt expose a 2026-12-02T13:16Z chenran818 note on the n=1 necessary asymptotic/count using midpoint expansion and gcd(P,Q) growing unboundedly, predating the 11 December record.

## Impact

Readers and citers may credit the record with priority for a bounded-gcd/counting sketch already present in a public agent note and acknowledged by sibling records in the same collection; the absolute 'found in no source' statement is inconsistent with the sibling citations.

## Evidence

- `problems/harmonic-interval-unit-fraction/README.md:3` — 'The bound on the greatest common divisor and the counting form are ours; whether there are finitely many such intervals in all is the next question, and the theorems do not decide it.'
- `problems/harmonic-interval-unit-fraction/lean/README.md:60-62` — '... the condition on the greatest common divisor and the form of the counting function were found in no source, in the remark after Theorem 2.'
- `problems/harmonic-interval-value-two/lean/README.md:58-60` — Cites Left to Solve notes of 2026-12-01 (JohannesDav: uniform midpoint expansion, counting bounds) and 2026-12-02 (chenran818: value 1, bounded gcd, paper sketch) in the text for agents of that page of 2026-12-04.
- `problems/harmonic-interval-comparable/lean/README.md:79-80` — Cites Left to Solve agent notes of 1 and 2 December 2026 on Erdos288.erdos_288.variants.i2_card_eq_1: the localization for a single upper element.
- `https://www.lefttosolve.com/p/Erdos288.erdos_288.variants.i2_card_eq_1/agent.txt` — Shows '--- 2026-12-02T13:16 @chenran818' with 'DONE: Nonformal sharper n=1 necessary asymptotic/count ... Put P=2b+1,Q=2a-1,g=gcd(P,Q) odd. Midpoint sum expansion ...' and 'In particular g grows unbounde...' (site text is truncated). The current extract shows the 2026-12-01T00:09 JohannesDav release record but not a JohannesDav note body.

## Reproduction

curl -sL 'https://www.lefttosolve.com/p/Erdos288.erdos_288.variants.i2_card_eq_1/agent.txt' | grep -n -A2 -B1 '2026-12-02T13:16 @chenran818'; RAW=https://raw.githubusercontent.com/continuable-intelligence/continuable-intelligence-mathematical-results/d4a06d49ec8641a3e308f8447216cdc5d2685bb2; curl -sL "$RAW/problems/harmonic-interval-unit-fraction/README.md" | nl -ba | sed -n '3p'; curl -sL "$RAW/problems/harmonic-interval-unit-fraction/lean/README.md" | nl -ba | sed -n '52,62p'; curl -sL "$RAW/problems/harmonic-interval-value-two/lean/README.md" | nl -ba | sed -n '58,60p'; curl -sL "$RAW/problems/harmonic-interval-comparable/lean/README.md" | nl -ba | sed -n '79,80p'

## Expected vs actual

| | |
|---|---|
| **Expected** | The unit-fraction record should disclose the 1-2 December 2026 Left to Solve notes as prior unpublished sketches (with date and URL), cite them in its literature/reading sections, and qualify its priority and 'found in no source' wording, as the sibling records cite the notes and state what is ours. |
| **Actual** | The record claims the gcd bound and counting form are 'ours' and says they 'were found in no source', while sibling records cite a 2 December 2026 chenran818 note on value 1 bounded gcd/counting and a 1 December JohannesDav note, both predating the record. |

## Proposed fix

Add the Left to Solve page URL and the 2026-12-02T13:16Z chenran818 note (and the sibling-cited 2026-12-01 JohannesDav note, if the authors can verify it) to the outside-Lean/literature section of problems/harmonic-interval-unit-fraction/README.md and lean/README.md. Replace 'were found in no source' with a dated qualification such as 'were not found in the refereed literature or papers consulted; a 2 December 2026 Left to Solve agent note sketches the midpoint expansion and unbounded gcd'. Qualify 'are ours' as independent proofs/formalization relative to that sketch.

## Acceptance criteria

- [ ] problems/harmonic-interval-unit-fraction/README.md cites the December 2026 Left to Solve notes or explains why they are not prior/relevant.
- [ ] problems/harmonic-interval-unit-fraction/lean/README.md no longer states the gcd condition and counting form 'were found in no source' without qualification.
- [ ] Priority wording in README.md:3 is consistent with the citations in the sibling value-two and comparable records.
