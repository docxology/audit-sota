---
id: ISSUE-139
title: "b3-lower-limit omits Voskresenskii's later 53/46 liminf bound"
severity: minor
priority: P3
category: attribution
labels: ["attribution", "literature"]
confidence: high
submit_ready: true
affected:
  - "problems/b3-lower-limit/README.md:3"
  - "problems/b3-lower-limit/lean/README.md:49-50"
  - "https://doi.org/10.5281/zenodo.25465347"
  - "commit d4a06d49ec8641a3e308f8447216cdc5d2685bb2"
source_finding_ids: []
source_candidate_ids: []
---

## Summary

`b3-lower-limit` (dated 4 December 2026) proves, for every $`B_3`$ set $`A`$ with lower limit $`\ell(A)=\liminf_{N\to\infty}|A\cap[1,N]|/N^{1/3}`$, that $`\ell(A)^3(T^2+\frac12)\le2`$ and $`\ell(A)\le59/50`$, where $`T=\int_0^1(1-s^3)^{1/3}\,ds`$. At `problems/b3-lower-limit/README.md:3` it compares its constant $`(2/(T^2+\frac12))^{1/3}\approx1.1603`$ with L. Parobek's November 2026 bound $`\ell\le1.199856`$ and says “the constant here is smaller”; `problems/b3-lower-limit/lean/README.md:49-50` lists only Parobek's $`\ell\le3^{1/3}`$ and $`\ell\le1.199856`$ among the quoted bounds.

Aleksei Voskresenskii's Zenodo preprint *Upper Bounds, Coupling Laws, and First-Moment Barriers for Lower Densities of Infinite $`B_{2k+1}`$ Sets and Sidon Sequences (Erdos Problems #41 and #1191)* (record created 20 December 2026, published 21 December 2026, DOI `10.5281/zenodo.25465347`) proves, for every infinite $`B_3`$ set $`A`$, $`\liminf_{N\to\infty}|A\cap[1,N]|^3/N\le\inf_{0<\lambda\le1}\cdots<1529/1000<(53/46)^3`$ and hence $`\liminf_{N\to\infty}|A\cap[1,N]|/N^{1/3}<53/46\approx1.152174`$, which is smaller than both Parobek's $`1.199856`$ and this record's $`1.1603`$. It also proves a quantitative $`\liminf`$–$`\limsup`$ coupling law for every odd $`h=2k+1\ge3`$. The bound is stated for every infinite $`B_3`$ set (for finite $`B_3`$ sets the liminf is trivially $`0`$). The posting postdates the 4 December 2026 record. Voskresenskii's preprint is unrefereed, and its claimed Lean formalization was not independently checked here.

The record's own theorem, its constants $`59/50`$ and $`1.1603`$, and its comparison with Parobek remain correct; the defect is that its state-of-the-question comparison and its Lean literature list are stale after this later independent posting.

## Impact

Readers of `problems/b3-lower-limit/README.md:3` are told that $`1.1603`$ is smaller than Parobek's $`1.199856`$, without learning that Voskresenskii posted a sharper unconditional bound $`<53/46\approx1.152174`$ (for every infinite $`B_3`$ set) and an explicit quantitative $`\liminf`$–$`\limsup`$ coupling law for odd $`h\ge3`$ on 21 December 2026. Readers of `problems/b3-lower-limit/lean/README.md:49-50` see only Parobek, O'Bryant and White/Rechnitzer among the quoted bounds. The record's own Theorem 1, Theorem 2, proof and Lean declarations are unaffected; this is a post-date literature disclosure, not a priority claim.

## Evidence

