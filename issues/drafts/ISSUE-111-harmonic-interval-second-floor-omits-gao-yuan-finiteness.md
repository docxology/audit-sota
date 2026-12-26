---
id: ISSUE-111
title: "harmonic-interval-second-floor calls singleton finiteness the next question, omitting Gao and Yuan's Lean finiteness proof and classification"
severity: medium
priority: P2
category: attribution
labels: ["attribution", "literature"]
confidence: high
submit_ready: true
affected: ["problems/harmonic-interval-second-floor/README.md:3,13", "problems/harmonic-interval-second-floor/lean/README.md:23-27,59-67,73-75", "https://github.com/AOZHIER/erdos-288-log-bounds", "https://doi.org/10.5281/zenodo.25532621", "https://doi.org/10.5281/zenodo.25619559", "https://doi.org/10.5281/zenodo.25630013", "commit d4a06d49ec8641a3e308f8447216cdc5d2685bb2"]
source_finding_ids: []
source_candidate_ids: []
---

## Summary

The record (dated 11 December 2026) proves two value-one results: for all but finitely many $(a,b)\in\mathcal S$ the ratio $(a+b)/(b-a+1)$ and $d^2/(4n+6)$ are convergents (`problems/harmonic-interval-second-floor/README.md:9`), and the number of solutions with $b\le X$ is $O(\log\log X)$ (`README.md:11`). At `README.md:3` it says "whether these intervals are finitely many in all is the next question, and the theorems do not decide it"; `lean/README.md:74` repeats under "Scope": "The finiteness of the set of solutions is the next question." Its cited-literature sections (`README.md:13`, `lean/README.md:59-67`) stop at Erdős–Graham, the problem page, the authors' earlier note and Lim–Steinerberger.

After the record's date, Qikai Gao and Ao Yuan's `AOZHIER/erdos-288-log-bounds` (repository created 18 December 2026) addressed exactly this:

- **v0.3.0** (Zenodo `10.5281/zenodo.25532621`, created `2026-12-22T15:31:57Z`) "adds the standalone Lean formalization of singleton finiteness and exponential separation for Erdős Problem #288", proving `singleton_finite_harmonic`: the set of triples $(x,b,c)$ with $0\le x<b$, $c\ge1$ and $H_b-H_x+1/c\in\mathbb Z$ is finite. Setting $x=a-1$ proves finiteness of the record's set $\mathcal S$ (value one included).
- **v0.4.0** (Zenodo `10.5281/zenodo.25619559`, created `2026-12-25T03:29:14Z`) and **v0.5.0** (Zenodo `10.5281/zenodo.25630013`, created `2026-12-25T13:00:20Z`) give the complete classification: exactly six triples $(0,1,1),(0,2,2),(1,2,2),(0,3,6),(1,3,6),(2,6,20)$, with $b<10{,}000{,}000$ in v0.5.0; under $x=a-1$ the value-one solutions are exactly $[2,2]$ ($k=2$), $[2,3]$ ($k=6$) and $[3,6]$ ($k=20$).

The record's Theorems 1 and 2 and its Lean proofs remain valid and independent; only the "finiteness is the next question" framing and the literature survey are stale.

## Impact

Readers of `README.md:3,13` and `lean/README.md:59-67,73-75` may believe finiteness of the solution set is still unresolved and are not told about Gao–Yuan's Lean finiteness proof or complete classification. The record's second-floor theorems (convergent characterization and $O(\log\log X)$ count) remain true, and the explicit value of $C$ is a separate question, but the "Scope" bullet presents a solved question as open. The record's own proof remains independent and is not superseded in its formalization.

## Evidence

