---
id: ISSUE-120
title: "exact-query-unbalance-four, -six, -seven, and -eight omit the Zenodo DOI for the anonymous certificate note"
severity: minor
priority: P3
category: citations
labels: ["citations", "literature"]
confidence: high
submit_ready: true
affected:
  - "problems/exact-query-unbalance-four/README.md:3,30"
  - "problems/exact-query-unbalance-four/lean/README.md:53,55"
  - "problems/exact-query-unbalance-six/README.md:3,26,30"
  - "problems/exact-query-unbalance-six/lean/README.md:61"
  - "problems/exact-query-unbalance-seven/README.md:3,30"
  - "problems/exact-query-unbalance-seven/lean/README.md:61"
  - "problems/exact-query-unbalance-eight/README.md:3,30"
  - "problems/exact-query-unbalance-eight/lean/README.md:60"
  - "https://doi.org/10.5281/zenodo.23509172"
  - "commit d4a06d49ec8641a3e308f8447216cdc5d2685bb2"
source_finding_ids: []
source_candidate_ids: []
---

## Summary

Four related records (`exact-query-unbalance-four`, `-six`, `-seven`, and `-eight`) cite an "anonymous note" for exact quantum query complexity certificates without identifying it in their main READMEs. The gap-four record omits the identifier from both its main and Lean READMEs. The gap-six, gap-seven, and gap-eight Lean READMEs already identify the note as "Zenodo 10.5281/zenodo.23509172" at lines 61, 61, and 60 respectively, but their main READMEs do not.

The primary record is the anonymous Zenodo dataset *Rational certificates for the exact quantum query complexity of nine open cases of EXACT_{k,l}^n (Ambainis-Iraids-Nagaj conjecture)*, version `1.0.0`, published 2026-10-20 (created `2026-10-20T18:26:59.940069+00:00`), DOI `10.5281/zenodo.23509172` (`https://doi.org/10.5281/zenodo.23509172`). The Zenodo record identifies the creator as `Anonymous`. Its description lists the nine certified cases: `n=7 {1,5}`; `n=8 {1,5},{1,6},{2,6}`; and `n=9 {2,6},{2,7},{1,5},{1,6},{1,7}`. This is an attribution and citation-consistency fix only: the records' theorem statements and Lean proofs remain valid.

## Impact

Readers of the four main READMEs cannot locate the nine rational certificates or the quoted Lemma 1 of the anonymous note, and the gap-four record gives no identifier in either README. The gap-six, gap-seven, and gap-eight main READMEs are also inconsistent with their own Lean notes, which already provide the Zenodo DOI. All four records' own results are unaffected, so this is minor, but the provenance of the supporting certificates and quotation is incomplete or inconsistent.

## Evidence

- `problems/exact-query-unbalance-four/README.md:3` — "... and an anonymous note gives rational certificates for nine triples with $`n\\le9`$; no other infinite family with $`d\\ge4`$ was found in a search of 24 November 2026." No identifier, date, or link.
- `problems/exact-query-unbalance-four/README.md:30` — "Cited from the literature: ... the nine certificates of the anonymous note. ... Cited, not read: the semidefinite characterization of exact query algorithms by Barnum, Saks and Szegedy, of which solved kernels are the primal side, as quoted in Lemma 1 of the anonymous note." Neither reference identifies the note.
- `problems/exact-query-unbalance-four/lean/README.md:53` — "  bound for `d ≥ 4`, the cases of Yao and Ye, and the nine certificates of the anonymous note." No DOI.
- `problems/exact-query-unbalance-four/lean/README.md:55` — "  in Lemma 1 of the anonymous note) (remark \"sources\" at the end)." No DOI.
- `problems/exact-query-unbalance-six/README.md:3` — "... an anonymous note certifies nine triples with $`n\\le9`$, of which $`(9,\\{1,7\\})`$ has $`d=6`$; the gaps four and five, for all $`n`$ and $`k`$, are proved in earlier notes of the same authors." No DOI.
- `problems/exact-query-unbalance-six/README.md:26` — "For $`n=9`$, $`k=1`$, $`l=7`$, the triple of the anonymous note, ..." No identifier.
- `problems/exact-query-unbalance-six/README.md:30` — "... the nine triples of the anonymous note; ... as quoted in Lemma 1 of the anonymous note." No DOI in the main README.
- `problems/exact-query-unbalance-six/lean/README.md:61` — "  `k = 1`, `l = n - 1`); the nine triples of the anonymous note (Zenodo 10.5281/zenodo.23509172), of which" — the Lean README already gives the DOI.
- `problems/exact-query-unbalance-seven/README.md:3` — "... an anonymous note certifies nine triples with $`n\\le9`$, with gaps four, five and six; the gaps four, five and six, for all $`n`$ and $`k`$, are proved in earlier notes of the same authors." No DOI.
- `problems/exact-query-unbalance-seven/README.md:30` — "... the nine triples of the anonymous note; ... as quoted in Lemma 1 of the anonymous note." No DOI in the main README.
- `problems/exact-query-unbalance-seven/lean/README.md:61` — "  `k = 1`, `l = n - 1`); the nine triples of the anonymous note (Zenodo 10.5281/zenodo.23509172), whose" — the Lean README already gives the DOI.
- `problems/exact-query-unbalance-eight/README.md:3` — "... an anonymous note certifies nine triples with $`n\\le9`$, with gaps four, five and six; the gaps four, five, six and seven, for all $`n`$ and $`k`$, are proved in earlier notes of the same authors." No DOI.
- `problems/exact-query-unbalance-eight/README.md:30` — "... the nine triples of the anonymous note; ... as quoted in Lemma 1 of the anonymous note." No DOI in the main README.
- `problems/exact-query-unbalance-eight/lean/README.md:60` — "  `k = 1`, `l = n - 1`); the nine triples of the anonymous note (Zenodo 10.5281/zenodo.23509172), whose" — the Lean README already gives the DOI.
- `https://zenodo.org/api/records/23509172` — title "Rational certificates for the exact quantum query complexity of nine open cases of EXACT_{k,l}^n (Ambainis-Iraids-Nagaj conjecture)", creator "Anonymous", version `1.0.0`, publication date `2026-10-20`, created `2026-10-20T18:26:59.940069+00:00`, DOI `10.5281/zenodo.23509172`. Description lists certificates for `n=7 {1,5}`; `n=8 {1,5},{1,6},{2,6}`; `n=9 {2,6},{2,7},{1,5},{1,6},{1,7}`.

