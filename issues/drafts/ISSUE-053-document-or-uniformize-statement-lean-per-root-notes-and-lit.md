---
id: ISSUE-053
title: "Document or uniformize Statement.lean, per-root notes and literature sections across Lean projects"
severity: minor
priority: P3
category: verification
labels: ["documentation", "verification"]
confidence: medium
submit_ready: true
affected: ["45 records with no Statement.lean (44 records whose root README omits cache get plus unitary-evolution-dilations); full ids in data/statement_faithfulness.json and candidate affected", "problems/g1-stability-and-zames-falb/lean/G1Odd (no local README.md; see ISSUE-040)", "problems/g1-stability-and-zames-falb/lean/G1Window (no local README.md; see ISSUE-040)", "13 lean READMEs with no literature/outside wording: qubit-mub-blocks, lieb-thirring-sum-three, pair-mortality-rational-parameters, harmonic-valence-quadratic-pencils, mub-ten-six-parity-classes, thrackle-pattern-laws-even-eight, root-lines-grothendieck, tree-slides-not-quadratic, sector-two-by-two-constant, spider-path-covers, binary-rota-basis-ranks-four-five, exact-query-all-gaps, sector-three-by-three-excess", "5 lean READMEs also lacking any cited/arXiv mention: binary-rota-basis-ranks-four-five, harmonic-valence-quadratic-pencils, mub-ten-six-parity-classes, pair-mortality-rational-parameters, thrackle-pattern-laws-even-eight"]
source_finding_ids: ["SF-06"]
source_candidate_ids: ["FRESH-CATALOGUE-DOCS-13"]
---

## Summary

Formalization entry points and notes are non-uniform across the 210 Lake roots. 45 of the 202 records have no file named `Statement.lean` (the 44 records whose root README omits `lake exe cache get`, plus unitary-evolution-dilations); the other 157 records contain 192 `Statement.lean` files. All 202 records do have `lean/README.md`, but the multi-root projects G1Odd and G1Window in g1-stability-and-zames-falb have no local `README.md`, and 13 `lean/README.md` files contain no literature or outside-Lean discussion (5 also lack any cited/arXiv mention), despite the root README claim that each project's notes identify arguments supplied in the paper or taken from the literature.

## Impact

Readers and verifiers cannot assume a `Statement.lean` entry point or per-root notes, and the root README overstates the uniformity and literature coverage of the notes. There are no broken links; this is a convention and documentation consistency issue.

## Evidence

- Record walk over `problems/**` at d4a06d4: 45 of 202 records have no `Statement.lean` (44 records whose root README omits `cache get` plus unitary-evolution-dilations); 157 records contain 192 `Statement.lean` files; none of the 45 READMEs mentions `Statement.lean`.
- `problems/g1-stability-and-zames-falb/lean/G1Odd` and `problems/g1-stability-and-zames-falb/lean/G1Window` contain no local `README.md`; the parent `lean/README.md` mentions both roots.
- `README.md:460` at d4a06d4 — 'Each project's formalization notes map the mathematical claims to Lean declarations and identify arguments supplied in the paper or taken from the literature.'
- `grep -Li 'literature\|outside' problems/*/lean/README.md` — 13 files: binary-rota-basis-ranks-four-five, exact-query-all-gaps, harmonic-valence-quadratic-pencils, lieb-thirring-sum-three, mub-ten-six-parity-classes, pair-mortality-rational-parameters, qubit-mub-blocks, root-lines-grothendieck, sector-three-by-three-excess, sector-two-by-two-constant, spider-path-covers, thrackle-pattern-laws-even-eight, tree-slides-not-quadratic.
- `grep -Li 'literature\|outside\|cited\|arxiv' problems/*/lean/README.md` — 5 files: binary-rota-basis-ranks-four-five, harmonic-valence-quadratic-pencils, mub-ten-six-parity-classes, pair-mortality-rational-parameters, thrackle-pattern-laws-even-eight.

## Reproduction

git clone https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results.git
cd continuable-intelligence-mathematical-results && git checkout d4a06d49ec8641a3e308f8447216cdc5d2685bb2
find problems -name 'Statement.lean' | wc -l
python3 - <<'PY'
from pathlib import Path
ps = [p for p in Path('problems').iterdir() if p.is_dir()]
print(len(ps), 'records;', sum(1 for p in ps if not list(p.rglob('Statement.lean'))), 'without Statement.lean')
print('root READMEs without cache get:', sum(1 for p in ps if 'cache get' not in (p / 'README.md').read_text()))
PY
grep -Li 'literature\|outside' problems/*/lean/README.md
grep -Li 'literature\|outside\|cited\|arxiv' problems/*/lean/README.md
for d in problems/g1-stability-and-zames-falb/lean/G1Odd problems/g1-stability-and-zames-falb/lean/G1Window; do test -f "$d/README.md" || echo "missing $d/README.md"; done
sed -n '460p' README.md

## Expected vs actual

| | |
|---|---|
| **Expected** | The root README describes the tolerated Lean layouts (direct declarations without Statement.lean; package-level notes covering multiple roots), or the projects are made uniform; each lean README identifies source/literature arguments as claimed. |
| **Actual** | Readers cannot assume a Statement.lean entry point or per-root notes; 13 lean notes do not name literature or outside-Lean arguments as the root README states (5 do not mention cited/arXiv either); G1Odd and G1Window have no local README. |

## Proposed fix

Document the accepted Lean layouts and where per-root notes live (including G1Odd and G1Window), add an 'Outside Lean/literature' paragraph to the 13 lean READMEs (or at least the 5 with no citations), or soften the root README claim at line 460. Optionally add Statement.lean proxies for the 45 direct-declaration records.

## Acceptance criteria

- [ ] Root README describes the actual Statement.lean and per-root notes layout.
- [ ] Each of the 13 (or documented subset) lean READMEs identifies source/literature arguments or the README claim is amended.
- [ ] The multi-root G1Odd/G1Window notes location is explicit.

## Notes / uncertainty

Absence of `Statement.lean` is a convention choice, not a proof gap; the minimal issue is the undocumented non-uniformity and the root README's claim about every project's notes. All counts above are reproducible with the commands; the 45 records without `Statement.lean` are the 44 root READMEs missing `cache get` plus unitary-evolution-dilations.
