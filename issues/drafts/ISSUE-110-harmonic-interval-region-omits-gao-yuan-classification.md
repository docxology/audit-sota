---
id: ISSUE-110
title: "harmonic-interval-region omits Gao and Yuan's complete singleton classification, which settles the value-one case in full"
severity: medium
priority: P2
category: attribution
labels: ["attribution", "literature"]
confidence: high
submit_ready: true
affected: ["problems/harmonic-interval-region/README.md:3,9,13", "problems/harmonic-interval-region/lean/README.md:23-26,51-59", "https://github.com/AOZHIER/erdos-288-log-bounds", "https://doi.org/10.5281/zenodo.25532621", "https://doi.org/10.5281/zenodo.25619559", "https://doi.org/10.5281/zenodo.25630013", "commit d4a06d49ec8641a3e308f8447216cdc5d2685bb2"]
source_finding_ids: []
source_candidate_ids: []
---

## Summary

The record (dated 11 December 2026) proves that the value-one solutions with $\log b\le10^{1000}$ are exactly $[2,2]$, $[2,3]$ and $[3,6]$ (`problems/harmonic-interval-region/README.md:9`), and at `README.md:3` says: "The value one and the range are ours; the theorem says nothing about intervals with $\log b\gt 10^{1000}$, so whether these intervals are finitely many in all is the next question." Its literature discussion (`README.md:13`, `lean/README.md:51-59`) cites only Erdős–Graham, the problem page, its own earlier note and D. Canter's repository of solutions with $b\le20000$.

That framing is stale in light of Qikai Gao and Ao Yuan's `AOZHIER/erdos-288-log-bounds` (repository created 18 December 2026):

- **v0.3.0** (Zenodo `10.5281/zenodo.25532621`, created `2026-12-22T15:31:57Z`) adds a standalone Lean 4 proof of `singleton_finite_harmonic`, settling the finiteness of all integer-value singleton tails, including value one.
- **v0.4.0** (Zenodo `10.5281/zenodo.25619559`, created `2026-12-25T03:29:14Z`) and **v0.5.0** (Zenodo `10.5281/zenodo.25630013`, created `2026-12-25T13:00:20Z`) prove the complete classification: $H_b-H_x+1/c\in\mathbb Z$ has exactly the six triples $(0,1,1),(0,2,2),(1,2,2),(0,3,6),(1,3,6),(2,6,20)$, with unconditional bound $b<10{,}000{,}000$ in v0.5.0. Under $x=a-1$, the value-one solutions are exactly $[2,2]$ ($k=2$), $[2,3]$ ($k=6$) and $[3,6]$ ($k=20$), so no value-one solution has $\log b>10^{1000}$.

The record's Theorem 1, Theorem 2 and kernel-certified proof remain valid and independent; the issue is missing later attribution and a stale "next question" statement.

## Impact

Readers of `README.md:3,13` and `lean/README.md:23-26,51-59` may believe the unrestricted value-one singleton case remains open beyond the explicit range, and will miss that Gao and Yuan's complete classification settles the value-one case (with $b<10{,}000{,}000$) and subsumes the exceptional branch. Canter's partial lists are the only comparison offered, which understates the current state of the literature. The record's explicit-range theorem and its self-contained proof remain valid.

## Evidence

