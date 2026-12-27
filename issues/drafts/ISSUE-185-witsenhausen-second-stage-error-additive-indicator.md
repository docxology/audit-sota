---
id: ISSUE-185
title: "witsenhausen-cheap-control-rate README states the two second-stage error bounds as separate inequalities, false on their overlap"
severity: minor
priority: P3
category: statement-fidelity
labels: ["documentation", "statement-fidelity"]
confidence: high
submit_ready: true
affected:
  - "problems/witsenhausen-cheap-control-rate/README.md:22"
  - "problems/witsenhausen-cheap-control-rate/witsenhausen-cheap-control-rate.pdf, Lemma 3"
  - "problems/witsenhausen-cheap-control-rate/lean/WitsenhausenRate/Pointwise.lean:37-41"
  - "commit d4a06d49ec8641a3e308f8447216cdc5d2685bb2"
source_finding_ids: []
source_candidate_ids: []
---

## Summary

`problems/witsenhausen-cheap-control-rate/README.md:22` says: “The second-stage error is at most $`a^2`$ when $`|N|\ge z_0`$ and at most $`4a^2`$ when $`|x|\ge a/2`$ and $`|N|\ge a-z_0`$.” Read as separate pointwise upper bounds, the first is false on the overlap of the two events. The note's Lemma 3 and Lean's `estimation_le` instead give the **additive indicator bound** $a^2 1_{|N|\ge z_0} + 4a^2 1_{|x|\ge a/2} 1_{|N|\ge a-z_0}$; in the overlap the error can be up to $5a^2$, not $a^2$.

## Impact

The stated pointwise bound is false: a reader applying the first inequality on $|N|\ge z_0$ gets a wrong estimate for $x$ and $N$ satisfying both events. The three-level proof's Gaussian estimate uses the correct additive expression (`README.md:26` and Lemma 3); this is an exposition/statement error, not a failure of the formal theorem.

## Evidence

- `problems/witsenhausen-cheap-control-rate/README.md:22`: the quoted separate-bound sentence.
- `problems/witsenhausen-cheap-control-rate/lean/WitsenhausenRate/Pointwise.lean:37-41`:
  `(threeF a x - threeG a z₀ (threeF a x + n)) ^ 2 ≤ a ^ 2 * (if z₀ ≤ |n| then 1 else 0) + 4 * a ^ 2 * ((if a / 2 ≤ |x| then 1 else 0) * (if a - z₀ ≤ |n| then 1 else 0))`.
- The note's Lemma 3 states the same sum, with the two event indicators.

Counterexample: take $a=1$, $z_0=1/2$, $x=1/2$, and $N=-3/2$. Then $f_a(x)=1$, $f_a(x)+N=-1/2$, and $g(-1/2)=-1$ under the README thresholds, so the squared second-stage error is $(1-(-1))^2=4$. All three conditions $|N|\ge z_0=1/2$, $|x|\ge a/2$, and $|N|\ge a-z_0=1/2$ hold, but the first README bound claims the error is at most $a^2=1$. The additive bound gives $1+4=5$, consistent with the error $4$.

## Reproduction

```sh
git clone https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results.git
cd continuable-intelligence-mathematical-results
git checkout d4a06d49ec8641a3e308f8447216cdc5d2685bb2
nl -ba problems/witsenhausen-cheap-control-rate/README.md | sed -n '19,27p'
nl -ba problems/witsenhausen-cheap-control-rate/lean/WitsenhausenRate/Pointwise.lean | sed -n '36,44p'
```

## Expected vs actual

| | |
|---|---|
| **Expected** | The README states the additive pointwise bound: $(f_a(x)-g(f_a(x)+N))^2\le a^2 1_{|N|\ge z_0}+4a^2 1_{|x|\ge a/2}1_{|N|\ge a-z_0}$ (or explicitly says the two terms sum). |
| **Actual** | The README states “at most $a^2$ when $|N|\ge z_0$” and a second separate “at most $4a^2$” clause, which is false on the overlap. |

## Proposed fix

Replace the second sentence of `problems/witsenhausen-cheap-control-rate/README.md:22` with the additive indicator inequality matching Lemma 3 and `Pointwise.lean:37-41`; keep the theorem, proof, and Lean code unchanged.

## Acceptance criteria

- [ ] README line 22 states the additive indicator bound and does not assert the false standalone $a^2$ bound on $|N|\ge z_0$.
- [ ] The expression matches Lean `estimation_le` and note Lemma 3.
- [ ] No theorem or proof changes.
