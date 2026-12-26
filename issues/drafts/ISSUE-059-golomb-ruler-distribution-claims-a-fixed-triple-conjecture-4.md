---
id: ISSUE-059
title: "golomb-ruler-distribution claims a fixed-triple Conjecture 4.1 proof and calls uniformity open after Cintioli's 1 December 2026 uniform proof and Bado's prior bounds"
severity: major
priority: P1
category: attribution
labels: ["attribution", "citations", "provenance", "documentation"]
confidence: high
submit_ready: true
affected: ["problems/golomb-ruler-distribution/README.md:3,7-21,35", "problems/golomb-ruler-distribution/GUIDE.pdf", "problems/golomb-ruler-distribution/golomb-ruler-distribution.pdf", "problems/golomb-ruler-distribution/lean/README.md:60-62", "README.md:385-386", "https://arxiv.org/abs/2612.00687 (Cintioli, v1 2026-12-01, v3 2026-12-16)", "Bado, Gap-tail inequalities and sharp positional stability for dense Golomb rulers (preprint, 2026, cited as [1] by Cintioli)", "commit 99d5fe0f8f9ecbcbea3342c853abe22b1d46f9ee (first added 2026-12-04 17:06:13 -0800 / 2026-12-05 01:06:13 UTC)", "commit d4a06d49ec8641a3e308f8447216cdc5d2685bb2 (snapshot checked; defect survives)"]
source_finding_ids: []
source_candidate_ids: ["DEEP-OUT-01"]
---

## Summary

The record says it proves Conjecture 4.1 of Carter, O'Bryant and Tao for each fixed strong WT-triple and calls 'uniformity in the triple ... the next question'; the README, GUIDE, research note, Lean notes and catalogue summary repeat the fixed-triple framing. Cintioli's arXiv:2612.00687v1 (1 December 2026) establishes Conjecture 4.1 in its stated uniform form with constants and thresholds depending only on gamma and b, strengthening Bado's prior fixed-triple positional coefficient and largest-gap assertion. The record cites neither work, and its fixed-triple/uniformity wording was superseded before its first commit on 4 December 2026.

## Impact

Readers and citers may credit this package with the first proof of Conjecture 4.1, or with identifying uniformity in the strong WT-triple as an open question, although both were already addressed in work published before the record's first commit. The independent Lean formalization may still be a novel contribution, but the priority and 'remaining question' framing is misleading until reframed and cited.

## Evidence

- `problems/golomb-ruler-distribution/README.md:3` — States 'We prove Conjecture 4.1 ... for each fixed strong WT-triple, with the constants sqrt(8) of those theorems replaced by 2' and 'The constants C below depend on the triple; uniformity in the triple is the next question.'
- `problems/golomb-ruler-distribution/README.md:35` — Outside-Lean/literature paragraph cites only Carter-O'Bryant-Tao, Cilleruelo and Riblet (plus Erdős-Freud as reported); it does not cite Cintioli, Bado or arXiv:2612.00687.
- `problems/golomb-ruler-distribution/GUIDE.pdf and problems/golomb-ruler-distribution/golomb-ruler-distribution.pdf` — GUIDE says 'The constants C depend on gamma, b, the triple (and delta); uniformity in the triple is the next question' and 'What the result settles. Conjecture 4.1 for every fixed strong WT-triple'; the research note says 'This is Conjecture 4.1 ... for a fixed triple ... uniformity of C in the triple is the next question.' A full-text search of GUIDE, note, README and lean/README for Cintioli/Bado/2612.00687 returns no hits.
- `README.md:385-386` — Catalogue summary says the bounds are 'proving Conjecture 4.1 of Carter, O'Bryant and Tao for each fixed triple' with no mention of a prior uniform proof.
- `https://arxiv.org/abs/2612.00687 (fetched 2026-12-26T00:13:03Z, HTTP 200; PDF v1 fetched 2026-12-26T00:19:14Z, HTTP 200)` — Cintioli, 'On the Distribution of Dense Golomb Rulers': submission history v1 1 Dec 2026 01:30:29 UTC, v2 2 Dec 2026, v3 16 Dec 2026; abstract and Section 1.2 state 'Together, these results establish Conjecture 4.1 in its stated uniform form.' Section 1.2 credits Bado [1] with the largest-gap assertion and fixed-triple positional coefficient, and Corollary 1.7 fixes gamma>=1, b in R and supplies C=C(gamma,b), n0=n0(gamma,b) for every strong WT triple. Reference [1] is I. O. Bado, 'Gap-tail inequalities and sharp positional stability for dense Golomb rulers', preprint, 2026.
- `public commit history` — commit 99d5fe0f8f9ecbcbea3342c853abe22b1d46f9ee (public URL HTTP 200) has author date 2026-12-04 17:06:13 -0800 (2026-12-05T01:06:13Z) and subject 'Publish 50 new results'; Cintioli v1 (2026-12-01T01:30:29Z) predates it.
- `problems/golomb-ruler-distribution/lean/README.md:60-62` — States 'Reading of the source: That the theorems are Conjecture 4.1 ... for a fixed triple, in the form of their Theorems 2.4 and 2.5'; no mention of Cintioli or Bado.

