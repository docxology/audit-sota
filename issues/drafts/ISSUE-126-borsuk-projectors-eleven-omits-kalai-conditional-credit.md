---
id: ISSUE-126
title: "borsuk-projectors-eleven credits Kalai only for the Damásdi comment and omits his conditional high-dimensional proposal"
severity: minor
priority: P3
category: attribution
labels: ["attribution", "literature"]
confidence: high
submit_ready: true
affected:
  - "problems/borsuk-projectors-eleven/README.md:3,32"
  - "problems/borsuk-projectors-eleven/lean/README.md:3-6,65-66"
  - "https://arxiv.org/abs/1505.04952v1"
  - "https://erdosproblemaday.com/day/505-openai-borsuk-fails-in-dimension-nine-refereed"
  - "commit d4a06d49ec8641a3e308f8447216cdc5d2685bb2"
source_finding_ids: []
source_candidate_ids: []
---

## Summary

The record proves that the rank-one orthogonal projector set $`X`$ of $`\mathbb R^4`$, with the Frobenius distance, is covered by eleven subsets of diameter strictly smaller than $`\sqrt2`$; with OpenAI's Theorem 1.1 this gives $`b(X)=11`$ and a nine-dimensional counterexample to Borsuk's covering assertion. `problems/borsuk-projectors-eleven/README.md:3` and its Lean README (`problems/borsuk-projectors-eleven/lean/README.md:3-6`) attribute the set and lower bound to the September 2026 OpenAI paper. Both files mention Gil Kalai only at `README.md:32` and `lean/README.md:65-66`, for G. Damásdi's 21 October 2026 comment on Kalai's blog post of that day.

Kalai's paper *Some old and new problems in combinatorial geometry I: Around Borsuk's problem*, arXiv:1505.04952v1 (19 May 2015), §2.4, already proposed the same projector-set construction $`C_3`$ (the image of all unit vectors under $`x\mapsto x\otimes x`$) as a candidate Borsuk counterexample. He did so conditionally: the double-cap Conjecture 2.8 would imply that $`C_3`$ is a counterexample to Borsuk's conjecture for $`d>70`$ or so. The erdosproblemaday day 505 entry also says "The construction is Kalai's: he proposed the projector sets of $`\mathbb R^n`$ as candidate counterexamples in 2011 and 2015, for $`n`$ large enough to reach dimensions above about 70."

The record should acknowledge this conditional, high-dimensional prior proposal without presenting it as an unconditional result or as a proof for dimension nine. This is a literature-attribution clarification; the record's four-dimensional theorem and Lean proof are unaffected.

## Impact

Readers of `problems/borsuk-projectors-eleven/README.md:3,32` and `problems/borsuk-projectors-eleven/lean/README.md:3-6,65-66` see Kalai mentioned only as the host of the Damásdi blog comment, which can suggest that the projector-set idea has no earlier provenance. The omission does not affect the record's theorem, lower bound or exhaustive computation; it is a minor prior-credit clarification that must be qualified as conditional on a still-open conjecture and restricted to high dimensions.

## Evidence

