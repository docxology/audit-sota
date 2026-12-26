---
id: ISSUE-109
title: "harmonic-interval-value-two omits Gao and Yuan's Lean singleton-finiteness proof and complete classification"
severity: medium
priority: P2
category: attribution
labels: ["attribution", "literature"]
confidence: high
submit_ready: true
affected: ["problems/harmonic-interval-value-two/README.md:3,47", "problems/harmonic-interval-value-two/lean/README.md:22-26,46-65", "https://github.com/AOZHIER/erdos-288-log-bounds", "https://doi.org/10.5281/zenodo.25532621", "https://doi.org/10.5281/zenodo.25619559", "https://doi.org/10.5281/zenodo.25630013", "commit d4a06d49ec8641a3e308f8447216cdc5d2685bb2"]
source_finding_ids: []
source_candidate_ids: []
---

## Summary

The record (dated 11 December 2026) proves a gcd-bounded value-two finiteness theorem, and at `problems/harmonic-interval-value-two/README.md:3` calls the unrestricted singleton-tail question "the next question": "whether there are finitely many such intervals in all is the next question." Its literature review (`README.md:47`, `lean/README.md:46-65`) ends with a search dated 10 December 2026 and cites no result from Qikai Gao and Ao Yuan. The Lean notes correctly limit the scope of the record's own theorem (`lean/README.md:22-26`: "the statement answers neither the sentence nor the formal variant"), but do not record that the formal variant `erdos_288.variants.i2_card_eq_1` has since been settled externally.

Gao and Yuan's `AOZHIER/erdos-288-log-bounds` (repository created 18 December 2026) released:

- **v0.3.0** (Zenodo `10.5281/zenodo.25532621`, created `2026-12-22T15:31:57Z`): "adds the standalone Lean formalization of singleton finiteness and exponential separation for Erdős Problem #288", proving `singleton_finite_harmonic` — the set of triples $(x,b,c)$ with $0\le x<b$, $c\ge1$ and $H_b-H_x+1/c\in\mathbb Z$ is finite. Setting $x=a-1$ is exactly the record's formal variant `i2_card_eq_1`.
- **v0.4.0** (`10.5281/zenodo.25619559`, created `2026-12-25T03:29:14Z`) and **v0.5.0** (`10.5281/zenodo.25630013`, created `2026-12-25T13:00:20Z`): complete classification of $H_b-H_x+1/c\in\mathbb Z$ as exactly six triples $(0,1,1),(0,2,2),(1,2,2),(0,3,6),(1,3,6),(2,6,20)$, with unconditional bound $b<10{,}000{,}000$ in v0.5.0 ($b<29{,}050{,}000$ in v0.4.0). For value two this gives exactly $[1,1]$ ($k=1$), $[1,2]$ ($k=2$) and $[1,3]$ ($k=6$).

The record's Theorem 1, explicit constants and 11 December 2026 proof remain valid and independent; the defect is stale literature status and missing later attribution. Gao-Yuan state that the general two-interval problem remains open.

## Impact

Readers of `README.md:3,47` and `lean/README.md:22-26,46-65` may believe the unrestricted value-two singleton finiteness question and formal-conjectures `i2_card_eq_1` are still open beyond the record's gcd-bounded theorem, and may miss the Lean 4 finiteness proof and the complete classification with bound $b<10{,}000{,}000$. The record's own gcd-bounded finiteness theorem remains valid.

## Evidence

