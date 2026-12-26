---
id: ISSUE-087
title: "State on the site and in citations that the research notes are not peer reviewed"
severity: minor
priority: P3
category: site
labels: ["documentation", "metadata", "site", "citation"]
confidence: high
submit_ready: true
affected: ["https://sotaresearch.org/about.html:37,69", "https://sotaresearch.org/catalogue.html:7", "https://sotaresearch.org/assets/publication.js:77-85"]
source_finding_ids: ["SE-10"]
source_candidate_ids: ["W2-MATH-07"]
---

## Summary

The site calls each PDF a research paper and invites readers to 'Cite the paper', and citation output produces @misc entries, but About, catalogue and publication.js nowhere state that the notes are preprints/research notes and not peer reviewed. Red-team finding SE-10 was downgraded to low severity but retained the recommendation to add a not-peer-reviewed statement.

## Impact

Readers and citers may infer journal peer review from 'research paper'/'Cite the paper' wording; adding the standard preprint caveat clarifies status without changing the mathematics.

## Evidence

- `https://sotaresearch.org/about.html:37` — Each entry includes a guide to the problem, a research paper and a proof you can check in Lean.
- `https://sotaresearch.org/about.html:69` — Cite the paper by SOTA PROJECT under its title and include the Git commit you checked.
- `https://sotaresearch.org/catalogue.html:7` — meta description: Explore mathematical results from SOTA RESEARCH, with research papers, guides and Lean proofs for each result.
- `https://sotaresearch.org/assets/publication.js:77-85` — citation ref and BibTeX @misc entries; no peer-review status statement.
- `grep over site pages/scripts` — 0 matches for peer.review|preprint|not peer in about.html, catalogue.html, publication.js, catalogue.js.

## Reproduction

curl -s https://sotaresearch.org/about.html | sed -n '37p;69p'
curl -s https://sotaresearch.org/catalogue.html | sed -n '7p'
curl -s https://sotaresearch.org/assets/publication.js | sed -n '77,86p'
curl -s https://sotaresearch.org/about.html https://sotaresearch.org/catalogue.html https://sotaresearch.org/assets/publication.js | grep -niE 'peer.review|preprint|not peer'

## Expected vs actual

| | |
|---|---|
| **Expected** | About/citation copy and BibTeX/JSON-LD clearly state the notes are research notes/preprints and not peer reviewed; @misc remains. |
| **Actual** | No peer-review status statement; pages call the notes research papers/papers. |

## Proposed fix

Add a short 'Research notes are not peer reviewed' line to About and the Cite panel, and include a preprint/not-peer-reviewed note in the citation/BibTeX output; keep @misc and avoid implying journal publication.

## Acceptance criteria

- [ ] About and citation UI state the notes are not peer reviewed.
- [ ] Citation output includes the status.
- [ ] No journal/venue/peer-review claim is added.