- `problems/harmonic-interval-second-floor/README.md:3` — "Erdős and Graham (1980, p. 34) wrote that they could not even show that a harmonic sum over an interval plus $`1/n`$ is an integer only finitely often, the case of Erdős Problem 288 in which one interval has a single element. Our statements concern the value one and are ours; whether these intervals are finitely many in all is the next question, and the theorems do not decide it."
- `problems/harmonic-interval-second-floor/README.md:13` — "An earlier note of the same authors proved that only finitely many elements of $`\mathcal S`$ have $`d\le G`$, for each $`G`$, and the bound $`O(\sqrt{\log X/\log\log X})`$; Theorem 2 replaces that bound. Lim and Steinerberger state..." No Gao–Yuan citation appears.
- `problems/harmonic-interval-second-floor/lean/README.md:23-27` — Defines `solutions` and `Statement` ("the number of solutions with `b ≤ X` is at most `C log log X` for all `X ≥ 3`, with one constant `C`") and `ConvergentStatement`; no external finiteness or classification status is recorded.
- `problems/harmonic-interval-second-floor/lean/README.md:59-67` — Under "Cited from the literature", bullets cite Erdős–Graham and the problem page, the authors' note `[so]` (`HarmonicInterval.main`, `HarmonicInterval.count_main`), and Lemmas 1, 4 and 8 of Lim–Steinerberger. Gao–Yuan is absent.
- `problems/harmonic-interval-second-floor/lean/README.md:73-75` — "### Scope / * The finiteness of the set of solutions is the next question. / * An explicit value of the constant `C` of `Statement` is a further question."
- `https://github.com/AOZHIER/erdos-288-log-bounds` — created 18 December 2026; description: "Logarithmic counting bounds, two-signed scale separation, effective constants, and Lean 4 core verification for Erdős–Graham Problem #288."
- `https://doi.org/10.5281/zenodo.25532621` — v0.3.0, created `2026-12-22T15:31:57Z`, "Harmonic Intervals, Singleton Finiteness, and Multi-Endpoint Counts (Erdős Problem #288)"; "Version v0.3.0 adds the standalone Lean formalization of singleton finiteness and exponential separation for Erdős Problem #288."
- `https://raw.githubusercontent.com/AOZHIER/erdos-288-log-bounds/main/erdos288-singleton/Erdos288/Statement.lean` — `theorem singleton_finite_harmonic : {t : ℕ × ℕ × ℕ | t.1 < t.2.1 ∧ 1 ≤ t.2.2 ∧ ∃ m : ℤ, harmonic t.2.1 - harmonic t.1 + 1 / (t.2.2:ℚ) = m}.Finite`.
- `https://doi.org/10.5281/zenodo.25619559` — v0.4.0, created `2026-12-25T03:29:14Z`, "Harmonic Intervals, Singleton Finiteness, Complete Classification, and Multi-Endpoint Counts (Erdős Problem #288)"; "$H_b - H_x + 1/c$ in Z has exactly six solutions ..." with effective bound $b<29{,}050{,}000$; "The general two-interval problem (both lengths unbounded) remains open."
- `https://doi.org/10.5281/zenodo.25630013` — v0.5.0, created `2026-12-25T13:00:20Z`, "Uniform Exponential Separation of Interval Harmonic Sums and Complete Classification of the Singleton-Tail Case of Erdős–Graham Problem #288"; "lowers the effective singleton-tail bound to b < 10,000,000 ... Retains the full Lean 4.36.0 formalization of ineffective +1/c finiteness."
- `https://raw.githubusercontent.com/AOZHIER/erdos-288-log-bounds/main/README.md` — Theorem 1.3: every triple $(x,b,c)$ with $0\le x<b$, $c\ge1$ and $H_b-H_x+1/c\in\mathbb Z$ obeys "b < 10{,}000{,}000"; Theorem 1.4: "exactly six solutions: overlapping (0,1,1), (0,2,2), (1,2,2) and unique three disjoint (c>b) solutions (0,3,6), (1,3,6), (2,6,20)." Under $x=a-1$, the value-one solutions are $[2,2]$ ($k=2$), $[2,3]$ ($k=6$) and $[3,6]$ ($k=20$).

## Reproduction

```sh
RAW=https://raw.githubusercontent.com/continuable-intelligence/continuable-intelligence-mathematical-results/d4a06d49ec8641a3e308f8447216cdc5d2685bb2
curl -sL "$RAW/problems/harmonic-interval-second-floor/README.md" | nl -ba | sed -n '3p;9p;11p;13p'
curl -sL "$RAW/problems/harmonic-interval-second-floor/lean/README.md" | nl -ba | sed -n '23,27p;59,67p;73,75p'

for id in 25532621 25619559 25630013; do
  curl -sL "https://zenodo.org/api/records/$id" | jq -r '[.metadata.title,.metadata.version,.created] | @tsv'
done
curl -sL https://raw.githubusercontent.com/AOZHIER/erdos-288-log-bounds/main/erdos288-singleton/Erdos288/Statement.lean | grep -n -A3 'singleton_finite_harmonic'
curl -sL https://raw.githubusercontent.com/AOZHIER/erdos-288-log-bounds/main/README.md | grep -nE 'Theorem 1\.3|Theorem 1\.4|10\{,\}000\{,\}000|exactly six solutions'
```

