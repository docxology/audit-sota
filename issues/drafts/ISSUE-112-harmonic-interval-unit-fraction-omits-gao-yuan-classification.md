---
id: ISSUE-112
title: "harmonic-interval-unit-fraction omits Gao and Yuan's singleton finiteness and value-one classification from its literature discussion"
severity: minor
priority: P3
category: attribution
labels: ["attribution", "literature"]
confidence: high
submit_ready: true
affected: ["problems/harmonic-interval-unit-fraction/README.md:3,38", "problems/harmonic-interval-unit-fraction/lean/README.md:23-26,52-62", "https://github.com/AOZHIER/erdos-288-log-bounds", "https://doi.org/10.5281/zenodo.25532621", "https://doi.org/10.5281/zenodo.25619559", "https://doi.org/10.5281/zenodo.25630013", "commit d4a06d49ec8641a3e308f8447216cdc5d2685bb2"]
source_finding_ids: []
source_candidate_ids: []
---

## Summary

The record (dated 11 December 2026) proves the value-one gcd-bounded finiteness theorem (Theorem 1) and the counting bound $C\sqrt{\log X/\log\log X}$ (Theorem 2), and at `problems/harmonic-interval-unit-fraction/README.md:3` says "whether there are finitely many such intervals in all is the next question, and the theorems do not decide it." Its existing literature discussion — `README.md:38` ("Cited ... outside the Lean project") and the "Outside the Lean project → Cited from the literature" section at `lean/README.md:52-62` — cites only Erdős–Graham, the problem page and Lim–Steinerberger (including the lower bound from the first version).

Qikai Gao and Ao Yuan's `AOZHIER/erdos-288-log-bounds` (repository created 18 December 2026) is not mentioned. Its **v0.3.0** (Zenodo `10.5281/zenodo.25532621`, created `2026-12-22T15:31:57Z`) adds a Lean 4 proof of `singleton_finite_harmonic`, establishing finiteness for all integer-value singleton tails. Its **v0.4.0** (`10.5281/zenodo.25619559`, created `2026-12-25T03:29:14Z`) and **v0.5.0** (`10.5281/zenodo.25630013`, created `2026-12-25T13:00:20Z`) give the complete classification of $H_b-H_x+1/c\in\mathbb Z$ as exactly six triples $(0,1,1),(0,2,2),(1,2,2),(0,3,6),(1,3,6),(2,6,20)$ with $b<10{,}000{,}000$ in v0.5.0; the value-one solutions are exactly $[2,2]$ ($k=2$), $[2,3]$ ($k=6$) and $[3,6]$ ($k=20$).

The record's Theorem 1, Theorem 2, proofs and Lean declarations remain valid and independent. This is a minor literature-status omission: the fix should expand the existing citation prose rather than restructure the note.

## Impact

Readers of `README.md:3,38` and `lean/README.md:52-62` may believe the unrestricted value-one singleton finiteness question is open, and will not see that Gao–Yuan v0.3.0 proves it in Lean and v0.4.0/v0.5.0 classify the value-one solutions exactly. The record's own qualitative gcd-bounded theorem and its explicit counting form remain valid, so the impact is limited to the stale state-of-the-question sentence and missing attribution in an otherwise narrow literature section.

## Evidence

- `problems/harmonic-interval-unit-fraction/README.md:3` — "We prove a precise form, stated by us, of the value-one case of a finiteness question of Erdős and Graham: among the intervals $`[a,b]`$ ... only finitely many have $`\gcd(2a-1,2b+1)\le G`$, for every $`G`$, and the number of all of them with $`b\le X`$ is $`O\bigl(\sqrt{\log X/\log\log X}\bigr)`$ ... The bound on the greatest common divisor and the counting form are ours; whether there are finitely many such intervals in all is the next question, and the theorems do not decide it."
- `problems/harmonic-interval-unit-fraction/README.md:38` — "The quotations of Erdős and Graham and of the problem page, Lemma 1 and Theorem 1 of Lim and Steinerberger, and the lower bound claimed in the first version of their paper are cited and lie outside Lean, as does our reading that its argument treats the case of greatest common divisor one." Gao–Yuan is absent.
- `problems/harmonic-interval-unit-fraction/lean/README.md:23-26` — Defines `solutions G` and `Statement` (finite for every `G`) and `CountStatement` (`C √(log X / log log X)`); no external finiteness or classification status is recorded.
- `problems/harmonic-interval-unit-fraction/lean/README.md:52-62` — Under "Outside the Lean project → Cited from the literature": Erdős–Graham and the problem page; Lim–Steinerberger Lemma 1 and Theorem 1; the positive lower bound from arXiv:2405.11354v1. The "Reading of the source" bullet discusses only the first version's reduced-fraction reading. Gao–Yuan is absent.
- `https://github.com/AOZHIER/erdos-288-log-bounds` — repository created 18 December 2026; description: "Logarithmic counting bounds, two-signed scale separation, effective constants, and Lean 4 core verification for Erdős–Graham Problem #288."
- `https://doi.org/10.5281/zenodo.25532621` — v0.3.0, created `2026-12-22T15:31:57Z`, "Harmonic Intervals, Singleton Finiteness, and Multi-Endpoint Counts (Erdős Problem #288)"; "Version v0.3.0 adds the standalone Lean formalization of singleton finiteness and exponential separation for Erdős Problem #288."
- `https://doi.org/10.5281/zenodo.25619559` — v0.4.0, created `2026-12-25T03:29:14Z`, "Harmonic Intervals, Singleton Finiteness, Complete Classification, and Multi-Endpoint Counts (Erdős Problem #288)"; "$H_b - H_x + 1/c$ in Z has exactly six solutions ..."; effective bound $b<29{,}050{,}000$; "The general two-interval problem (both lengths unbounded) remains open."
- `https://doi.org/10.5281/zenodo.25630013` — v0.5.0, created `2026-12-25T13:00:20Z`, "Uniform Exponential Separation of Interval Harmonic Sums and Complete Classification of the Singleton-Tail Case of Erdős–Graham Problem #288"; "lowers the effective singleton-tail bound to b < 10,000,000 ... Retains the full Lean 4.36.0 formalization of ineffective +1/c finiteness."
- `https://raw.githubusercontent.com/AOZHIER/erdos-288-log-bounds/main/README.md` — Theorem 1.3: every triple $(x,b,c)$ with $0\le x<b$, $c\ge1$ and $H_b-H_x+1/c\in\mathbb Z$ obeys "b < 10{,}000{,}000"; Theorem 1.4: "exactly six solutions: overlapping (0,1,1), (0,2,2), (1,2,2) and unique three disjoint (c>b) solutions (0,3,6), (1,3,6), (2,6,20)." Under $x=a-1$, the value-one solutions are $[2,2]$ ($k=2$), $[2,3]$ ($k=6$) and $[3,6]$ ($k=20$).

