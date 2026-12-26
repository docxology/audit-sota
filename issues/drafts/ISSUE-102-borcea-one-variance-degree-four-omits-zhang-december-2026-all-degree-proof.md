---
id: ISSUE-102
title: "borcea-one-variance-degree-four omits Zhang's 18 December 2026 all-degree mean-deviation proof and says the article was not located"
severity: minor
priority: P3
category: attribution
labels: ["attribution", "literature"]
confidence: high
submit_ready: true
affected: ["problems/borcea-one-variance-degree-four/README.md:9,29", "problems/borcea-one-variance-degree-four/lean/README.md:117-119", "https://hexagonmath.org/2612.04066v1", "https://hexagonmath.org/pdf/2612.04066v1", "commit d4a06d49ec8641a3e308f8447216cdc5d2685bb2"]
source_finding_ids: []
source_candidate_ids: []
---

## Summary

The record (dated 23 December 2026) credits only Sendov, Shen and Yuan and Li for the mean-deviation bound in all degrees at `problems/borcea-one-variance-degree-four/README.md:9`, and at :29 cites Zhang only for the case `p=2` (arXiv:2610.02035v1, Theorem 1.2). Its Lean literature review, P4 at `problems/borcea-one-variance-degree-four/lean/README.md:117-119`, lists Teng Zhang's `borcea-p1-variance` repository at commit `9bc8380496bd` of 15 December 2026 but records (README read; the article was not located; not run here).

Teng Zhang's preprint *Borcea's variance conjecture for complex polynomials*, hexagon:2612.04066v1, is now publicly available at https://hexagonmath.org/2612.04066v1 (version 1 published 18 December 2026; manuscript date 15 December 2026). It proves that every zero of a complex polynomial of degree at least two has a critical point within the mean deviation of the zeros (Theorem 1.4), and hence establishes Borcea's `r`-variance conjecture for `1 <= r <= infinity` in all degrees. The record's independent quartic Lean proof remains valid and independent; this is an attribution and stale-state-of-the-art issue.

## Impact

Readers relying on README.md:9 may believe the all-degree mean-deviation proof is due only to Sendov, Shen and Yuan and to Li, and readers relying on README.md:29 may think Zhang's contribution covers only `p=2`. The Lean P4 entry incorrectly states that Zhang's article cannot be located, leaving the record's literature audit stale. The record's own quartic theorem and its independence claims are unaffected.

## Evidence

- `problems/borcea-one-variance-degree-four/README.md:9` — "Schubr, Theorem 1.3 proves a stronger quartic bound using the circular deviation. Sendov, Shen and Yuan and Li report the mean-deviation bound in all degrees. The accompanying proof is independent of those developments." Zhang's all-degree preprint is not cited.
- `problems/borcea-one-variance-degree-four/README.md:29` — "Zhang, Theorem 1.2 (https://arxiv.org/abs/2610.02035v1) proves the bound at p=2 for every degree. Yi Taifeng reports the bound for every degree at p>=17/10..." Only the `p=2` paper is cited.
- `problems/borcea-one-variance-degree-four/lean/README.md:117-119` — "(P4) https://github.com/zhangteng2000/borcea-p1-variance, commit 9bc8380496bd of 15 December 2026: verification code of a computer-assisted proof of the bound `σ_1` in every degree (README read; the article was not located; not run here)."
- `https://hexagonmath.org/2612.04066v1` — Hexagon record `hexagon:2612.04066v1`, headline "Borcea's variance conjecture for complex polynomials", contributed by Teng Zhang (ORCID 0009-0003-4204-3682), version 1, published 2026-12-18, CC BY 4.0. Abstract: "We prove that every zero of a complex polynomial of degree at least two has a critical point at distance at most the mean deviation of the zeros. This establishes Borcea's r-variance conjecture for all 1 <= r <= infinity."
- `https://hexagonmath.org/pdf/2612.04066v1` — manuscript dated December 15, 2026. Theorem 1.4: "Let p be a complex polynomial of degree n >= 2. For every zero a of p, there exists a critical point ζ of p such that |a - ζ| <= σ_1(p). In particular, Conjecture 1.1 holds for all 1 <= r <= infinity." The proof concludes that since `σ_1(p) <= σ_r(p)` for every `r >= 1`, the same critical point works for every `r`.