## Expected vs actual

| | |
|---|---|
| **Expected** | The record (dated 11 December 2026) should state at `README.md:3` and `lean/README.md:74` that finiteness of the value-one solution set is now proved by Gao–Yuan v0.3.0 (`singleton_finite_harmonic`, 22 December 2026), with the complete classification in v0.4.0/v0.5.0 (25 December 2026): exactly six triples, value-one solutions $[2,2]$, $[2,3]$, $[3,6]$, and $b<10{,}000{,}000$. The record's Theorems 1 and 2 should remain as independent earlier results, and the 11 December 2026 date and explicit-$C$ question should be retained. `README.md:13` and `lean/README.md:59-67` should add dated Gao–Yuan citations with repository and DOIs. |
| **Actual** | `README.md:3` says "whether these intervals are finitely many in all is the next question, and the theorems do not decide it"; `lean/README.md:74` says "The finiteness of the set of solutions is the next question."; the literature lists cite only Erdős–Graham, the problem page, the earlier note and Lim–Steinerberger, with no Gao–Yuan entry. |

## Proposed fix

Update only status and literature prose in `problems/harmonic-interval-second-floor/README.md` and `problems/harmonic-interval-second-floor/lean/README.md`; keep Theorem 1, Theorem 2, all definitions, Lean declarations, proofs and bounds unchanged.

1. **`README.md:3`** — Keep the record's description of its value-one second-floor results and its historical citation of Erdős–Graham. Replace "whether these intervals are finitely many in all is the next question, and the theorems do not decide it" with a dated note: Gao and Yuan's `AOZHIER/erdos-288-log-bounds` v0.3.0 (Zenodo `10.5281/zenodo.25532621`, 22 December 2026) proves `singleton_finite_harmonic` in Lean, settling finiteness of the value-one singleton tail (and all integer values); v0.4.0/v0.5.0 (`10.5281/zenodo.25619559`, `10.5281/zenodo.25630013`, 25 December 2026) give the complete classification of six triples with $b<10{,}000{,}000$, so the value-one solutions are exactly $[2,2]$, $[2,3]$ and $[3,6]$. State that the record is dated 11 December 2026, predates these releases, and its theorems remain independent.
2. **`README.md:13`** — Add a sentence after the earlier-note/Lim–Steinerberger comparison recording Gao–Yuan's v0.3.0 Lean finiteness proof and v0.4.0/v0.5.0 complete classification with the six-triple list, value-one pairs and bound; keep all existing comparisons.
3. **`lean/README.md:59-67`** — Add dated bullets under "Cited from the literature" for the Gao–Yuan repository and v0.3.0/v0.4.0/v0.5.0, including `singleton_finite_harmonic`, the six triples and $b<10{,}000{,}000$; mark them as external results not checked in this project's Lean, and keep the `[so]` and Lim–Steinerberger bullets.
4. **`lean/README.md:73-75`** — Replace the bullet "The finiteness of the set of solutions is the next question." with the current status: finiteness is proved externally by Gao–Yuan v0.3.0 (Lean) and the value-one case is completely classified in v0.5.0; note that these are not checked in this project's Lean, and keep "An explicit value of the constant `C` of `Statement` is a further question" (separating the record's explicit-count goal from the external classification).

## Acceptance criteria

- [ ] `README.md:3` no longer calls finiteness of the solution set "the next question"; it cites Gao–Yuan v0.3.0 (22 December 2026) and v0.4.0/v0.5.0 (25 December 2026), the six triples, value-one solutions $[2,2]$, $[2,3]$, $[3,6]$, and $b<10{,}000{,}000$, while preserving the record's own statements and independence.
- [ ] `README.md:13` adds Gao–Yuan with dates, repository and DOIs without removing the earlier-note or Lim–Steinerberger comparison.
- [ ] `lean/README.md:59-67` adds dated Gao–Yuan literature bullets under the existing "Cited from the literature" list.
- [ ] `lean/README.md:73-75` no longer states that finiteness is an open "next question"; it marks the external finiteness/classification results as not checked in this project's Lean and retains the explicit-$C$ question.
- [ ] The record's Theorems 1 and 2, formal statements, Lean declarations and proofs remain unchanged.
