---
id: ISSUE-100
title: "harmonic-interval-value-two-count omits Gao and Yuan's Lean singleton-finiteness proof and complete classification"
severity: medium
priority: P2
category: attribution
labels: ["attribution", "literature"]
confidence: high
submit_ready: true
affected: ["problems/harmonic-interval-value-two-count/README.md:43-45,64", "https://github.com/AOZHIER/erdos-288-log-bounds", "https://doi.org/10.5281/zenodo.25405572", "https://doi.org/10.5281/zenodo.25532621", "https://doi.org/10.5281/zenodo.25552148", "https://doi.org/10.5281/zenodo.25619559", "https://doi.org/10.5281/zenodo.25630013", "commit d4a06d49ec8641a3e308f8447216cdc5d2685bb2"]
source_finding_ids: []
source_candidate_ids: []
---

## Summary

The record (dated 23 December 2026) frames the singleton-tail problem in README.md:43 as an open question beyond $\mathcal R$: "Whether $\mathcal R$ is finite is the next question; beyond it stands the question of formal-conjectures for every integer value, whether only finitely many triples $(a,b,k)$ of positive integers with $a\le b$ have $\sum_{m=a}^b1/m+1/k\in\mathbb N$." It then states at README.md:45 that "[t]wo unrefereed texts make claims on such pairs of intervals" (OpenAI Codex and C. Davis; J. He with OpenAI Codex agents) and repeats in the credits at README.md:64 that the earlier fixed-total argument is only credited to c1-06 "cited, not read".

This omits Qikai Gao and Ao Yuan's project `github.com/AOZHIER/erdos-288-log-bounds`, which addresses exactly this question: v0.2.0-preprint (Zenodo 10.5281/zenodo.25405572, created 19 December 2026); v0.3.0 (Zenodo 10.5281/zenodo.25532621, created 22 December 2026), containing a Lean 4 proof of `singleton_finite_harmonic`; v0.3.1 (Zenodo 10.5281/zenodo.25552148, created 23 December 2026 04:39Z), extending the Lean archive; and v0.4.0 (Zenodo 10.5281/zenodo.25619559) and v0.5.0 (Zenodo 10.5281/zenodo.25630013), both created 25 December 2026, giving a complete classification with the unconditional bound $b<10{,}000{,}000$ and the full list of solutions, including the total-2 ones.

Their theorem covers every integer triple $(x,b,c)$ with $0\le x<b$, $c\ge1$ and $H_b-H_x+1/c\in\mathbb Z$ (with $H_0=0$). Since the record's singleton-tail question is precisely $\sum_{m=a}^b1/m+1/k\in\mathbb N$ (set $x=a-1$), including the fixed total 2 counted by the record, that question is settled by Gao and Yuan's theorem. This issue is attribution and literature status only: the record's own theorem statements and explicit count bounds are unaffected and should remain as stated.

## Impact

Readers may believe the singleton-tail problem for $\sum_{m=a}^b1/m+1/k\in\mathbb N$ (including fixed total 2) remains open beyond the record's $\mathcal R$ question, and may miss both the Lean 4 finiteness proof and the complete finite classification $b<10{,}000{,}000$ with its six-solution list. The record's explicit count bound $B+3\log\log X+6$ remains its own independent contribution, but the priority and open-problem framing in README.md:43-45 and the source credits in README.md:64 are stale and incomplete.

## Evidence

