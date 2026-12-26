---
id: ISSUE-105
title: "harmonic-interval-comparable omits December status results from jasonjche/erdos-288 and Gao–Yuan's singleton classification"
severity: medium
priority: P2
category: attribution
labels: ["attribution", "literature"]
confidence: high
submit_ready: true
affected: ["problems/harmonic-interval-comparable/README.md:9,39", "problems/harmonic-interval-comparable/lean/README.md:79-80,88-89", "https://github.com/jasonjche/erdos-288", "https://github.com/jasonjche/erdos-288/blob/main/results/moment-separation/MomentCase.lean", "https://github.com/AOZHIER/erdos-288-log-bounds", "https://doi.org/10.5281/zenodo.25532621", "https://doi.org/10.5281/zenodo.25630013", "commit d4a06d49ec8641a3e308f8447216cdc5d2685bb2"]
source_finding_ids: []
source_candidate_ids: []
---

## Summary

The record dates its kernel proof to 4 December 2026 (`lean/README.md:88-89`), and its literature discussion (`README.md:39`, `lean/README.md:79-80`) stops at Nayak, Canter, the 28 November 2026 `scale-separation.md` note, and the Left to Solve agent notes of 1–2 December 2026. Two later December developments are absent from the 23 December 2026 snapshot:

1. **`jasonjche/erdos-288`** (repository created 17 December 2026; accompanying note dated 16 December 2026). Its `results/moment-separation/MomentCase.lean` proves `Erdos288.moment_case`: only finitely many unordered pairs of intervals with integer reciprocal sum satisfy
   $$100\log\log m\,\log s \le (\log m)^2,$$
   where $m=\min(b,d)$ and $s=\max(a,c)$ are the smaller right endpoint and larger left endpoint; intervals may overlap. The repository README observes that for each fixed positive $A$ only finitely many solutions have $s\le m^A$, which on the record's set $\mathcal S_K$ implies Theorem 1 for every fixed $K$.
2. **Qikai Gao and Ao Yuan, `AOZHIER/erdos-288-log-bounds`**. Version v0.3.0 (Zenodo `10.5281/zenodo.25532621`, created 22 December 2026, before the snapshot) proves `singleton_finite_harmonic` in Lean and the `formal-conjectures` statement `i2_card_eq_1`. Version v0.5.0 (Zenodo `10.5281/zenodo.25630013`, created 25 December 2026, after the snapshot but now public) gives the complete singleton classification with unconditional bound $b<10{,}000{,}000$ and the exact six-solution list.

`README.md:39` still says that "For a single upper element the localization appears in agent notes on Left to Solve of 1 and 2 December 2026", and `lean/README.md:79-80` attributes the single-upper-element localization only to those notes. The record's own theorem statements, 4 December kernel proof, and independence claims remain valid; this is a later-status and attribution omission.

## Impact

Readers of `README.md:9` and `:39` and of `lean/README.md:79-80,88-89` may believe the record's December literature survey is current and that singleton/localization results rest only on the 1–2 December Left to Solve notes. They will miss the 17 December Lean finiteness theorem for the moment-separation range (which independently implies Theorem 1 for each fixed $K$), the 22 December Lean proof of `singleton_finite_harmonic` and `i2_card_eq_1`, and the 25 December complete singleton classification $b<10{,}000{,}000$. The record's own proofs remain valid and independent.

## Evidence

