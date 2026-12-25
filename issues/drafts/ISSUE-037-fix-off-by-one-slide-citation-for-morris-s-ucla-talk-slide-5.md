---
id: ISSUE-037
title: "Fix off-by-one slide citation for Morris's UCLA talk (slide 5, not 6)"
severity: minor
priority: P3
category: citations
labels: ["documentation", "citations"]
confidence: high
submit_ready: true
affected: ["problems/witte-pgroup-hamiltonian/README.md:23", "problems/hamiltonian-cayley-p-times-two/README.md:3", "https://deductivepress.ca/dmorris/talks/HamCyc-Easy-UCLA-2-2015.pdf"]
source_finding_ids: []
source_candidate_ids: ["FRESH-CITATIONS-06"]
---

## Summary

Two READMEs cite 'slide 6' of D. W. Morris's UCLA 2015 talk for the open problem 'Find ham cycle when r = 2 (and |P₂| = Z₂)', but that slide is slide 5 of 18. Slide 6 of the deck is the separate 'G almost abelian' problem.

## Impact

Readers following the slide citation land on a different open problem, making the source locator inaccurate.

## Evidence

- `problems/witte-pgroup-hamiltonian/README.md:23` — Cites 'slides, UCLA 2015, slide 6' for the r=2 open problem.
- `problems/hamiltonian-cayley-p-times-two/README.md:3` — Cites 'UCLA, February 2015, slide 6' for the r=2 open problem.
- `pdftotext of https://deductivepress.ca/dmorris/talks/HamCyc-Easy-UCLA-2-2015.pdf` — 18-slide deck; the slide containing 'Open Problem | Find ham cycle when r = 2 | (and |P2| = Z2)' has footer '5 / 18'; the next slide ('Find a ham cycle in Cay(G; S) if G is almost abelian') has footer '6 / 18'.

## Reproduction

curl -sSL the talk PDF; pdftotext; locate 'Find ham cycle when r = 2' and read the slide footer.

## Expected vs actual

| | |
|---|---|
| **Expected** | The slide number cited matches the deck page containing the quoted open problem (slide 5). |
| **Actual** | Both READMEs say slide 6. |

## Proposed fix

Change 'slide 6' to 'slide 5' in the two READMEs and update any site-generated snippet if regenerated.

## Acceptance criteria

- [ ] Both READMEs cite slide 5 for the r=2 open problem.

## Notes / uncertainty

The quoted problem text is verbatim apart from unicode subscript substitutions. The same deck's almost-abelian problem is on slide 6.