- `problems/harmonic-interval-value-two/README.md:3` — "recorded there as \"still open even if $`|I_2|=1`$\", and its formal version `erdos_288.variants.i2_card_eq_1` in formal-conjectures asks that the set of triples ... be finite. The value $`2`$ and the bound on the greatest common divisor are ours; whether there are finitely many such intervals in all is the next question. A statement for the value $`2`$ with a bound on the greatest common divisor was not found by the recorded search of 10 December 2026."
- `problems/harmonic-interval-value-two/README.md:47` — "The record of the search of 10 December 2026 covers GitHub repositories, the Left to Solve pages and the texts above." The list cites Erdős–Graham, the problem page, formal-conjectures, Lim–Steinerberger, Cohn, Fatou–Dujella, Canter, Nayak, Left to Solve notes and Henriksson; Gao–Yuan is absent.
- `problems/harmonic-interval-value-two/lean/README.md:23-26` — "its formal version `erdos_288.variants.i2_card_eq_1` of formal-conjectures: finiteness for all integer values and all intervals. No source asks for the value 2 with a bound on `gcd (2 a - 1) (2 b + 1)`; that restriction and the value are ours, so the statement answers neither the sentence nor the formal variant."
- `problems/harmonic-interval-value-two/lean/README.md:46-65` — "## Cited from the literature ... These are cited in the note in unnumbered remarks and are not checked in Lean." Lists Erdős–Graham, Bloom/erdosproblems.com/288, formal-conjectures, Canter, Nayak, Left to Solve notes, Henriksson, Lim–Steinerberger, Cohn and Dujella; no Gao–Yuan entry.
- `https://github.com/AOZHIER/erdos-288-log-bounds` — created 18 December 2026; description: "Logarithmic counting bounds, two-signed scale separation, effective constants, and Lean 4 core verification for Erdős–Graham Problem #288."
- `https://doi.org/10.5281/zenodo.25532621` — v0.3.0, created `2026-12-22T15:31:57Z`, "Harmonic Intervals, Singleton Finiteness, and Multi-Endpoint Counts (Erdős Problem #288)"; "Version v0.3.0 adds the standalone Lean formalization of singleton finiteness and exponential separation for Erdős Problem #288."
- `https://raw.githubusercontent.com/AOZHIER/erdos-288-log-bounds/main/erdos288-singleton/Erdos288/Statement.lean` — `theorem singleton_finite_harmonic : {t : ℕ × ℕ × ℕ | t.1 < t.2.1 ∧ 1 ≤ t.2.2 ∧ ∃ m : ℤ, harmonic t.2.1 - harmonic t.1 + 1 / (t.2.2:ℚ) = m}.Finite`.
- `https://doi.org/10.5281/zenodo.25619559` — v0.4.0, created `2026-12-25T03:29:14Z`, "Harmonic Intervals, Singleton Finiteness, Complete Classification, and Multi-Endpoint Counts (Erdős Problem #288)"; "H_b - H_x + 1/c in Z has exactly six solutions ... and an explicit effective bound b < 29,050,000"; "The general two-interval problem (both lengths unbounded) remains open."
- `https://doi.org/10.5281/zenodo.25630013` — v0.5.0, created `2026-12-25T13:00:20Z`, "Uniform Exponential Separation of Interval Harmonic Sums and Complete Classification of the Singleton-Tail Case of Erdős–Graham Problem #288"; "lowers the effective singleton-tail bound to b < 10,000,000 ... Retains the full Lean 4.36.0 formalization of ineffective +1/c finiteness."
- `https://raw.githubusercontent.com/AOZHIER/erdos-288-log-bounds/main/README.md` — Theorem 1.3: every triple $(x,b,c)$ with $0\le x<b$, $c\ge1$ and $H_b-H_x+1/c\in\mathbb Z$ obeys "b < 10{,}000{,}000"; Theorem 1.4: "exactly six solutions: overlapping (0,1,1), (0,2,2), (1,2,2) and unique three disjoint (c>b) solutions (0,3,6), (1,3,6), (2,6,20)". With $x=a-1$, the value-two pairs are $[1,1]$ ($k=1$), $[1,2]$ ($k=2$) and $[1,3]$ ($k=6$); the value-one pairs are $[2,2]$ ($k=2$), $[2,3]$ ($k=6$) and $[3,6]$ ($k=20$).

## Reproduction

```sh
RAW=https://raw.githubusercontent.com/continuable-intelligence/continuable-intelligence-mathematical-results/d4a06d49ec8641a3e308f8447216cdc5d2685bb2
curl -sL "$RAW/problems/harmonic-interval-value-two/README.md" | nl -ba | sed -n '3p;47p'
curl -sL "$RAW/problems/harmonic-interval-value-two/lean/README.md" | nl -ba | sed -n '23,26p;46,65p'

curl -sL https://api.github.com/repos/AOZHIER/erdos-288-log-bounds | jq -r '.created_at,.description'
for id in 25532621 25619559 25630013; do
  curl -sL "https://zenodo.org/api/records/$id" | jq -r '[.metadata.title,.metadata.version,.created] | @tsv'
done
curl -sL https://raw.githubusercontent.com/AOZHIER/erdos-288-log-bounds/main/erdos288-singleton/Erdos288/Statement.lean | grep -n -A3 'singleton_finite_harmonic'
curl -sL https://raw.githubusercontent.com/AOZHIER/erdos-288-log-bounds/main/README.md | grep -nE 'Theorem 1\.3|Theorem 1\.4|10\{,\}000\{,\}000|exactly six solutions'
```

