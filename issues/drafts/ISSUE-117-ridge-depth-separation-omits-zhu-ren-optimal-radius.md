---
id: ISSUE-117
title: "ridge-depth-separation omits Zhu–Ren's 24 December 2026 optimal support-radius results"
severity: minor
priority: P3
category: attribution
labels: ["attribution", "literature"]
confidence: high
submit_ready: true
affected: ["problems/ridge-depth-separation/README.md:3,9,14", "problems/ridge-depth-separation/lean/README.md:3-4", "README.md:420-421", "https://arxiv.org/abs/2612.41251", "commit d4a06d49ec8641a3e308f8447216cdc5d2685bb2"]
source_finding_ids: []
source_candidate_ids: []
---

## Summary

The ridge-depth-separation record settles the depths-two-and-three case of Safran's question with a support radius polynomial in the dimension, namely uniform on a ball of radius $Cd^3$ (`problems/ridge-depth-separation/README.md:3,9,14`). It describes Safran's remaining quantitative goal, a support radius polynomial in $d$ or bounded by an absolute constant, without claiming optimality. On 24 December 2026, Zetong Zhu and Jiankang Ren posted arXiv:2612.41251v1, *Depth Separation and Sharp Approximation Bounds under Product Distributions*, which determines the minimum support radius for exponential depth separation between depth-two and depth-three ReLU networks under product distributions: the optimal radius is $\Theta(\sqrt{d})$ over product distributions and $\Theta(d)$ over uniform cubes. The record predates that preprint by thirteen days and makes no optimality claim, so the defect is a missing dated citation and stale state-of-question framing; the record's own theorems and proofs are unaffected.

## Impact

Readers of `problems/ridge-depth-separation/README.md:3` are left with the impression that the optimal support radius for depths two and three is unresolved at the scale stated there, when the cited December preprint claims a sharp determination and credits this record as prior work. Downstream readers may also cite the $Cd^3$ radius without noting that the optimal radius is $\Theta(d)$ over uniform cubes. The theorem remains correct and independently proved; only the literature attribution and currency of the open-question framing need correction.

## Evidence

- `problems/ridge-depth-separation/README.md:3` — "We settle the case of depths two and three, with support radius polynomial in the dimension, of the question of Safran ... Safran proves such a separation with a law supported at radius exponential in $d^3$ and writes that his result 'leaves open the quantitatively stronger goal of obtaining the same separation with support radius polynomial in $d$, or ideally bounded by an absolute constant' ... Nothing here concerns a radius bounded by an absolute constant, nor depths other than two and three."
- `problems/ridge-depth-separation/README.md:9` — "**Theorem 1.** ... computed on $\mathbb R^d$ by a ReLU network of depth three of width at most $Cd^3$, ... with $R=Cd^3$".
- `problems/ridge-depth-separation/README.md:14` — "**Corollary 2.** ... with the support radius $Cd^3$ in place of $2^{C'd^3}$."
- `https://arxiv.org/abs/2612.41251` — Zetong Zhu and Jiankang Ren, *Depth Separation and Sharp Approximation Bounds under Product Distributions*, arXiv:2612.41251v1, submitted 24 December 2026. The abstract states: "We determine the minimum support radius for exponential depth separation between depth-two and depth-three ReLU networks under product distributions, with no restrictions on the weights of the shallow network. For globally 1-Lipschitz targets taking values in [0,1] and fixed small approximation error, the optimal radius is Θ(√d) over product distributions and Θ(d) over uniform cubes." Table 1 of the preprint cites the prior uniform-on-ball radius $R=Cd^3$ result of this record (at commit `13e636e`, the record's first publication).
- The record's first commit `13e636e` is dated 11 December 2026, thirteen days before the preprint's submission; the record makes no optimality claim, and its Theorems 1 and 3 and Corollary 2 are unchanged.

## Reproduction

```sh
git clone https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results.git
cd continuable-intelligence-mathematical-results
git checkout d4a06d49ec8641a3e308f8447216cdc5d2685bb2
nl -ba problems/ridge-depth-separation/README.md | sed -n '3p;9p;14p'

cd /tmp
curl -sL https://arxiv.org/abs/2612.41251 \
  | grep -oE '<meta name="citation_(title|author|date)" content="[^"]+"'
curl -sL https://arxiv.org/abs/2612.41251 | grep -oE '<blockquote class="abstract[^>]*>.*</blockquote>'
```

The first `nl` command shows the polynomial-radius statements and the quoted Safran open goal. The `curl` commands show the preprint's title, authors, date (2026/12/24), and abstract with the $\Theta(\sqrt d)$ and $\Theta(d)$ optimal radius.

## Expected vs actual

| | |
|---|---|
| **Expected** | The record README cites Zhu–Ren's December 2026 optimal-radius results as later work that sharpens the state of the question, while stating that the record's own $Cd^3$ theorems are independent and remain unchanged. |
| **Actual** | The record README describes the polynomial-radius goal without citing Zhu–Ren, leaving the state-of-question presentation stale as of 24 December 2026. |

## Proposed fix

Keep Theorems 1 and 3 and Corollary 2 and every proof claim unchanged. Add a dated citation near the end of the introductory paragraph at `problems/ridge-depth-separation/README.md:3` (and, if desired, a sentence after Corollary 2 at line 14), for example:

> After this note was written, Zhu and Ren (arXiv:2612.41251v1, 24 December 2026) determined the minimum support radius for this separation under product distributions, obtaining $\Theta(\sqrt{d})$ over product distributions and $\Theta(d)$ over uniform cubes, and cite the present record for the prior uniform-on-ball radius $Cd^3$ bound. The present note makes no optimality claim, and its theorem is independent of that later work.

In `problems/ridge-depth-separation/lean/README.md:3-4`, add the same date-qualified reference to Zhu–Ren in the accompanying-note or citation context, without changing the formal statements. If the root summary at `README.md:420-421` is edited in the same pass, mention the later optimal-radius result there as well, but do not make that edit if it would conflict with an open pull request.

## Acceptance criteria

- [ ] `problems/ridge-depth-separation/README.md:3` (and optionally the text after line 14) cites Zhu and Ren, arXiv:2612.41251v1 (24 December 2026), with the $\Theta(\sqrt d)$ product-distribution and $\Theta(d)$ uniform-cube optimal radius, and notes that the record's $Cd^3$ theorem is independent and unchanged.
- [ ] `problems/ridge-depth-separation/lean/README.md:3-4` includes a date-qualified reference to arXiv:2612.41251v1 without altering any Lean statement or formal scope claim.
- [ ] Theorems 1 and 3, Corollary 2, all proof claims, and the Lean project remain unchanged.
