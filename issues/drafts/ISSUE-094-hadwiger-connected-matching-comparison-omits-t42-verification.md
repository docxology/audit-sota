---
id: ISSUE-094
title: "hadwiger connected-matching comparison omits Sadhu's t<=42 verification"
severity: minor
priority: P3
category: attribution
labels: ["attribution", "citations"]
confidence: high
submit_ready: true
affected: ["problems/hadwiger-matching-reduction-plane-seven/README.md:16-17", "https://doi.org/10.5281/zenodo.22896747", "https://doi.org/10.5281/zenodo.22868146", "commit d4a06d49ec8641a3e308f8447216cdc5d2685bb2"]
source_finding_ids: []
source_candidate_ids: []
---

## Summary

The 23 December 2026 hadwiger-matching-reduction-plane-seven record says that the bounds of Proposition 4 are weaker than `m ≥ 181`, `cm ≥ 22`, "which follow from the verification of the connected matching conjecture for `t ≤ 22` by Chen and Deng (Graphs Combin. 41, 2025)" (lines 16-17). Ankan Sadhu's Zenodo preprint "The Füredi–Gyárfás–Simonyi Conjecture for t <= 42" (DOI 10.5281/zenodo.22896747, publication date 2026-09-22) states that Chen and Deng proved the conjecture for $t\le22$, and then proves it for $t\le42$. That is an explicitly stronger verification, and it predates the record's 23 December 2026 date. This draft does not assert any exact $m$ or $cm$ thresholds derived from $t\le42$, because the preprint abstract does not state them; the finding is that the cited $t\le22$ verification is no longer the strongest and the comparison should be updated or dated.

## Impact

Readers may think the Proposition 4 comparison is against the strongest known connected-matching verification and miss Sadhu's $t\le42$ result. The record's own Lean theorems and proofs are not questioned.

## Evidence

- `problems/hadwiger-matching-reduction-plane-seven/README.md:16-17` — "The bounds of Proposition 4 are weaker than `m ≥ 181`, `cm ≥ 22`, which follow from the verification of the connected matching conjecture for `t ≤ 22` by Chen and Deng (Graphs Combin. 41, 2025)."
- `https://doi.org/10.5281/zenodo.22896747` — Ankan Sadhu, "The Füredi–Gyárfás–Simonyi Conjecture for $t <= 42$"; Zenodo record 22896747, concept DOI 10.5281/zenodo.22868146, publication date 2026-09-22. The abstract states: "Chen and Deng proved the conjecture for $t \le 22$. Using their structure theorem for a minimal counterexample, together with a deficiency-sensitive four-cycle bound in the complement and a random near-perfect pairing, we prove the conjecture for $t \le 42$." The Zenodo versions endpoint lists this record dated 2026-09-22 and an earlier version record 22868147 dated 2026-09-21.
- The record's catalogue date is 2026-12-23, so Sadhu's 22 September 2026 verification is prior by about three months. Chen and Deng's $t\le22$ result remains correctly cited as the earlier verification; it is simply not the strongest one cited in the comparison.

## Reproduction

RAW=https://raw.githubusercontent.com/continuable-intelligence/continuable-intelligence-mathematical-results/d4a06d49ec8641a3e308f8447216cdc5d2685bb2; curl -sL "$RAW/problems/hadwiger-matching-reduction-plane-seven/README.md" | nl -ba | sed -n '16,17p'; curl -sL https://zenodo.org/api/records/22896747 | jq -r '.id, .conceptdoi, .metadata.publication_date, .metadata.title, .metadata.description' | grep -E '22896747|22868146|2026-09-22|42'; curl -sL https://zenodo.org/api/records/22896747/versions | jq -r '.hits.hits[] | "\(.id) \(.metadata.publication_date)"'

## Expected vs actual

| | |
|---|---|
| **Expected** | Lines 16-17 should cite Sadhu's $t\le42$ verification (Zenodo 10.5281/zenodo.22896747, 22 September 2026) as the stronger available verification, keep Chen and Deng as the earlier $t\le22$ step, and date or qualify any comparison of Proposition 4's bounds so it is clear which verification the numbers `m ≥ 181`, `cm ≥ 22` come from. |
| **Actual** | Lines 16-17 cite only Chen and Deng's $t\le22$ verification and present the resulting `m ≥ 181`, `cm ≥ 22` comparison as the record's benchmark, omitting Sadhu's stronger $t\le42$ result. |

## Proposed fix

Update `problems/hadwiger-matching-reduction-plane-seven/README.md:16-17` to cite Ankan Sadhu, "The Füredi–Gyárfás–Simonyi Conjecture for t <= 42", Zenodo DOI 10.5281/zenodo.22896747 (publication date 22 September 2026; concept DOI 10.5281/zenodo.22868146), and state that Sadhu's $t\le42$ verification is stronger than the Chen-Deng $t\le22$ verification. Either recompute and state the stronger numerical consequences if they are derived and checked, or label `m ≥ 181`, `cm ≥ 22` explicitly as consequences of the $t\le22$ verification rather than the strongest benchmark. Do not insert unverified $t\le42$-derived numerical thresholds.

## Acceptance criteria

- [ ] `problems/hadwiger-matching-reduction-plane-seven/README.md:16-17` cite Sadhu's $t\le42$ verification with DOI and publication date.
- [ ] The text states that Chen and Deng's $t\le22$ verification is no longer the strongest cited result and no longer implies that the comparison reflects the strongest known verification.
- [ ] Any numerical $m$ or $cm$ thresholds retained are either sourced or derived and checked; no unverified $t\le42$-derived numbers are asserted.
