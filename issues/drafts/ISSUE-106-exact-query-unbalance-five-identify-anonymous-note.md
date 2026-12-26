---
id: ISSUE-106
title: "exact-query-unbalance-five cites an unidentified \"anonymous note\" for its certificates and Barnum-Saks-Szegedy quotation"
severity: minor
priority: P3
category: citations
labels: ["citations", "literature"]
confidence: high
submit_ready: true
affected: ["problems/exact-query-unbalance-five/README.md:3,26,30", "problems/exact-query-unbalance-five/lean/README.md:56,60", "https://doi.org/10.5281/zenodo.23509172", "commit d4a06d49ec8641a3e308f8447216cdc5d2685bb2"]
source_finding_ids: []
source_candidate_ids: []
---

## Summary

`problems/exact-query-unbalance-five/README.md:3,26,30` and `problems/exact-query-unbalance-five/lean/README.md:56,60` repeatedly cite an "anonymous note" for the rational certificates of the triples `(8,1,6)`, `(9,1,6)` and `(9,2,7)`, for "Theorem 3", and for the Barnum-Saks-Szegedy characterization "as quoted in Lemma 1", without giving an identifier, date, or link.

The primary record for that note is the anonymous Zenodo dataset *Rational certificates for the exact quantum query complexity of nine open cases of EXACT_{k,l}^n (Ambainis-Iraids-Nagaj conjecture)*, version 1.0.0, published 20 October 2026 (created `2026-10-20T18:26:59Z`), DOI `10.5281/zenodo.23509172` (`https://doi.org/10.5281/zenodo.23509172`). The record's description lists exact rational Barnum-Saks-Szegedy SDP certificates for nine cases, including the three triples named in the main README. Identifying the note is a citation fix only: the record's own theorem statements and Lean proofs remain valid and should remain as written.

## Impact

Readers cannot verify or locate the certificates used for the `n=7` and `n=8,9` cases, the quoted Theorem 3, or Lemma 1's quotation of the Barnum-Saks-Szegedy characterization from the README or the Lean formalization notes. Citations of the record's own results are complete, so this is minor; the affected dependency claims are self-contained and do not change the proved theorem, but the provenance of the supporting certificates and quotation is incomplete.

## Evidence

- `problems/exact-query-unbalance-five/README.md:3` — "...the case $`l=n`$ follows from it by taking complements of the input, an anonymous note certifies the triples $`(8,1,6)`$, $`(9,1,6)`$ and $`(9,2,7)`$, and the gap four is treated in an earlier note of the same authors; no other infinite family with $`d=5`$ was found in a search of 26 November 2026." No identifier, date, or link is given for the note.
- `problems/exact-query-unbalance-five/README.md:26` — "For $`n=8`$, $`k=1`$, $`l=6`$, one of the triples of the anonymous note, one added one gives nine variables..." No pointer to a record.
- `problems/exact-query-unbalance-five/README.md:30` — "Cited from the literature: ... Theorem 3 of the anonymous note; and the earlier note of the same authors on the gap four..." and "Cited, not read: the semidefinite characterization of Barnum, Saks and Szegedy, of which solved kernels are the primal side, as quoted in Lemma 1 of the anonymous note." Neither mention identifies the note.
- `problems/exact-query-unbalance-five/lean/README.md:56` — "...the cases of Yao and Ye, and the nine certificates of the anonymous note."
- `problems/exact-query-unbalance-five/lean/README.md:60` — "The semidefinite characterization of exact query algorithms by Barnum, Saks and Szegedy (cited, not read; as quoted in Lemma 1 of the anonymous note) (remark \"sources\" at the end)."
- `https://doi.org/10.5281/zenodo.23509172` — Zenodo record 23509172, anonymous creator (`"creators": [{"name": "Anonymous"}]`), resource type Dataset, version `1.0.0`, publication date `2026-10-20`, created `2026-10-20T18:26:59.940069+00:00`, licence MIT, title "Rational certificates for the exact quantum query complexity of nine open cases of EXACT_{k,l}^n (Ambainis-Iraids-Nagaj conjecture)", file `exact-query-certificates/exact-query-certificates-v1.0.0.zip`.
- The record description states: "Exact rational Barnum-Saks-Szegedy SDP certificates showing that the exact quantum query complexity of EXACT_{k,l}^n (f(x)=1 iff |x| in {k,l}) equals max{n-k,l}-1 for n=7 {1,5}; n=8 {1,5},{1,6},{2,6}; n=9 {2,6},{2,7},{1,5},{1,6},{1,7}. With the lower bound of Ambainis, Iraids and Nagaj (2017) this settles these cases of their Conjecture 1 (l-k>=2), which were open after Yao and Ye (2023)." The triples `(8,1,6)`, `(9,1,6)` and `(9,2,7)` are among these cases.