- `problems/harmonic-interval-comparable/README.md:9` — "**Theorem 1.** For every $`K\ge0`$ the set $`\mathcal S_K`$ is finite."
- `problems/harmonic-interval-comparable/README.md:39` — "A stronger statement along disjoint solutions was posted on 28 November 2026 in the unrefereed note scale-separation.md of the repository 1337isnot1337/solved-conjectures; Theorem 2 was obtained independently, and for disjoint pairs Theorem 1 follows from that statement. For a single upper element the localization appears in agent notes on Left to Solve of 1 and 2 December 2026."
- `problems/harmonic-interval-comparable/lean/README.md:79-80` — "Left to Solve, agent notes of 1 and 2 December 2026 on `Erdos288.erdos_288.variants.i2_card_eq_1`: the localization for a single upper element."
- `problems/harmonic-interval-comparable/lean/README.md:88-89` — "That the statement of scale-separation.md is stronger than Theorem 2 along disjoint solutions, and that Theorem 2 was obtained independently of it (kernel proof 2026-12-04) (remark after Theorem 2)."
- `https://github.com/jasonjche/erdos-288` — Created 17 December 2026; description: "Work in progress on Erdős problem #288. Lean proofs of restricted results, computational checks and research drafts. The full problem remains unresolved here." `results/moment-separation/note.pdf` is dated 16 December 2026.
- `https://github.com/jasonjche/erdos-288/blob/main/results/moment-separation/MomentCase.lean` — `theorem moment_case` proves `Set.Finite` of tuples with $1\le a\le b$, $1\le c\le d$, integer reciprocal sum and $100\log\log(\min b\,d)\log(\max a\,c)\le(\log(\min b\,d))^2$. The proof uses `HarmonicSieve.finite_moment` and symmetry between the two intervals; the file ends with `#print axioms HarmonicSieve.finite_moment` and `#print axioms Erdos288.moment_case`.
- `https://github.com/jasonjche/erdos-288/blob/main/README.md` — "Let $m=\\min(b,d)$ and $s=\\max(a,c)$. The formal result Erdos288.moment_case proves that only finitely many solutions satisfy $100\\log\\log m\\,\\log s \\le (\\log m)^2$. In particular, for each fixed positive exponent $A$, only finitely many solutions have $s\\le m^A$." Since on $\mathcal S_K$ one has $s\le\max(b,d)\le(\min(b,d))^K=m^K$, this gives Theorem 1 for each fixed $K$.
- `https://github.com/AOZHIER/erdos-288-log-bounds` — Qikai Gao and Ao Yuan, project on Erdős Problem 288; repository created 18 December 2026, with releases v0.2.0-preprint through v0.5.0.
- `https://doi.org/10.5281/zenodo.25532621` — v0.3.0, created 22 December 2026: "Harmonic Intervals, Singleton Finiteness, and Multi-Endpoint Counts (Erdős Problem #288)"; contains the Lean 4 proof of `singleton_finite_harmonic` and the formal-conjectures statement `i2_card_eq_1`.
- `https://raw.githubusercontent.com/AOZHIER/erdos-288-log-bounds/main/erdos288-singleton/Erdos288/Statement.lean` — `theorem singleton_finite_harmonic : {t : ℕ × ℕ × ℕ | t.1 < t.2.1 ∧ 1 ≤ t.2.2 ∧ ∃ m : ℤ, harmonic t.2.1 - harmonic t.1 + 1 / (t.2.2:ℚ) = m}.Finite`.
- `https://doi.org/10.5281/zenodo.25630013` — v0.5.0, created 25 December 2026: "Uniform Exponential Separation of Interval Harmonic Sums and Complete Classification of the Singleton-Tail Case of Erdős–Graham Problem #288". README Theorem 1.3 gives the unconditional bound $b<10{,}000{,}000$; Theorem 1.4 gives exactly six solutions to $H_b-H_x+1/c\in\mathbb Z$, namely $(0,1,1),(0,2,2),(1,2,2),(0,3,6),(1,3,6),(2,6,20)$.

## Reproduction

```sh
RAW=https://raw.githubusercontent.com/continuable-intelligence/continuable-intelligence-mathematical-results/d4a06d49ec8641a3e308f8447216cdc5d2685bb2
curl -sL "$RAW/problems/harmonic-interval-comparable/README.md" | nl -ba | sed -n '9p;39p'
curl -sL "$RAW/problems/harmonic-interval-comparable/lean/README.md" | nl -ba | sed -n '79,80p;88,89p'

# jasonjche/erdos-288 repo date, note date, and Lean theorem
curl -sL https://api.github.com/repos/jasonjche/erdos-288 | jq -r '.created_at,.description'
curl -sL https://raw.githubusercontent.com/jasonjche/erdos-288/main/results/moment-separation/MomentCase.lean | grep -n -A8 'theorem moment_case'
curl -sL https://raw.githubusercontent.com/jasonjche/erdos-288/main/README.md | grep -n -A6 'Let \$m='

# Gao-Yuan v0.3.0 and v0.5.0 dates and Lean statement
curl -sL https://zenodo.org/api/records/25532621 | jq -r '.metadata.title,.created,.metadata.version,.doi'
curl -sL https://zenodo.org/api/records/25630013 | jq -r '.metadata.title,.created,.metadata.version,.doi'
curl -sL https://raw.githubusercontent.com/AOZHIER/erdos-288-log-bounds/main/erdos288-singleton/Erdos288/Statement.lean | grep -n -A3 'singleton_finite_harmonic'
curl -sL https://raw.githubusercontent.com/AOZHIER/erdos-288-log-bounds/main/README.md | grep -nE 'Theorem 1\.3|Theorem 1\.4|10\{,\}000\{,\}000|exactly six solutions'
```

## Expected vs actual

