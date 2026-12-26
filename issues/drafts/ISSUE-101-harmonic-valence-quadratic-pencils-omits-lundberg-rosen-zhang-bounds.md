---
id: ISSUE-101
title: "harmonic-valence-quadratic-pencils lower-bound frontier omits Lundberg-Rosen-Zhang upper bound"
severity: minor
priority: P3
category: attribution
labels: ["attribution", "literature"]
confidence: high
submit_ready: true
affected: ["problems/harmonic-valence-quadratic-pencils/README.md:9", "problems/harmonic-valence-quadratic-pencils/README.md:15", "problems/harmonic-valence-quadratic-pencils/README.md:38", "problems/harmonic-valence-quadratic-pencils/README.md:48", "https://arxiv.org/abs/2611.13278v1", "commit d4a06d49ec8641a3e308f8447216cdc5d2685bb2"]
source_finding_ids: []
source_candidate_ids: []
---

## Summary

The harmonic-valence-with-a-quadratic-term record presents its Part II lower construction as the frontier for $N(n,2)$, the maximum number of distinct complex zeros of $p+\overline q$ for polynomials of degrees $n$ and $2$. It states $\liminf_{n\to\infty} N(n,2)/n \ge 4$ and advertises a "separation of asymptotic bounds" that excludes $3n+C$, without citing the matching upper bound of Erik Lundberg, Zvi Rosen and Teng Zhang, "On the number of zeros of polyanalytic polynomials", arXiv:2611.13278v1 (9 November 2026). That paper proves every finite-zero polynomial of degree $n$ in $z$ and $m<n$ in $\bar z$ has at most $(4m+1)n-5m$ distinct zeros, with asymptotically sharp examples for each fixed $m$. For $m=2$ this gives $N(n,2)\le 9n-10$, and its examples give $N(n,2)/n\to 9$. The record's Part I sharp family bound and Part II single-quadratic construction remain distinct contributions, but the state-of-question and lower-bound frontier statements are stale.

## Impact

Readers may believe the lower-bound slope $4$ or the exclusion of $3n+C$ defines the frontier for the unrestricted $N(n,2)$ problem, missing that $N(n,2)/n$ is already known to have exact linear slope $9$ asymptotically (upper bound $9n-10$, examples tending to $9$). The record's own formal results in Lundberg's family and its fixed-quadratic construction are not challenged; the missing citation only affects positioning and the state-of-question framing.

## Evidence

- `problems/harmonic-valence-quadratic-pencils/README.md:9` — "**A separation of asymptotic bounds.** ... In the second family the guaranteed count divided by $n$ tends to $4$. This excludes an upper bound $3n+C$ for the unrestricted problem". The slope-$4$ lower bound and the $3n+C$ exclusion are presented without relation to known upper bounds.
- `problems/harmonic-valence-quadratic-pencils/README.md:15` — defines $N(n,2)$ as the maximum number of distinct complex zeros over degrees $n$ and $2$, without citing the general bound of arXiv:2611.13278v1.
- `problems/harmonic-valence-quadratic-pencils/README.md:38` — "Consequently $\liminf_{n\to\infty}N(n,2)/n\ge4$." This is a valid lower bound but not stated against the asymptotically sharp upper bound.
- `problems/harmonic-valence-quadratic-pencils/README.md:48` — "the exclusion of a universal bound of the form $3n+C$" is listed as a formal-verification highlight, again without the later known upper bound context.
- `https://arxiv.org/abs/2611.13278v1` — Erik Lundberg, Zvi Rosen and Teng Zhang, "On the number of zeros of polyanalytic polynomials", submitted 9 November 2026. The abstract states: "We prove that a complex polynomial $f(z,\bar z)$ of degree $n$ in $z$ and degree $m<n$ in $\bar{z}$, with finitely many zeros, has at most $(4m+1)n-5m$ distinct zeros in $\mathbb{C}$... We provide examples showing that the bound is asymptotically sharp as $n\to\infty$ for each fixed $m$." Setting $m=2$ gives $N(n,2)\le 9n-10$ and examples with $N(n,2)/n\to9$.
- The preprint predates the record; the record's introduction does not cite it.

## Reproduction

RAW=https://raw.githubusercontent.com/continuable-intelligence/continuable-intelligence-mathematical-results/d4a06d49ec8641a3e308f8447216cdc5d2685bb2; curl -sL "$RAW/problems/harmonic-valence-quadratic-pencils/README.md" | nl -ba | sed -n '9p;15p;38p;48p'; curl -sL https://arxiv.org/abs/2611.13278 | sed -n '/<blockquote class="abstract/,/<\/blockquote>/p' | sed 's/<[^>]*>//g'; curl -sL https://arxiv.org/abs/2611.13278 | grep -oE '<title>[^<]*|Submitted on[^<]*' | head -4

## Expected vs actual

| | |
|---|---|
| **Expected** | The record should cite Lundberg, Rosen and Zhang, arXiv:2611.13278v1 (9 November 2026), state the $m=2$ specialization $N(n,2)\le 9n-10$ and the asymptotically sharp examples with $N(n,2)/n\to 9$, and describe its own lower bound and $3n+C$ exclusion as suboptimal relative to that known bound while keeping its distinct Part I and Part II contributions. |
| **Actual** | Lines 9, 15, 38 and 48 present the slope-$4$ lower bound and the exclusion of $3n+C$ as the frontier for the unrestricted $N(n,2)$ problem without citing the known upper bound $9n-10$ or the sharp-slope examples. |

## Proposed fix

Add arXiv:2611.13278v1 (Lundberg, Rosen and Zhang, 9 November 2026) to the introduction of `problems/harmonic-valence-quadratic-pencils/README.md`. Near line 15, alongside the definition of $N(n,2)$, note that the general bound gives $N(n,2)\le 9n-10$ and examples with $N(n,2)/n\to 9$. Reword line 38 to state the lower bound $\liminf N(n,2)/n\ge4$ in that context, and reword line 9's "separation of asymptotic bounds" so the exclusion of $3n+C$ and the slope-$4$ construction are framed relative to the known asymptotic slope $9$ rather than as the unrestricted frontier. Keep the record's Part I sharp family bound and Part II single-quadratic construction claims intact.

## Acceptance criteria

- [ ] `problems/harmonic-valence-quadratic-pencils/README.md` cites arXiv:2611.13278v1 (Lundberg, Rosen and Zhang, submitted 9 November 2026) with an accurate one-line description.
- [ ] The record states the $m=2$ specialization $N(n,2)\le 9n-10$ and that examples achieve $N(n,2)/n\to9$.
- [ ] Lines 9, 38 and 48 no longer frame the slope-$4$ lower bound or the $3n+C$ exclusion as the frontier for the unrestricted $N(n,2)$ problem.
- [ ] The Part I sharp family bound and Part II single-quadratic construction wording remains distinct and unchanged in substance.