## Reproduction

```sh
RAW=https://raw.githubusercontent.com/continuable-intelligence/continuable-intelligence-mathematical-results/d4a06d49ec8641a3e308f8447216cdc5d2685bb2
curl -sL "$RAW/problems/harmonic-interval-unit-fraction/README.md" | nl -ba | sed -n '3p;38p'
curl -sL "$RAW/problems/harmonic-interval-unit-fraction/lean/README.md" | nl -ba | sed -n '23,26p;52,62p'

for id in 25532621 25619559 25630013; do
  curl -sL "https://zenodo.org/api/records/$id" | jq -r '[.metadata.title,.metadata.version,.created] | @tsv'
done
curl -sL https://raw.githubusercontent.com/AOZHIER/erdos-288-log-bounds/main/README.md | grep -nE 'Theorem 1\.3|Theorem 1\.4|10\{,\}000\{,\}000|exactly six solutions'
```

## Expected vs actual

| | |
|---|---|
| **Expected** | `README.md:3` should state that the unrestricted value-one finiteness question has since been settled by Gao–Yuan v0.3.0 (`singleton_finite_harmonic`, 22 December 2026), with complete classification in v0.4.0/v0.5.0 (25 December 2026): six triples, value-one solutions $[2,2]$, $[2,3]$, $[3,6]$, and $b<10{,}000{,}000$. The record's theorem statements and 11 December 2026 proof should stay intact as independent work. `README.md:38` and the existing `lean/README.md:52-62` literature bullets should be expanded with dated Gao–Yuan entries (repository, DOIs, theorem names, six-solution list, bound), noting the external results are not checked in this project's Lean. |
| **Actual** | `README.md:3` calls unrestricted finiteness "the next question" and says "the theorems do not decide it"; `README.md:38` and `lean/README.md:52-62` cite only Erdős–Graham, the problem page and Lim–Steinerberger, with no Gao–Yuan entry. |

## Proposed fix

Extend the existing citation prose in `problems/harmonic-interval-unit-fraction/README.md` and `problems/harmonic-interval-unit-fraction/lean/README.md`; do not add a new section or alter theorems, proofs, bounds or Lean declarations.

1. **`README.md:3`** — Keep the record's own value-one gcd-bounded and counting statements. Replace "whether there are finitely many such intervals in all is the next question, and the theorems do not decide it" with a status note: Gao and Yuan's `AOZHIER/erdos-288-log-bounds` v0.3.0 (Zenodo `10.5281/zenodo.25532621`, 22 December 2026) proves `singleton_finite_harmonic` in Lean, settling finiteness for all integer values, and v0.4.0/v0.5.0 (`10.5281/zenodo.25619559`, `10.5281/zenodo.25630013`, 25 December 2026) classify the solutions: exactly six triples, value-one solutions $[2,2]$, $[2,3]$, $[3,6]$, and $b<10{,}000{,}000$. State that the record is dated 11 December 2026, predates these releases, and its proofs remain independent; keep that the general two-interval problem remains open.
2. **`README.md:38`** — Expand the "cited and lie outside Lean" sentence with Gao–Yuan's repository, v0.3.0/v0.4.0/v0.5.0 DOIs/dates, `singleton_finite_harmonic`, the six-solution list and the value-one pairs; retain all existing Erdős–Graham, problem-page and Lim–Steinerberger citations.
3. **`lean/README.md:52-62`** — Add dated bullets for the Gao–Yuan repository and v0.3.0/v0.4.0/v0.5.0 under the existing "Cited from the literature" list, marking them as external and not checked in this project's Lean; keep the existing bullets and the "Reading of the source" note. If useful, add a short clause there noting that Gao–Yuan's later classification is independent of the record's first-version reading.

## Acceptance criteria

- [ ] `README.md:3` no longer calls unrestricted value-one finiteness "the next question"; it cites Gao–Yuan v0.3.0 (22 December 2026) and v0.4.0/v0.5.0 (25 December 2026), the six triples, value-one solutions $[2,2]$, $[2,3]$, $[3,6]$, and $b<10{,}000{,}000$, while preserving the record's own statements and independence.
- [ ] `README.md:38` includes dated Gao–Yuan entries in the existing cited-outside-Lean prose while keeping all prior citations.
- [ ] `lean/README.md:52-62` adds dated Gao–Yuan bullets under the existing "Cited from the literature" list and states they are not checked in this project's Lean.
- [ ] No new section or structural change is introduced; the record's Theorem 1, Theorem 2, proofs, counting bound and Lean declarations remain unchanged.