## Reproduction

git clone https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results.git
cd continuable-intelligence-mathematical-results
git checkout d4a06d49ec8641a3e308f8447216cdc5d2685bb2
nl -ba problems/golomb-ruler-distribution/README.md | sed -n '3p;35p'
nl -ba README.md | sed -n '385,386p'
grep -rnEi 'Cintioli|Bado|2612\.00687' problems/golomb-ruler-distribution README.md || echo 'no citation'
pdftotext -raw problems/golomb-ruler-distribution/GUIDE.pdf - | grep -n 'uniformity in the triple'
pdftotext -raw problems/golomb-ruler-distribution/golomb-ruler-distribution.pdf - | grep -n 'fixed triple\|uniformity'
git log --diff-filter=A --format='%H %ad %s' --date=iso -- problems/golomb-ruler-distribution/README.md
curl -sS 'https://api.github.com/repos/continuable-intelligence/continuable-intelligence-mathematical-results/commits/99d5fe0f8f9ecbcbea3342c853abe22b1d46f9ee' | jq -r '.commit.author.date'
curl -sS 'https://export.arxiv.org/api/query?id_list=2612.00687' | sed 's/<[^>]*>/ /g' | tr -s ' \n' ' ' | grep -oE 'Submitted on[^<]{0,40}|2026-12-01T01:30:29Z|establish Conjecture 4\.1 in its stated uniform form'
curl -sSL 'https://arxiv.org/abs/2612.00687' | sed 's/<[^>]*>/ /g' | tr -s ' \n' ' ' | grep -oE '\[v[0-9]\][^)]{0,100}|Submitted on 1 Dec 2026[^.]{0,40}' | head

## Expected vs actual

| | |
|---|---|
| **Expected** | The record README, GUIDE, research note, Lean notes and catalogue/site summary cite Bado and Cintioli (arXiv:2612.00687, v1 2026-12-01) with dates and scope, state that the uniform Conjecture 4.1 proof predates the record, and present this package's contribution as an independent Lean formalization and its constants rather than as first proof; uniformity in the strong WT triple is not described as the next open question. |
| **Actual** | The record says 'We prove Conjecture 4.1 ... for each fixed strong WT-triple' and 'uniformity in the triple is the next question'; GUIDE, research note, Lean notes and root summary repeat the fixed-triple framing, and none cites Bado or Cintioli. Cintioli's 1 December 2026 v1 already establishes the uniform form with constants independent of the triple, and credits Bado's prior fixed-triple/largest-gap results. |

## Proposed fix

Add Bado (as cited in Cintioli [1]) and Cintioli arXiv:2612.00687 (v1 2026-12-01; v3 2026-12-16) to problems/golomb-ruler-distribution/README.md, GUIDE/note sources and lean/README.md, with dates and scope. Rewrite README.md:3, the GUIDE/note priority paragraphs and the root README catalogue summary to acknowledge the prior fixed-triple and uniform results and to describe this package as an independent Lean formalization/alternative proof and constants. Regenerate GUIDE.pdf, golomb-ruler-distribution.pdf and the result page/catalogue summary from the corrected text.

## Acceptance criteria

- [ ] problems/golomb-ruler-distribution/README.md, GUIDE.pdf, golomb-ruler-distribution.pdf and lean/README.md cite Bado and Cintioli/arXiv:2612.00687 with dates and scope.
- [ ] No record or catalogue text describes uniformity in the strong WT triple as the next open question; the record distinguishes Bado's fixed-triple/largest-gap results and Cintioli's uniform proof from this package's Lean contribution.
- [ ] README.md:385-386 and the rendered result summary reflect the prior work, and grep -rnEi 'Cintioli|Bado|2612\.00687' finds the new citations.
