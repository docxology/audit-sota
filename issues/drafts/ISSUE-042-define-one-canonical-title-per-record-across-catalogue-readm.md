---
id: ISSUE-042
title: "Define one canonical title per record across catalogue, README H1 and PDF metadata"
severity: minor
priority: P3
category: metadata
labels: ["metadata", "documentation", "bug"]
confidence: high
submit_ready: true
affected: ["README.md catalogue entries and problem README H1s", "catalogue titles != README H1 (25): tridisc-tetrablock-least-size-three, lieb-thirring-sum-three, tetrablock-parrott-four-by-four, kippenhahn-seven-irreducible-pair, g1-absolute-stability-interval, binary-rota-basis-ranks-four-five, hadwiger-matching-reduction-plane-seven, hamiltonian-cayley-p-times-two, thrackle-pattern-laws-even-eight, depolarizing-threshold-bracket, exact-query-all-gaps, mub-ten-six-parity-classes, exact-query-unbalance-eight, exact-query-unbalance-seven, exact-query-unbalance-six, qubit-ppt-no-symmetric-extension, zaremba-bound-five-powers-of-seven, b3-liminf-limsup-block-law, balanced-nyman-positive-gain, harmonic-interval-value-two, zaremba-two-seven-family, odd-coefficient-lehmer-constant, wilmshurst-column-two-excess, harmonic-valence-column-two, circulant-copositive-six-parrilo", "wilmshurst-column-two-excess", "hamiltonian-cayley-p-times-two", "exact-query-all-gaps", "note PDF metadata titles differing from catalogue titles (86-91/202 depending on normalizer; candidate audited 91)", "three-way distinct set (12-17/202; candidate audited 17)"]
source_finding_ids: ["XR-07"]
source_candidate_ids: ["FRESH-CATALOGUE-DOCS-06", "FRESH-MATH-06"]
---

## Summary

The catalogue title, record README H1 and note PDF metadata title are not kept equal: under NFKD-ASCII normalization 25/202 catalogue titles differ from the README H1 and 86-91/202 PDF metadata titles differ from the catalogue title, with 12-17 records differing in all three places. Some differences are paraphrase, but three titles omit binding hypotheses or overstate scope: wilmshurst-column-two-excess drops the n ≡ 2 (mod 4) restriction, hamiltonian-cayley-p-times-two drops the commutator-subgroup restriction, and exact-query-all-gaps has H1/PDF 'at every gap' while the proved results cover even gaps d ≥ 4 (plus separate cases).

## Impact

The README instructs readers to cite the note 'under its title', but the title differs by surface. Titles that omit binding hypotheses or overstate scope make the headline claim inaccurate as written, affecting citers and readers skimming the catalogue.

## Evidence

- `Normalized comparison over fresh clone` — Catalogue title != README H1: 25/202; catalogue != note PDF Title: 86-91/202 (87 in prior audit, 91 with candidate normalizer); H1 != PDF title: 73-83/202; three-way distinct: 12-17/202.
- `README.md:449-450 vs problems/wilmshurst-column-two-excess/README.md:1` — Catalogue title 'At least 3n + 2 zeros in Wilmshurst's quadratic column' omits the n ≡ 2 (mod 4) restriction stated in the summary and problem H1.
- `README.md:265-266 vs problems/hamiltonian-cayley-p-times-two/README.md:1` — Catalogue title 'Hamiltonian cycles on products of odd p-groups with the group of order two' omits the commutator-subgroup exponent p/order at most p^2 restriction in the summary/H1.
- `README.md:326-327 vs problems/exact-query-all-gaps/README.md:1-3` — Catalogue title says 'even Hamming-weight gaps'; problem H1/PDF says 'at every gap'; the result covers even gaps d ≥ 4 reductions, d=8 and k=2 cases, and lower bounds generally.
- `README.md:475` — 'Cite the research note by SOTA PROJECT under its title...' without defining which title is canonical.

## Reproduction

For each record compare data/catalogue.json title, README.md first '# ' heading and `pdfinfo` Title under NFKD-ASCII/punctuation normalization (×→x); inspect README lines 265-266, 326-327, 449-450 and the three problem README H1s.

## Expected vs actual

| | |
|---|---|
| **Expected** | One canonical title per record is used in catalogue/root README, record README H1, PDF metadata and citation generation; titles carry conditions that change the truth of the headline claim (n ≡ 2 mod 4; commutator restrictions; even gaps or 'towards every gap'). |
| **Actual** | Titles diverge across surfaces, and three headlines omit or overstate their scope relative to the result and summary. |

## Proposed fix

Declare a canonical title (for example the reviewed README H1/PDF visible title), regenerate catalogue/root README titles, record H1s and PDF metadata from it, and add a title-consistency check to the site build. Add 'for n ≡ 2 (mod 4)' to the Wilmshurst title, add the commutator exponent/order restriction or 'partial results' to the Hamiltonian title, and change exact-query's H1 to 'at even gaps' or 'towards every gap'. Regenerate results.js if it embeds titles.

## Acceptance criteria

- [ ] Catalogue title, README H1 and PDF metadata Title are identical under the documented normalization for all 202 records, or a documented mapping exists.
- [ ] Citation instructions refer to the canonical title.
- [ ] The three scope-sensitive titles include their binding hypotheses or explicit scope.
- [ ] Static site assets derived from catalogue titles are refreshed.

## Notes / uncertainty

Combines related audit findings. Exact counts depend on accent/punctuation normalization and ×→x folding: the prior audit reported 87 PDF-title mismatches and 17 three-way; a fresh run with a slightly different normalizer gives 86 and 12. The substantive scope findings are unaffected. Exact-query H1 also appears in ISSUE-025 (scope overstatement in summaries); coordinate edits so the H1 is changed once.