## Reproduction

```sh
RAW=https://raw.githubusercontent.com/continuable-intelligence/continuable-intelligence-mathematical-results/d4a06d49ec8641a3e308f8447216cdc5d2685bb2

# All "anonymous note" occurrences in the two READMEs
curl -sL "$RAW/problems/exact-query-unbalance-five/README.md" | grep -n 'anonymous note'
curl -sL "$RAW/problems/exact-query-unbalance-five/lean/README.md" | grep -n 'anonymous note'

# Exact affected lines
curl -sL "$RAW/problems/exact-query-unbalance-five/README.md" | nl -ba | sed -n '3p;26p;30p'
curl -sL "$RAW/problems/exact-query-unbalance-five/lean/README.md" | nl -ba | sed -n '56p;60p'

# Primary record metadata
curl -sL https://zenodo.org/api/records/23509172 | jq -r '
  .metadata.title,
  .metadata.version,
  .metadata.publication_date,
  .created,
  .metadata.creators[0].name,
  .doi,
  (.metadata.description | gsub("<[^>]+>"; ""))
'
```

## Expected vs actual

| | |
|---|---|
| **Expected** | Each occurrence of "the anonymous note" in the two READMEs identifies the primary record with its title, anonymous creator, version, publication date, and DOI or URL, so readers can locate the certificates, Theorem 3, and Lemma 1. |
| **Actual** | README.md:3, :26, :30 and lean/README.md:56, :60 cite "an anonymous note" with no identifier, date, author/creator name, or link. |

## Proposed fix

Update only the two READMEs; leave all theorem statements, proofs, Lean declarations, and claims about the gap-five result unchanged.

1. `problems/exact-query-unbalance-five/README.md:3`: expand "an anonymous note certifies the triples `(8,1,6)`, `(9,1,6)` and `(9,2,7)`" into a citation of the anonymous Zenodo record with title, version 1.0.0, publication date 20 October 2026, and link `https://doi.org/10.5281/zenodo.23509172`.
2. `problems/exact-query-unbalance-five/README.md:26`: replace "the anonymous note" with the same identified citation (or a short form linked to the first footnote/reference).
3. `problems/exact-query-unbalance-five/README.md:30`: identify "Theorem 3 of the anonymous note" and "Lemma 1 of the anonymous note" as belonging to the same Zenodo record, keeping the record's anonymous attribution and the "cited, not read" qualification for Barnum, Saks and Szegedy.
4. `problems/exact-query-unbalance-five/lean/README.md:56` and `:60`: add the same title, version/date, and DOI link for "the anonymous note" and "Lemma 1 of the anonymous note", matching the main README's citation style.
5. Keep the creator as `Anonymous`; do not invent an author name. Do not alter the record's own results or the note's relation to them.

## Acceptance criteria

- [ ] README.md:3 cites the anonymous Zenodo record with title, version 1.0.0, publication date 20 October 2026 (created `2026-10-20T18:26:59Z`), and DOI `10.5281/zenodo.23509172` (or its resolver URL).
- [ ] README.md:26 identifies "the anonymous note" consistently with the citation at :3.
- [ ] README.md:30 identifies both "Theorem 3 of the anonymous note" and "Lemma 1 of the anonymous note" with the same record citation while preserving the anonymous creator attribution and the "cited, not read" qualification.
- [ ] lean/README.md:56 and :60 cite the same record with matching identifier, date, and link.
- [ ] The record's theorem statements, proofs, Lean declarations, and claims about the gap-five cases are unchanged, and no author name is invented for the anonymous creator.