- `problems/b3-lower-limit/README.md:3` (commit d4a06d49ec8641a3e308f8447216cdc5d2685bb2) — “L. Parobek (November 2026) proved $`\ell\le1.199856`$ by another method; the constant $`(2/(T^2+\frac12))^{1/3}\approx1.1603`$ here is smaller.” No later bound or Voskresenskii reference in the README.
- `problems/b3-lower-limit/lean/README.md:49-50` — “* The statements quoted in the remark of Section 1: Problem 41 of erdosproblems.com and its record there, the bounds” / “`ℓ(A) ≤ 3^(1/3)` and `ℓ(A) ≤ 1.199856` of Parobek, the sentence of O'Bryant on odd `h`, and the constants of White”. No Voskresenskii entry.
- `https://doi.org/10.5281/zenodo.25465347` (Zenodo record 25465347) — Aleksei Voskresenskii, *Upper Bounds, Coupling Laws, and First-Moment Barriers for Lower Densities of Infinite $`B_{2k+1}`$ Sets and Sidon Sequences (Erdos Problems #41 and #1191)*, preprint, record created 2026-12-20, publication date 2026-12-21, DOI `10.5281/zenodo.25465347`. The paper's Theorem `thm:b3_bound` proves for every infinite $`B_3`$ set $`A`$ that $`\liminf |A\cap[1,N]|^3/N<1529/1000<(53/46)^3`$, hence $`\liminf |A\cap[1,N]|/N^{1/3}<53/46\approx1.152174`$; it also proves a quantitative $`\liminf`$–$`\limsup`$ coupling law for all odd $`h\ge3`$.
- The same preprint is unrefereed and reports a claimed Lean formalization (Mathlib v4.37.0) at the public repository `https://github.com/patators-commits/erdos-41-1191-densities`; that formalization was not cloned, built or independently checked here.
- Chronology: the record is dated 4 December 2026; the Zenodo record was created 20 December 2026 and published 21 December 2026, so the posting is later than the record.

## Reproduction

```sh
git clone https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results.git
cd continuable-intelligence-mathematical-results
git checkout d4a06d49ec8641a3e308f8447216cdc5d2685bb2

nl -ba problems/b3-lower-limit/README.md | sed -n '3p'
nl -ba problems/b3-lower-limit/lean/README.md | sed -n '49,50p'
grep -nE 'Voskresenskii|25465347|53/46' problems/b3-lower-limit/README.md problems/b3-lower-limit/lean/README.md || echo 'no Voskresenskii reference'

# Primary Zenodo metadata and TeX statements
curl -sL https://zenodo.org/api/records/25465347 | jq -r '
  .metadata.title,
  .metadata.creators[0].name,
  .metadata.publication_date,
  .created,
  .doi
'
curl -sL 'https://zenodo.org/records/25465347/files/main.tex?download=1' -o main.tex
grep -nE '53/46|1529/1000|thm:b3_bound|Coupling Law' main.tex | head -20
```

The record commands show the Parobek comparison at `README.md:3` and the literature list at `lean/README.md:49-50`, with no Voskresenskii reference. The Zenodo query and TeX inspection show the title, author, 2026-12-21 publication date, DOI, the explicit `< 53/46` bound and the coupling-law theorem.

## Expected vs actual

| | |
|---|---|
| **Expected** | `problems/b3-lower-limit/README.md:3` adds, after the Parobek comparison, a dated note that after this record (4 December 2026) Voskresenskii posted on 21 December 2026 (Zenodo DOI `10.5281/zenodo.25465347`) a sharper unconditional bound $`\liminf |A\cap[1,N]|/N^{1/3}<53/46\approx1.152174`$ for every infinite $`B_3`$ set (finite sets trivially have liminf 0), together with a quantitative $`\liminf`$–$`\limsup`$ coupling law for odd $`h\ge3`$, qualified as unrefereed with its claimed Lean formalization not independently checked; `lean/README.md:49-50` carries the same dated reference and qualification. |
| **Actual** | `README.md:3` cites only Parobek and says the record's constant is smaller; `lean/README.md:49-50` lists only Parobek, O'Bryant and White/Rechnitzer among the quoted bounds; neither mentions Voskresenskii, the $`53/46`$ bound or the coupling law. |

## Proposed fix

Preserve all theorem statements, constants, proofs, Lean declarations and build instructions.

1. In `problems/b3-lower-limit/README.md:3`, after the Parobek comparison, add a dated note: after this record (4 December 2026), Aleksei Voskresenskii, *Upper Bounds, Coupling Laws, and First-Moment Barriers for Lower Densities of Infinite $`B_{2k+1}`$ Sets and Sidon Sequences (Erdos Problems #41 and #1191)*, Zenodo (published 21 December 2026), DOI `10.5281/zenodo.25465347`, proves for every infinite $`B_3`$ set $`A`$ that $`\liminf_{N\to\infty}|A\cap[1,N]|/N^{1/3}<53/46\approx1.152174`$ (finite $`B_3`$ sets trivially have liminf $`0`$), and proves a quantitative $`\liminf`$–$`\limsup`$ coupling law for every odd $`h=2k+1\ge3`$. State that the preprint is unrefereed and its claimed Lean formalization was not independently checked here. Keep the comparison with Parobek intact and do not claim priority over Voskresenskii or vice versa.
2. In `problems/b3-lower-limit/lean/README.md` under “Cited from the literature” (lines 49-50), add the same dated reference and unrefereed/Lean-not-checked qualification as external literature not checked in this Lean project. Keep the existing Parobek, O'Bryant and White/Rechnitzer entries.
3. Do not alter Theorem 1, Theorem 2, the constants $`59/50`$ and $`1.1603`$, the $`T`$ integral, the proof outline, Lean declarations or build instructions.

## Acceptance criteria

- [ ] `problems/b3-lower-limit/README.md:3` cites Voskresenskii's Zenodo record with title, DOI `10.5281/zenodo.25465347`, publication date 21 December 2026, and the bound $`\liminf |A\cap[1,N]|/N^{1/3}<53/46\approx1.152174`$ for every infinite $`B_3`$ set (noting finite sets trivially have liminf $`0`$).
- [ ] The note states that the posting postdates the 4 December 2026 record, is unrefereed, and its claimed Lean formalization was not independently checked.
- [ ] The note records the quantitative $`\liminf`$–$`\limsup`$ coupling law for odd $`h\ge3`$.
- [ ] `problems/b3-lower-limit/lean/README.md:49-50` carries the same dated reference and qualification under “Cited from the literature”.
- [ ] The record's Theorem 1, Theorem 2, constants $`59/50`$ and $`1.1603`$, comparison with Parobek, proofs, Lean declarations and build instructions remain unchanged.

## Notes / uncertainty

Voskresenskii's Zenodo record is an unrefereed preprint; its $`53/46`$ bound and coupling law were not independently re-proved here, and its claimed Lean formalization was not rebuilt or checked. The record's own continuous bound and $`59/50`$ remain correct; only the state-of-the-question comparison and the Lean literature list are stale after the 21 December 2026 posting. The issue asks for a dated later-literature disclosure, not a priority claim against the 4 December 2026 result.