## Expected vs actual

| | |
|---|---|
| **Expected** | The record, dated 11 December 2026 and predating Gao–Yuan's releases, should carry a current status note at `README.md:3` and `lean/README.md:22-26` stating that v0.3.0 (22 December 2026) proves singleton finiteness in Lean (`singleton_finite_harmonic`, matching `i2_card_eq_1`) and that v0.4.0/v0.5.0 (25 December 2026) give the complete six-triple classification with $b<10{,}000{,}000$ (value-two pairs $[1,1]$, $[1,2]$, $[1,3]$), while the general two-interval problem remains open. The literature lists at `README.md:47` and `lean/README.md:46-65` should add dated Gao–Yuan entries with repository and DOIs. The record's own theorem and 10 December 2026 search scope remain intact. |
| **Actual** | `README.md:3` still calls unrestricted finiteness "the next question" and quotes "still open even if $|I_2|=1$" without noting the later Lean proof or classification; `README.md:47` and `lean/README.md:46-65` end at the 10 December 2026 search and omit Gao–Yuan entirely; `lean/README.md:23-26` describes `i2_card_eq_1` as a source question without recording that it has since been settled. |

## Proposed fix

Update only the status and literature prose in `problems/harmonic-interval-value-two/README.md` and `problems/harmonic-interval-value-two/lean/README.md`; leave Theorem 1, Corollary 2, Proposition 3, all proofs, explicit constants and Lean declarations unchanged.

1. **`README.md:3`** — Keep the record's own gcd-bounded statement and the quote from the problem page as historical context. Replace "whether there are finitely many such intervals in all is the next question" with a dated status note: Gao and Yuan's `AOZHIER/erdos-288-log-bounds` v0.3.0 (Zenodo `10.5281/zenodo.25532621`, 22 December 2026) proves `singleton_finite_harmonic` in Lean, which under $x=a-1$ is `erdos_288.variants.i2_card_eq_1`, and v0.4.0/v0.5.0 (`10.5281/zenodo.25619559`, `10.5281/zenodo.25630013`, 25 December 2026) prove exactly six triples for $H_b-H_x+1/c\in\mathbb Z$ with $b<10{,}000{,}000$; state that the reference to "still open even if $|I_2|=1$" is a historical problem-page record, and that the general two-interval problem remains open. Note that the record's search of 10 December 2026 predates these releases and that its own proof remains independent.
2. **`README.md:47`** — Add Gao and Yuan to the "Cited from the literature" paragraph with repository URL, v0.3.0/v0.4.0/v0.5.0 DOIs and dates, the Lean theorem name, the six-solution list and the $b<10{,}000{,}000$ bound; keep every existing citation and comparison.
3. **`lean/README.md:22-26`** — Keep the accurate scope sentence that the record's own gcd-bounded value-two statement answers neither the general sentence nor the formal variant, and add that the formal variant `i2_card_eq_1` is now proved by `singleton_finite_harmonic` in Gao–Yuan v0.3.0 and that the value-two case is completely classified in v0.5.0; mark these as external results not checked in this project's Lean.
4. **`lean/README.md:46-65`** — Add dated bullets under "Cited from the literature" for the Gao–Yuan repository and v0.3.0/v0.4.0/v0.5.0, including the six triples and $b<10{,}000{,}000$; do not change the record's own declarations or axiom list.

## Acceptance criteria

- [ ] `README.md:3` no longer calls unrestricted value-two singleton finiteness "the next question"; it cites Gao–Yuan v0.3.0 (22 December 2026, `singleton_finite_harmonic` / `i2_card_eq_1`) and v0.4.0/v0.5.0 (25 December 2026) complete classification with $b<10{,}000{,}000$, while retaining the record's own gcd-bounded theorem and independence claim.
- [ ] `README.md:47` adds Gao–Yuan with repository URL, v0.3.0/v0.4.0/v0.5.0 DOIs and dates, the six-solution list, the value-two pairs $[1,1]$, $[1,2]$, $[1,3]$, and preserves all prior citations.
- [ ] `lean/README.md:22-26` preserves the scope limitation of the record's own theorem while noting that `i2_card_eq_1` is now proved externally by `singleton_finite_harmonic`, not checked in this project's Lean.
- [ ] `lean/README.md:46-65` adds dated Gao–Yuan literature bullets under the existing list.
- [ ] The record's Theorem 1, Corollary 2, Proposition 3, proofs, examples and Lean declarations remain unchanged.
