---
id: ISSUE-130
title: "foguel-hankel-car-bound says the formulation is ours and Ricard 2002 is unread despite its explicit weighted-Hankel bound"
severity: medium
priority: P2
category: attribution
labels: ["attribution", "literature"]
confidence: high
submit_ready: true
affected:
  - "problems/foguel-hankel-car-bound/README.md:3,34"
  - "problems/foguel-hankel-car-bound/lean/README.md:25,30,40"
  - "https://doi.org/10.1006/jfan.2001.3899"
  - "commit d4a06d49ec8641a3e308f8447216cdc5d2685bb2"
source_finding_ids: []
source_candidate_ids: []
---

## Summary

The record `problems/foguel-hankel-car-bound/README.md:3` opens with "We prove a precise form, stated by us, of explicit similarity constants for the Foguel–Hankel operators ... of Davidson and Paulsen", and says "We found no explicit constant for the sufficiency in the sources we read (search of 24 November 2026); Ricard's paper of 2002 was not among them, and his theorem is cited, not read, as stated by Chalmoukis and Stylogiannis." Line 34 repeats that "the formulation for this class is ours, and the record of the search." The formalization notes make the same claims at `problems/foguel-hankel-car-bound/lean/README.md:25` ("the formulation for this class is ours"), `:30` ("after Ricard 2002, not read") and `:40` ("whether Ricard 2002 has this is undetermined (unread)").

Éric Ricard's *On a Question of Davidson and Paulsen*, Journal of Functional Analysis 192 (2002), 283–294, DOI `10.1006/jfan.2001.3899`, predates the record by more than two decades. Its Proposition 1 gives an explicit weighted-Hankel bound with constant `B₂^(1/2)`, and the following remark extends the result to `ℓ²`-contractive families. In the record's notation `B² = Σ(k+1)²|α_k|²` is the same quantity as Ricard's `B₂`, so Ricard's `B₂^(1/2)` is `B` in the record's notation. The record's theorem and formalization remain valid, but its literature status, unread/Ricard statements and novelty formulation require qualification.

## Impact

Readers are told that the formulation for this class is the record's and that no explicit constant for the sufficiency was found in the sources read, while Ricard's 2002 paper already gives an explicit weighted-Hankel bound `B₂^(1/2)` and its `ℓ²`-contractive extension. The record also records Ricard's theorem as "cited, not read" and says it is "undetermined (unread)" whether Ricard has the `ℓ²`-contractive formulation. This is an attribution and literature-status defect: it can mislead readers and citers about priority and provenance of the explicit bound and formulation. The record's own theorem, constants `2B+√(1+4B²)` and `B/2`, and Lean proofs are not asserted to be wrong.

## Evidence

