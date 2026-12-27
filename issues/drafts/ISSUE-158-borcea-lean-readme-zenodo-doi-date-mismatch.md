---
id: ISSUE-158
title: "borcea-one-variance-degree-four Lean README pins Zenodo DOI 25109671 to 11 December while that concept DOI resolves to the 24 December edition 2"
severity: minor
priority: P3
category: citations
labels: ["citations", "literature"]
confidence: high
submit_ready: true
affected:
  - "problems/borcea-one-variance-degree-four/README.md:9"
  - "problems/borcea-one-variance-degree-four/lean/README.md:98-101,138"
  - "https://zenodo.org/records/25109672"
  - "https://doi.org/10.5281/zenodo.25109671"
  - "commit d4a06d49ec8641a3e308f8447216cdc5d2685bb2"
source_finding_ids: []
source_candidate_ids: []
---

## Summary

The root README and Lean README give incompatible version metadata for the same Schubr Zenodo work. `problems/borcea-one-variance-degree-four/README.md:9` links `https://zenodo.org/records/25109672` for Schubr's Theorem 1.3. The Lean README instead cites `doi:10.5281/zenodo.25109671, dated 11 December 2026` at lines 98-99. In the live Zenodo API on 2026-12-27, `10.5281/zenodo.25109671` is the concept DOI, while the 11 December 2026 edition is record 25109672; the concept DOI currently resolves to record 25605196, whose publication date is 24 December 2026 and whose version is 2. Thus the Lean README pairs a concept/current-version identifier with the earlier version's date and differs from the root README's version-specific link.

The mathematical theorem citation and the record's Lean statements are unaffected; this is a version-pinning/date-provenance defect for the Schubr comparison.

## Impact

A reader following the Lean README's DOI gets the later 24 December edition 2 rather than the 11 December version dated in the same sentence, while the root README links the 11 December record directly. This makes priority/overlap dates ambiguous for the Schubr comparison.

## Evidence

- `problems/borcea-one-variance-degree-four/README.md:9` — “[Schubr, Theorem 1.3](https://zenodo.org/records/25109672) proves a stronger quartic bound using the circular deviation.”
- `problems/borcea-one-variance-degree-four/lean/README.md:98-99` — “(P1) S. Schubr, "Borcea's mean-deviation conjecture for quartic polynomials and for polynomials with three distinct zeros", Zenodo, doi:10.5281/zenodo.25109671, dated 11 December 2026:”
- Zenodo API `https://zenodo.org/api/records/25109672`: record 25109672, metadata publication date `2026-12-11`, DOI `10.5281/zenodo.25109672`, concept record `25109671`.
- Zenodo API `https://zenodo.org/api/records/25109671` and `https://zenodo.org/records/25109671` (2026-12-27): concept DOI `10.5281/zenodo.25109671` resolves to record `25605196`, version `2`, publication date `2026-12-24`.

## Reproduction

```sh
curl -sS https://zenodo.org/api/records/25109671 | jq '{id,conceptrecid,doi,publication_date:.metadata.publication_date,version:.metadata.version}'
curl -sS https://zenodo.org/api/records/25109672 | jq '{id,conceptrecid,doi,publication_date:.metadata.publication_date,version:.metadata.version}'
git clone https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results.git
cd continuable-intelligence-mathematical-results
git checkout d4a06d49ec8641a3e308f8447216cdc5d2685bb2
nl -ba problems/borcea-one-variance-degree-four/README.md | sed -n '9p'
nl -ba problems/borcea-one-variance-degree-four/lean/README.md | sed -n '98,99p'
```

## Expected vs actual

| | |
|---|---|
| **Expected** | The Lean README cites either the version-specific 11 December record/DOI `10.5281/zenodo.25109672` (matching the root README) or states explicitly that it cites the concept DOI/current 24 December edition 2, with both dates distinguished. |
| **Actual** | The Lean README cites `10.5281/zenodo.25109671` as “dated 11 December 2026,” while that concept DOI resolves to the 24 December edition 2 and the 11 December version is record/DOI `25109672`. |

## Proposed fix

In `problems/borcea-one-variance-degree-four/lean/README.md:98-101`, cite the version-specific DOI `10.5281/zenodo.25109672` for the 11 December 2026 edition used by the root README (and optionally note the concept DOI plus the 24 December edition 2 separately). Keep the mathematical attribution, theorem statement, and Lean source unchanged. Update line 138 only if it repeats the version citation.

## Acceptance criteria

- [ ] The Lean README's Schubr citation names the 11 December 2026 edition using the matching version-specific DOI/record (or explicitly distinguishes the concept DOI and the later edition 2 with both dates).
- [ ] Root and Lean README version metadata no longer conflict.
- [ ] No theorem, proof, or Lean source is changed.

## Notes / uncertainty

Zenodo API metadata was read live on 2026-12-27. The root README already uses the correct 11 December record link; the issue is the Lean README's date/DOI pairing. This is a provenance/citation defect, not a claim about the mathematical content of either edition.