- `problems/harmonic-interval-value-two-count/README.md:43` — "Whether $\mathcal R$ is finite is the next question; beyond it stands the question of formal-conjectures for every integer value, whether only finitely many triples $(a,b,k)$ of positive integers with $a\le b$ have $\sum_{m=a}^b1/m+1/k\in\mathbb N$." This presents the singleton-tail finiteness question as pending, with no mention of Gao and Yuan.
- `problems/harmonic-interval-value-two-count/README.md:45` — "Two unrefereed texts make claims on such pairs of intervals; they are claims and are not checked in Lean..." The two texts cited there are OpenAI Codex and C. Davis, and J. He with OpenAI Codex agents; Gao and Yuan are absent despite having a Lean 4 proof and an exact classification.
- `problems/harmonic-interval-value-two-count/README.md:64` — Credits the earlier fixed-total argument only indirectly ("the earlier argument for fixed totals that the audit of the latter credits to c1-06 (cited, not read, as reported there)") and does not name Gao and Yuan.
- `https://github.com/AOZHIER/erdos-288-log-bounds` — Qikai Gao and Ao Yuan, "Harmonic Intervals, Singleton Complete Classification, and Multi-Endpoint Counts (Erdős Problem #288)".
- `https://doi.org/10.5281/zenodo.25405572` — v0.2.0-preprint, created 19 December 2026.
- `https://doi.org/10.5281/zenodo.25532621` — v0.3.0, created 22 December 2026; full Lean 4 proof of ineffective singleton finiteness, including `singleton_finite_harmonic`.
- `https://doi.org/10.5281/zenodo.25552148` — v0.3.1, created 23 December 2026 04:39Z.
- `https://doi.org/10.5281/zenodo.25619559` and `https://doi.org/10.5281/zenodo.25630013` — v0.4.0 and v0.5.0, both created 25 December 2026. v0.4.0 classifies all solutions with $b<29{,}050{,}000$; v0.5.0 sharpens the explicit bound to $b<10{,}000{,}000$.
- `https://raw.githubusercontent.com/AOZHIER/erdos-288-log-bounds/main/erdos288-singleton/Erdos288/Statement.lean` — `theorem singleton_finite_harmonic : {t : ℕ × ℕ × ℕ | t.1 < t.2.1 ∧ 1 ≤ t.2.2 ∧ ∃ m : ℤ, harmonic t.2.1 - harmonic t.1 + 1 / (t.2.2:ℚ) = m}.Finite`. With $x=t_1$, $b=t_2.1$, $c=t_2.2$, this is exactly the finite-solution statement for $0\le x<b$, $c\ge1$, $H_b-H_x+1/c\in\mathbb Z$; setting $x=a-1$ gives the record's $\sum_{m=a}^b1/m+1/k\in\mathbb N$ formulation.
- `https://raw.githubusercontent.com/AOZHIER/erdos-288-log-bounds/main/README.md` — v0.5.0 Theorem 1.3 states: every integer triple $(x,b,c)$ with $0\le x<b$, $c\ge1$ satisfying $H_b-H_x+1/c\in\mathbb Z$ obeys $b<10{,}000{,}000$; Theorem 1.4 lists exactly six solutions, $(0,1,1),(0,2,2),(1,2,2),(0,3,6),(1,3,6),(2,6,20)$. Translated to $(a,b,k)$ with $a=x+1$, the three total-2 solutions are $(1,1,1),(1,2,2),(1,3,6)$, matching the record's examples at README.md:19; the other three have total 1, including $(2,2,2)$ which is not in $\mathcal S$ for total 2. The README also records that the $b<10{,}000{,}000$ classification is a paper + exact `Fraction`/SymPy proof (Tier 2) while the Lean 4 proof (Tier 3) establishes ineffective finiteness (`singleton_finite_harmonic`), so the distinction should be stated accurately.

## Reproduction

```sh
RAW=https://raw.githubusercontent.com/continuable-intelligence/continuable-intelligence-mathematical-results/d4a06d49ec8641a3e308f8447216cdc5d2685bb2
curl -sL "$RAW/problems/harmonic-interval-value-two-count/README.md" | nl -ba | sed -n '43p;45p;64p'

# Gao-Yuan Zenodo versions and creation timestamps
curl -sL https://zenodo.org/api/records/25405572 | jq -r '.metadata.title, .created, .metadata.publication_date'
curl -sL https://zenodo.org/api/records/25532621 | jq -r '.metadata.title, .created, .metadata.publication_date'
curl -sL https://zenodo.org/api/records/25552148 | jq -r '.metadata.title, .created, .metadata.publication_date'
curl -sL https://zenodo.org/api/records/25619559 | jq -r '.metadata.title, .created, .metadata.publication_date'
curl -sL https://zenodo.org/api/records/25630013 | jq -r '.metadata.title, .created, .metadata.publication_date'

# Lean theorem statement and scope
curl -sL https://raw.githubusercontent.com/AOZHIER/erdos-288-log-bounds/main/erdos288-singleton/Erdos288/Statement.lean | grep -n -A3 'singleton_finite_harmonic'

# Complete classification, explicit bound, and solution list
curl -sL https://raw.githubusercontent.com/AOZHIER/erdos-288-log-bounds/main/README.md | grep -nE 'Theorem 1\.3|Theorem 1\.4|10\{,\}000\{,\}000|exactly six solutions|29\{,\}050'
```

