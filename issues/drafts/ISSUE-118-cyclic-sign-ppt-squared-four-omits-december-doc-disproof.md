---
id: ISSUE-118
title: "cyclic-sign-ppt-squared-four omits December 2026 DOC conjecture disproof preprints"
severity: minor
priority: P3
category: attribution
labels: ["attribution", "literature"]
confidence: high
submit_ready: true
affected: ["problems/cyclic-sign-ppt-squared-four/README.md:3", "problems/cyclic-sign-ppt-squared-four/lean/README.md:69-75", "https://arxiv.org/abs/2612.34631", "https://hexagonmath.org/2612.04934v2", "commit d4a06d49ec8641a3e308f8447216cdc5d2685bb2"]
source_finding_ids: []
source_candidate_ids: []
---

## Summary

The cyclic-sign-ppt-squared-four record proves that the composition of two cyclic sign covariant PPT maps on $M_4$ is entanglement breaking, settling the dimension-four cyclic sign case of the question of Gulati, Nechita and Singh. Its README and Lean notes cite the parent DOC conjecture of Singh and Nechita (Conjecture 5.1 of arXiv:2011.03809) and call the PPT squared conjecture for all maps or all DOC maps in dimension four "the next question" (`problems/cyclic-sign-ppt-squared-four/lean/README.md:74-75`). In December 2026, two preprints by Gulati, Nechita and Park claim a negative answer to Conjecture 5.1 for two PPT DOC maps on $M_{22,950}$: arXiv:2612.34631 (21 December 2026) and Hexagon `2612.04934v2` (20 December 2026). Neither paper treats the cyclic sign subclass, and both leave open whether two PPT DOC maps on $M_4$ can compose to a non-entanglement-breaking map. The record's theorem is unaffected; the defect is stale state-of-question framing of the parent conjecture and missing dated citations.

## Impact

Readers of `problems/cyclic-sign-ppt-squared-four/README.md:3` and the scope section of the Lean README are told that the parent conjecture of Singh and Nechita remains framed as open as of the 24 November 2026 novelty search, with no indication that a December 2026 preprint announcement claims a disproof for two PPT DOC maps in dimension $22{,}950$ while leaving dimension four open. This misstates the current status of the surrounding literature. The record's own $d=4$ cyclic-sign result remains correct and unaffected.

## Evidence

- `problems/cyclic-sign-ppt-squared-four/README.md:3` — "The cyclic sign maps form a subclass of the diagonal orthogonal covariant maps, for which Singh and Nechita conjecture that the composition of two PPT maps is entanglement breaking [Related conjecture, Conjecture 5.1](https://arxiv.org/abs/2011.03809v2); the theorem here concerns the cyclic sign subclass in dimension four only. ... Márquez González writes that in the diagonal orthogonal covariant class 'the first unresolved deterministic dimension is four'." No later DOC disproof is mentioned.
- `problems/cyclic-sign-ppt-squared-four/lean/README.md:69-70` — "Novelty: the result was not found by the recorded search of 24 November 2026, and no wider claim of novelty is made."
- `problems/cyclic-sign-ppt-squared-four/lean/README.md:74-75` — "The PPT squared conjecture for all maps in `d = 4`, and for all DOC maps in `d = 4` (Conjecture 5.1 of arXiv:2011.03809 at `d = 4` is larger: `A, B, C` need not be circulant), is the next question."
- `https://arxiv.org/abs/2612.34631` — Aabhas Gulati, Ion Nechita, Sang-Jun Park, *Factor widths and compositions of DOC maps*, arXiv:2612.34631, submitted 21 December 2026. The introduction states that the answer to Singh–Nechita Conjecture 5.1 is negative: a companion paper exhibits two PPT DOC channels on $M_{22,950}$ in a common basis whose composition is not entanglement breaking. The abstract states that compositions of three PPT DOC maps are entanglement breaking; the conclusion states that every PPT DOC map has entanglement-breaking index at most $3$ and that the smallest dimension for two maps lies between $4$ and $22{,}950$.
- `https://hexagonmath.org/2612.04934v2` — Aabhas Gulati, Ion Nechita, Sang-Jun Park, *High Schmidt number in compositions of two PPT channels with diagonal orthogonal covariance*, Hexagon `2612.04934v2`, dated 20 December 2026. The abstract claims a disproof for two channels on $M_{22,950}$; its open-question section states that whether two PPT DOC channels on $M_4$ can have a non-entanglement-breaking composition remains open. The Hexagon page marks the text as AI-generated.
- Both December preprints are unrefereed, and their claimed disproof has not been independently verified here. Neither paper states a result about the cyclic sign covariant subclass; both state that the general $d=4$ case for two DOC maps remains open.

