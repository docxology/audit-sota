---
id: ISSUE-037
title: "Withdrawn: Morris UCLA talk open-problem citation to slide 6 is correct"
severity: minor
priority: P3
category: citations
labels: ["documentation", "citations"]
confidence: high
submit_ready: false
affected: ["problems/witte-pgroup-hamiltonian/README.md:23", "problems/hamiltonian-cayley-p-times-two/README.md:3", "https://deductivepress.ca/dmorris/talks/HamCyc-Easy-UCLA-2-2015.pdf"]
source_finding_ids: []
source_candidate_ids: ["FRESH-CITATIONS-06"]
---

## Summary

This draft is withdrawn. The two READMEs cite slide 6 of D. W. Morris's UCLA 2015 talk for the open problem "Find ham cycle when r = 2 (and |P₂| = Z₂)", and slide 6 is the correct slide. An earlier audit reading of the 6-up PDF layout mistook slide 5 for the problem slide.

## Impact

None. The current README citations are accurate; no public correction is needed.

## Evidence

- `problems/witte-pgroup-hamiltonian/README.md:23` — cites "slides, UCLA 2015, slide 6" for the r=2 open problem.
- `problems/hamiltonian-cayley-p-times-two/README.md:3` — cites "UCLA, February 2015, slide 6" for the r=2 open problem.
- `pdftotext -bbox` of https://deductivepress.ca/dmorris/talks/HamCyc-Easy-UCLA-2-2015.pdf — the Open Problem block "Find ham cycle when r = 2 (and |P₂| = Z₂)" is in the right column of page 1 at x≈313-538, y≈667-687; its footer at x≈578, y≈751 reads "6 / 18".
- The left-column slide 5 footer at x≈290, y≈751 reads "5 / 18" and contains the dihedral-groups statement, not the r=2 open problem.

## Reproduction

curl -sSL https://deductivepress.ca/dmorris/talks/HamCyc-Easy-UCLA-2-2015.pdf -o /tmp/morris.pdf
pdftotext -f 1 -l 1 -bbox /tmp/morris.pdf /tmp/morris.xml
grep -n 'Find\|6 / 18\|5 / 18' /tmp/morris.xml

## Expected vs actual

| | |
|---|---|
| **Expected** | The cited slide number matches the slide containing the quoted open problem, and the READMEs cite slide 6. |
| **Actual** | Both READMEs cite slide 6; the PDF's Open Problem slide is slide 6 of 18. The draft is therefore withdrawn. |

## Proposed fix

No repository change. Keep the existing slide-6 citations.

## Acceptance criteria

- [x] Both READMEs retain the slide-6 citation for the r=2 open problem.
- [x] No false off-by-one issue is submitted.

## Notes / uncertainty

Withdrawn false positive recorded 2026-12-26 after coordinate-level PDF verification.