- `problems/borsuk-projectors-eleven/README.md:3` — "We settle the case of the upper bound, for one set, of the question that OpenAI leave open about their counterexample to Borsuk's covering assertion: the set $`X`$ of rank-one orthogonal projectors of $`\mathbb R^4`$ ... The theorem does not determine the smallest dimension in which it fails or the exact value of $`b(X)`$." [Source paper, §1](https://github.com/openai/math/tree/main/preprints/A-nine-dimensional-counterexample-to-Borsuks-covering-assertion-September-23-2026). ... Our theorem is only the upper bound $`b(X)\le11`$ ... the smallest dimension in which Borsuk's assertion fails is the next question." No Kalai prior proposal.
- `problems/borsuk-projectors-eleven/README.md:32` — "Outside Lean, cited: ... and the comment of G. Damásdi on [G. Kalai's blog post of 21 October 2026](https://gilkalai.wordpress.com/2026/10/21/progress-on-borsuks-problem-and-answer-to-tyi-60/), which reports that ChatGPT showed every finite subset of $`X`$ to be $`8`$-colourable and gives the argument ... Cited, not read: the finite counterexample in dimension 63 of Grinsztajn ... and Walkup's bound ..." Kalai appears only as the blog author, not for any earlier projector-set proposal.
- `problems/borsuk-projectors-eleven/lean/README.md:3-6` — "This Lean project accompanies the note of the same title by SOTA PROJECT. The set and the undetermined value are from OpenAI, *A nine-dimensional counterexample to Borsuk's covering assertion* (23 September 2026), Section 1; the definitions of the projectors and of the set are taken from its comparator file `BorsukNine.lean` ..." No earlier proposal.
- `problems/borsuk-projectors-eleven/lean/README.md:65-66` — "the comment of G. Damásdi of 21 October 2026 on G. Kalai's blog post of that day (read): his report that ChatGPT showed every finite subset of the projector set to be 8-colourable, and his argument ..." Again only the blog comment.
- `https://arxiv.org/abs/1505.04952v1` — Gil Kalai, *Some old and new problems in combinatorial geometry I: Around Borsuk's problem*, arXiv:1505.04952v1, submitted 19 May 2015. Section 2.4, "Spherical sets without pairwise orthogonal vectors", introduces $`C_3`$ as the image of all unit vectors under $`x\mapsto x\otimes x`$ (the rank-one projectors), states Conjecture 2.8 (a measurable subset of $`S^n`$ without two orthogonal vectors has volume at most twice two spherical caps of radius $`\pi/4`$) and says that if true this "will show that $`C_3`$ defined above is a counterexample to Borsuk's conjecture for $`d>70`$ or so."
- `https://erdosproblemaday.com/day/505-openai-borsuk-fails-in-dimension-nine-refereed` — day entry 505 (closed 20 October 2026): "The construction is Kalai's: he proposed the projector sets of $`\mathbb R^n`$ as candidate counterexamples in 2011 and 2015, for $`n`$ large enough to reach dimensions above about 70." The same page notes Kahn–Kalai 1993 and OpenAI's 6 October/September 2026 proof.
- The OpenAI paper (23 September 2026) is cited at `problems/borsuk-projectors-eleven/README.md:3,32` and `lean/README.md:3-6` as the unconditional nine-dimensional counterexample and the source of the definitions and lower bound.

## Reproduction

```sh
git clone https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results.git
cd continuable-intelligence-mathematical-results
git checkout d4a06d49ec8641a3e308f8447216cdc5d2685bb2

nl -ba problems/borsuk-projectors-eleven/README.md | sed -n '3p;32p'
nl -ba problems/borsuk-projectors-eleven/lean/README.md | sed -n '3,6p;65,66p'

curl -sL https://arxiv.org/abs/1505.04952v1 \
  | grep -oE '<meta name="citation_(title|author|date)" content="[^"]+"'
curl -sL https://arxiv.org/pdf/1505.04952v1 -o /tmp/kalai-1505.04952v1.pdf
pdftotext /tmp/kalai-1505.04952v1.pdf - | sed -n '/Spherical sets without pairwise orthogonal vectors/,/Borsuk/p' | head -30
curl -sL https://erdosproblemaday.com/day/505-openai-borsuk-fails-in-dimension-nine-refereed \
  | grep -ioE '.{0,120}(Kalai|projector sets).{0,180}' | head -5
```

The file commands show that Kalai is mentioned only for the Damásdi blog comment. The arXiv commands show the 2015 date and Section 2.4's conditional double-cap argument for $`C_3`$ and $`d>70`$; the erdosproblemaday grep shows the explicit prior-proposal attribution.

## Expected vs actual

| | |
|---|---|
| **Expected** | `problems/borsuk-projectors-eleven/README.md:3,32` and `problems/borsuk-projectors-eleven/lean/README.md:3-6,65-66` cite Kalai, arXiv:1505.04952v1 (19 May 2015), §2.4, as the earlier conditional proposal of the projector-set construction as a Borsuk counterexample under the double-cap Conjecture 2.8 for $`d>70`$, clearly distinguished from the unconditional nine-dimensional result and the record's four-dimensional upper bound. |
| **Actual** | Both files mention Kalai only for the Damásdi comment on his 21 October 2026 blog post; neither cites arXiv:1505.04952v1 or the earlier projector-set proposal, and the surrounding attribution reads as if the construction starts with the OpenAI preprint. |

## Proposed fix

Preserve every theorem statement, proof, Lean declaration and numerical computation.

1. In `problems/borsuk-projectors-eleven/README.md:3`, after the provenance sentence for the OpenAI set, add a short qualified clause, for example: "The projector-set construction was proposed earlier, conditionally, by G. Kalai, *Some old and new problems in combinatorial geometry I: Around Borsuk's problem*, arXiv:1505.04952v1 (19 May 2015), §2.4: under his double-cap Conjecture 2.8 it would give a counterexample to Borsuk's conjecture for $`d>70`$; this is a conditional high-dimensional proposal, not an unconditional result." Link the arXiv record.
2. In `problems/borsuk-projectors-eleven/README.md:32`, add the same arXiv reference to the "Outside Lean, cited" list, next to the Damásdi/Kalai blog entry, and mark it cited, not read if that is the record's convention. Do not attribute the dimension-nine lower bound or the $`b(X)=11`$ result to Kalai.
3. In `problems/borsuk-projectors-eleven/lean/README.md:3-6` (source note) or `:65-66` (literature list), add the same qualified Kalai reference as external literature not checked in Lean, noting the double-cap hypothesis and $`d>70`$ restriction.
4. Ensure the text does not describe Kalai's proposal as unconditional, as a proof, or as settling dimension nine or dimension four; keep the OpenAI paper as the unconditional source.

## Acceptance criteria

- [ ] `problems/borsuk-projectors-eleven/README.md:3` cites Kalai, arXiv:1505.04952v1 (19 May 2015), §2.4, as an earlier conditional proposal of the projector-set construction.
- [ ] The citation states the double-cap Conjecture 2.8 hypothesis and the $`d>70`$ range, and says it is not an unconditional result.
- [ ] `problems/borsuk-projectors-eleven/README.md:32` and `problems/borsuk-projectors-eleven/lean/README.md:3-6,65-66` carry the same qualified reference, with the Lean note marking it as external literature not checked in Lean.
- [ ] The record's theorem, lower-bound attribution to OpenAI, Lean declarations and build instructions remain unchanged.
- [ ] No sentence attributes the dimension-nine or four-dimensional result to Kalai.

## Notes / uncertainty

The Kalai paper is cited for the existence of a conditional proposal in §2.4, not as a proof or as an unconditional counterexample. The double-cap conjecture and the exact threshold (`d>70` or so) are quoted from Kalai's own prose. The erdosproblemaday page is a secondary corroboration of the prior-proposal attribution; the primary source is arXiv:1505.04952v1.
