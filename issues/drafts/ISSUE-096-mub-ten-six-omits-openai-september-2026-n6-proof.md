---
id: ISSUE-096
title: "mub-ten-six-parity-classes omits OpenAI's 24 September 2026 N(6)=3 proof and only cites its five-member Lean bound"
severity: minor
priority: P3
category: attribution
labels: ["attribution", "citations", "priority"]
confidence: high
submit_ready: true
affected: ["problems/mub-ten-six-parity-classes/README.md:18,65", "https://raw.githubusercontent.com/openai/math/main/preprints/The-maximum-number-of-mutually-unbiased-bases-in-dimension-six-September-24-2026/The-maximum-number-of-mutually-unbiased-bases-in-dimension-six-September-24-2026.pdf", "https://github.com/openai/math/blob/main/lean/docs/266.md", "https://arxiv.org/abs/2611.06917", "commit adc7f1241b42 (OpenAI preprint public 2026-10-06)", "commit d4a06d49ec8641a3e308f8447216cdc5d2685bb2"]
source_finding_ids: []
source_candidate_ids: []
---

## Summary

The record (dated 23 December 2026) says at d=6 every class statement on four bases is a case of N(6)=3, 'claimed in 2026 with computer-assisted proofs, among them' the Cárdenes Wuttig and Tindall classification of all mutually unbiased triples of C^6 (arXiv:2611.06917, submitted 4 November 2026). Its formal-verification paragraph mentions item 266 of the openai/math repository only as a dimension-six Lean formalization 'whose theorem bounds every family in its model by five members'. OpenAI's preprint 'The maximum number of mutually unbiased bases in dimension six', dated 24 September 2026 and publicly committed on 6 October 2026, states in Theorem 1.1 that no four pairwise mutually unbiased orthonormal bases exist in C^6 under its stated arithmetic and compiler conditions, hence N(6)=3. The record never cites the preprint or its N(6)=3 theorem.

## Impact

Readers relying on the 'among them' list and line 65 may think OpenAI's contribution is only a weaker five-member Lean bound and may read the 4 November 2026 topological classification as the first or principal 2026 computer-assisted proof of N(6)=3. The omission misstates the priority history. This is a priority and attribution issue only; the record's independent Lean proofs are not questioned.

## Evidence

- `problems/mub-ten-six-parity-classes/README.md:18` — 'At d=6 every class statement on four bases is a case of N(6)=3, claimed in 2026 with computer-assisted proofs, among them the classification of all mutually unbiased triples of C^6 by Cárdenes Wuttig and Tindall (arXiv:2611.06917; repository JoeyT1994/NoFourMUBS).' No OpenAI citation appears in this status sentence.
- `problems/mub-ten-six-parity-classes/README.md:65` — 'We read the documentation of item 266 of the openai/math repository, a Lean formalization for dimension six whose theorem bounds every family in its model by five members ... nothing of either is used.' The N(6)=3 preprint is not cited.
- OpenAI preprint `The-maximum-number-of-mutually-unbiased-bases-in-dimension-six-September-24-2026.pdf` — title page: OpenAI, September 24, 2026; Theorem 1.1 (Computer-assisted): under the arithmetic and compiler conditions in Appendix A, the fresh complete execution documented in Section 7.5 certifies that there are no four pairwise mutually unbiased orthonormal bases in C^6; consequently N(6)=3.
- GitHub openai/math history — the preprint path first appears in commit adc7f1241b42, 'Initial commit', authored 2026-10-06T21:58:50Z.
- `https://github.com/openai/math/blob/main/lean/docs/266.md` — item 266's Lean notes link the preprint and say: 'The linked formalization proves a weaker family bound: every family in its mutually unbiased bases model has at most five members'; 'The selected statement does not establish the paper's upper bound of three or its computer-assisted exclusion of four arbitrary bases.'
- `https://arxiv.org/abs/2611.06917` — 'Using topology to reveal all mutually unbiased bases in dimension six', submitted 4 November 2026, after the OpenAI preprint.

## Reproduction

RAW=https://raw.githubusercontent.com/continuable-intelligence/continuable-intelligence-mathematical-results/d4a06d49ec8641a3e308f8447216cdc5d2685bb2; curl -sL "$RAW/problems/mub-ten-six-parity-classes/README.md" | nl -ba | sed -n '18p;65p'; curl -sL 'https://raw.githubusercontent.com/openai/math/main/preprints/The-maximum-number-of-mutually-unbiased-bases-in-dimension-six-September-24-2026/The-maximum-number-of-mutually-unbiased-bases-in-dimension-six-September-24-2026.pdf' | pdftotext - - | grep -A3 -E 'Theorem 1.1|September 24, 2026'; curl -sL https://raw.githubusercontent.com/openai/math/main/lean/docs/266.md | grep -iE 'weaker family bound|does not establish'; curl -sL 'https://api.github.com/repos/openai/math/commits?path=preprints/The-maximum-number-of-mutually-unbiased-bases-in-dimension-six-September-24-2026/The-maximum-number-of-mutually-unbiased-bases-in-dimension-six-September-24-2026.pdf&per_page=1' | jq -r '.[0] | [.sha[0:12], .commit.author.date, .commit.message] | @tsv'; curl -sL https://arxiv.org/abs/2611.06917 | grep -oE 'Submitted on [^]]+'

## Expected vs actual

| | |
|---|---|
| **Expected** | The d=6 status at README.md:18 should credit OpenAI's 24 September 2026 preprint (public 6 October 2026), Theorem 1.1, for N(6)=3 before Cárdenes Wuttig and Tindall (4 November 2026), and README.md:65 should distinguish item 266's five-member Lean bound from the preprint's N(6)=3 proof. |
| **Actual** | README.md:18 lists only Cárdenes Wuttig and Tindall among the 2026 N(6)=3 proofs; README.md:65 mentions item 266 only as a five-member Lean bound and never cites the preprint or Theorem 1.1. |

## Proposed fix

In problems/mub-ten-six-parity-classes/README.md, add the OpenAI 24 September 2026 preprint and Theorem 1.1 to the d=6 status at line 18, dated before arXiv:2611.06917, and clarify at line 65 that item 266's Lean notes prove only the weaker five-member family bound and explicitly link the preprint. Update the reference and citation data if generated. Leave the record's theorem statements and independence claims unchanged.

## Acceptance criteria

- [ ] README.md:18 cites OpenAI's 24 September 2026 preprint and Theorem 1.1 for N(6)=3, ahead of Cárdenes Wuttig and Tindall (4 November 2026).
- [ ] README.md:65 distinguishes the five-member Lean bound in item 266 from the preprint's N(6)=3 proof and links the preprint.
- [ ] The text does not imply the record's Lean proofs depend on either source or that the record's own statements are defective.
