---
id: ISSUE-174
title: "harmonic-interval-value-two-count Lean README still calls fixed-total finiteness merely claimed and omits Gao–Yuan's Lean proof and classification"
severity: minor
priority: P3
category: attribution
labels: ["attribution", "literature"]
confidence: high
submit_ready: true
affected:
  - "problems/harmonic-interval-value-two-count/lean/README.md:112-114"
  - "problems/harmonic-interval-value-two-count/README.md:43-45,64"
  - "https://github.com/AOZHIER/erdos-288-log-bounds"
  - "https://doi.org/10.5281/zenodo.25532621"
  - "https://doi.org/10.5281/zenodo.25552148"
  - "https://doi.org/10.5281/zenodo.25619559"
  - "https://doi.org/10.5281/zenodo.25630013"
  - "commit d4a06d49ec8641a3e308f8447216cdc5d2685bb2"
source_finding_ids: []
source_candidate_ids: []
---

## Summary

`problems/harmonic-interval-value-two-count/lean/README.md:112-113` says: “Whether the set `rung2Set` is finite is the next question; by `solutions_finite_of_rung2` a positive answer gives the finiteness of `solutions`. Finiteness at every fixed value is claimed by another method (remark after Theorem 2).” Line 114 lists the formal variant `erdos_288.variants.i2_card_eq_1` under “Beyond it” for every integer value of the sum.

Qikai Gao and Ao Yuan's project `github.com/AOZHIER/erdos-288-log-bounds` contains a Lean 4 proof of `singleton_finite_harmonic`: v0.3.0 (Zenodo `10.5281/zenodo.25532621`, created 22 December 2026) and v0.3.1 (`10.5281/zenodo.25552148`, created 23 December 2026) prove finiteness for all triples $0\le x<b$, $c\ge1$, $H_b-H_x+1/c\in\mathbb Z$, covering every fixed integer total including total 2. Versions v0.4.0 (`10.5281/zenodo.25619559`, 25 December 2026) and v0.5.0 (`10.5281/zenodo.25630013`, 25 December 2026) give a complete finite classification with bound $b<29{,}050{,}000$ and then $b<10{,}000{,}000$ and six solutions, as a paper plus exact-computation proof rather than an end-to-end Lean classification.

The Lean README's “claimed by another method” wording and its “Beyond it” framing are stale. This expands the corresponding Gao–Yuan omission on `problems/harmonic-interval-value-two-count/README.md:43-45,64` to the Lean README scope section; both should be fixed together.

## Impact

Readers of the Lean README are told that finiteness at every fixed value is only “claimed” and that the formal variant for every integer value lies “beyond” the record's questions, even though Gao and Yuan provide a Lean proof (`singleton_finite_harmonic`) and an explicit six-solution classification (with a paper-plus-exact-computation proof for the classification). Fixing only the root README leaves the Lean README stale and inconsistent with the record's literature scope.

## Evidence

- `problems/harmonic-interval-value-two-count/lean/README.md:112-114` — “Whether the set `rung2Set` is finite is the next question; by `solutions_finite_of_rung2` a positive answer gives the finiteness of `solutions`. Finiteness at every fixed value is claimed by another method (remark after Theorem 2).” / “Beyond it: the formal variant `erdos_288.variants.i2_card_eq_1` for every integer value of the sum.”
- `problems/harmonic-interval-value-two-count/README.md:43` — “Whether $\mathcal R$ is finite is the next question; beyond it stands the question of formal-conjectures for every integer value, whether only finitely many triples $(a,b,k)$ of positive integers with $a\le b$ have $\sum_{m=a}^b1/m+1/k\in\mathbb N$.” Root README line 64 credits the earlier fixed-total argument only indirectly via c1-06 (“cited, not read, as reported there”) and does not name Gao and Yuan.
- `https://raw.githubusercontent.com/AOZHIER/erdos-288-log-bounds/main/erdos288-singleton/Erdos288/Statement.lean` lines 11-13 — `theorem singleton_finite_harmonic : {t : ℕ × ℕ × ℕ | t.1 < t.2.1 ∧ 1 ≤ t.2.2 ∧ ∃ m : ℤ, harmonic t.2.1 - harmonic t.1 + 1 / (t.2.2:ℚ) = m}.Finite := by simpa only [harmonicRat_eq_harmonic] using singleton_finite_explicit`.
- Zenodo API records: v0.3.0 record `25532621` created `2026-12-22T15:31:57Z` and v0.3.1 record `25552148` created `2026-12-23T04:39:14Z`, containing the Lean 4 proof of `singleton_finite_harmonic`; v0.4.0 record `25619559` created `2026-12-25T03:29:14Z` and v0.5.0 record `25630013` created `2026-12-25T13:00:20Z`.
- `https://raw.githubusercontent.com/AOZHIER/erdos-288-log-bounds/main/README.md` — v0.4.0 Theorem 1.3 gives the bound $b<29{,}050{,}000$ and the six-solution classification; v0.5.0 Theorem 1.3/1.4 sharpens the bound to $b<10{,}000{,}000$ with the six solutions $(0,1,1),(0,2,2),(1,2,2),(0,3,6),(1,3,6),(2,6,20)$. The README states that the explicit bound and classification are a paper plus exact Python `Fraction`/SymPy proof, not formalized end-to-end in Lean.