- `problems/foguel-hankel-car-bound/README.md:3` — "We prove a precise form, stated by us, of explicit similarity constants for the Foguel–Hankel operators ... of Davidson and Paulsen: if $`\|\sum b_kC_k\|\le\|b\|_2`$ and $`B^2=\sum(k+1)^2|\alpha_k|^2`$ is finite, then $`R`$ is similar to a contraction with constant at most $`2B+\sqrt{1+4B^2}`$, and for finitely many matrices with the canonical anticommutation relations every such similarity costs at least $`B/2`$." Later on line 3: "We found no explicit constant for the sufficiency in the sources we read (search of 24 November 2026); Ricard's paper of 2002 was not among them, and his theorem is cited, not read, as stated by Chalmoukis and Stylogiannis."
- `problems/foguel-hankel-car-bound/README.md:34` — "Cited, not read: Bourgain's factorization lemma, as stated by Davidson and Paulsen, p. 163, and Ricard's theorem, as stated by Chalmoukis and Stylogiannis. ... Our reading of the sources: that their $`B`$ is the square of ours, that the criterion for the infinite CAR family is known, that the formulation for this class is ours, and the record of the search."
- `problems/foguel-hankel-car-bound/lean/README.md:25` — "the next question, and the formulation for this class is ours. Known, for the infinite CAR family: for infinite `B` the"
- `problems/foguel-hankel-car-bound/lean/README.md:30` — "arXiv:1302.0546, after Ricard 2002, not read; also Clouâtre, arXiv:1302.6170, Theorem 6.1, and Badea,"
- `problems/foguel-hankel-car-bound/lean/README.md:40` — "`gamma_le` and `exists_gamma` are stated for the families with `‖∑ b_k C_k‖ ≤ ‖b‖₂`, not for maps `T`; whether Ricard 2002 has this is undetermined (unread)."
- `https://doi.org/10.1006/jfan.2001.3899` — É. Ricard, "On a Question of Davidson and Paulsen", *Journal of Functional Analysis* **192** (2002), 283–294, DOI `10.1006/jfan.2001.3899` (2002; ScienceDirect PII `S0022123601938996`). Proposition 1 gives the explicit weighted-Hankel bound with constant `B₂^(1/2)`, and the following remark extends it to `ℓ²`-contractive families. In the record's notation `B² = Σ(k+1)²|α_k|²` is Ricard's `B₂`, so Ricard's `B₂^(1/2)` corresponds to the record's `B`.
- The publisher PDF at ScienceDirect was blocked during verification; an author thesis/HAL copy was checked for Proposition 1 and the following remark.

## Reproduction

```sh
git clone https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results.git
cd continuable-intelligence-mathematical-results
git checkout d4a06d49ec8641a3e308f8447216cdc5d2685bb2

# Record claims of novelty / unread Ricard
nl -ba problems/foguel-hankel-car-bound/README.md | sed -n '3p;34p'
nl -ba problems/foguel-hankel-car-bound/lean/README.md | sed -n '25p;30p;40p'

# Show all Ricard mentions and the "ours"/search wording
grep -RniE 'Ricard|formulation for this class|explicit constant|not read|unread|search of' \
  problems/foguel-hankel-car-bound/README.md problems/foguel-hankel-car-bound/lean/README.md

# Public bibliographic metadata for the 2002 paper
curl -sL 'https://api.crossref.org/works/10.1006/jfan.2001.3899' | jq -r '
  .message.title[0],
  (.message.author // [] | map(.family + " " + .given) | join(", ")),
  .message["container-title"][0],
  .message.volume,
  .message.page,
  (.message.issued["date-parts"][0] | map(tostring) | join("-"))
'
```

The repository commands show the "stated by us"/"formulation for this class is ours" and unread-Ricard sentences; the Crossref query prints the 2002 title, author, journal, volume, pages and year for DOI `10.1006/jfan.2001.3899`.

## Expected vs actual

| | |
|---|---|
| **Expected** | `problems/foguel-hankel-car-bound/README.md:3,34` and `problems/foguel-hankel-car-bound/lean/README.md:25,30,40` acknowledge É. Ricard, "On a Question of Davidson and Paulsen", *J. Funct. Anal.* 192 (2002) 283–294, DOI `10.1006/jfan.2001.3899`, as prior work: Proposition 1 gives the explicit weighted-Hankel bound `B₂^(1/2)` (corresponding to `B` here) and the following remark extends it to `ℓ²`-contractive families. The record no longer describes Ricard 2002 as unread/undetermined or states without qualification that the formulation for this class is ours; any novelty claim is limited to the explicit similarity constant `2B+√(1+4B²)`, the lower bound `B/2`, the dyadic estimates, or the particular presentation, after comparison with Ricard. |
| **Actual** | `README.md:3` says "We prove a precise form, stated by us" and records Ricard 2002 as not among the sources read; `README.md:34` says "the formulation for this class is ours" and lists Ricard as "cited, not read"; `lean/README.md:25` says "the formulation for this class is ours"; `:30` says "after Ricard 2002, not read"; `:40` says whether Ricard 2002 has the `ℓ²`-contractive formulation "is undetermined (unread)." |