- `problems/harmonic-interval-region/README.md:3` — "We prove a precise form, stated by us, of the value-one case of a finiteness question of Erdős and Graham in an explicit range: the intervals $`[a,b]`$ of positive integers with $`\log b\le10^{1000}`$ for which $`1/a+\dots+1/b+1/k=1`$ ... are exactly $`[2,2]`$, $`[2,3]`$ and $`[3,6]`$." Later in the same paragraph: "The value one and the range are ours; the theorem says nothing about intervals with $`\log b\gt 10^{1000}`$, so whether these intervals are finitely many in all is the next question."
- `problems/harmonic-interval-region/README.md:9` — "**Theorem 1.** If $`(a,b)\in\mathcal S`$, then $`(a,b)`$ is $`(2,2)`$, $`(2,3)`$ or $`(3,6)`$, or $`\log b\gt 10^{1000}`$."
- `problems/harmonic-interval-region/README.md:13` — "A public repository of D. Canter lists, for every integer value, the solutions with $`b\le20000`$, found by computer, and those with $`a\gt b/2`$; for the value one it has the same three pairs. Theorem 1 extends the range to $`\log b\le10^{1000}`$." No Gao–Yuan result is cited.
- `problems/harmonic-interval-region/lean/README.md:23-24` — "`solutions` is the set of pairs `(a, b)` with `1 ≤ a ≤ b` and `1/a + ... + 1/b + 1/k = 1` for some `k ≥ 1`. `Statement`: every solution is `(2,2)`, `(2,3)` or `(3,6)`, or `log b > 10 ^ 1000`. `Converse`: the three pairs are solutions."
- `problems/harmonic-interval-region/lean/README.md:51-59` — Under "Cited from the literature", the bullets cite Erdős–Graham and the problem page, the authors' earlier note `[so2]` (`HarmonicSecondFloor.main`), and the Canter repository. Gao–Yuan is not cited.
- `https://github.com/AOZHIER/erdos-288-log-bounds` — repository created 18 December 2026; description: "Logarithmic counting bounds, two-signed scale separation, effective constants, and Lean 4 core verification for Erdős–Graham Problem #288."
- `https://doi.org/10.5281/zenodo.25532621` — v0.3.0, created `2026-12-22T15:31:57Z`, "Harmonic Intervals, Singleton Finiteness, and Multi-Endpoint Counts (Erdős Problem #288)"; "adds the standalone Lean formalization of singleton finiteness and exponential separation for Erdős Problem #288."
- `https://doi.org/10.5281/zenodo.25619559` — v0.4.0, created `2026-12-25T03:29:14Z`, "Harmonic Intervals, Singleton Finiteness, Complete Classification, and Multi-Endpoint Counts (Erdős Problem #288)"; "$H_b - H_x + 1/c$ in Z has exactly six solutions ...", with effective bound $b<29{,}050{,}000$; "The general two-interval problem (both lengths unbounded) remains open."
- `https://doi.org/10.5281/zenodo.25630013` — v0.5.0, created `2026-12-25T13:00:20Z`, "Uniform Exponential Separation of Interval Harmonic Sums and Complete Classification of the Singleton-Tail Case of Erdős–Graham Problem #288"; "lowers the effective singleton-tail bound to b < 10,000,000 ... Retains the full Lean 4.36.0 formalization of ineffective +1/c finiteness."
- `https://raw.githubusercontent.com/AOZHIER/erdos-288-log-bounds/main/README.md` — Theorem 1.3: every triple $(x,b,c)$ with $0\le x<b$, $c\ge1$ and $H_b-H_x+1/c\in\mathbb Z$ obeys "b < 10{,}000{,}000"; Theorem 1.4: "exactly six solutions: overlapping (0,1,1), (0,2,2), (1,2,2) and unique three disjoint (c>b) solutions (0,3,6), (1,3,6), (2,6,20)." With $x=a-1$, the value-one pairs are $[2,2]$ ($k=2$), $[2,3]$ ($k=6$) and $[3,6]$ ($k=20$).

## Reproduction

```sh
RAW=https://raw.githubusercontent.com/continuable-intelligence/continuable-intelligence-mathematical-results/d4a06d49ec8641a3e308f8447216cdc5d2685bb2
curl -sL "$RAW/problems/harmonic-interval-region/README.md" | nl -ba | sed -n '3p;9p;13p'
curl -sL "$RAW/problems/harmonic-interval-region/lean/README.md" | nl -ba | sed -n '23,26p;51,59p'

for id in 25532621 25619559 25630013; do
  curl -sL "https://zenodo.org/api/records/$id" | jq -r '[.metadata.title,.metadata.version,.created] | @tsv'
done
curl -sL https://raw.githubusercontent.com/AOZHIER/erdos-288-log-bounds/main/README.md | grep -nE 'Theorem 1\.3|Theorem 1\.4|10\{,\}000\{,\}000|exactly six solutions'
```