## Expected vs actual

| | |
|---|---|
| **Expected** | README.md:43-45 and :64 should cite Gao and Yuan's `erdos-288-log-bounds` project with the v0.2.0/v0.3.0/v0.3.1/v0.4.0/v0.5.0 dates and DOIs, state that their theorem covers $0\le x<b$, $c\ge1$, $H_b-H_x+1/c\in\mathbb Z$ so the record's singleton-tail question including fixed total 2 is settled, and record that the Lean 4 proof (v0.3.0/v0.3.1) proves finiteness while the complete classification $b<10{,}000{,}000$ and solution list (v0.4.0/v0.5.0) are exact-computation paper proofs. The record's own explicit count bound and theorem statements should remain intact. |
| **Actual** | README.md:43 calls the singleton-tail question the next question "beyond" $\mathcal R$; README.md:45 says only two unrefereed texts make claims; README.md:64 credits fixed totals only via c1-06. Gao and Yuan's Lean proof and complete classification are omitted. |

## Proposed fix

Update `problems/harmonic-interval-value-two-count/README.md` only; leave all theorem statements, the explicit count bound $B+3\log\log X+6$, proofs and Lean declarations unchanged.

1. At README.md:43, replace the stale "beyond it stands" framing with an explicit note that the singleton-tail question (including fixed total 2) is settled by Gao and Yuan, while the finiteness of the record's own set $\mathcal R$ remains open. Keep the formal-conjectures formulation as context.
2. At README.md:45, change "Two unrefereed texts" to include Gao and Yuan as a third text (keeping the OpenAI Codex/C. Davis and J. He citations), with the repository URL and version DOIs/dates. State precisely that their theorem covers $0\le x<b$, $c\ge1$, $H_b-H_x+1/c\in\mathbb Z$ and therefore the record's singleton-tail question with $\sum_{m=a}^b1/m+1/k\in\mathbb N$ (set $x=a-1$); summarize the Lean 4 proof of `singleton_finite_harmonic` (v0.3.0/v0.3.1) and the complete classification $b<10{,}000{,}000$ with its solution list, including total 2 (v0.4.0/v0.5.0).
3. At README.md:64, add Gao and Yuan to the credited literature and update the fixed-total attribution to cite the v0.3.0/v0.3.1 Lean proof and v0.4.0/v0.5.0 classification, retaining the existing c1-06 note.
4. State the unrefereed status and distinguish Lean-checked finiteness from the exact-computation classification, matching the record's existing citation style.

## Acceptance criteria

- [ ] README.md:43 no longer presents the singleton-tail question as unresolved beyond $\mathcal R$, and explicitly distinguishes it from the record's own explicit count bound.
- [ ] README.md:45 cites Qikai Gao and Ao Yuan (`github.com/AOZHIER/erdos-288-log-bounds`) with the Zenodo DOIs and dates for v0.2.0-preprint (19 December 2026), v0.3.0 (22 December 2026), v0.3.1 (23 December 2026 04:39Z), and v0.4.0/v0.5.0 (25 December 2026).
- [ ] The citation states the scope $0\le x<b$, $c\ge1$, $H_b-H_x+1/c\in\mathbb Z$, the Lean 4 proof of `singleton_finite_harmonic`, and the complete classification $b<10{,}000{,}000$ with its six solutions including the total-2 ones.
- [ ] README.md:64 credits Gao and Yuan and no longer leaves the fixed-total question attributed only through c1-06.
- [ ] The record's theorem statements, explicit count bound $B+3\log\log X+6$, proofs, and Lean declarations remain unchanged.