## Reproduction

```sh
git clone https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results.git
cd continuable-intelligence-mathematical-results
git checkout d4a06d49ec8641a3e308f8447216cdc5d2685bb2

# Exact target lines across all four records
nl -ba problems/exact-query-unbalance-four/README.md | sed -n '3p;30p'
nl -ba problems/exact-query-unbalance-four/lean/README.md | sed -n '53p;55p'
nl -ba problems/exact-query-unbalance-six/README.md | sed -n '3p;26p;30p'
nl -ba problems/exact-query-unbalance-six/lean/README.md | sed -n '61p'
nl -ba problems/exact-query-unbalance-seven/README.md | sed -n '3p;30p'
nl -ba problems/exact-query-unbalance-seven/lean/README.md | sed -n '61p'
nl -ba problems/exact-query-unbalance-eight/README.md | sed -n '3p;30p'
nl -ba problems/exact-query-unbalance-eight/lean/README.md | sed -n '60p'

# Show all anonymous-note and DOI occurrences in the four records
for k in four six seven eight; do
  echo "== $k README =="
  grep -n 'anonymous note\|23509172' "problems/exact-query-unbalance-$k/README.md"
  echo "== $k lean/README =="
  grep -n 'anonymous note\|23509172' "problems/exact-query-unbalance-$k/lean/README.md"
done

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
| **Expected** | Each of the four main READMEs identifies "the anonymous note" with the Zenodo dataset title, anonymous creator, version `1.0.0`, publication date 20 October 2026, and DOI `10.5281/zenodo.23509172` (or its resolver URL). The gap-four Lean README also identifies the note consistently; the gap-six, gap-seven, and gap-eight Lean READMEs remain consistent with their main READMEs. |
| **Actual** | The gap-four record omits the title and DOI from both `README.md:3,30` and `lean/README.md:53,55`; the gap-six, gap-seven, and gap-eight main READMEs omit the title and DOI at the listed lines, while their Lean READMEs already contain `(Zenodo 10.5281/zenodo.23509172)`. |

## Proposed fix

1. In `problems/exact-query-unbalance-four/README.md:3` and `:30`, and in `problems/exact-query-unbalance-four/lean/README.md:53,55`, identify "the anonymous note" with its full title, anonymous creator, version `1.0.0`, publication date 20 October 2026, and DOI link `https://doi.org/10.5281/zenodo.23509172`. Preserve the "cited, not read" qualification for the Barnum–Saks–Szegedy quotation.
2. In `problems/exact-query-unbalance-six/README.md:3,26,30`, `problems/exact-query-unbalance-seven/README.md:3,30`, and `problems/exact-query-unbalance-eight/README.md:3,30`, add the same short citation or a link to the DOI at first mention, and use it consistently at the example/certificate references and in the formal-verification citations. Match the existing Lean README wording `(Zenodo 10.5281/zenodo.23509172)` or provide the equivalent DOI link.
3. Keep the creator as `Anonymous`; do not invent an author name. Do not alter any theorem statement, proof, Lean declaration, or claim about the record's own results.
4. Prefer one uniform citation form across all four records and their Lean READMEs, while preserving each record's gap-specific list of certified cases.

## Acceptance criteria

- [ ] `problems/exact-query-unbalance-four/README.md:3,30` cites the anonymous Zenodo dataset with title, version `1.0.0`, publication date 20 October 2026, and DOI `10.5281/zenodo.23509172` (or resolver URL).
- [ ] `problems/exact-query-unbalance-four/lean/README.md:53,55` identifies the same record and preserves the "cited, not read" qualification.
- [ ] `problems/exact-query-unbalance-six/README.md:3,26,30`, `problems/exact-query-unbalance-seven/README.md:3,30`, and `problems/exact-query-unbalance-eight/README.md:3,30` identify the note with the same DOI, consistent with their Lean READMEs at lines 61, 61, and 60 respectively.
- [ ] The creator remains `Anonymous`; no author name is invented.
- [ ] All theorem statements, proofs, Lean declarations, and claims about the records' own results are unchanged.