| | |
|---|---|
| **Expected** | `README.md:9` (or an immediately following status note) and `README.md:39` should disclose the 16–17 December 2026 `jasonjche/erdos-288` moment-separation theorem showing that for each fixed $K$ only finitely many solutions have $s\le m^K$, hence independently implying Theorem 1 for each fixed $K$, while retaining the record's 4 December proof as independent. `README.md:39` and Lean `README.md:79-80` should cite Gao and Yuan's v0.3.0 Lean proof of `singleton_finite_harmonic` / `i2_card_eq_1` (22 December 2026) and the v0.5.0 complete singleton classification $b<10{,}000{,}000$ (25 December 2026), distinguishing them from the earlier 1–2 December Left to Solve notes. `lean/README.md:88-89` should keep the 4 December kernel-proof date while noting the later independent results. |
| **Actual** | `README.md:9` states Theorem 1 with no status note; `README.md:39` and `lean/README.md:79-80` attribute the single-upper-element localization only to the 1–2 December Left to Solve notes; `lean/README.md:88-89` records only the 4 December kernel date and the 28 November scale-separation comparison. The two later December items are omitted. |

## Proposed fix

Update only the literature/status prose in `problems/harmonic-interval-comparable/README.md` and `problems/harmonic-interval-comparable/lean/README.md`. Keep Theorem 1, Theorem 2, all proofs, the 4 December kernel-proof date, and all independence claims unchanged.

1. **`README.md:9`** — Keep the theorem statement unchanged; add a short note immediately after it (or in the attribution paragraph at `:39`) stating that `jasonjche/erdos-288` (`results/moment-separation/MomentCase.lean`, repository created 17 December 2026, note dated 16 December 2026) proves finiteness of pairs with $100\log\log m\log s\le(\log m)^2$ where $m=\min(b,d)$, $s=\max(a,c)$, allowing overlapping intervals, and that for each fixed $K$ this implies Theorem 1 on $\mathcal S_K$; state that the record's kernel proof is dated 4 December 2026 and remains independent.
2. **`README.md:39`** — Add a sentence after the scale-separation discussion citing `jasonjche/erdos-288` with its date and URL. Replace "For a single upper element the localization appears in agent notes on Left to Solve of 1 and 2 December 2026" with a statement that the 1–2 December Left to Solve notes gave an earlier localization for a single upper element, and that Gao and Yuan's `AOZHIER/erdos-288-log-bounds` v0.3.0 (Zenodo `10.5281/zenodo.25532621`, 22 December 2026) proves `singleton_finite_harmonic` in Lean and `i2_card_eq_1` in formal-conjectures, while v0.5.0 (Zenodo `10.5281/zenodo.25630013`, 25 December 2026) gives the complete singleton classification with bound $b<10{,}000{,}000$ and the six-solution list. Distinguish Lean-checked finiteness (v0.3.0) from the exact-computation classification (v0.5.0), and note that v0.5.0 postdates the 23 December 2026 snapshot.
3. **`lean/README.md:79-80`** — Update the Left to Solve bullet to qualify it as the earlier 1–2 December 2026 note, and add bullets under "Cited from the literature" for (a) `jasonjche/erdos-288`, `results/moment-separation/MomentCase.lean`, `Erdos288.moment_case` and its note dated 16 December 2026 (repository 17 December 2026), and (b) Gao and Yuan, `AOZHIER/erdos-288-log-bounds`, v0.3.0 (22 December 2026, `singleton_finite_harmonic`, `i2_card_eq_1`) and v0.5.0 (25 December 2026, complete classification $b<10{,}000{,}000$), with DOIs and dates.
4. **`lean/README.md:88-89`** — Keep "(kernel proof 2026-12-04)" and add that the 16–17 December `jasonjche/erdos-288` moment-separation result and the 22–25 December Gao–Yuan singleton results are later independent work; do not imply the record's proof depends on them.

## Acceptance criteria

- [ ] `README.md:9` keeps Theorem 1 unchanged and is accompanied by a status/attribution note citing `jasonjche/erdos-288` (`MomentCase.lean`, `Erdos288.moment_case`, note dated 16 December 2026, repository created 17 December 2026) and explaining that it implies Theorem 1 for each fixed $K$, while the record's 4 December proof remains independent.
- [ ] `README.md:39` no longer states that the single-upper-element localization appears only in the 1–2 December Left to Solve notes; it cites Gao and Yuan's v0.3.0 (22 December 2026, Zenodo `10.5281/zenodo.25532621`) Lean proof of `singleton_finite_harmonic` and `formal-conjectures` `i2_card_eq_1`, and v0.5.0 (25 December 2026, Zenodo `10.5281/zenodo.25630013`) complete singleton classification $b<10{,}000{,}000$ with its six-solution list, distinguishing the two tiers and the snapshot date.
- [ ] `lean/README.md:79-80` retains the 1–2 December Left to Solve attribution as earlier work and adds dated literature bullets for `jasonjche/erdos-288` and Gao–Yuan (`AOZHIER/erdos-288-log-bounds`) at v0.3.0 and v0.5.0.
- [ ] `lean/README.md:88-89` retains the 4 December 2026 kernel-proof date and notes the later independent December results.
- [ ] The record's Theorem 1, Theorem 2, proofs, formal statements, and independence claims remain unchanged.