## Reproduction

RAW=https://raw.githubusercontent.com/continuable-intelligence/continuable-intelligence-mathematical-results/d4a06d49ec8641a3e308f8447216cdc5d2685bb2; curl -sL "$RAW/problems/borcea-one-variance-degree-four/README.md" | nl -ba | sed -n '9p;29p'; curl -sL "$RAW/problems/borcea-one-variance-degree-four/lean/README.md" | nl -ba | sed -n '117,119p'; curl -sL https://hexagonmath.org/2612.04066v1 | grep -oE '"headline":"[^"]+"|"datePublished":"[^"]+"|"abstract":"[^"]+"'; curl -sL https://hexagonmath.org/pdf/2612.04066v1 | pdftotext - - | grep -A4 -E 'Theorem 1.4|Date: December 15, 2026'

## Expected vs actual

| | |
|---|---|
| **Expected** | README.md:9 should credit Teng Zhang's preprint *Borcea's variance conjecture for complex polynomials*, hexagon:2612.04066v1 (version 1, 18 December 2026; manuscript dated 15 December 2026), for the mean-deviation bound in all degrees, alongside Sendov, Shen and Yuan and Li. README.md:29 should distinguish Zhang's `p=2` theorem (arXiv:2610.02035v1) from the all-degree `σ_1` / `σ_r` theorem in hexagon:2612.04066v1. Lean README P4 should link the located preprint instead of saying the article was not located. |
| **Actual** | README.md:9 credits only Sendov, Shen and Yuan and Li for the all-degree mean-deviation bound; README.md:29 cites Zhang only for `p=2`; `lean/README.md:117-119` states that the article was not located. |

## Proposed fix

In `problems/borcea-one-variance-degree-four/README.md`:

- At line 9, add Teng Zhang, *Borcea's variance conjecture for complex polynomials*, Hexagon preprint hexagon:2612.04066v1 (version 1, 18 December 2026; manuscript dated 15 December 2026), https://hexagonmath.org/2612.04066v1, proving the mean-deviation bound in every degree and hence the `r`-variance bound for all `1 <= r <= infinity`, alongside Sendov, Shen and Yuan and Li. Keep the sentence that the accompanying proof is independent.
- At line 29, distinguish the two Zhang works: arXiv:2610.02035v1, Theorem 1.2, proves the bound at `p=2` for every degree, whereas hexagon:2612.04066v1 proves the `σ_1` bound in every degree and thus every `1 <= r <= infinity`. Update the sentence "Section 1 of the paper compares the results in detail" only if needed to cover both papers.

In `problems/borcea-one-variance-degree-four/lean/README.md` at P4 (lines 117-119), replace "(README read; the article was not located; not run here)" with a link to https://hexagonmath.org/2612.04066v1 (hexagon:2612.04066v1, version 1 posted 18 December 2026; manuscript dated 15 December 2026; abstract/statement read; repository and proof not built or run here).

Leave the record's Theorem 1, Corollary 1, Theorem 2, Lean development, and independence claims unchanged. Regenerate any citation metadata if present.

## Acceptance criteria

- [ ] `problems/borcea-one-variance-degree-four/README.md:9` cites Teng Zhang, hexagon:2612.04066v1 (18 December 2026; manuscript dated 15 December 2026), for the all-degree mean-deviation bound and the `1 <= r <= infinity` consequence, alongside Sendov, Shen and Yuan and Li.
- [ ] `problems/borcea-one-variance-degree-four/README.md:29` distinguishes arXiv:2610.02035v1 (`p=2`) from hexagon:2612.04066v1 (all-degree `σ_1` and all `r >= 1`).
- [ ] `problems/borcea-one-variance-degree-four/lean/README.md:117-119` no longer says "the article was not located" and links the Hexagon preprint with its date and version.
- [ ] The record's independent quartic Lean proof and its independence claims remain unchanged and are not implied to depend on Zhang's work.
