---
id: ISSUE-161
title: "witsenhausen-cheap-control-rate calls the matching lower side a next question after Ganz's 15 December 2026 Hexagon claim of the matching nonlinear-gain asymptotic"
severity: minor
priority: P3
category: attribution
labels: ["attribution", "literature"]
confidence: medium
submit_ready: true
affected:
  - "problems/witsenhausen-cheap-control-rate/README.md:3"
  - "problems/witsenhausen-cheap-control-rate/lean/README.md:21-24,64-68"
  - "https://hexagonmath.org/2612.02440v1"
  - "commit d4a06d49ec8641a3e308f8447216cdc5d2685bb2"
source_finding_ids: []
source_candidate_ids: []
---

## Summary

The record's README says it determines the upper side of the exponent and that “the matching lower side of the exponent [is] not determined here” (`problems/witsenhausen-cheap-control-rate/README.md:3`); its Lean README lists the lower side as not claimed (`lean/README.md:64-68`). A later Hexagon preprint by David Ganz, “Optimal strategies and exact costs in Witsenhausen's counterexample,” version 1 dated 15 December 2026 (`hexagon:2612.02440v1`), claims a first-nonlinear-gain asymptotic of order `k^{1+b²} L^{-1-bλ}` in its weight convention; after converting its full weight `k` to the record's `k²` convention (`2b² = 32σ²/(4σ²-1)² = θ_3(σ)`), this is the matching order of the second-order gap and hence the other side of the exponent for `σ > 1/2`. The record postdates none of this — it is from 4 December 2026 — so this is not a priority omission; the record's verified one-sided theorem remains valid. The issue is stale present-tense status that omits a later, explicitly qualified external claim.

The Hexagon page labels the text “Primarily AI-generated” and “Human understanding: no parts,” and the paper's own note says no contribution has been checked and understood by a human; its proof has not been independently verified. The paper also explicitly does not determine all farther jumps or the full level count.

## Impact

Readers of the README and Lean formalization notes are told that the matching lower side is not determined anywhere in the record, without any mention of Ganz's later claim or its substantial reliability caveats. This is a literature-status/attribution defect; the formal upper-side theorem and Lean declarations are unaffected.

## Evidence

- `problems/witsenhausen-cheap-control-rate/README.md:3` — “The optimal controllers of Witsenhausen's problem and the matching lower side of the exponent are not determined here.”
- `problems/witsenhausen-cheap-control-rate/lean/README.md:66-68` — “Not claimed in Lean: * the lower side of the exponent (an upper bound `Gstar s k ≤ k ^ (θ(s) - ε)`), hence the value of the rate itself; * the level count of minimizers…”
- Hexagon `https://hexagonmath.org/2612.02440v1` (title “Optimal strategies and exact costs in Witsenhausen's counterexample,” author David Ganz, version 1, 2026-12-15; page metadata and PDF `https://hexagonmath.org/pdf/2612.02440v1`): Section 8.1 defines the full weight and states Theorem 8.1 with first improvement order `k^{1+b²} L^{-1-bλ}`; page labels the work “Primarily AI-generated” and “Human understanding: no parts.”
- `https://hexagonmath.org/2612.02440v1` was read live on 2026-12-27; its BibTeX note says no contribution “has been checked and understood by any human” and lists AI tools.
- The record's source/date is 2026-12-04; the Ganz preprint is 15 December 2026.

## Reproduction

```sh
git clone https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results.git
cd continuable-intelligence-mathematical-results
git checkout d4a06d49ec8641a3e308f8447216cdc5d2685bb2
nl -ba problems/witsenhausen-cheap-control-rate/README.md | sed -n '3p'
nl -ba problems/witsenhausen-cheap-control-rate/lean/README.md | sed -n '64,68p'
curl -sSL https://hexagonmath.org/2612.02440v1 | rg -i '2026-12-15|Primarily AI-generated|Human understanding'
```

## Expected vs actual

| | |
|---|---|
| **Expected** | The README/Lean scope wording notes the later Ganz 15 December 2026 Hexagon claim, if cited, only as an unrefereed, primarily AI-generated, not-human-verified claim; states its claimed matching order after weight conversion and that it does not determine the full level count; does not treat it as established. |
| **Actual** | The README/Lean notes present the matching lower side as simply not determined, with no mention of the later Hexagon claim or its caveats. |

## Proposed fix

Add a dated literature-status sentence to `problems/witsenhausen-cheap-control-rate/README.md:3` and `lean/README.md:21-24,64-68`: cite David Ganz, *Optimal strategies and exact costs in Witsenhausen's counterexample*, `hexagon:2612.02440v1` (15 December 2026), explicitly qualified as an unrefereed, primarily AI-generated preprint whose proof has not been independently verified; state that after converting its effective weight to the record's `k²` convention its Theorem 8.1 claims the matching order of the first nonlinear gain for `σ > 1/2`, while it does not determine all farther jumps or the full level count. Keep the Lean-verified one-sided theorem as stated; do not alter Lean statements or claims.

## Acceptance criteria

- [ ] README and Lean notes cite the Ganz preprint with date, identifier, and AI-generated/unrefereed/unverified qualification.
- [ ] The claimed matching order is described with the weight-convention caveat and the level-count limitation.
- [ ] The record's own Lean-verified upper-side theorem and no-lean claims remain accurate.

## Notes / uncertainty

Confidence is medium because the external source is unrefereed, explicitly primarily AI-generated, and was not independently proof-checked in this audit. The issue requests qualified disclosure and updated status wording, not acceptance of the claim as established. The preprint postdates the record, so it is not a priority omission.