## Expected vs actual

| | |
|---|---|
| **Expected** | `README.md:3` and `:13` and `lean/README.md:51-59` should disclose that Gao–Yuan v0.3.0 (22 December 2026) proves singleton finiteness in Lean and v0.4.0/v0.5.0 (25 December 2026) prove the complete six-triple classification with $b<10{,}000{,}000$, under which the value-one solutions are exactly $[2,2]$, $[2,3]$ and $[3,6]$. The record (dated 11 December 2026) should present its $\log b\le10^{1000}$ range theorem as an earlier independent explicit-range result, not as the current frontier, and should no longer ask whether the unrestricted value-one case is finite. |
| **Actual** | `README.md:3` states "whether these intervals are finitely many in all is the next question"; `README.md:13` and `lean/README.md:51-59` cite only Canter, the problem page and the authors' earlier note; Gao–Yuan v0.3.0/v0.4.0/v0.5.0 and the complete classification are absent. |

## Proposed fix

Update only the status and literature prose in `problems/harmonic-interval-region/README.md` and `problems/harmonic-interval-region/lean/README.md`; preserve Theorem 1, Theorem 2, `Converse`, both kernel certificates, all proofs and Lean declarations.

1. **`README.md:3`** — Keep the record's explicit-range statement and its scope sentence about $\log b>10^{1000}$ as a limitation of this theorem. Replace "so whether these intervals are finitely many in all is the next question" with the current status: Gao and Yuan's v0.3.0 (Zenodo `10.5281/zenodo.25532621`, 22 December 2026) proves singleton finiteness in Lean, and v0.4.0/v0.5.0 (`10.5281/zenodo.25619559`, `10.5281/zenodo.25630013`, 25 December 2026) classify $H_b-H_x+1/c\in\mathbb Z$ as exactly six triples with $b<10{,}000{,}000$; in particular the value-one solutions are exactly $[2,2]$, $[2,3]$ and $[3,6]$, so the branch $\log b>10^{1000}$ contains no value-one solution. Note that the record is dated 11 December 2026 and its proof remains independent; keep that the general two-interval problem remains open.
2. **`README.md:13`** — After the Canter sentence, add Gao–Yuan as a later, stronger comparison: v0.3.0 Lean finiteness and v0.4.0/v0.5.0 complete classification with values, six-triple list and $b<10{,}000{,}000$, stating explicitly that this settles the unrestricted value-one case. Keep the earlier-note and Canter discussion.
3. **`lean/README.md:51-59`** — Add dated bullets under "Cited from the literature" for `AOZHIER/erdos-288-log-bounds` and v0.3.0/v0.4.0/v0.5.0, with DOIs, the `singleton_finite_harmonic` theorem, the six triples and $b<10{,}000{,}000$; note they are external results not checked in this project's Lean. Keep the `[so2]` and Canter bullets unchanged.
4. Do not alter the formal `Statement` or `Converse` declarations; if a remark is added to `lean/README.md:23-26`, keep `log b > 10 ^ 1000` as the statement of this project and clearly separate the external strengthening.

## Acceptance criteria

- [ ] `README.md:3` no longer presents unrestricted value-one finiteness as "the next question"; it cites Gao–Yuan v0.3.0 (22 December 2026) and v0.4.0/v0.5.0 (25 December 2026), the six triples and $b<10{,}000{,}000$, and states that the value-one solutions are exactly $[2,2]$, $[2,3]$ and $[3,6]$.
- [ ] `README.md:13` adds Gao–Yuan as a later comparison alongside Canter and states that the complete classification supersedes the range restriction, while retaining the record's independent-range claim.
- [ ] `lean/README.md:51-59` cites the Gao–Yuan repository and v0.3.0/v0.4.0/v0.5.0 with dates and DOIs, marking them as external and not checked in this project's Lean.
- [ ] The record's Theorem 1, Theorem 2, `Converse`, certificate declarations, proofs and Lean formal statements remain unchanged.
- [ ] The record's 11 December 2026 date and the independence of its explicit-range proof are preserved in the wording.