## Reproduction

```sh
git clone https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results.git
cd continuable-intelligence-mathematical-results
git checkout d4a06d49ec8641a3e308f8447216cdc5d2685bb2
nl -ba problems/cyclic-sign-ppt-squared-four/README.md | sed -n '3p'
nl -ba problems/cyclic-sign-ppt-squared-four/lean/README.md | sed -n '69,75p'

curl -sL https://arxiv.org/abs/2612.34631 \
  | grep -oE '<meta name="citation_(title|author|date)" content="[^"]+"'
curl -sL https://arxiv.org/abs/2612.34631 | grep -oE '<blockquote class="abstract[^>]*>.*</blockquote>'

curl -sL https://hexagonmath.org/2612.04934v2 | grep -iE 'open question|M_4|M_\{4\}|Schmidt|disprov|AI-generated' | head -20
```

The first two commands show the record's current wording, including the 24 November 2026 novelty-search date and the "next question" scope claim. The `curl` commands show the December 2026 preprints' titles, authors, dates, abstract claims, and open-question status for $M_4$.

## Expected vs actual

| | |
|---|---|
| **Expected** | The record README and Lean scope notes cite the December 2026 Gulati–Nechita–Park preprints as later, unrefereed claims of a negative answer to Singh–Nechita Conjecture 5.1 for two PPT DOC maps on $M_{22,950}$, while correctly stating that the cyclic-sign $d=4$ case is unaffected and that two PPT DOC maps on $M_4$ remain open. |
| **Actual** | Neither file mentions the December 2026 preprints; the Lean scope section still calls the general $d=4$ DOC case "the next question" with only the 24 November 2026 novelty search recorded. |

## Proposed fix

Preserve the theorem, its proof, and the formal statements. In `problems/cyclic-sign-ppt-squared-four/README.md:3`, after the Singh–Nechita Conjecture 5.1 citation, add a dated, qualified sentence such as:

> In December 2026, Gulati, Nechita and Park posted preprints (arXiv:2612.34631, 21 December 2026; Hexagon `2612.04934v2`, 20 December 2026) claiming a negative answer to Conjecture 5.1 for two PPT DOC maps on $M_{22,950}$, while leaving open whether two PPT DOC maps on $M_4$ can compose to a non-entanglement-breaking map. These preprints are unrefereed and do not treat the cyclic sign subclass.

In `problems/cyclic-sign-ppt-squared-four/lean/README.md:74-75`, replace the unqualified "is the next question" phrasing with a date-qualified statement:

> As of 26 December 2026, two unrefereed preprints by Gulati, Nechita and Park (arXiv:2612.34631; Hexagon `2612.04934v2`) claim a negative answer to Conjecture 5.1 for two PPT DOC maps on $M_{22,950}$, while stating that the $d = 4$ case for two DOC maps remains open. The cyclic sign $d = 4$ theorem proved here is independent of that development.

Update the 24 November 2026 novelty-search note only if needed to avoid implying the search covers later literature; do not remove it.

## Acceptance criteria

- [ ] `problems/cyclic-sign-ppt-squared-four/README.md:3` carries a dated citation to arXiv:2612.34631 and Hexagon `2612.04934v2`, qualified as unrefereed claims about $M_{22,950}$ that leave $d=4$ DOC open and do not address the cyclic sign subclass.
- [ ] `problems/cyclic-sign-ppt-squared-four/lean/README.md:74-75` no longer states the general $d=4$ DOC case unqualified as "the next question", and notes the December 2026 preprints and the open $M_4$ question.
- [ ] The cyclic-sign $d=4$ theorem, its formalization, the witness, and all proof claims remain unchanged.