## Proposed fix

1. In `problems/foguel-hankel-car-bound/README.md:3`, replace the unqualified "stated by us" with a qualified statement of the record's form, and revise the search/read sentence to add a dated note that Ricard 2002 was subsequently read: cite É. Ricard, "On a Question of Davidson and Paulsen", *J. Funct. Anal.* **192** (2002), 283–294, DOI `10.1006/jfan.2001.3899`, Proposition 1 and the following remark; state that Proposition 1 gives the explicit weighted-Hankel bound `B₂^(1/2)` and the following remark extends it to `ℓ²`-contractive families, and that Ricard's `B₂` is the record's `B²` so `B₂^(1/2) = B`. Keep the record's theorem statement and constant `2B+√(1+4B²)` unchanged; qualify novelty by saying the self-contained presentation, the explicit similarity constant, the lower bound `B/2` and the dyadic estimates are what this note supplies, without asserting they are the first explicit results unless verified against Ricard. Preserve the historical statement that the 24 November 2026 search did not include Ricard's paper, now followed by the later reading.
2. In `problems/foguel-hankel-car-bound/README.md:34`, move Ricard 2002 from "Cited, not read" into the literature list as read (Proposition 1 and the following remark), remove or qualify "that the formulation for this class is ours", and retain the comparison that their `B` is the square of the record's `B` (with the `B₂` notation made explicit).
3. In `problems/foguel-hankel-car-bound/lean/README.md:25,30,40`, replace "the formulation for this class is ours" with a qualified attribution to Ricard 2002 (Proposition 1 and following remark) and Davidson–Paulsen; change "after Ricard 2002, not read" to cite Ricard as read; and replace "whether Ricard 2002 has this is undetermined (unread)" with the finding that Ricard's Proposition 1 and following remark supply the weighted-Hankel bound and its `ℓ²`-contractive extension, while noting precisely whether the map `T` phrasing is covered by Ricard or is the record's presentation.
4. Do not alter any theorem statement, any of the constants `2B+√(1+4B²)` or `B/2`, any Lean declaration, or any proof. Keep the literature-only status explicit so readers know Ricard's result is cited and not formalized in this Lean project.

## Acceptance criteria

- [ ] `problems/foguel-hankel-car-bound/README.md:3,34` cites Ricard, *J. Funct. Anal.* 192 (2002) 283–294, DOI `10.1006/jfan.2001.3899`, Proposition 1 and the following remark, including the explicit weighted-Hankel bound `B₂^(1/2)` and its `ℓ²`-contractive extension.
- [ ] `problems/foguel-hankel-car-bound/lean/README.md:25,30,40` no longer says the formulation for this class is ours without qualification, no longer labels Ricard 2002 "not read"/"unread", and records Ricard's explicit bound and extension.
- [ ] The text explains the `B₂`/`B²` correspondence and qualifies novelty of the explicit similarity constant `2B+√(1+4B²)`, lower bound `B/2` and dyadic estimates rather than claiming the class formulation is new.
- [ ] The 24 November 2026 search record is preserved as a dated historical statement with the later Ricard reading noted.
- [ ] All theorem statements, constants, Lean declarations, proofs and build instructions are unchanged.

## Notes / uncertainty

The ScienceDirect/publisher PDF for DOI `10.1006/jfan.2001.3899` was blocked during verification; an author thesis/HAL copy was checked for Proposition 1 and the following remark. Exact page-level wording and the precise constants should be re-confirmed against the published version when accessible, and the novelty of the record's explicit similarity constant `2B+√(1+4B²)`, lower bound `B/2` and dyadic estimates relative to Ricard's Proposition 1 has not been fully determined here. The mathematical theorem and Lean formalization are not in question; this is an attribution and literature-status fix.
