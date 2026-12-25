---
id: ISSUE-053
title: "Document or uniformize Statement.lean, per-root notes and literature sections across Lean projects"
severity: minor
priority: P3
category: verification
labels: ["documentation", "verification"]
confidence: medium
submit_ready: false
affected: ["45 records with no Statement.lean (44 records whose root README omits cache get plus unitary-evolution-dilations); full ids in data/statement_faithfulness.json and candidate affected", "problems/g1-stability-and-zames-falb/lean/G1Odd (no local README.md; see ISSUE-040)", "problems/g1-stability-and-zames-falb/lean/G1Window (no local README.md; see ISSUE-040)", "13 lean READMEs with no literature/outside wording: qubit-mub-blocks, lieb-thirring-sum-three, pair-mortality-rational-parameters, harmonic-valence-quadratic-pencils, mub-ten-six-parity-classes, thrackle-pattern-laws-even-eight, root-lines-grothendieck, tree-slides-not-quadratic, sector-two-by-two-constant, spider-path-covers, binary-rota-basis-ranks-four-five, exact-query-all-gaps, sector-three-by-three-excess", "5 lean READMEs also lacking any cited/arXiv mention: binary-rota-basis-ranks-four-five, harmonic-valence-quadratic-pencils, mub-ten-six-parity-classes, pair-mortality-rational-parameters, thrackle-pattern-laws-even-eight"]
source_finding_ids: ["SF-06"]
source_candidate_ids: ["FRESH-CATALOGUE-DOCS-13"]
---

## Summary

Formalization entry points and notes are non-uniform across the 210 Lake roots. 45 of the 202 records have no file named Statement.lean (the 44 records whose root README omits cache get plus unitary-evolution-dilations); the other 157 records contain 192 Statement.lean files. All 202 records do have lean/README.md, but the multi-root projects G1Odd and G1Window in g1-stability-and-zames-falb have no local README (also tracked in ISSUE-040), and 13 lean/README.md files contain no literature or outside-Lean discussion (5 also lack any cited/arXiv mention), despite the root README claim that each project's notes identify literature-supplied arguments.

## Impact

Readers and verifiers cannot assume a Statement.lean entry point or per-root notes, and the root README overstates uniformity of literature notes. There are no broken links; this is a convention and documentation consistency issue.

## Evidence

- Record walk over problems/** for Statement.lean -> 45 of 202 records have none (44 cache-get records + unitary-evolution-dilations); 157 records contain 192 Statement.lean files; none of the 45 READMEs references Statement.lean (0 hits).
- problems/g1-stability-and-zames-falb/lean -> G1Odd and G1Window contain no local README.md; parent lean/README.md mentions both roots (also ISSUE-040).
- README.md:460 -> 'Each project's formalization notes map the mathematical claims to Lean declarations and identify arguments supplied in the paper or taken from the literature.'
- grep -Li 'literature\|outside' problems/*/lean/README.md (case-insensitive) -> 13 lean READMEs; adding cited/arxiv leaves 5: binary-rota-basis-ranks-four-five, harmonic-valence-quadratic-pencils, mub-ten-six-parity-classes, pair-mortality-rational-parameters, thrackle-pattern-laws-even-eight. Note the candidate's 6-name list is not reproducible by one grep: exact-query-all-gaps, qubit-mub-blocks and spider-path-covers cite arXiv.
- all 202 problems/<id>/lean/README.md exist; 40 internal links resolve and all Lean anchors are in range.

## Reproduction

cd /Volumes/GitVault/Local/tmp/sota-live && find problems -name 'Statement.lean' | wc -l && python3 -c "from pathlib import Path; ps=[p for p in Path('problems').iterdir() if p.is_dir()]; print(len(ps), sum(1 for p in ps if not list(p.rglob('Statement.lean'))))" && grep -Li 'literature\|outside' problems/*/lean/README.md && grep -Li 'literature\|outside\|cited\|arxiv' problems/*/lean/README.md

## Expected vs actual

| | |
|---|---|
| **Expected** | The root README describes the tolerated Lean layouts (direct declarations without Statement.lean; package-level notes covering multiple roots), or the projects are made uniform; each lean README identifies source/literature arguments as claimed. |
| **Actual** | Readers cannot assume a Statement.lean entry point or per-root notes; 13 lean notes do not name literature/outside arguments as the root README states (5 do not mention cited/arXiv either). |

## Proposed fix

Document the accepted Lean layouts and where per-root notes live (including G1Odd/G1Window, referencing ISSUE-040), add an 'Outside Lean/literature' paragraph to the 13 lean READMEs (or at least the 5 with no citations), or soften the root README claim. Optionally add Statement.lean proxies for the 45 direct-declaration records.

## Acceptance criteria

- [ ] Root README describes the actual Statement.lean and per-root notes layout.
- [ ] Each of the 13 (or documented subset) lean READMEs identifies source/literature arguments or the README claim is amended.
- [ ] The multi-root G1Odd/G1Window notes location is explicit (coordinated with ISSUE-040).

## Notes / uncertainty

No broken links or missing package-level notes. submit_ready=false because treating absence of Statement.lean as a defect is a convention choice; counts are reproducible except the corrected literature list. Overlaps ISSUE-040 (G1 READMEs) and ISSUE-026 (thrackle Statement) at the record level. The 45-record list is enumerated in ISSUE-053 and data/statement_faithfulness.json.
