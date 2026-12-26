---
id: ISSUE-064
title: "Cite Zixuan He's 10 December 2026 ternary-cubic proof in harmonic-cubic-chebyshev-ratio"
severity: medium
priority: P2
category: attribution
labels: ["priority", "citations", "provenance", "parallel-work"]
confidence: high
submit_ready: true
affected: ["problems/harmonic-cubic-chebyshev-ratio/README.md:3,33", "problems/harmonic-cubic-chebyshev-ratio/lean/README.md:50-61", "https://synapsesocial.com/papers/6b1ce58ba1d630fa6412be4c", "https://doi.org/10.5281/zenodo.25039178", "commit 13e636e (ratio record first added 2026-12-11)", "commit 99d5fe0 (companion four-dimensional record first added 2026-12-04)", "commit d4a06d49ec8641a3e308f8447216cdc5d2685bb2"]
source_finding_ids: []
source_candidate_ids: ["DEEP-PRIO-05"]
---

## Summary

The 11 December 2026 ratio record says 'We settle the case of three variables of Conjecture 6.8 of V. Tkachev' and its lean notes say the search found no proof of the equality. Zixuan He's Synapse page 'The global Chebyshev optimum for harmonic ternary cubics' is dated 10 December 2026 and states the identical 35/9 result, the same orthogonal-image-of-xyz minimizers, and that it settles the dimension-three clause; DOI 10.5281/zenodo.25039178 has DataCite creation metadata 2026-12-10T08:07:07Z (the Zenodo record was later removed 2026-12-18). The ratio record cites Tkachev and mentions its own 4 December companion harmonic-cubic-chebyshev-four (which already proves n=3 and n=4), but does not cite He.

## Impact

Readers may think the 11 December standalone note conducted a current literature search and first proved the case, missing He's 10 December 2026 parallel posting; the collection itself retains earlier priority via the 4 December companion.

## Evidence

- `problems/harmonic-cubic-chebyshev-ratio/README.md:3,33` — Line 3: 'We settle the case of three variables of Conjecture 6.8 of V. Tkachev: on R^3 the least ratio ... is 35/9, and the forms attaining it are exactly c x1x2x3 composed with an orthogonal map, c != 0.' Line 33: 'No proof of the equality was found in the recorded search.'
- `problems/harmonic-cubic-chebyshev-ratio/lean/README.md:50-61` — Cited-from-the-literature list names the companion four-dimensional note [SO], Tkachev and Chen-Qi-Virga; line 60 says 'our search found no proof of the equality'; no He citation.
- `https://synapsesocial.com/papers/6b1ce58ba1d630fa6412be4c` — Page dated December 10, 2026 Open Access, author Zixuan He, DOI https://doi.org/10.5281/zenodo.25039178; abstract states the least squared supremum-to-L^2 ratio is 35/9, every minimizer is a nonzero scalar multiple of an orthogonal image of xyz, and 'This settles the dimension-three clause of Tkachev's Conjecture 6.8'.
- `https://api.datacite.org/dois/10.5281/zenodo.25039178 and https://zenodo.org/api/records/25039178` — DataCite concept DOI metadata created 2026-12-10T08:07:07Z, title 'The global Chebyshev optimum for harmonic ternary cubics'; Zenodo API returns a deleted-record tombstone with removal_date 2026-12-18T10:37:14Z and citation DOI 10.5281/zenodo.25039179.
- `problems/harmonic-cubic-chebyshev-four/README.md:3 and git history` — Companion README proves n=3 and n=4 and was first added in 99d5fe0 authored 2026-12-04; ratio README first appears in 13e636e authored 2026-12-11.

## Reproduction

RAW=https://raw.githubusercontent.com/continuable-intelligence/continuable-intelligence-mathematical-results/d4a06d49ec8641a3e308f8447216cdc5d2685bb2; curl -sL "$RAW/problems/harmonic-cubic-chebyshev-ratio/README.md" | nl -ba | sed -n '3p;33p'; curl -sL "$RAW/problems/harmonic-cubic-chebyshev-ratio/lean/README.md" | nl -ba | sed -n '50,61p'; curl -sL "$RAW/problems/harmonic-cubic-chebyshev-four/README.md" | nl -ba | sed -n '3p'; curl -sL https://api.datacite.org/dois/10.5281/zenodo.25039178 | jq -r '.data.attributes.created, .data.attributes.titles[0].title'; curl -sL https://zenodo.org/api/records/25039178 | head -c 400; git clone --quiet https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results.git; cd continuable-intelligence-mathematical-results; git log --format='%h %ad %s' --date=short -- problems/harmonic-cubic-chebyshev-ratio/README.md problems/harmonic-cubic-chebyshev-four/README.md

## Expected vs actual

| | |
|---|---|
| **Expected** | The ratio record should cite Zixuan He's 10 December 2026 public posting (Synapse page; DOI 10.5281/zenodo.25039178) as parallel work on the n=3 clause, replace the unconditional 'no proof found' sentence with a dated literature statement, and state that the collection's 4 December companion already proved n=3 (and n=4). |
| **Actual** | The 11 December record cites Tkachev and mentions its companion but omits He's 10 December posting and says the search found no proof of the equality. |

## Proposed fix

Add He's Synapse page and DOI to problems/harmonic-cubic-chebyshev-ratio/README.md and lean/README.md as an independent public parallel posting; date/qualify the 'no proof found' sentence and note that the 4 December harmonic-cubic-chebyshev-four record already proved n=3. Add the parallel citation to the reference list/citation data if generated.

## Acceptance criteria

- [ ] problems/harmonic-cubic-chebyshev-ratio/README.md and lean/README.md cite Zixuan He's 10 December 2026 work as parallel work on the n=3 clause.
- [ ] The 'no proof found' sentence is replaced by a dated literature statement and notes the collection's 4 December companion already proved n=3.
- [ ] The record's priority wording does not imply the 11 December standalone note was the first proof.
