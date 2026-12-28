---
id: ISSUE-199
title: "CORRECTIONS says the 27 December update left research papers unchanged although it corrected two research papers"
severity: minor
priority: P3
category: docs
labels: ["documentation", "provenance"]
confidence: high
submit_ready: true
affected:
  - "CORRECTIONS.md:5-29"
  - "https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/commit/b812c16d68f9b6c5d3fe2bb81fe4b2dcaa0fe3a6"
  - "problems/binary-rota-basis-ranks-four-five/binary-rota-basis-ranks-four-five.pdf"
  - "problems/mub-ten-six-parity-classes/mub-ten-six-parity-classes.pdf"
source_finding_ids: ["W21-SCI-001"]
source_candidate_ids: []
---

## Summary

`CORRECTIONS.md:29` says, under the 27 December 2026 heading, "This update changes the guides and documentation only. The research papers, Lean statements and proof sources are unchanged." The 27 December update (`b812c16`) also changed the explanatory text of two research-paper PDFs: `binary-rota-basis-ranks-four-five.pdf` and `mub-ten-six-parity-classes.pdf`. The same commit message and release notes explicitly say the update corrects explanatory text in two papers and three guides.

## Impact

The corrections log is the public record of what changed in a published mathematical result. A reader comparing revisions is told that research papers were untouched when two research-note PDFs changed. This weakens the reliability of the correction record and can obscure which version of a paper supports a formalization.

## Affected

- `CORRECTIONS.md:5-29` — the 27 December entry places the new paper/guide corrections and the older sentence "The research papers ... are unchanged" under one dated heading.
- `problems/binary-rota-basis-ranks-four-five/binary-rota-basis-ranks-four-five.pdf`
- `problems/mub-ten-six-parity-classes/mub-ten-six-parity-classes.pdf`

## Evidence

- `git show b812c16 --format=full` says:
  - "Correct statement summaries, publication records and reproduction instructions (#259)"
  - "Correct the explanatory text in two papers and three guides."
- `git diff --name-status 38b971e..b812c16` shows modified research-note PDFs:
  - `problems/binary-rota-basis-ranks-four-five/binary-rota-basis-ranks-four-five.pdf`
  - `problems/mub-ten-six-parity-classes/mub-ten-six-parity-classes.pdf`
- The changed paper text is substantive, not metadata-only:
  - In the Rota paper, the abstract and the discussion after Theorem 4 changed the Lean scope from "every numbered statement" to the vector form through dimension four, with the binary matroid corollary derived on paper.
  - In the MUB paper, the introduction and discussion of Theorem 4 changed the attribution and scope of the computer-assisted dimension-six result.
- `CORRECTIONS.md:13` separately says "These edits leave the Lean statements and proofs unchanged," which is true (the commit contains no `.lean` changes). The conflict is the broader sentence at line 29 claiming research papers are unchanged.
- The prior revision of `CORRECTIONS.md` had the same sentence before this update, so the likely repair is to scope it to the earlier guide-only contributor update or rewrite it to say that the 27 December update corrected explanatory text in two papers and three guides while leaving Lean statements, proofs and proof sources unchanged.

## Expected vs actual

| | |
|---|---|
| **Expected** | The 27 December corrections entry accurately reports that explanatory text in two research papers changed, while Lean statements, proofs and proof sources are unchanged. |
| **Actual** | `CORRECTIONS.md:29` says “The research papers, Lean statements and proof sources are unchanged,” contradicting the two changed research-note PDFs and the commit/release description. |

## Proposed fix

Either qualify the line-29 sentence explicitly to the earlier guide-only update, or replace it with wording such as:

> This update corrected explanatory text in two research papers and three guides. The Lean statements, proofs and proof sources are unchanged.

Also consider naming the two affected papers in the 27 December entry.

## Reproduction

```sh
git clone https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results.git
cd continuable-intelligence-mathematical-results
git show --stat b812c16
git show b812c16:CORRECTIONS.md | nl -ba | sed -n '5,29p'
git diff --name-only 38b971e..b812c16 | grep -E '(binary-rota|mub-ten).*\.pdf$'
```

## Acceptance criteria

- [ ] `CORRECTIONS.md` scopes the earlier unchanged-papers sentence to the guide-only update, or explicitly states that the 27 December update changed explanatory text in two research papers and three guides.
- [ ] The 27 December entry continues to state that Lean statements, proofs and proof sources are unchanged.
- [ ] The affected papers are named, or the correction record otherwise makes clear which research papers changed.