## Reproduction

```sh
git clone https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results.git
cd continuable-intelligence-mathematical-results
git checkout d4a06d49ec8641a3e308f8447216cdc5d2685bb2
nl -ba problems/harmonic-interval-value-two-count/lean/README.md | sed -n '112,114p'
nl -ba problems/harmonic-interval-value-two-count/README.md | sed -n '43,45p;64p'

curl -sL https://raw.githubusercontent.com/AOZHIER/erdos-288-log-bounds/main/erdos288-singleton/Erdos288/Statement.lean | sed -n '11,13p'
for id in 25532621 25552148 25619559 25630013; do
  curl -sL "https://zenodo.org/api/records/$id" | jq -r '"\(.id) \(.metadata.version) \(.created)"'
done
curl -sL https://raw.githubusercontent.com/AOZHIER/erdos-288-log-bounds/main/README.md | grep -nE 'Theorem 1\.3|Theorem 1\.4|29\{,\}050|10\{,\}000\{,\}000|exactly six solutions|Fraction|SymPy'
```

## Expected vs actual

| | |
|---|---|
| **Expected** | The Lean README keeps the `rung2Set` next question and `solutions_finite_of_rung2` implication, cites Gao and Yuan's v0.3.0/v0.3.1 Lean 4 proof of `singleton_finite_harmonic` for every fixed integer total including total 2, and cites v0.4.0/v0.5.0 for the complete classification ($b<29{,}050{,}000$ then $b<10{,}000{,}000$; six solutions; paper plus exact-computation proof) while distinguishing that work from this project's Lean development. |
| **Actual** | Lean README lines 112-114 call finiteness at every fixed value “claimed by another method (remark after Theorem 2)” and list the `i2_card_eq_1` variant only under “Beyond it,” with no mention of Gao and Yuan's Lean theorem or classification. |

## Proposed fix

Fold this into the existing Gao–Yuan literature correction for `problems/harmonic-interval-value-two-count/README.md:43-45,64` and extend its affected list with `problems/harmonic-interval-value-two-count/lean/README.md:112-114`. Keep the `rung2Set` finiteness question and the true implication `solutions_finite_of_rung2`. Replace “Finiteness at every fixed value is claimed by another method (remark after Theorem 2)” with a dated citation to Qikai Gao and Ao Yuan, `AOZHIER/erdos-288-log-bounds`: v0.3.0/v0.3.1 (Zenodo `10.5281/zenodo.25532621` / `25552148`, 22–23 December 2026) Lean 4 proof of `singleton_finite_harmonic` for every fixed integer total including total 2, and v0.4.0/v0.5.0 (`10.5281/zenodo.25619559` / `25630013`, 25 December 2026) complete classification ($b<29{,}050{,}000$ then $b<10{,}000{,}000$; six solutions; paper plus exact-computation proof, not end-to-end Lean). Qualify the “Beyond it” `i2_card_eq_1` bullet as settled externally by `singleton_finite_harmonic` while distinguishing it from the record's own Lean project. Do not alter theorem statements, explicit count bounds, proofs, or Lean declarations.

## Acceptance criteria

- [ ] `problems/harmonic-interval-value-two-count/lean/README.md:112-114` no longer calls fixed-total finiteness merely “claimed by another method” and distinguishes the external Lean proof from this project's Lean.
- [ ] The Lean README cites Gao and Yuan with the repository URL, Zenodo DOIs/dates for v0.3.0/v0.3.1 and v0.4.0/v0.5.0, states that `singleton_finite_harmonic` covers every fixed integer total including total 2, and reports the complete classification with the correct bounds ($b<29{,}050{,}000$ in v0.4.0, $b<10{,}000{,}000$ in v0.5.0) and six solutions, marked paper-plus-exact-computation rather than end-to-end Lean.
- [ ] The `rung2Set` next question and `solutions_finite_of_rung2` implication are retained.
- [ ] The line 114 `i2_card_eq_1` bullet is qualified as settled externally and tied to the dated citation.
- [ ] Root README (lines 43-45,64) and Lean README corrections are consistent, and no theorem, proof, or Lean source is changed.

## Notes / uncertainty

Verified from the Zenodo API records and the Gao–Yuan GitHub repository README and `erdos288-singleton/Erdos288/Statement.lean` on 2026-12-27. The v0.4.0 bound is $b<29{,}050{,}000$; only v0.5.0 sharpens it to $b<10{,}000{,}000$. The six solutions are $(0,1,1),(0,2,2),(1,2,2),(0,3,6),(1,3,6),(2,6,20)$; the three total-2 solutions in the record's $(a,b,k)$ notation are $(1,1,1),(1,2,2),(1,3,6)$. The classification is a paper plus exact-computation proof (not formalized end-to-end in Lean), while the v0.3.0/v0.3.1 finiteness theorem is a Lean 4 proof. This issue is an attribution expansion of the root README omission to the Lean README scope section; no mathematical theorem or Lean proof in the record is affected.
