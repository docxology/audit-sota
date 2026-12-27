---
id: ISSUE-160
title: "cyclic-sign-ppt-squared-four invokes the dimension-10 disproof of the unrestricted PPT-squared conjecture without attributing it"
severity: minor
priority: P3
category: attribution
labels: ["attribution", "literature"]
confidence: high
submit_ready: true
affected:
  - "problems/cyclic-sign-ppt-squared-four/lean/README.md:79-80"
  - "https://github.com/openai/math/blob/1581d4cbdd69a0faf34b2089614fe2a814316a6a/preprints/Entanglement-with-zero-distillable-secret-key-in-local-dimension-ten-September-27-2026/paper.pdf"
  - "https://openquantumproblems.com/p/C12"
  - "commit d4a06d49ec8641a3e308f8447216cdc5d2685bb2"
source_finding_ids: []
source_candidate_ids: []
---

## Summary

`problems/cyclic-sign-ppt-squared-four/lean/README.md:79-80` says “The theorem is not derived from the unrestricted conjecture (false in dimension `10`) and makes no statement about it.” The dimension-10 disproof is a substantial external result, but the record gives no citation, date, or qualification for it. OpenAI's September 2026 manuscript “Entanglement with zero distillable secret key in local dimension ten” (public 6 October 2026) constructs two PPT maps on `M_10(C)` whose composition is not entanglement breaking (Theorems 1.2–1.3); its trace-preserving single-channel square counterexample is in dimension 21, while dimension four remains open. The record's own dimension-four cyclic-sign theorem is unaffected, and this is distinct from the December 2026 DOC preprints already covered by another issue.

## Impact

The Lean formalization notes assert a major unrestricted-conjecture disproof without telling the reader which result, dimension convention, or publication status it refers to. A reader may also conflate the two-map dimension-10 counterexample with a trace-preserving single-channel counterexample (dimension 21) or with the record's dimension-four problem. Attribution and scope qualification are missing.

## Evidence

- `problems/cyclic-sign-ppt-squared-four/lean/README.md:79-80` — “The theorem is not derived from the unrestricted conjecture (false in dimension `10`) and makes no statement about it.”
- OpenAI Math Release, “Entanglement with zero distillable secret key in local dimension ten,” 27 September 2026 (public 6 October 2026), Theorems 1.2–1.3: explicit PPT maps on `M_10(C)` whose composition is not entanglement breaking; a trace-preserving PPT channel on `M_21(C)` whose square is not entanglement breaking.
- Open Quantum Problems C12 (accessed 2026-12-27) records the two-map `M_10(C)` disproof, the trace-preserving `M_21(C)` channel, and notes dimension four remains open.
- The record's root README and Lean README contain no OpenAI citation or `dimension 10` attribution beyond this unsourced parenthetical (`rg -n 'OpenAI|dimension.?10' problems/cyclic-sign-ppt-squared-four/` returns only this Lean README line).

## Reproduction

```sh
git clone https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results.git
cd continuable-intelligence-mathematical-results
git checkout d4a06d49ec8641a3e308f8447216cdc5d2685bb2
nl -ba problems/cyclic-sign-ppt-squared-four/lean/README.md | sed -n '79,80p'
rg -n -i 'OpenAI|dimension.?10|false in dimension' problems/cyclic-sign-ppt-squared-four
```

## Expected vs actual

| | |
|---|---|
| **Expected** | The parenthetical is attributed to a named public source with its date and scope (two PPT maps on `M_10(C)`; the single trace-preserving channel counterexample is in dimension 21), or removed if not needed. |
| **Actual** | An unsourced parenthetical asserts “unrestricted conjecture (false in dimension `10`)” with no author, title, date, link, or distinction between the two-map and channel forms. |

## Proposed fix

At `problems/cyclic-sign-ppt-squared-four/lean/README.md:79-80`, cite OpenAI's September 2026 preprint (Theorems 1.2–1.3) with date and public link, and state that the `d = 10` counterexample is a pair of PPT maps (not necessarily trace preserving), that the trace-preserving single-channel counterexample is in dimension 21, and that dimension four remains open. If desired, cite Open Quantum Problems C12 and the independent recomputation noted there. Keep the record's theorem, Lean source, and the December DOC provenance separate.

## Acceptance criteria

- [ ] The parenthetical names a public primary source with date and exact scope.
- [ ] It distinguishes the dimension-10 two-map result from the dimension-21 trace-preserving channel result and does not imply the record's own theorem is affected.
- [ ] No theorem, proof, or Lean declaration changes.

## Notes / uncertainty

The OpenAI manuscript is a public GitHub release, not a peer-reviewed journal article; the citation should be labelled accordingly. The issue concerns attribution/qualification only. Existing coverage of the December 2026 DOC preprints is a different defect and is not duplicated here.
