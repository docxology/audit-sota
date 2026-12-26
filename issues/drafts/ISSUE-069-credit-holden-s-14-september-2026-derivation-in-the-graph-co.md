---
id: ISSUE-069
title: "Credit Holden's 14 September 2026 derivation in the graph-complement-nu opening"
severity: medium
priority: P2
category: attribution
labels: ["attribution", "priority", "provenance"]
confidence: medium
submit_ready: true
affected: ["problems/graph-complement-nu/README.md:3,7,17,27", "commit d4a06d49ec8641a3e308f8447216cdc5d2685bb2"]
source_finding_ids: []
source_candidate_ids: ["DEEP-OUT-05"]
---

## Summary

The first sentence says 'We settle the case of graphs with l(G)+l(G^c) >= n-2 ... of the graph complement conjecture ... as stated by Barioli, Fallat, Gupta and Li'. The same README later says Holden's manuscript of 14 September 2026 contains 'the minimum-semidefinite-rank forms of (A) and Corollary 3(a)' and that 'the same derivation is in SP10_partial_results.zip enclosed in Holden's manuscript'. Since mr_nu(G)=n-nu(G), the minimum-semidefinite-rank form of (A) is algebraically equivalent to the nu-form claimed as settled; the note itself says its addition is the nu-language class, Strong Arnold construction, bipartite classes and kernel-checked proofs.

## Impact

Readers relying on the opening sentence may credit the note with first settling cases already derived in equivalent form in Holden's manuscript; the contribution of the note is obscured.

## Evidence

- `problems/graph-complement-nu/README.md:3` — Opening sentence: 'We settle the case of graphs with l(G)+l(G^c) >= n-2 ... of the graph complement conjecture for the positive semidefinite Colin de Verdiere parameter nu as stated by Barioli, Fallat, Gupta and Li'.
- `problems/graph-complement-nu/README.md:7,17` — Defines mr_nu(G)=n-nu(G); says Theorem 4 is derived from Hall's Corollary 3.22 and 'the same derivation is in SP10_partial_results.zip enclosed in Holden's manuscript'.
- `problems/graph-complement-nu/README.md:27` — Outside Lean cites 'Holden's manuscript of 14 September 2026 with its two enclosures (the derivation of (C) in its Section 6, the minimum-semidefinite-rank forms of (A) and Corollary 3(a), its Theorems 2.1 and 4.1)' and says 'What the note adds is the class of (A) written for nu, the construction with the Strong Arnold Property by an explicit family, the bipartite classes of Theorem 2, and the kernel-checked proofs'.

## Reproduction

RAW=https://raw.githubusercontent.com/continuable-intelligence/continuable-intelligence-mathematical-results/d4a06d49ec8641a3e308f8447216cdc5d2685bb2; curl -sL "$RAW/problems/graph-complement-nu/README.md" | nl -ba | sed -n '3p;7p;17p;27p'

## Expected vs actual

| | |
|---|---|
| **Expected** | The opening/introduction should credit Holden's 14 September 2026 manuscript for the prior equivalent minimum-semidefinite-rank derivation of (A) and Corollary 3(a), and state the contribution as the nu-language version, Strong Arnold explicit construction, bipartite classes and Lean formalization. |
| **Actual** | The record opens with unqualified 'We settle the case ...' while its final paragraph acknowledges Holden's manuscript contains equivalent derivations; the introduction does not mention Holden. |

## Proposed fix

Rewrite the opening paragraph to cite Holden's manuscript and the equivalent minimum-semidefinite-rank derivation, then state precisely what the note adds. Optionally add a priority note in the errata or root summary. Keep the theorem statements unchanged.

## Acceptance criteria

- [ ] graph-complement-nu README introduction credits Holden's prior equivalent derivation or explains precisely why the forms are not equivalent.
- [ ] The note states its contribution without presenting the prior cases as newly settled.
- [ ] No claim of priority for the already-derived cases remains unqualified in the introduction.
